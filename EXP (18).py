"""
Task 14: Perspective transform.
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
    h, w = img.shape[:2]
    # Four corners of original (source) and destination (e.g. trapezoid effect)
    src = np.float32([[0, 0], [w, 0], [w, h], [0, h]])
    dst = np.float32([[30, 30], [w - 30, 50], [w - 50, h - 30], [50, h - 50]])
    M = cv2.getPerspectiveTransform(src, dst)
    perspective = cv2.warpPerspective(img, M, (w, h))
    cv2.imshow("Original", img)
    cv2.imshow("Perspective Transform", perspective)
    print("Task 14: Perspective transform done. Close windows to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
