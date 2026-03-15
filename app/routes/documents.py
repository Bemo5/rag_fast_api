from fastapi import APIRouter, UploadFile, File
from app.services import document_service

router = APIRouter()


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    content = await file.read()
    chunks_stored = document_service.ingest_file(file.filename, content)
    return {"chunks_stored": chunks_stored}
