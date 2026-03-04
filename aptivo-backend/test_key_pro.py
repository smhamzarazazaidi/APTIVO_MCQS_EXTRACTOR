import os
import google.generativeai as genai

api_key = "AIzaSyDlNKKV1cU7lfJ95DWZ9OBdW3ObGHU0e3k"
genai.configure(api_key=api_key)

try:
    model = genai.GenerativeModel("gemini-pro")
    response = model.generate_content("Hello")
    print("gemini-pro Success! Response:", response.text)
except Exception as e:
    print("gemini-pro Error:", type(e).__name__, str(e))

try:
    model = genai.GenerativeModel("gemini-1.0-pro")
    response = model.generate_content("Hello")
    print("gemini-1.0-pro Success! Response:", response.text)
except Exception as e:
    print("gemini-1.0-pro Error:", type(e).__name__, str(e))
