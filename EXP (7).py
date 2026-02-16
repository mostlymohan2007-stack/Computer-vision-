"""
Task 3: Canny edge detection.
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
    # Canny: low_threshold, high_threshold (edges with gradient between these are kept)
    edges = cv2.Canny(gray, 50, 150)
    cv2.imshow("Original", img)
    cv2.imshow("Canny Edges", edges)
    print("Task 3: Canny edge detection done. Close windows to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
