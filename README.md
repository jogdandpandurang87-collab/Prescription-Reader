
# 🩺 AI Medical Prescription Reader

An AI-powered application that extracts information from medical prescriptions using **Computer Vision**, **OCR**, and **Large Language Models (LLMs)**.

---

## Features

- Upload prescription image
- Image preprocessing using OpenCV
- Text extraction using Tesseract OCR
- Medical information extraction using Mistral AI
- Structured JSON output
- Export results as JSON

---

## Project Architecture

```
Prescription Image
        │
        ▼
OpenCV
(Image Preprocessing)
        │
        ▼
Tesseract OCR
(Text Extraction)
        │
        ▼
Mistral LLM
(Information Extraction)
        │
        ▼
JSON Parser
        │
        ▼
Export JSON
```

---

## Project Structure

```
AI_Medical_Prescription_Reader/

│── app.py
│── cv.py
│── ocr.py
│── llm.py
│── prompt.py
│── parser.py
│── export.py
│── utils.py
│── requirements.txt
│── README.md
│── .env
│── img.png
```

---

## Technologies Used

- Python
- OpenCV
- Tesseract OCR
- Mistral AI
- LangChain
- Pillow
- NumPy

---

## Workflow

1. Upload prescription image.
2. Preprocess image using OpenCV.
3. Extract text using Tesseract OCR.
4. Send extracted text to Mistral AI.
5. Extract structured medical information.
6. Parse JSON response.
7. Display and export results.

---

## Sample JSON Output

```json
{
  "patient_name": "John Doe",
  "doctor_name": "Dr. Smith",
  "hospital_or_clinic": "City Hospital",
  "date": "12-07-2026",
  "diagnosis": "Viral Fever",
  "medicines": [
    "Paracetamol",
    "Vitamin C"
  ],
  "dosage": [
    "1 Tablet",
    "1 Tablet"
  ],
  "duration": [
    "5 Days",
    "7 Days"
  ],
  "instructions": [
    "After Food",
    "Drink Water"
  ],
  "follow_up_required": "After 7 Days"
}
```

---

## Skills Demonstrated

- Computer Vision
- OCR
- Generative AI
- Prompt Engineering
- JSON Parsing
- Python
- Image Processing

---

## Future Improvements

- Streamlit Web Interface
- EasyOCR Support
- PDF Upload
- PostgreSQL Database
- FastAPI Backend
- Medical Report Chat (RAG)
- Docker Deployment
- AWS Deployment

---

## Author

Pandurang Jogdand
