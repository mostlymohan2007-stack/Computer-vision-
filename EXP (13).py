"""
Task 9: Image scaling (bigger and smaller).
"""
import cv2
from resources import get_image_path, ensure_downloaded


def run():
    ensure_downloaded()
    img = cv2.imread(get_image_path())
    if img is None:
        print("Could not read image.")
        return
    h, w = img.shape[:2]
    # Scale down to 50%
    smaller = cv2.resize(img, (w // 2, h // 2), interpolation=cv2.INTER_AREA)
    # Scale up to 150%
    bigger = cv2.resize(img, (int(w * 1.5), int(h * 1.5)), interpolation=cv2.INTER_LINEAR)
    cv2.imshow("Original", img)
    cv2.imshow("Smaller (50%)", smaller)
    cv2.imshow("Bigger (150%)", bigger)
    print("Task 9: Scaling done. Close windows to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
