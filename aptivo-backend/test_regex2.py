import re
import json

with open("dump_text.txt", "r", encoding="utf-8") as f:
    text = f.read()

# Pre-clean
text = re.sub(r'https?://\S+', '', text)
text = re.sub(r'--- Page \d+ ---', '', text)
text = re.sub(r'New Section \d+ Page \d+', '', text)
text = re.sub(r'Form the Desk.*', '', text)

# Find options blocks.
# We look for A) or A. followed by text, then B) or B. etc.
pattern = r'(?P<q>.*?)\s*[A]\)[\s\*]*(?P<a>.*?)\s*[B]\)[\s\*]*(?P<b>.*?)\s*[C]\)[\s\*]*(?P<c>.*?)\s*[D]\)[\s\*]*(?P<d>.*?)(?=\n.*?[A]\)|\Z)'
mcqs = []

# Since questions might not be separated cleanly, let's just split the document by "A)"
# Actually, A) B) C) D) might be on the same line or multiple lines.

blocks = re.split(r'\s*A\)\s*', text)
print(f"Blocks split by 'A)': {len(blocks)}")

# first block is junk or the first question.
for i in range(1, len(blocks)):
    q_text = blocks[i-1].strip()
    # To get only the question and not the previous D) option, we need to extract from the previous block
    
    # but wait, it's better to find all A) B) C) D) using regex
    pass

import re

# This regex looks for A) ... B) ... C) ... D) ...
# and the text immediately preceding A) is the question.
pattern2 = r'(?s)(?:^|\n)(.*?)\s*[A][\)\.](.*?)[B][\)\.](.*?)[C][\)\.](.*?)[D][\)\.](.*?)(?=(?:^|\n)(?:.*?)\s*[A][\)\.]|\Z)'

matches = re.findall(pattern2, text)
print(f"Matches found: {len(matches)}")

for i, m in enumerate(matches[:3]):
    q = m[0].strip()
    
    # Clean up q by removing previous D option if it was captured there? 
    # Because of the positive lookahead in the regex, it splits properly!
    # Wait, the lookahead finds the NEXT A). So q contains everything from the END of the LAST D) up to the CURRENT A).
    print(f"\n--- MCQ {i+1} ---")
    print(f"Q: {q[-100:]}") # just last 100 chars to see
    print(f"A: {m[1].strip()}")
    print(f"B: {m[2].strip()}")
    
