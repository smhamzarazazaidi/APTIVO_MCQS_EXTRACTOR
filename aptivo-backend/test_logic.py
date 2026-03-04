import os
import asyncio

# Direct key injection to test if env is the problem
os.environ["GEMINI_API_KEY"] = "AIzaSyDlNKKV1cU7lfJ95DWZ9OBdW3ObGHU0e3k"

from ai_processor import process_mcqs_with_ai

async def test():
    with open("dump_text.txt", "r", encoding="utf-8") as f:
        text = f.read()

    # just send first 2 pages
    pages = text.split("--- Page")
    snippet = "--- Page".join(pages[:3])

    print(f"Sending {len(snippet)} chars to AI...")
    try:
        mcqs = await process_mcqs_with_ai(snippet, "test.pdf")
        print(f"\nAI found {len(mcqs)} MCQs")
        if mcqs:
            import json
            print(json.dumps(mcqs[0], indent=2))
    except Exception as e:
        print(f"ERROR: {str(e)}")

asyncio.run(test())
