"""
Task 18: Crop, copy, paste ROI (region of interest).
"""
import cv2
from resources import get_image_path, ensure_downloaded


def run():
    ensure_downloaded()
    img = cv2.imread(get_image_path())
    if img is None:
        print("Could not read image.")
        return
    h, w = img.shape[:2]
    # Define ROI: top-left region (e.g. 200x200)
    x1, y1, rw, rh = 50, 50, 200, 200
    roi = img[y1 : y1 + rh, x1 : x1 + rw].copy()
    # Paste ROI elsewhere (e.g. bottom-right)
    x2, y2 = w - rw - 50, h - rh - 50
    img_with_paste = img.copy()
    img_with_paste[y2 : y2 + rh, x2 : x2 + rw] = roi
    # Draw rectangle around original ROI
    cv2.rectangle(img_with_paste, (x1, y1), (x1 + rw, y1 + rh), (0, 255, 0), 2)
    cv2.imshow("Original", img)
    cv2.imshow("ROI only (cropped)", roi)
    cv2.imshow("Copy-paste ROI", img_with_paste)
    print("Task 18: Crop, copy, paste ROI done. Close windows to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
