
import cv2
import numpy as np

from src.pick_place.vision import (
    filter_contours,
    detect_rectangles_on_image,
)


# Create a mask containing one small and one large rectangle
def test_filter_contours():
    
    image = np.zeros((200, 200), dtype=np.uint8)

    cv2.rectangle(image, (10, 10), (15, 15), 255, -1)
    cv2.rectangle(image, (50, 50), (130, 110), 255, -1)

    contours, _ = cv2.findContours(
        image, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    filtered_contours = filter_contours(
        contours, min_area=3000, max_area=300000
    )

    assert len(filtered_contours) == 1


# Create a white image containing five black rectangles
def test_detect_rectangles_on_image():
    
    image = np.full((480, 640, 3), 255, dtype=np.uint8)

    positions = [
        (40, 40),
        (180, 40),
        (320, 40),
        (100, 180),
        (400, 180),
    ]

    for x, y in positions:
        cv2.rectangle(image, (x, y), (x + 80, y + 60), (0, 0, 0), -1)

    detected_objects, annotated_image = detect_rectangles_on_image(image)

    assert len(detected_objects) == 5
    assert annotated_image.shape == image.shape
    assert not np.array_equal(annotated_image, image)
