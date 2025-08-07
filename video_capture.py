import logging
from collections import deque
import cv2

log = logging.getLogger("video")
vid_buffer = deque(maxlen=10_000)

def start_video(cam_index=0):
    cap = cv2.VideoCapture(cam_index)
    if not cap.isOpened():
        log.error(f"Camera {cam_index} could not be opened.")
        return
    log.info(f"Video capture started on camera {cam_index}")
    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            # Encode to JPEG to keep size manageable
            _, jpeg = cv2.imencode('.jpg', frame)
            vid_buffer.append(jpeg.tobytes())
    finally:
        cap.release()
