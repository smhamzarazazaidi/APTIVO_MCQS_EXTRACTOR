import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
keys = os.environ.get("API_KEY_POOL", "").split(",")
models = ["gemini-1.5-flash", "gemini-1.5-flash-latest", "gemini-pro"]

print(f"Testing {len(keys)} keys across {len(models)} models...")

for i, key in enumerate(keys):
    key = key.strip()
    if not key: continue
    print(f"\n--- Testing Key #{i+1} (ends in {key[-4:]}) ---")
    genai.configure(api_key=key)
    for model_name in models:
        try:
            model = genai.GenerativeModel(model_name)
            response = model.generate_content("Say 'hello'", generation_config={"max_output_tokens": 10})
            print(f"  [SUCCESS] {model_name}: {response.text.strip()}")
            # If one works, this key is good for this model
        except Exception as e:
            msg = str(e).replace("\n", " ")
            print(f"  [FAILED] {model_name}: {msg[:100]}")
