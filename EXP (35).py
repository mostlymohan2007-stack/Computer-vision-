"""
Task 31: Image segmentation using threshold.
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
    # Binary threshold: below 127 -> 0, else 255
    _, thresh_binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)
    # Otsu's method (auto threshold)
    _, thresh_otsu = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    cv2.imshow("Original", img)
    cv2.imshow("Binary Threshold (127)", thresh_binary)
    cv2.imshow("Otsu Threshold", thresh_otsu)
    print("Task 31: Threshold segmentation done. Close windows to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
