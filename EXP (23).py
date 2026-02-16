"""
Task 19: Erosion (morphological) — same as Task 6, explicit morphological.
"""
import cv2
import numpy as np
from resources import get_image_path, ensure_downloaded


def run():
    ensure_downloaded()
    img = cv2.imread(get_image_path())
    if img is None:
        print("Could not read image.")
        return
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
    kernel = np.ones((7, 7), np.uint8)
    eroded = cv2.erode(binary, kernel)
    cv2.imshow("Binary", binary)
    cv2.imshow("Morphological Erosion", eroded)
    print("Task 19: Morphological erosion done. Close windows to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
