import pdfplumber
import os

path = "uploads/NED MATH COMPUTERIZED PAPERS.pdf"
if os.path.exists(path):
    with pdfplumber.open(path) as pdf:
        print(f"Total Pages: {len(pdf.pages)}")
else:
    print("File not found.")
