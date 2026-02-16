"""
Task 2: Gaussian blur.
"""
import cv2
from resources import get_image_path, ensure_downloaded


def run():
    ensure_downloaded()
    img = cv2.imread(get_image_path())
    if img is None:
        print("Could not read image.")
        return
    # Gaussian blur: (kernel_width, kernel_height), sigmaX (0 = auto from kernel size)
    blurred = cv2.GaussianBlur(img, (15, 15), 0)
    cv2.imshow("Original", img)
    cv2.imshow("Gaussian Blur", blurred)
    print("Task 2: Gaussian blur done. Close windows to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
