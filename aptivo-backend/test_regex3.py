import re
import json

with open("dump_text.txt", "r", encoding="utf-8") as f:
    text = f.read()

# Pre-clean
text = re.sub(r'https?://\S+', '', text)
text = re.sub(r'--- Page \d+ ---', '', text)
text = re.sub(r'New Section \d+ Page \d+', '', text)
text = re.sub(r'Form the Desk.*', '', text)

# Split the text by Option A marker
# The marker is typically A) or A. or (A).
# But be careful not to split inside a word like "A)"
parts = re.split(r'\s*[A]\)[\s\*]*|\s*A\.[\s\*]*|\s*\(A\)[\s\*]*', text)

mcqs = []
print(f"Total parts split by A-marker: {len(parts)}")

for i in range(1, len(parts)):
    # The previous part contains the Question (at its end, after the previous D option)
    prev_part = parts[i-1]
    
    # Try to find B), C), D) in the current part
    # A single pattern to extract B, C, D
    # The text before B) is Option A
    match = re.search(r'(?P<a>.*?)\s*(?:B\)|B\.|\(B\))[\s\*]*(?P<b>.*?)\s*(?:C\)|C\.|\(C\))[\s\*]*(?P<c>.*?)\s*(?:D\)|D\.|\(D\))[\s\*]*(?P<d>.*)', parts[i], re.DOTALL)
    
    if match:
        opt_a = match.group('a').strip()
        opt_b = match.group('b').strip()
        opt_c = match.group('c').strip()
        opt_d = match.group('d').strip()
        
        # Now get the question from prev_part
        # It's everything after the previous option D, or just the whole prev_part if it's the first question.
        # Let's clean up prev_part by isolating the Question text.
        # Often it starts with a number.
        q_text = prev_part.strip()
        
        # If there were previous options in prev_part, this is normally handled because we split by A,
        # but what if the previous D option was in prev_part?
        # Actually, since we split by A), the previous D option is in parts[i-1] only if the previous part DID NOT contain B) C) D).
        # Wait, if we split by A), parts[i-1] contains B, C, D of the PREVIOUS question, AND the CURRENT question.
        # So q_text is everything AFTER the D option of the previous question.
        # To accomplish this, instead of splitting by A), let's find all option blocks!
        pass

# Approach 2: Find all Options blocks (A, B, C, D)
pattern = r'(?:A\)|A\.|\(A\))\s*(.*?)\s*(?:B\)|B\.|\(B\))\s*(.*?)\s*(?:C\)|C\.|\(C\))\s*(.*?)\s*(?:D\)|D\.|\(D\))\s*(.*?)(?=(?:\s*\d+[\.\)]|\s*A\)|\Z))'

options_matches = list(re.finditer(pattern, text, re.DOTALL))
print(f"Total options matches: {len(options_matches)}")

# Now for each option match, the question is the text BEFORE it, up to the PREVIOUS option match (or start)
for i, match in enumerate(options_matches):
    start_idx = match.start()
    
    if i == 0:
        q_start = 0
    else:
        q_start = options_matches[i-1].end()
        
    q_text = text[q_start:start_idx].strip()
    
    # Further clean q_text to find start of question (mostly a number)
    q_match = re.search(r'(\d+[\.\)].*)', q_text, re.DOTALL)
    if q_match:
        q_text = q_match.group(1).strip()
        
    if i < 3: # print first 3
        print(f"\n--- MCQ {i+1} ---")
        print(f"Q: {q_text}")
        print(f"A: {match.group(1).strip()}")
        print(f"B: {match.group(2).strip()}")
        print(f"C: {match.group(3).strip()}")
        print(f"D: {match.group(4).strip()}")
