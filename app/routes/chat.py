from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
import logging

from schemas import QueryRequest, QueryResponse
from rag_pipeline import conversation_chain, memory

router = APIRouter()

@router.post("/chat", response_model=QueryResponse)
async def chat(request: QueryRequest):
    query = request.query
    if not query:
        raise HTTPException(status_code=400, detail="Query missing")

    try:
        logging.debug(f"User query: {query}")
        result = conversation_chain.invoke({"question": query})

        answer = result["answer"]
        sources = []
        if "source_documents" in result:
            for doc in result["source_documents"]:
                sources.append({
                    "product_id": doc.metadata.get("product_id"),
                    "section": doc.metadata.get("section"),
                    "title": doc.metadata.get("title"),
                    "score": doc.metadata.get("score")
                })

        return JSONResponse(content={
            "answer": answer,
            "sources": sources,
            "history": [msg.content for msg in memory.chat_memory.messages]
        })
    except Exception as e:
        logging.error(f"Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))
