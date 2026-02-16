"""
Task 1: Read image and convert to grayscale.
"""
import cv2
from resources import get_image_path, ensure_downloaded


def run():
    ensure_downloaded()
    path = get_image_path()
    # Read image in color (BGR)
    img = cv2.imread(path)
    if img is None:
        print("Could not read image.")
        return
    # Convert to grayscale (single channel)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    cv2.imshow("Original", img)
    cv2.imshow("Grayscale", gray)
    print("Task 1: Grayscale conversion done. Close windows to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
