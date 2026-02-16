"""
Task 33: Create rectangle on white image.
"""
import cv2
import numpy as np


def run():
    img = np.ones((400, 500, 3), dtype=np.uint8)
    img[:] = (255, 255, 255)
    # Draw rectangle (x1,y1), (x2,y2), color, thickness
    cv2.rectangle(img, (100, 100), (400, 300), (0, 0, 255), 3)
    cv2.imshow("Rectangle on White", img)
    print("Task 33: Rectangle on white image. Close window to exit.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run()
