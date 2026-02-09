# Backend API

## Setup

1. Install dependencies (use **Python 3.10 or 3.11** so chromadb installs and you can use local `./chroma_db`):
   ```bash
   python3.11 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
   On Mac + Python 3.13, full chromadb often fails to build; 3.10/3.11 use prebuilt wheels.  
   **If you have chromadb-client** (e.g. Python 3.13): the app will connect to Chroma over HTTP. Run Chroma in Docker: `docker run -d -v chroma-data:/data -p 8001:8000 --name chroma chromadb/chroma`

2. **Optional – OCR for scanned/image-of-text PDFs:**  
   To extract text from PDFs that contain images of text (e.g. scanned docs), install:
   - **Tesseract OCR**: `brew install tesseract` (macOS) or [tesseract docs](https://tesseract-ocr.github.io/) for your OS  
   - **Poppler** (for pdf2image): `brew install poppler` (macOS) or `apt install poppler-utils` (Linux)  
   If these are not installed, normal PDF text extraction still works; only image-based pages will be skipped.

3. Set `OPENAI_API_KEY` in a `.env` file (used for chat completions).

4. Run the server:
```bash
uvicorn main:app --reload
```

The API will be available at http://localhost:8000

## API Endpoints

- `POST /api/assistants` - Create a new assistant with documents
- `GET /api/assistants` - List all assistants
- `GET /api/assistants/{assistant_id}` - Get assistant details
- `POST /api/chat` - Chat with an assistant

