# AI RAG Assistant

A full-stack application for creating AI assistants that can answer questions based on uploaded documents using RAG (Retrieval Augmented Generation) with local Ollama models.

## Tech Stack

- **Backend**: FastAPI (Python)
- **Frontend**: React + Vite + TypeScript + Tailwind CSS
- **AI Model**: Ollama (local)
- **Vector Database**: ChromaDB
- **Embeddings**: Sentence Transformers

## Prerequisites

1. Python 3.8+
2. Node.js 18+
3. Ollama running locally on port 11434
4. llama3.2 model installed in Ollama

## Setup

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Make sure Ollama is running:
```bash
# Check if Ollama is running
curl http://localhost:11434/api/tags

# If not, start Ollama and pull the model:
ollama pull llama3.2
```

5. Run the backend server:
```bash
uvicorn main:app --reload
```

Backend will be available at http://localhost:8000

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Run the development server:
```bash
npm run dev
```

Frontend will be available at http://localhost:5173

## Usage

1. Open http://localhost:5173 in your browser
2. Fill in the form:
   - Enter assistant name
   - Enter description
   - Upload documents (PDF, TXT, MD, etc.)
3. Click "Create Assistant"
4. You'll be redirected to the chat window
5. Ask questions about your uploaded documents

## Project Structure

```
Ai-RAG/
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── services/
│   │   ├── ollama_service.py   # Ollama integration
│   │   ├── document_service.py # Document processing
│   │   └── rag_service.py      # RAG retrieval
│   ├── uploads/               # Uploaded documents
│   └── chroma_db/             # Vector database
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── AssistantForm.tsx
│   │   │   └── ChatWindow.tsx
│   │   ├── App.tsx
│   │   └── main.tsx
│   └── package.json
└── README.md
```

## API Endpoints

- `POST /api/assistants` - Create assistant with documents
- `GET /api/assistants` - List all assistants
- `GET /api/assistants/{assistant_id}` - Get assistant details
- `POST /api/chat` - Chat with assistant

## Notes

- Documents are processed and stored in ChromaDB for vector search
- The system uses sentence transformers for embeddings
- RAG retrieves relevant document chunks before generating responses
- Make sure Ollama is running before using the chat feature

