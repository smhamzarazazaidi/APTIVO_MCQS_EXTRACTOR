"""
APTIVO — ADVANCED AI EXTRACTION (CHUNKED + SORTED)
Processes docs in 2-page chunks for 100% accuracy and proper LaTeX.
"""
import os
import json
import re
import asyncio
import google.generativeai as genai

from dotenv import load_dotenv

load_dotenv()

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
        err_str = str(e).lower()
        # If it's a permission or quota issue, raise it so sem_extract can rotate keys
        if "403" in err_str or "429" in err_str or "permission" in err_str or "leaked" in err_str:
            raise e
            
        print(f"    ! Chunk JSON mode failed ({str(e)[:60]}), retrying as text...")
        try:
            response = model.generate_content(prompt)
            return robust_json_parser(response.text)
        except Exception as e2:
            print(f"    ! Chunk fully failed: {type(e2).__name__}: {str(e2)}")
            return []


async def process_mcqs_with_ai(raw_text: str, filename: str, api_key: str = None) -> list:
    """High-accuracy pipeline: Chunks text, processes via Gemini with Key Rotation."""
    load_dotenv(override=True)
    # 1. Get Key Pool
    env_keys = os.environ.get("API_KEY_POOL", "").split(",")
    primary_key = os.environ.get("GEMINI_API_KEY")
    pool = [k.strip() for k in env_keys if k.strip()]
    if primary_key and primary_key.strip() not in pool:
        pool.insert(0, primary_key.strip())
        
    if api_key and api_key not in ("local", "", None):
        pool = [api_key.strip()] # Override with user key if provided

    if not pool:
        raise ValueError("No GEMINI_API_KEYs found in environment!")

    # 2. Split raw text by page markers
    raw_pages = re.split(r'--- Page \d+ ---', raw_text)
    pages = [p.strip() for p in raw_pages if len(p.strip()) > 30]
    if not pages:
        pages = [raw_text.strip()]

    all_mcqs = []
    batch_size = 2 
    total_batches = (len(pages) + batch_size - 1) // batch_size
    
    # Concurrency control: 1 per key to be safe, up to 5 total
    max_concurrency = min(len(pool), 5)
    semaphore = asyncio.Semaphore(max_concurrency)

    # Blacklist for dead/leaked keys
    dead_keys = set()
    
    async def sem_extract(batch_text, batch_idx):
        async with semaphore:
            # Filter pool for active keys
            active_pool = [k for k in pool if k not in dead_keys]
            if not active_pool:
                print(f"    !! Batch {batch_idx}: No active keys left!")
                return []
                
            # Key rotation on active pool
            key_idx = (batch_idx - 1) % len(active_pool)
            current_key = active_pool[key_idx]
            
            print(f"DEBUG: Batch {batch_idx} using Key ending in {current_key[-4:]}")
            genai.configure(api_key=current_key)
            
            # Exact model names from list_models output
            models_to_try = [
                "gemini-flash-latest",
                "gemini-2.0-flash-lite",
                "gemini-pro-latest"
            ]
            
            for model_name in models_to_try:
                try:
                    model = genai.GenerativeModel(model_name)
                    res = await extract_chunk(model, batch_text)
                    if res and len(res) > 0:
                        print(f"    ✓ Batch {batch_idx} SUCCESS with {model_name}")
                        return res
                except Exception as e:
                    err_str = str(e)
                    if "leaked" in err_str.lower() or "403" in err_str:
                        print(f"    ! Key {current_key[-4:]} appears dead/leaked. Blacklisting.")
                        dead_keys.add(current_key)
                        # Try next available key
                        return await sem_extract(batch_text, batch_idx)
                    print(f"    ! Batch {batch_idx} trial with {model_name} failed: {err_str[:60]}")
                    continue
            
            return []

    print(f"--- AI Phase: {len(pages)} pages | {total_batches} batches (Rotation Enabled) ---")

    tasks = []
    for i in range(0, len(pages), batch_size):
        batch_text = "\n\n".join(pages[i:i + batch_size])
        batch_num = (i // batch_size) + 1
        tasks.append(sem_extract(batch_text, batch_num))

    results_list = await asyncio.gather(*tasks)
    
    for r in results_list:
        if r:
            all_mcqs.extend(r)

    print(f"--- AI Phase Done: {len(all_mcqs)} total MCQs ---")
    return all_mcqs
