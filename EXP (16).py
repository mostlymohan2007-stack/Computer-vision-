"""
Task 12: 270° rotation (or 90° counter-clockwise).
"""
import cv2
from resources import get_image_path, ensure_downloaded


def run():
    ensure_downloaded()
    img = cv2.imread(get_image_path())
    if img is None:
        print("Could not read image.")
        return
    rotated = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)
    cv2.imshow("Original", img)
    cv2.imshow("270 deg (90 CCW)", rotated)
    print("Task 12: 270° rotation done. Close windows to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
