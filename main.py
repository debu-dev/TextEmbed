from fastapi import FastAPI
from router import embedding_router, chunking_router

app = FastAPI()

app.include_router(embedding_router.router)
app.include_router(chunking_router.router)
