from sentence_transformers import SentenceTransformer

model = SentenceTransformer("chingizof/finetune-nomic",
                            trust_remote_code=True,
                            device="cpu")

def generate_embeddings(texts):
    embeddings = model.encode(texts, normalize_embeddings=True)
    return {"embeddings": embeddings.tolist()}
