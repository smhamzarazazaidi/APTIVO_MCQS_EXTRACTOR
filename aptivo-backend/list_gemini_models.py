import os
import google.generativeai as genai

# Try to list models to see what is available with the user's key
# In the actual app we use the UI one, but here we'll use environment
api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    # Try getting it from the active main.py process if it's there
    # But since I'm just an agent, I'll ask for it if listing fails or skip
    print("Please set GEMINI_API_KEY in environment to debug.")
else:
    genai.configure(api_key=api_key)
    print("Available models:")
    try:
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                print(m.name)
    except Exception as e:
        print(f"Error listing models: {e}")
