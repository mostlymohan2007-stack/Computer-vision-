"""
Task 26: Reverse video frames (play video backwards).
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
    # Read all frames into list
    frames = []
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frames.append(frame)
    cap.release()
    if not frames:
        print("No frames in video.")
        return
    # Play backwards
    fps = 25
    delay = int(1000 / fps)
    for i in range(len(frames) - 1, -1, -1):
        cv2.imshow("Reverse Video", frames[i])
        if cv2.waitKey(delay) & 0xFF == ord("q"):
            break
    cv2.destroyAllWindows()
    print("Task 26: Reverse video done.")


if __name__ == "__main__":
    run()
