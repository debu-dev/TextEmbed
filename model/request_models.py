from pydantic import BaseModel
from typing import List

class EmbeddingRequest(BaseModel):
    texts: List[str]

class ChunkRequest(BaseModel):
    file_path: str
    start_page: int = 0
    chunk_size: int = 1000
    overlap: int = 100
