import ctypes
import subprocess
import time
from datetime import datetime
from pathlib import Path
import cv2
import numpy as np


def find_built_in_camera_index(exclude_keywords: tuple[str, ...] = ("poly", "studio", "obs", "virtual")) -> int:
    """
    Lists Windows camera devices and returns the index of the first built-in/integrated
    camera, skipping excluded devices like Poly Studio.
    """
    ps_command = (
        "Get-PnpDevice -Class Camera,Image -Status OK | "
        "Select-Object -ExpandProperty FriendlyName"
    )
    try:
        result = subprocess.run(
            ["powershell", "-NoProfile", "-Command", ps_command],
            capture_output=True,
            text=True,
            timeout=3,
            creationflags=subprocess.CREATE_NO_WINDOW,
        )
        devices = [line.strip() for line in result.stdout.splitlines() if line.strip()]

        for idx, name in enumerate(devices):
            lower_name = name.lower()
            if not any(bad in lower_name for bad in exclude_keywords):
                if any(good in lower_name for good in ("integrated", "built-in", "front", "hd webcam", "usb2.0")):
                    return idx

        for idx, name in enumerate(devices):
            if not any(bad in name.lower() for bad in exclude_keywords):
                return idx

    except Exception:
        pass

    return 0


def hide_folder_windows(folder_path: Path) -> None:
    try:
        ctypes.windll.kernel32.SetFileAttributesW(str(folder_path), 0x02)
    except Exception:
        pass


def get_sharpness_score(frame: np.ndarray) -> float:
    """
    Measures image sharpness using the variance of the Laplacian.
    Higher score = sharper edges; lower score = motion blur or out-of-focus.
    """
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    return float(cv2.Laplacian(gray, cv2.CV_64F).var())


def is_frame_valid(frame: np.ndarray, min_brightness: float = 20.0) -> bool:
    if frame is None or frame.size == 0:
        return False
    return float(np.mean(frame)) > min_brightness


def sharpen_frame(frame: np.ndarray, strength: float = 0.35) -> np.ndarray:
    """Applies subtle unsharp masking to make facial details crisp without noise."""
    blurred = cv2.GaussianBlur(frame, (0, 0), sigmaX=2.0)
    return cv2.addWeighted(frame, 1.0 + strength, blurred, -strength, 0)


def stamp_timestamp(frame: np.ndarray, text: str) -> np.ndarray:
    annotated = frame.copy()
    font = cv2.FONT_HERSHEY_SIMPLEX
    position = (15, annotated.shape[0] - 15)
    cv2.putText(annotated, text, position, font, 0.6, (0, 0, 0), 4, cv2.LINE_AA)
    cv2.putText(annotated, text, position, font, 0.6, (255, 255, 255), 2, cv2.LINE_AA)
    return annotated


def capture_sharpest_candidate(cap: cv2.VideoCapture, sample_frames: int = 5) -> np.ndarray | None:
    """Grabs multiple rapid frames and returns the single sharpest one."""
    best_frame = None
    best_score = -1.0

    for _ in range(sample_frames):
        ret, frame = cap.read()
        if not ret or not is_frame_valid(frame):
            continue

        score = get_sharpness_score(frame)
        if score > best_score:
            best_score = score
            best_frame = frame

    return best_frame


def snap_intruder(
    burst_count: int = 3,
    burst_delay: float = 0.35,
    warmup_timeout: float = 3.0,
) -> list[Path]:
    folder_path = Path.home() / "Documents" / ".trap_logs"
    folder_path.mkdir(parents=True, exist_ok=True)
    hide_folder_windows(folder_path)

    cam_index = find_built_in_camera_index()
    saved_files: list[Path] = []
    cap = cv2.VideoCapture(cam_index, cv2.CAP_DSHOW)

    try:
        if not cap.isOpened():
            print(f"Error: Could not open camera at index {cam_index}.")
            return saved_files

        # Request autofocus and minimize internal frame buffering so frames are fresh
        cap.set(cv2.CAP_PROP_AUTOFOCUS, 1)
        cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

        # Wait for exposure and autofocus to settle
        start_time = time.monotonic()
        ready = False
        while (time.monotonic() - start_time) < warmup_timeout:
            ret, frame = cap.read()
            if ret and is_frame_valid(frame):
                # Flush 4 frames so autofocus & auto-exposure finish locking in
                for _ in range(4):
                    cap.read()
                ready = True
                break
            time.sleep(0.05)

        if not ready:
            print("Error: Timed out waiting for camera sensor to wake up.")
            return saved_files

        # For each burst shot, sample 5 rapid frames and keep only the sharpest one
        for i in range(burst_count):
            if i > 0:
                time.sleep(burst_delay)

            sharp_frame = capture_sharpest_candidate(cap, sample_frames=5)
            if sharp_frame is None:
                continue

            # Apply light unsharp mask and timestamp
            crisp_frame = sharpen_frame(sharp_frame, strength=0.35)
            now = datetime.now()
            stamped = stamp_timestamp(crisp_frame, now.strftime("%Y-%m-%d %H:%M:%S"))

            full_path = folder_path / f"intruder_{now.strftime('%Y%m%d_%H%M%S')}_{i + 1}.jpg"
            if cv2.imwrite(str(full_path), stamped, [cv2.IMWRITE_JPEG_QUALITY, 95]):
                saved_files.append(full_path)
                print(f"Saved sharp photo (Camera {cam_index}): {full_path}")

    finally:
        cap.release()

    return saved_files


if __name__ == "__main__":
    snap_intruder()