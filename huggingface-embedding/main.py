import os
import numpy as np
from sentence_transformers import SentenceTransformer

# ==============================
# CONFIG
# ==============================
MODEL_NAME = "intfloat/e5-small-v2"
MODEL_DIR = "models/e5-small-v2"

# ==============================
# DOWNLOAD / LOAD MODEL
# ==============================
if not os.path.exists(MODEL_DIR):
    print("Downloading model...")
    model = SentenceTransformer(MODEL_NAME)
    model.save(MODEL_DIR)
    print(f"Model saved to {MODEL_DIR}")
else:
    print("Loading model from local directory...")
    model = SentenceTransformer(MODEL_DIR)

# ==============================
# SAMPLE DATA (you can replace with PDF later)
# ==============================
sentences = [
    "Machine learning is a field of artificial intelligence.",
    "Deep learning uses neural networks with many layers.",
    "Python is a popular programming language.",
    "Transformers are widely used in NLP tasks."
]

# ==============================
# CREATE EMBEDDINGS
# ==============================
passages = [f"passage: {s}" for s in sentences]
embeddings = model.encode(passages, normalize_embeddings=True)

print(f"Indexed {len(sentences)} sentences.")

# ==============================
# SEARCH FUNCTION
# ==============================
def search(query, top_k=2):
    query_embedding = model.encode(
        f"query: {query}",
        normalize_embeddings=True
    )

    scores = np.dot(embeddings, query_embedding)
    top_indices = np.argsort(scores)[::-1][:top_k]

    return [(sentences[i], float(scores[i])) for i in top_indices]

# ==============================
# TEST QUERY
# ==============================
if __name__ == "__main__":
    query = "What is deep learning?"

    results = search(query)

    print("\nTop Results:")
    for text, score in results:
        print(f"{score:.4f} -> {text}")
