# This is a sample Python script.
import torch
# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from sentence_transformers import SentenceTransformer

# Initialize FastAPI app
app = FastAPI(title="Embedding Service")

# Load model once at startup (IMPORTANT)
model = SentenceTransformer("chingizof/finetune-nomic",
                            trust_remote_code=True,
                            device="cpu")

# Request schema
class TextRequest(BaseModel):
    texts: List[str]

# Response schema (optional but clean)
class EmbeddingResponse(BaseModel):
    embeddings: List[List[float]]

@app.get("/")
def health_check():
    return {"status": "ok"}


@app.post("/embed", response_model=EmbeddingResponse)
def get_embeddings(request: TextRequest):
    texts = request.texts

    # Generate embeddings (batch processing)
    embeddings = model.encode(
        texts,
        batch_size=32,
        normalize_embeddings=True
    )

    return {"embeddings": embeddings.tolist()}

