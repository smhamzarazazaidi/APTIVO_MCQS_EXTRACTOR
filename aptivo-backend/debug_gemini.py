import os
import asyncio
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from ai_processor import extract_chunk
import google.generativeai as genai

async def debug_call():
    genai.configure(api_key="AIzaSyDlNKKV1cU7lfJ95DWZ9OBdW3ObGHU0e3k")
    model = genai.GenerativeModel("gemini-2.5-flash")
    text = "1. What is chemistry? A) Science B) Art C) Math D) None"
    
    try:
        res = await extract_chunk(model, text)
        print("RESULT:")
        print(res)
    except Exception as e:
        print("ERR_FULL:")
        import traceback
        traceback.print_exc()

asyncio.run(debug_call())
