from PIL import Image
import pytesseract


# Set Tesseract Path
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def extract_text(image):
    """
    Extract text from image using Tesseract OCR.
    """

    # Convert NumPy array to PIL Image
    if not isinstance(image, Image.Image):
        image = Image.fromarray(image)

    text = pytesseract.image_to_string(image)

    return text.strip()