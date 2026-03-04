"""
APTIVO — HIGH-PRECISION OCR ENGINE
Optimized for Mathematical OCR with 300DPI forced scanning.
"""
import os
import re
import pdfplumber
import pytesseract
from PIL import Image
import cv2
import numpy as np
from docx import Document

# Tesseract Paths
TESS_DIR = r"C:\Users\SRT\Downloads\ocr aptivo\t"
pytesseract.pytesseract.tesseract_cmd = os.path.join(TESS_DIR, "tesseract.exe")
os.environ["TESSDATA_PREFIX"] = os.path.join(TESS_DIR, "tessdata")

def preprocess_for_ocr(pil_img: Image.Image) -> Image.Image:
    """Enhanced preprocessing: Upscales and Adaptively Thresholds for Math."""
    img = np.array(pil_img.convert("L"))
    
    # 2x Resize to help with tiny math subscripts (industry best practice)
    img = cv2.resize(img, None, fx=2.0, fy=2.0, interpolation=cv2.INTER_CUBIC)
    
    # Noise reduction
    img = cv2.medianBlur(img, 3)
    
    # Sharpen
    kernel = np.array([[-1,-1,-1], [-1,9,-1], [-1,-1,-1]])
    img = cv2.filter2D(img, -1, kernel)
    
    # Binary Thresholding
    _, img = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    
    return Image.fromarray(img)

def extract_from_pdf(path: str) -> str:
    """Deep visual scan for PDF pages to ensure mathematical integrity."""
    full_text = ""
    print(f"--- [APTIVO] Reading File Logic: {os.path.basename(path)} ---")
    
    try:
        with pdfplumber.open(path) as pdf:
            total_pages = len(pdf.pages)
            for i, page in enumerate(pdf.pages):
                print(f"  > Scanning Visual Layer (Page {i+1}/{total_pages})...")
                
                # Use high-res 300DPI to capture math symbols and superscripts
                img_obj = page.to_image(resolution=300).original
                processed_img = preprocess_for_ocr(img_obj)
                
                # Standard Autodetect (PSM 3)
                page_text = pytesseract.image_to_string(processed_img, config="--psm 3")
                
                if not page_text.strip():
                    # Fallback to sparse text detection if page seems empty
                    print(f"    ! Page {i+1} sparse, running secondary scan...")
                    page_text = pytesseract.image_to_string(processed_img, config="--psm 11")
                
                full_text += f"\n--- Page {i+1} ---\n{page_text}"
                
        print(f"--- Extraction Stage Finished: {len(full_text)} characters scanned ---")
        return full_text
    except Exception as e:
        print(f"!!! OCR ENGINE ERROR: {str(e)} !!!")
        return "FATAL_ERROR: PDF extraction failed."

def extract_from_image(path: str) -> str:
    """High-accuracy Scan for PNG/JPG."""
    img = Image.open(path)
    img = preprocess_for_ocr(img)
    return pytesseract.image_to_string(img, config="--psm 6")

def extract_from_docx(path: str) -> str:
    """Word Document extraction."""
    doc = Document(path)
    return "\n".join([p.text for p in doc.paragraphs if p.text.strip()])

def extract_text(path: str, ext: str) -> str:
    """Router for all extraction methods."""
    ext = ext.lower()
    if ext == ".pdf": return extract_from_pdf(path)
    if ext in [".png", ".jpg", ".jpeg"]: return extract_from_image(path)
    if ext == ".docx": return extract_from_docx(path)
    raise ValueError(f"Extension '{ext}' not supported.")
