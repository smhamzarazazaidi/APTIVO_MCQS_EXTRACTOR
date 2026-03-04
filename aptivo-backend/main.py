"""
APTIVO MCQ Extraction Backend — FastAPI (Native AI Version)
"""
import os
import shutil
from typing import List
from fastapi import FastAPI, UploadFile, File, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import uvicorn
from dotenv import load_dotenv

# Load key from .env
load_dotenv()

# Local imports
from extractor import extract_text
from ai_processor import process_mcqs_with_ai
from excel_exporter import export_to_excel

app = FastAPI(title="APTIVO MCQ Engine")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.get("/")
def root():
    return {"status": "ok", "mode": "APTIVO Native AI Engine"}

@app.post("/extract")
async def extract_mcqs(
    files: List[UploadFile] = File(...),
    x_api_key: str = Header(None, alias="X-API-Key")
):
    print(f"--- Process Request: {len(files)} docs ---")
    all_mcqs = []
    
    for file in files:
        ext = os.path.splitext(file.filename)[1].lower()
        save_path = os.path.join(UPLOAD_DIR, file.filename)
        
        with open(save_path, "wb") as f:
            shutil.copyfileobj(file.file, f)
            
        print(f"  * Processing: {file.filename}")
        try:
            # 1. OCR (Deep Visual Scan)
            raw_text = extract_text(save_path, ext)
            print(f"  * Text Scan: {len(raw_text)} chars")
            
            # 2. Logic Extraction (Native AI Scanner)
            # Passes api_key if provided, otherwise uses .env
            mcqs = await process_mcqs_with_ai(raw_text, file.filename, x_api_key)
            print(f"  * Result: {len(mcqs)} MCQs found")
            
            all_mcqs.extend(mcqs)
        except Exception as e:
            # Clean error logging (ASCII only)
            safe_err = str(e).encode('ascii', 'ignore').decode('ascii')
            print(f"  ! Error during processing: {safe_err}")
            # Ensure we're not crashing on the next print
            
    # Sorting: Subject -> Topic -> Question Text
    all_mcqs.sort(key=lambda x: (x.get('subject', ''), x.get('topic', ''), x.get('question', '')))
    
    return {"total": len(all_mcqs), "mcqs": all_mcqs}

@app.post("/download")
async def download_excel(data: dict):
    mcqs = data.get("mcqs", [])
    if not mcqs: return {"error": "no data"}
    
    path = export_to_excel(mcqs)
    return FileResponse(
        path,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        filename="APTIVO_MCQs.xlsx"
    )

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
