from pathlib import Path
from typing import List
from pypdf import PdfReader

from services.chroma_client import chroma_client

# Optional OCR: run on every PDF page and combine with native text (catches screenshots in docs, scanned pages)
try:
    import pytesseract
    from pdf2image import convert_from_path
    _OCR_AVAILABLE = True
except ImportError:
    _OCR_AVAILABLE = False


class DocumentService:
    def __init__(self):
        self.chunk_size = 1000
        self.chunk_overlap = 200
    
    def _split_text(self, text: str) -> list:
        """Split text into chunks with overlap"""
        if len(text) <= self.chunk_size:
            return [text]
        
        chunks = []
        start = 0
        while start < len(text):
            end = start + self.chunk_size
            chunk = text[start:end]
            
            # Try to break at sentence boundary
            if end < len(text):
                last_period = chunk.rfind('.')
                last_newline = chunk.rfind('\n')
                break_point = max(last_period, last_newline)
                if break_point > self.chunk_size // 2:
                    chunk = chunk[:break_point + 1]
                    end = start + break_point + 1
            
            chunks.append(chunk)
            start = end - self.chunk_overlap
        
        return chunks
    
    def _ocr_all_pages(self, file_path: str, num_pages: int) -> List[str]:
        """Convert PDF to images (first to last page in one call) and run OCR on each. Returns list of text per page."""
        if not _OCR_AVAILABLE or num_pages <= 0:
            return []
        try:
            images = convert_from_path(
                file_path,
                first_page=1,
                last_page=num_pages,
                dpi=200,
            )
            return [(pytesseract.image_to_string(img) or "").strip() for img in images]
        except Exception:
            return []

    def _load_pdf(self, file_path: str) -> str:
        """Load text from PDF: run both extract_text() and OCR on every page and combine (catches screenshots in docs, scanned pages)."""
        reader = PdfReader(file_path)
        pages = list(reader.pages)
        num_pages = len(pages)
        native_texts = [(page.extract_text() or "").strip() for page in pages]
        # Run OCR on every page so we get text from embedded images (screenshots, scanned content)
        ocr_texts = self._ocr_all_pages(file_path, num_pages) if _OCR_AVAILABLE else []
        text_parts = []
        for i in range(num_pages):
            native = native_texts[i]
            ocr = (ocr_texts[i] or "").strip() if i < len(ocr_texts) else ""
            parts = [p for p in (native, ocr) if p]
            page_text = "\n".join(parts) if parts else ""
            text_parts.append(page_text)
        return "\n".join(text_parts)
    
    def _load_text(self, file_path: str) -> str:
        """Load text from text file"""
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    
    async def process_documents(self, assistant_id: str, file_paths: list):
        """Process documents and store embeddings"""
        try:
            all_chunks = []
            all_metadata = []
            
            for file_path in file_paths:
                path = Path(file_path)
                source = path.name
                
                # Load document based on file type
                if path.suffix.lower() == '.pdf':
                    text = self._load_pdf(str(path))
                else:
                    # Try text loader for other files
                    text = self._load_text(str(path))
                print(text)
                # Split text into chunks
                chunks = self._split_text(text)
                
                # Store chunks with metadata
                for chunk in chunks:
                    all_chunks.append(chunk)
                    all_metadata.append({"source": source})
            
            # Store documents in ChromaDB (ChromaDB embeds with default ONNX model)
            if all_chunks:
                collection = chroma_client.get_or_create_collection(
                    name=f"assistant_{assistant_id}",
                    metadata={"assistant_id": assistant_id}
                )
                collection.add(
                    documents=all_chunks,
                    ids=[f"{assistant_id}_{i}" for i in range(len(all_chunks))],
                    metadatas=all_metadata
                )
            
            return len(all_chunks)
        except Exception as e:
            raise Exception(f"Error processing documents: {str(e)}")

