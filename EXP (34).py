"""
Task 30: Smile detection (Haar cascade).
"""
import cv2
from resources import get_image_path, ensure_downloaded


def run():
    ensure_downloaded()
    img = cv2.imread(get_image_path())
    if img is None:
        print("Could not read image.")
        return
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )
    smile_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_smile.xml")
    faces = face_cascade.detectMultiScale(gray, 1.1, 5)
    result = img.copy()
    for (fx, fy, fw, fh) in faces:
        roi_gray = gray[fy : fy + fh, fx : fx + fw]
        smiles = smile_cascade.detectMultiScale(roi_gray, 1.7, 20, minSize=(25, 25))
        for (sx, sy, sw, sh) in smiles:
            cv2.rectangle(
                result, (fx + sx, fy + sy), (fx + sx + sw, fy + sy + sh), (0, 255, 255), 2
            )
    cv2.imshow("Original", img)
    cv2.imshow("Smile Detection", result)
    print("Task 30: Smile detection done. Close windows to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
