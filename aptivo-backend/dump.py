import os
from extractor import extract_text

path = os.path.join("uploads", "NED MATH COMPUTERIZED PAPERS.pdf")
text = extract_text(path, ".pdf")
with open("dump_text.txt", "w", encoding="utf-8") as f:
    f.write(text)
print("Dumped.")
