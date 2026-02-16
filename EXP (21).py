"""
Task 17: Watermarking (overlay text or logo on image).
"""
import cv2
from resources import get_image_path, ensure_downloaded


def run():
    ensure_downloaded()
    img = cv2.imread(get_image_path())
    if img is None:
        print("Could not read image.")
        return
    watermarked = img.copy()
    # Semi-transparent text watermark (bottom-right)
    text = "CV Lab"
    font = cv2.FONT_HERSHEY_SIMPLEX
    (tw, th), _ = cv2.getTextSize(text, font, 1, 2)
    x = img.shape[1] - tw - 20
    y = img.shape[0] - 20
    cv2.putText(watermarked, text, (x, y), font, 1, (255, 255, 255), 2)
    cv2.putText(watermarked, text, (x, y), font, 1, (0, 0, 0), 1)
    cv2.imshow("Original", img)
    cv2.imshow("Watermarked", watermarked)
    print("Task 17: Watermarking done. Close windows to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
