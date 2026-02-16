"""
Task 40: Extract text from video (OCR using pytesseract if available).
"""
import cv2
from resources import get_video_path, ensure_downloaded

try:
    import pytesseract
    PYTESSERACT_AVAILABLE = True
except ImportError:
    PYTESSERACT_AVAILABLE = False


def run():
    ensure_downloaded()
    if not PYTESSERACT_AVAILABLE:
        print("pytesseract not installed. Install: pip install pytesseract")
        print("Also install Tesseract binary: https://github.com/UB-Mannheim/tesseract/wiki")
        # Still show a few frames with placeholder text
        path = get_video_path()
        cap = cv2.VideoCapture(path)
        for _ in range(5):
            ret, frame = cap.read()
            if ret:
                cv2.putText(
                    frame, "OCR not available (install pytesseract)", (20, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2
                )
                cv2.imshow("Video (no OCR)", frame)
                cv2.waitKey(500)
        cap.release()
        cv2.destroyAllWindows()
        return
    path = get_video_path()
    cap = cv2.VideoCapture(path)
    if not cap.isOpened():
        print("Could not open video.")
        return
    # Sample every N-th frame and run OCR
    frame_skip = 30
    n = 0
    all_text = []
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        n += 1
        if n % frame_skip != 0:
            continue
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        text = pytesseract.image_to_string(gray)
        if text.strip():
            all_text.append(f"--- Frame {n} ---\n{text.strip()}")
    cap.release()
    print("Extracted text from video (sampled frames):")
    print("\n".join(all_text) if all_text else "No text detected in sampled frames.")
    print("\nTask 40: OCR from video done.")


if __name__ == "__main__":
    run()
