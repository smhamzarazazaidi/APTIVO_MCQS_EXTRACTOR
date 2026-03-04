import re

text = """
1. What is the value of x?
(A) 5 (B) 6 (C) 7 (D) 8
2. Which is a vector?
A) Force B) Mass C) Time D) Length
3. Solve dy/dx?
A. 1 B. 0 C. x D. x^2
"""

def test_extract(text):
    # Match digits followed by . or ) at start of line
    blocks = re.split(r'\n?\s*(\d+)\s*[\.\)]', text)
    print(f"Blocks: {len(blocks)}")
    for i in range(1, len(blocks), 2):
        q_id = blocks[i]
        content = blocks[i+1]
        print(f"\nQ#{q_id}: {content[:30]}...")
        
        # Match (A) or A) or A.
        # We use a pattern that finds the label and then everything up to the next label or end
        # We'll use findall for better control
        opt_pattern = r'[\s\(]([A-Da-d])[\.\)]\s*(.*?)(?=\s*[\(\[]?[B-Db-d][\.\)\]]|$)'
        opts = re.findall(opt_pattern, content, re.DOTALL)
        print(f"  Options Found: {len(opts)}")
        for label, val in opts:
            print(f"    {label}: {val.strip()}")

if __name__ == "__main__":
    test_extract(text)
