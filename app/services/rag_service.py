from app.core.config import settings
from app.services import embedding_service, chroma_service, llm_service


def answer_question(question: str) -> dict:
    question_embedding = embedding_service.embed(question)
    chunks = chroma_service.query(question_embedding, n_results=settings.TOP_K)

    context = "\n\n".join(chunks)
    prompt = (
        "You are a helpful assistant. Use the following context to answer the question.\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {question}"
    )

    answer = llm_service.generate(prompt)
    sources = [chunk[:200] for chunk in chunks]

    return {"answer": answer, "sources": sources}
