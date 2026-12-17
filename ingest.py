"""Step 1 of the RAG chatbot: read a PDF, chunk it, embed it, save the index.

Run:  python ingest.py handbook.pdf
Everything runs locally. No API key, no cloud, no cost.
"""
import json
import sys

import numpy as np
from fastembed import TextEmbedding
from pypdf import PdfReader

MODEL = "BAAI/bge-small-en-v1.5"  # small, fast, free embedding model
CHUNK_SIZE = 600   # characters per chunk
OVERLAP = 120      # characters shared between neighbours


def chunk_page(text: str, page: int) -> list[dict]:
    """Split one page into overlapping chunks, remembering the page number."""
    lines = [" ".join(line.split()) for line in text.splitlines() if line.strip()]
    merged = []
    for line in lines:  # re-join lines that were only wrapped by the PDF layout
        if merged and (line[0].islower() or merged[-1].endswith(",")):
            merged[-1] += " " + line
        else:
            merged.append(line)
    text = "\n".join(merged)
    chunks = []
    start = 0
    while start < len(text):
        piece = text[start:start + CHUNK_SIZE].strip()
        if piece:
            chunks.append({"text": piece, "page": page})
        start += CHUNK_SIZE - OVERLAP
    return chunks


def main() -> None:
    pdf_path = sys.argv[1] if len(sys.argv) > 1 else "handbook.pdf"
    reader = PdfReader(pdf_path)
    print(f"Reading {pdf_path}: {len(reader.pages)} pages")

    chunks: list[dict] = []
    for number, page in enumerate(reader.pages, start=1):
        chunks.extend(chunk_page(page.extract_text() or "", number))
    print(f"Split into {len(chunks)} chunks")

    print(f"Embedding with {MODEL} (first run downloads the model once)...")
    embedder = TextEmbedding(MODEL, cache_dir="models")
    vectors = np.array(list(embedder.embed([c["text"] for c in chunks])))
    vectors = vectors / np.linalg.norm(vectors, axis=1, keepdims=True)

    np.savez("index.npz", vectors=vectors)
    with open("chunks.json", "w") as f:
        json.dump({"source": pdf_path, "chunks": chunks}, f, indent=1)
    print(f"Saved index.npz {vectors.shape} and chunks.json")
    print("Now run: python ask.py")


if __name__ == "__main__":
    main()
