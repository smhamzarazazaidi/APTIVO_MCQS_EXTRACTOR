# APTIVO — AI MCQ Extraction Engine

A premium, full-stack platform for extracting, classifying, and analyzing Multiple Choice Questions from various document formats using AI.

## 🚀 Key Features
- **Multi-Format Extraction**: Support for PDF, Word (.docx), and Images (PNG, JPG, JPEG).
- **Intelligent OCR**: Enhanced preprocessing and Tesseract integration for scanned papers.
- **AI Classification**: Strictly adheres to the subject/topic/subtopic hierarchy.
- **LaTeX Support**: Professional formatting for all mathematical and scientific formulas.
- **Styled Excel Export**: Color-coded difficulty levels and summarized statistics.
- **Premium UI**: Modern dark-mode interface with glassmorphism and real-time stats.

## 🛠️ Project Structure
- `/aptivo-frontend`: React + Tailwind CSS + Vite
- `/aptivo-backend`: FastAPI + Python

## 📥 Prerequisites
1. **Python 3.9+**
2. **Node.js 18+**
3. **Tesseract OCR** (installed in the path configured in `extractor.py`)
4. **Gemini API Key**

## 🏁 Getting Started

### 1. Setup Backend
```bash
cd aptivo-backend
pip install -r requirements.txt
# Set your API Key as an environment variable or via the UI
set GEMINI_API_KEY=your_key_here
python main.py
```

### 2. Setup Frontend
```bash
cd aptivo-frontend
npm install
npm run dev
```

### 3. Usage
- Open `http://localhost:3000`
- Click **"Configure AI"** and enter your Gemini API Key (stored locally).
- Drag and drop your question papers.
- Review results in the interactive table.
- Click **"Download Excel"** to get the formatted output.

---
Built by APTIVO EdTech Engine
