"""
Task 10: 90° rotation (clockwise).
"""
import cv2
from resources import get_image_path, ensure_downloaded


def run():
    ensure_downloaded()
    img = cv2.imread(get_image_path())
    if img is None:
        print("Could not read image.")
        return
    # 90° clockwise: rotate with ROTATE_90_CLOCKWISE
    rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
    cv2.imshow("Original", img)
    cv2.imshow("90 deg CW", rotated)
    print("Task 10: 90° rotation done. Close windows to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
