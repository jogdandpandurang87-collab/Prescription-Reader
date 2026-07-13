from PIL import Image

from cv import preprocess_image
from ocr import extract_text
from llm import analyze_prescription
from export import export_json
from utils import print_analysis


def main():

    image_path = "img.png"

    try:
        # Step 1 : Load Image
        image = Image.open(image_path)
        print("✅ Image Loaded Successfully")

        # Step 2 : Computer Vision
        processed_image = preprocess_image(image)
        print("✅ Image Preprocessing Completed")

        # Step 3 : OCR
        extracted_text = extract_text(processed_image)

        print("\n========== Extracted Text ==========\n")
        print(extracted_text)

        # Step 4 : LLM
        data = analyze_prescription(extracted_text)

        # Step 5 : Display Result
        print_analysis(data)

        # Step 6 : Export JSON
        filename = export_json(data.model_dump())

        print(f"\n✅ Result saved as {filename}")

    except FileNotFoundError:
        print("❌ Image not found.")

    except Exception as e:
        print("❌ Error:", e)


if __name__ == "__main__":
    main()