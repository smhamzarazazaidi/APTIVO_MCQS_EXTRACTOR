import os
import asyncio
import re

import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ai_processor import process_mcqs_with_ai
from extractor import extract_text

async def test():
    path = os.path.join("uploads", "JPG NED Chemistry handout for Round-2 2023 new.pdf")
    if not os.path.exists(path):
        print("PDF Not Found")
        return
        
    print("Testing OCR on Chemistry PDF...")
    # Just test first 2 pages
    import pdfplumber
    with pdfplumber.open(path) as pdf:
        first_pages = pdf.pages[:2]
        text = ""
        for i, page in enumerate(first_pages):
            from extractor import preprocess_for_ocr
            import pytesseract
            img = page.to_image(resolution=300).original
            img = preprocess_for_ocr(img)
            page_text = pytesseract.image_to_string(img, config="--psm 3")
            if not page_text.strip():
                page_text = pytesseract.image_to_string(img, config="--psm 11")
            text += f"\n--- Page {i+1} ---\n{page_text}"
            
    print(f"OCR extracted {len(text)} chars from first 2 pages.")
    print("Preview of OCR text:")
    print(text[:500])
    
    print("\n\nTesting AI on the text...")
    try:
        mcqs = await process_mcqs_with_ai(text, "chem.pdf")
        print(f"AI extracted {len(mcqs)} MCQs.")
        if mcqs:
            print(f"First MCQ: {mcqs[0].get('question')[:100]}...")
    except Exception as e:
        print(f"AI Error: {str(e)}")

if __name__ == "__main__":
    asyncio.run(test())
