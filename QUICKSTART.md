# Quick Start Guide

## Prerequisites Check

1. **Python 3.8+** installed
2. **Node.js 18+** installed
3. **Ollama** installed and running

## Step 1: Start Ollama

Make sure Ollama is running and the model is available:

```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# If Ollama is not installed, install it first
# Then pull the model:
ollama pull llama3.2

# Start Ollama (if not already running)
ollama serve
```

## Step 2: Start Backend

Open a terminal and run:

```bash
cd backend

# Create virtual environment (first time only)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies (first time only)
pip install -r requirements.txt

# Start the server
uvicorn main:app --reload
```

Backend will run on http://localhost:8000

## Step 3: Start Frontend

Open another terminal and run:

```bash
cd frontend

# Install dependencies (first time only)
npm install

# Start the dev server
npm run dev
```

Frontend will run on http://localhost:5173

## Step 4: Use the Application

1. Open http://localhost:5173 in your browser
2. Fill in the form:
   - Assistant Name: e.g., "My Document Assistant"
   - Description: e.g., "Helps answer questions about my documents"
   - Upload one or more documents (PDF, TXT, MD, etc.)
3. Click "Create Assistant"
4. Wait for processing (this may take a moment)
5. You'll be redirected to the chat window
6. Start asking questions about your documents!

## Troubleshooting

### Ollama Connection Error
- Make sure Ollama is running: `ollama serve`
- Check if the model is available: `ollama list`
- If llama3.2 is not available, pull it: `ollama pull llama3.2`

### Backend Errors
- Make sure all Python dependencies are installed
- Check that port 8000 is not in use
- Verify Ollama is accessible at http://localhost:11434

### Frontend Errors
- Make sure all npm packages are installed
- Check that port 5173 is not in use
- Verify the backend is running on port 8000

### Document Processing Errors
- Make sure uploaded files are valid (PDF, TXT, MD)
- Check file size (very large files may take time to process)
- Verify you have write permissions in the backend/uploads directory

