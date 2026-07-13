import cv2
import numpy as np


def preprocess_image(pil_image):
    """
    Preprocess image before OCR.
    """

    # Convert PIL Image to NumPy array
    image = np.array(pil_image)

    # Convert RGB to Grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)

    # Remove Noise
    blur = cv2.GaussianBlur(gray, (3, 3), 0)

    # Convert to Black & White
    threshold = cv2.threshold(
        blur,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )[1]

    return threshold