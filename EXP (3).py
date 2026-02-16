"""
Task 39: Reverse video in slow motion.
"""
import cv2
from resources import get_video_path, ensure_downloaded


def run():
    ensure_downloaded()
    path = get_video_path()
    cap = cv2.VideoCapture(path)
    if not cap.isOpened():
        print("Could not open video.")
        return
    frames = []
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frames.append(frame)
    cap.release()
    if not frames:
        print("No frames.")
        return
    # Slow motion: e.g. 5 FPS (delay 200 ms per frame)
    delay = 200
    for i in range(len(frames) - 1, -1, -1):
        cv2.imshow("Reverse Slow Motion", frames[i])
        if cv2.waitKey(delay) & 0xFF == ord("q"):
            break
    cv2.destroyAllWindows()
    print("Task 39: Reverse slow motion done.")


if __name__ == "__main__":
    run()
