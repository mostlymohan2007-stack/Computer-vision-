"""
Task 32: Create white image + 4 colored boxes.
"""
import cv2
import numpy as np


def run():
    # White canvas 400x400
    img = np.ones((400, 400, 3), dtype=np.uint8)
    img[:] = (255, 255, 255)
    # Four colored boxes (BGR)
    cv2.rectangle(img, (20, 20), (180, 180), (255, 0, 0), -1)    # Blue
    cv2.rectangle(img, (220, 20), (380, 180), (0, 255, 0), -1)   # Green
    cv2.rectangle(img, (20, 220), (180, 380), (0, 0, 255), -1)   # Red
    cv2.rectangle(img, (220, 220), (380, 380), (0, 255, 255), -1) # Yellow
    cv2.imshow("White + 4 Colored Boxes", img)
    print("Task 32: White image with 4 colored boxes. Close window to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
