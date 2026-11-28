from pathlib import Path

import chromadb
from docx import Document
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer

BASE_DIR = Path(__file__).resolve().parents[1]
DB_DIR = BASE_DIR / "data" / "chroma"
DB_DIR.mkdir(parents=True, exist_ok=True)

_client = chromadb.PersistentClient(path=str(DB_DIR))
_collection = _client.get_or_create_collection("khiet_ai_knowledge")
_embedder = None

def _model():
    global _embedder
    if _embedder is None:
        _embedder = SentenceTransformer(
            "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
        )
    return _embedder

def _read_file(path: Path) -> str:
    suffix = path.suffix.lower()
    if suffix == ".txt":
        return path.read_text(encoding="utf-8", errors="ignore")
    if suffix == ".pdf":
        reader = PdfReader(str(path))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    if suffix == ".docx":
        doc = Document(str(path))
        return "\n".join(paragraph.text for paragraph in doc.paragraphs)
    raise ValueError("Định dạng chưa hỗ trợ.")

def _chunks(text: str, size: int = 700, overlap: int = 100):
    text = " ".join(text.split())
    if not text:
        return []
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start : start + size])
        start += size - overlap
    return chunks

def add_document(path: Path) -> int:
    chunks = _chunks(_read_file(path))
    if not chunks:
        raise ValueError("Không trích xuất được văn bản từ tài liệu.")
    embeddings = _model().encode(chunks).tolist()
    ids = [f"{path.name}-{index}" for index in range(len(chunks))]
    _collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=[{"source": path.name} for _ in chunks],
    )
    return len(chunks)

def search_knowledge(query: str, n_results: int = 4) -> str:
    total = _collection.count()
    if total == 0:
        return ""
    query_vector = _model().encode([query]).tolist()
    result = _collection.query(
        query_embeddings=query_vector,
        n_results=min(n_results, total),
    )
    documents = result.get("documents", [[]])[0]
    metadata = result.get("metadatas", [[]])[0]
    return "\n\n".join(
        f"[Nguồn: {meta.get('source', 'không rõ')}]\n{document}"
        for document, meta in zip(documents, metadata)
    )
