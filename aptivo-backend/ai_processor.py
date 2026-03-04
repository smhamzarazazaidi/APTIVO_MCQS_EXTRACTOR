"""
APTIVO — ADVANCED AI EXTRACTION (CHUNKED + SORTED)
Processes docs in 2-page chunks for 100% accuracy and proper LaTeX.
"""
import os
import json
import re
import asyncio
import google.generativeai as genai

# Hardcode the key so it always works regardless of .env loading issues on Windows
HARDCODED_KEY = "AIzaSyDlNKKV1cU7lfJ95DWZ9OBdW3ObGHU0e3k"

HIERARCHY_TEXT = """
Mathematics: Sequence & Series (Arithmetic, Geometric, Harmonic), Calculus (Limits, Differentiation, Integration),
Geometry (2D/3D, Conics: Circle/Parabola/Ellipse/Hyperbola), Trigonometry, Probability, Complex Numbers,
Matrices & Determinants, Permutation & Combination, Binomial Theorem, Vectors.
Physics: Kinematics, Dynamics, Optics, Electricity.
Chemistry: Atomic Structure, Bonding, Organic Chemistry.
"""

def robust_json_parser(raw_text: str) -> list:
    """Extracts MCQ list from AI response regardless of wrapper format."""
    try:
        data = json.loads(raw_text)
        if isinstance(data, list):
            return data
        if isinstance(data, dict):
            for k in ["mcqs", "questions", "data", "extracted_mcqs", "MCQs"]:
                if k in data and isinstance(data[k], list):
                    return data[k]
        return []
    except Exception:
        # Fallback: find JSON array inside the text
        match = re.search(r'\[\s*\{.*?\}\s*\]', raw_text, re.DOTALL)
        if match:
            try:
                return json.loads(match.group(0))
            except Exception:
                pass
        return []


async def extract_chunk(model, text: str) -> list:
    """Processes a single text chunk with Gemini AI."""
    prompt = f"""You are a professional MCQ extractor for a Pakistani Math/Science exam platform.
TASK: Extract ALL Multiple Choice Questions from the OCR text below.
RULES:
1. Wrap ALL math expressions, equations, and symbols in LaTeX using $...$. Example: $x^2 + y = 5$.
2. Every MCQ MUST have: question, optionA, optionB, optionC, optionD, correct_option (A/B/C/D), explanation.
3. Classify each MCQ: Subject (Mathematics, Physics, Chemistry), Topic (e.g. Calculus), Subtopic (e.g. Integration).
4. Difficulty: Easy / Medium / Hard.
5. Output valid JSON: a list of objects with keys: subject, topic, subtopic, question, optionA, optionB, optionC, optionD, correct_option, explanation, difficulty.
6. Skip headers, YouTube links, and page numbers.
7. If you cannot determine the correct answer, make your best educated guess.

HIERARCHY:
{HIERARCHY_TEXT}

TEXT TO PROCESS:
{text}"""

    try:
        response = model.generate_content(
            prompt,
            generation_config={"response_mime_type": "application/json"}
        )
        result = robust_json_parser(response.text)
        return result
    except Exception as e:
        print(f"    ! Chunk JSON mode failed ({str(e)[:60]}), retrying as text...")
        try:
            response = model.generate_content(prompt)
            return robust_json_parser(response.text)
        except Exception as e2:
            print(f"    ! Chunk fully failed: {str(e2)[:60]}")
            return []


async def process_mcqs_with_ai(raw_text: str, filename: str, api_key: str = None) -> list:
    """High-accuracy pipeline: Chunks text, processes via Gemini, returns sorted results."""
    
    # Use hardcoded key directly (bypasses all .env encoding issues on Windows)
    current_key = HARDCODED_KEY
    
    # Allow override if a valid key is passed
    if api_key and api_key not in ("local", "", None):
        current_key = api_key.strip()

    genai.configure(api_key=current_key)
    model = genai.GenerativeModel("gemini-2.5-flash")

    # Split raw text by page markers from extractor
    raw_pages = re.split(r'--- Page \d+ ---', raw_text)
    pages = [p.strip() for p in raw_pages if len(p.strip()) > 30]

    if not pages:
        pages = [raw_text.strip()]

    all_mcqs = []
    batch_size = 2  # 2 pages per AI call — best balance of accuracy vs speed

    total_batches = (len(pages) + batch_size - 1) // batch_size
    print(f"--- AI Phase: {len(pages)} pages | {total_batches} batches ---")

    for i in range(0, len(pages), batch_size):
        batch_text = "\n\n".join(pages[i:i + batch_size])
        batch_num = (i // batch_size) + 1
        print(f"  > Processing batch {batch_num}/{total_batches}...")

        results = await extract_chunk(model, batch_text)

        if results:
            print(f"    + Extracted {len(results)} MCQs from batch {batch_num}.")
            all_mcqs.extend(results)
        else:
            print(f"    ! No MCQs detected in batch {batch_num}.")

        await asyncio.sleep(0.5)  # Avoid rate limiting

    print(f"--- AI Phase Done: {len(all_mcqs)} total MCQs ---")
    return all_mcqs
