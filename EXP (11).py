"""
Task 7: Video display (normal, slow, fast).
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
    fps = cap.get(cv2.CAP_PROP_FPS) or 25
    print("Press: n=normal, s=slow, f=fast, q=quit")
    delay_normal = int(1000 / fps)
    delay_slow = int(1000 / (fps * 0.5))
    delay_fast = int(1000 / (fps * 2))
    current_delay = delay_normal
    while True:
        ret, frame = cap.read()
        if not ret:
            cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            continue
        cv2.imshow("Video", frame)
        key = cv2.waitKey(current_delay) & 0xFF
        if key == ord("q"):
            break
        elif key == ord("n"):
            current_delay = delay_normal
            print("Normal speed")
        elif key == ord("s"):
            current_delay = delay_slow
            print("Slow")
        elif key == ord("f"):
            current_delay = delay_fast
            print("Fast")
    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
