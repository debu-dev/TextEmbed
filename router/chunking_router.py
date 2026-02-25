from fastapi import APIRouter
from model.request_models import ChunkRequest
from service.chunking_service import process_pdf

router = APIRouter(prefix="/chunk", tags=["Chunking"])

@router.post("/")
def chunk_pdf(req: ChunkRequest):
    return process_pdf(req)
