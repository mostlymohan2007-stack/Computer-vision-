"""
Task 25: Object detection (simple — using Haar cascade for cars/objects).
"""
import cv2
import os
from resources import get_image_path, ensure_downloaded


def run():
    ensure_downloaded()
    img = cv2.imread(get_image_path())
    if img is None:
        print("Could not read image.")
        return
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # Use OpenCV's built-in cascade (e.g. frontal face as generic object detector for demo)
    cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    if not os.path.exists(cascade_path):
        cascade_path = cv2.data.haarcascades + "haarcascade_eye.xml"
    detector = cv2.CascadeClassifier(cascade_path)
    # Detect objects (faces as example; for "watch" we use same idea — any cascade)
    objects = detector.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
    result = img.copy()
    for (x, y, w, h) in objects:
        cv2.rectangle(result, (x, y), (x + w, y + h), (0, 255, 0), 2)
    cv2.imshow("Original", img)
    cv2.imshow("Object Detection", result)
    print(f"Task 25: Detected {len(objects)} object(s). Close windows to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
