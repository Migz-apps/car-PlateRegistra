# Car Number Plate Extraction System (ANPR)

This project implements a complete Automatic Number Plate Recognition (ANPR) pipeline in Python, based on the book *"Car Number Plate Extraction in Three Steps - Detection, Alignment, and OCR"* by Gabriel Baziramwabo.

## 🚀 Project Overview
The system captures live video from a webcam, detects vehicle license plates using geometric contours, corrects the perspective (alignment), and extracts the alphanumeric characters using Tesseract OCR. 

### Features:
- **Live Detection**: Real-time plate localization.
- **Perspective Rectification**: Warps skewed plates into a flat $450 \times 140$ rectangle.
- **Temporal Confirmation**: Validates the plate over multiple frames to prevent false positives.
- **Data Logging**: Saves confirmed plates and timestamps to a CSV file.

---

## 🛠️ The Pipeline
The system follows a modular three-step architecture:

1.  **Detection**: Filters contours by area and aspect ratio (2.0 - 6.0) to find candidate plate regions.
2.  **Alignment**: Performs a 4-point perspective transform to normalize the image for the OCR engine.
3.  **OCR & Validation**: Uses Tesseract to read text and Regular Expressions (Regex) to ensure it matches the Rwandan plate format (`AAA 000 A`).



---

## ⚙️ Installation & Setup

### 1. Prerequisites
- Python 3.10+
- **Tesseract OCR Engine**: 
  - **Windows**: Download the installer from [UB-Mannheim](https://github.com/UB-Mannheim/tesseract/wiki).
  - **macOS**: `brew install tesseract`
  - **Linux**: `sudo apt install tesseract-ocr`

### 2. Environment Setup
Clone this repository and set up the environment using `uv` (or `pip`):

```bash
# Create virtual environment
uv venv

# Activate (Windows)
.\.venv\Scripts\activate
# Activate (macOS/Linux)
source .venv/bin/activate

# Install dependencies
uv pip install -r requirements.txt