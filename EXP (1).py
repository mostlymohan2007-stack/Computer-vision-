"""
Task 37: Foreground subtraction (extract foreground; background removed).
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
    # Simple approach: Otsu threshold -> foreground mask (bright = foreground or vice versa)
    _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    # Assume foreground is lighter; else invert
    if np.mean(img[thresh == 255]) < np.mean(img[thresh == 0]):
        thresh = cv2.bitwise_not(thresh)
    fg = cv2.bitwise_and(img, img, mask=thresh)
    cv2.imshow("Original", img)
    cv2.imshow("Foreground mask", thresh)
    cv2.imshow("Foreground only", fg)
    print("Task 37: Foreground subtraction. Close windows to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
