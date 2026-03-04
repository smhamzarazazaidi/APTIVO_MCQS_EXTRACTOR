import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
keys = os.environ.get("API_KEY_POOL", "").split(",")
# Use the ones that seemed likely
models = ["gemini-flash-latest", "gemini-pro-latest"]

print(f"Testing {len(keys)} keys...")

valid_keys = []

for i, key in enumerate(keys):
    key = key.strip()
    if not key: continue
    genai.configure(api_key=key)
    try:
        model = genai.GenerativeModel("gemini-flash-latest")
        response = model.generate_content("Hi", generation_config={"max_output_tokens": 5})
        print(f"Key #{i+1} (...{key[-4:]}): VALID")
        valid_keys.append(key)
    except Exception as e:
        err = str(e)
        if "leaked" in err.lower():
            reason = "LEAKED"
        elif "403" in err:
            reason = "PERMISSION_DENIED"
        elif "404" in err:
            reason = "MODEL_NOT_FOUND"
        else:
            reason = err[:50]
        print(f"Key #{i+1} (...{key[-4:]}): FAILED - {reason}")

print(f"\nSummary: {len(valid_keys)} / {len(keys)} keys are actually working.")
if valid_keys:
    print("Found working keys! Updating .env...")
    # Update .env with only working keys
    with open(".env", "w") as f:
        f.write(f"GEMINI_API_KEY={valid_keys[0]}\n")
        f.write(f"API_KEY_POOL={','.join(valid_keys)}\n")
else:
    print("CRITICAL: ALL API KEYS ARE INVALID OR LEAKED.")
