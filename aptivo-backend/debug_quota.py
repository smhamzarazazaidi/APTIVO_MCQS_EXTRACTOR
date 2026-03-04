import traceback
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

print("Key:", os.environ.get("GEMINI_API_KEY")[:10] + "...")

try:
    res = model.generate_content("Testing if quota is available.")
    print("SUCCESS:", res.text)
except Exception as e:
    print(f"FAILED: {type(e).__name__}: {str(e)}")
