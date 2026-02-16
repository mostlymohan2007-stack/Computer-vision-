"""
Task 28: Vehicle detection in video (Haar cascade for cars).
"""
import cv2
import os
from resources import get_video_path, ensure_downloaded


def run():
    ensure_downloaded()
    path = get_video_path()
    cap = cv2.VideoCapture(path)
    if not cap.isOpened():
        print("Could not open video.")
        return
    # OpenCV has haarcascade for cars (full body)
    cascade_path = cv2.data.haarcascades + "haarcascade_fullbody.xml"
    if not os.path.exists(cascade_path):
        cascade_path = cv2.data.haarcascades + "haarcascade_upperbody.xml"
    if not os.path.exists(cascade_path):
        cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    car_cascade = cv2.CascadeClassifier(cascade_path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 25
    delay = max(1, int(1000 / fps))
    print("Playing video with vehicle detection. Press q to quit.")
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        vehicles = car_cascade.detectMultiScale(gray, 1.1, 3, minSize=(50, 50))
        for (x, y, w, h) in vehicles:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.imshow("Vehicle Detection", frame)
        if cv2.waitKey(delay) & 0xFF == ord("q"):
            break
    cap.release()
    cv2.destroyAllWindows()
    print("Task 28: Vehicle detection done.")


if __name__ == "__main__":
    run()
