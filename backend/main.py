from fastapi import FastAPI, UploadFile, File, HTTPException, Form
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import os
from pathlib import Path
import uuid
from datetime import datetime

from services.ollama_service import OllamaService
from services.document_service import DocumentService
from services.rag_service import RAGService

app = FastAPI(title="AI RAG Assistant API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vite default port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
ollama_service = OllamaService()
document_service = DocumentService()
rag_service = RAGService()

# Create uploads directory
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

# Store assistants in memory (in production, use a database)
assistants_db = {}


class AssistantCreate(BaseModel):
    name: str
    description: str


class ChatMessage(BaseModel):
    message: str
    assistant_id: str


@app.get("/")
async def root():
    return {"message": "AI RAG Assistant API"}


@app.post("/api/assistants")
async def create_assistant(
    name: str = Form(...),
    description: str = Form(...),
    files: List[UploadFile] = File(...)
):
    """Create a new assistant with uploaded documents"""
    try:
        assistant_id = str(uuid.uuid4())
        assistant_dir = UPLOAD_DIR / assistant_id
        assistant_dir.mkdir(exist_ok=True)
        
        # Save uploaded files
        saved_files = []
        for file in files:
            file_path = assistant_dir / file.filename
            with open(file_path, "wb") as f:
                content = await file.read()
                f.write(content)
            saved_files.append(str(file_path))
        
        # Process documents and create embeddings
        await document_service.process_documents(assistant_id, saved_files)
        
        # Store assistant metadata
        assistants_db[assistant_id] = {
            "id": assistant_id,
            "name": name,
            "description": description,
            "created_at": datetime.now().isoformat(),
            "files": [f.filename for f in files]
        }
        
        return {
            "assistant_id": assistant_id,
            "name": name,
            "description": description,
            "message": "Assistant created successfully"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/assistants/{assistant_id}")
async def get_assistant(assistant_id: str):
    """Get assistant details"""
    if assistant_id not in assistants_db:
        raise HTTPException(status_code=404, detail="Assistant not found")
    return assistants_db[assistant_id]


@app.post("/api/chat")
async def chat(chat_message: ChatMessage):
    """Chat with the assistant using RAG"""
    try:
        if chat_message.assistant_id not in assistants_db:
            raise HTTPException(status_code=404, detail="Assistant not found")
        
        # Retrieve relevant context from documents
        relevant_docs = await rag_service.retrieve_context(
            chat_message.assistant_id,
            chat_message.message
        )
        
        # Build context for the prompt
        context = "\n\n".join([doc['page_content'] for doc in relevant_docs])
        
        # Create messages for Ollama
        system_prompt = f"""You are a helpful assistant. Answer questions based on the following context from the documents.
        
Context:
{context}

Answer the user's question based on the context provided. If the answer is not in the context, say so."""
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": chat_message.message}
        ]
        
        # Get response from Ollama
        response = await ollama_service.chat_completion(messages)
        
        return {
            "response": response,
            "assistant_id": chat_message.assistant_id
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/assistants")
async def list_assistants():
    """List all assistants"""
    return {"assistants": list(assistants_db.values())}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

