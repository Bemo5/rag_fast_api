import io
from app.core.config import settings
from app.services import embedding_service, chroma_service


def chunk_text(text: str) -> list[str]:
    size = settings.CHUNK_SIZE
    overlap = settings.CHUNK_OVERLAP
    chunks = []
    start = 0
    while start < len(text):
        end = start + size
        chunks.append(text[start:end])
        start += size - overlap
    return chunks


def ingest_file(filename: str, content: bytes) -> int:
    if filename.endswith(".pdf"):
        from pypdf import PdfReader
        reader = PdfReader(io.BytesIO(content))
        text = "\n".join(page.extract_text() or "" for page in reader.pages)
    else:
        text = content.decode("utf-8")

    chunks = chunk_text(text)
    embeddings = embedding_service.embed_batch(chunks)
    metadatas = [{"source": filename} for _ in chunks]
    
    chroma_service.add(chunks, embeddings, metadatas)
    return len(chunks)
