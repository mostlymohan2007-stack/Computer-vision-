"""
Task 15: Harris corner detection.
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
    gray = np.float32(gray)
    # Harris: blockSize, ksize, k (sensitivity)
    dst = cv2.cornerHarris(gray, blockSize=2, ksize=3, k=0.04)
    dst = cv2.dilate(dst, None)
    result = img.copy()
    result[dst > 0.01 * dst.max()] = [0, 0, 255]
    cv2.imshow("Original", img)
    cv2.imshow("Harris Corners", result)
    print("Task 15: Harris corner detection done. Close windows to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
