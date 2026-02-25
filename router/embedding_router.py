from fastapi import APIRouter
from model.request_models import EmbeddingRequest
from service.embedding_service import generate_embeddings

router = APIRouter(prefix="/embedding", tags=["Embedding"])

@router.post("/")
def get_embeddings(req: EmbeddingRequest):
    return generate_embeddings(req.texts)
