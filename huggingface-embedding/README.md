# 🔍 Semantic Similarity Search with E5 (Hugging Face)

[⬅️ Back to Workspace Overview](../README.md)

This project demonstrates a simple **semantic search system** using a lightweight embedding model from Hugging Face:
**`intfloat/e5-small-v2`**

It can extract text from a PDF document or use built-in examples to perform **similarity search** and find the most relevant sentences for a given query.

---

## 🚀 Features

* ✅ Uses a **small, fast embedding model** (`intfloat/e5-small-v2`)
* ✅ Supports **PDF text extraction** (via PyPDF2)
* ✅ Automatically downloads and caches the model locally (`models/`)
* ✅ Supports **semantic similarity search**
* ✅ Uses **cosine similarity (via dot product)**
* ✅ Clean and minimal implementation (easy to extend into RAG systems)

---

## 🧠 How It Works

1. **Input:** The system looks for a PDF at `./data/document.pdf`.
2. **Extraction:** If found, it extracts the first few sentences. Otherwise, it falls back to built-in examples.
3. **Embedding:** Sentences and queries are converted into vector embeddings using the model.
4. **Search:** Cosine similarity scores are calculated between the query and sentences.
5. **Output:** Top matching sentences are returned.

---

## ⚙️ Installation

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

### 1. Run the script

```bash
python main.py
```

### 2. PDF Setup (Optional)

To use your own data:
1. Create a `data/` folder if it doesn't exist.
2. Place your document as `data/document.pdf`.
3. The script will automatically extract the first 5 sentences for indexing.

---

### 3. First Run (Model Download)

* The model will be downloaded automatically on the first run.
* It will be saved in: `models/e5-small-v2/`
* Future runs will load the model locally.

---

### 4. Example Output

```
Loading model from local directory...
Extracting sentences from './data/document.pdf'...
Extracted 5 sentence(s) from PDF.

Indexed 5 sentence(s):
  1. Deep learning is a subset of machine learning.
  ...

Query: "What is deep learning?"
Top Results:
  0.8942 -> Deep learning is a subset of machine learning.
  0.7215 -> ...
```

---

## 🧪 Modify Input Data

You can customize the script behavior in `main.py`:

* **`PDF_PATH`**: Change the source PDF location.
* **`max_sentences`**: Adjust how many sentences to extract from the PDF.
* **`query`**: Update the search query at the bottom of the script.

---

## ⚠️ Important (E5 Model Usage)

This model requires special prefixes:

* `"passage: "` → for dataset sentences
* `"query: "` → for search queries

Example:

```python
passages = [f"passage: {s}" for s in sentences]
query_embedding = model.encode(f"query: {query}")
```

---

## 📐 Similarity Method

* Embeddings are **normalized**
* Similarity is computed using:

```
cosine_similarity = dot_product
```

---

## 📁 Project Structure

```
.
├── main.py
├── models/
│   └── e5-small-v2/
└── README.md
```

---

## 🚀 Future Improvements

* 🔹 Add FAISS for scalable vector search
* 🔹 Load and chunk real PDFs
* 🔹 Build FastAPI endpoint for search
* 🔹 Add hybrid search (BM25 + embeddings)

---

## 💡 Use Cases

* Semantic search engines
* Document retrieval (RAG systems)
* Chatbot context retrieval
* Knowledge base search

---

## 🏁 Summary

This project is a **minimal semantic search pipeline** that demonstrates:

* Embedding generation
* Vector similarity
* Query-based retrieval

It serves as a **foundation for building advanced AI systems like RAG pipelines**.
