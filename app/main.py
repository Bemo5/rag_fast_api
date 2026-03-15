from fastapi import FastAPI
from app.routes import documents, query

app = FastAPI()
app.include_router(documents.router, prefix="/documents")
app.include_router(query.router)
