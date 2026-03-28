import os
import re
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
# PDF TEXT EXTRACTION
# ==============================
def extract_sentences_from_pdf(pdf_path: str, max_sentences: int = 5) -> list[str]:
    """
    Extract clean sentences from a PDF file using PyPDF2.
    Returns up to `max_sentences` non-trivial sentences.
    """
    try:
        import PyPDF2
    except ImportError:
        raise ImportError("Install PyPDF2: pip install PyPDF2")

    raw_text = ""
    with open(pdf_path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                raw_text += page_text + " "

    # Split into sentences on . ! ?
    raw_sentences = re.split(r'(?<=[.!?])\s+', raw_text.strip())

    # Clean and filter trivially short or whitespace-only entries
    sentences = []
    for s in raw_sentences:
        s = s.strip()
        if len(s.split()) >= 5:          # keep sentences with ≥ 5 words
            sentences.append(s)
        if len(sentences) == max_sentences:
            break

    if not sentences:
        raise ValueError(f"No usable sentences found in '{pdf_path}'.")

    return sentences

# ==============================
# LOAD SENTENCES
# ==============================
PDF_PATH = "./data/document.pdf"   # ← set your PDF path here, or leave as-is to use defaults

if os.path.exists(PDF_PATH):
    print(f"Extracting sentences from '{PDF_PATH}'...")
    sentences = extract_sentences_from_pdf(PDF_PATH, max_sentences=5)
    print(f"Extracted {len(sentences)} sentence(s) from PDF.")
else:
    print(f"PDF '{PDF_PATH}' not found — using built-in example sentences.")
    sentences = [
        "Machine learning is a field of artificial intelligence.",
        "Deep learning uses neural networks with many layers.",
        "Python is a popular programming language.",
        "Transformers are widely used in NLP tasks.",
        "Natural language processing enables computers to understand human text.",
    ]

# ==============================
# CREATE EMBEDDINGS
# ==============================
passages = [f"passage: {s}" for s in sentences]
embeddings = model.encode(passages, normalize_embeddings=True)

print(f"\nIndexed {len(sentences)} sentence(s):")
for i, s in enumerate(sentences, 1):
    print(f"  {i}. {s}")

# ==============================
# SEARCH FUNCTION
# ==============================
def search(query: str, top_k: int = 2) -> list[tuple[str, float]]:
    """Return the top_k most relevant sentences for a query."""
    query_embedding = model.encode(
        f"query: {query}",
        normalize_embeddings=True,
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

    print(f"\nQuery: \"{query}\"")
    print("Top Results:")
    for text, score in results:
        print(f"  {score:.4f} -> {text}")
