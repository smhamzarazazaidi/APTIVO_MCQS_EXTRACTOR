import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
print(f"Loaded key: {api_key[:10]}...{api_key[-5:]}")

genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-1.5-flash")
try:
    response = model.generate_content("Hello")
    print("Success! Response:", response.text)
except Exception as e:
    print("Error:", type(e).__name__, str(e))
