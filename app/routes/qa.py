from fastapi import APIRouter
from schemas import QueryRequest, QueryResponse
from rag_pipeline import qa_chain

router = APIRouter()

@router.post("/qa", response_model=QueryResponse)
async def get_answer(request: QueryRequest):
    response = qa_chain.run(request.query)
    return QueryResponse(answer=response)
