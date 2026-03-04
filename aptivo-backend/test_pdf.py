import pdfplumber

with pdfplumber.open("uploads/NED MATH COMPUTERIZED PAPERS.pdf") as pdf:
    text = ""
    for page in pdf.pages[:2]:
        text += page.extract_text() + "\n--- PAGE ---\n"
        
with open("pdf_text.txt", "w", encoding="utf-8") as f:
    f.write(text)
print("Done.")
