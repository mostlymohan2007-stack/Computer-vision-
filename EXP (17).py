"""
Task 13: Affine transform (rotation + scaling + translation).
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
    # Affine: 2x3 matrix. Example: scale 0.8, rotate ~15°, translate (50, 30)
    center = (w / 2, h / 2)
    M = cv2.getRotationMatrix2D(center, 15, 0.8)
    M[0, 2] += 50
    M[1, 2] += 30
    affine = cv2.warpAffine(img, M, (w, h))
    cv2.imshow("Original", img)
    cv2.imshow("Affine Transform", affine)
    print("Task 13: Affine transform done. Close windows to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
