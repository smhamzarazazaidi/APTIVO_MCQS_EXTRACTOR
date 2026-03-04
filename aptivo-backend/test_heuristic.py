import re

with open("dump_text.txt", "r", encoding="utf-8") as f:
    text = f.read()

mcqs = []
lines = text.split('\n')

current_q = ""
current_opts = []

for line in lines:
    line = line.strip()
    if not line: continue
    if re.search(r'youtu\.be|Page|New Section|Mathsflix', line, re.I): continue
    
    # Check if line contains multiple options
    # Or starts with A) B) C) D)
    is_opt = False
    
    # If the line starts with A) or B) etc.
    if re.match(r'^[A-D][\)\.]', line, re.I) or re.match(r'^[\(][A-D][\)]', line, re.I):
        is_opt = True
    elif re.search(r'A[\)\.\]].*?B[\)\.\]]', line, re.I) or re.search(r'a[\)\.\]].*?b[\)\.\]]', line, re.I):
        is_opt = True
        
    if is_opt:
        current_opts.append(line)
        # If we see D) or if we have collected options, let's just collect until next question starts?
        pass # Better: just accumulate options.
    else:
        # If we already have options accumulated, then this new line must be the START of the NEXT question.
        if current_opts:
            mcqs.append({"q": current_q.strip(), "opt": " ".join(current_opts)})
            current_q = line + " "
            current_opts = []
        else:
            current_q += line + " "

if current_q or current_opts:
    mcqs.append({"q": current_q.strip(), "opt": " ".join(current_opts)})

print(f"Extracted {len(mcqs)} raw MCQs")
for i, m in enumerate(mcqs[:5]):
    print(f"\n[{i+1}] Q: {m['q']}")
    print(f"     O: {m['opt']}")
