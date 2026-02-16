"""
Task 5: Histogram analysis by color.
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
    # Split into B, G, R channels
    b, g, r = cv2.split(img)
    # Compute histograms (256 bins, range 0-255)
    hist_b = cv2.calcHist([b], [0], None, [256], [0, 256])
    hist_g = cv2.calcHist([g], [0], None, [256], [0, 256])
    hist_r = cv2.calcHist([r], [0], None, [256], [0, 256])
    # Draw histograms on a black image
    h = 300
    w = 256
    hist_img = np.zeros((h, w * 3, 3), dtype=np.uint8)
    hist_img[:] = (0, 0, 0)
    for i in range(256):
        cv2.line(hist_img, (i, h), (i, h - int(hist_b[i] * h / max(hist_b))), (255, 0, 0), 1)
        cv2.line(hist_img, (w + i, h), (w + i, h - int(hist_g[i] * h / max(hist_g))), (0, 255, 0), 1)
        cv2.line(hist_img, (w * 2 + i, h), (w * 2 + i, h - int(hist_r[i] * h / max(hist_r))), (0, 0, 255), 1)
    cv2.imshow("Original", img)
    cv2.imshow("Histograms (B | G | R)", hist_img)
    print("Task 5: Histogram by color done. Close windows to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
