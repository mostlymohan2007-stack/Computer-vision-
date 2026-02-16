"""
Task 4: Histogram equalization + comparison.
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
    # Histogram equalization improves contrast by spreading pixel intensities
    equalized = cv2.equalizeHist(gray)
    cv2.imshow("Original Grayscale", gray)
    cv2.imshow("Histogram Equalized", equalized)
    print("Task 4: Histogram equalization done. Close windows to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
