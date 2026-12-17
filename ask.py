"""Step 2 of the RAG chatbot: ask questions, get answers with sources.

Run:  python ask.py
Retrieval is real vector search. The answer is quoted from the best
matching sentences in your PDF, so the bot cannot invent facts.
"""
import json
import re

import numpy as np
from fastembed import TextEmbedding

MODEL = "BAAI/bge-small-en-v1.5"
TOP_K = 3
MIN_SCORE = 0.64  # below this, we honestly say "not in the document"

with open("chunks.json") as f:
    DATA = json.load(f)
CHUNKS = DATA["chunks"]
VECTORS = np.load("index.npz")["vectors"]
EMBEDDER = TextEmbedding(MODEL, cache_dir="models")


def embed(texts: list[str]) -> np.ndarray:
    vectors = np.array(list(EMBEDDER.embed(texts)))
    return vectors / np.linalg.norm(vectors, axis=1, keepdims=True)


def search(question: str) -> list[tuple[float, dict]]:
    """Cosine similarity between the question and every chunk."""
    query = embed([question])[0]
    scores = VECTORS @ query
    best = np.argsort(scores)[::-1][:TOP_K]
    return [(float(scores[i]), CHUNKS[i]) for i in best]


def best_sentences(question: str, hits: list[tuple[float, dict]]) -> list[str]:
    """Pick the sentences inside the top chunks that match the question."""
    sentences = []
    for _, chunk in hits:
        sentences.extend(re.split(r"(?<=[.!?])\s+|\n", chunk["text"]))
    sentences = [s.strip() for s in sentences
                 if len(s.strip()) > 40 and s.strip()[0].isupper()]
    scores = embed(sentences) @ embed([question])[0]
    order = np.argsort(scores)[::-1]
    picked = [sentences[order[0]]]
    if len(order) > 1 and scores[order[1]] >= max(MIN_SCORE, scores[order[0]] - 0.06):
        picked.append(sentences[order[1]])
    return picked


def answer(question: str) -> None:
    hits = search(question)
    top_score, top_chunk = hits[0]
    if top_score < MIN_SCORE:
        print("Bot: I could not find that in the document.")
        print(f"     (best match scored only {top_score:.2f})")
        return
    evidence = best_sentences(question, hits)
    print(f"Bot: According to page {top_chunk['page']}:")
    for sentence in evidence:
        print(f'     "{sentence}"')
    sources = ", ".join(
        f"page {c['page']} ({s:.2f})" for s, c in hits)
    print(f"     Sources: {DATA['source']} {sources}")


def main() -> None:
    print(f"Chatting with {DATA['source']} - {len(CHUNKS)} chunks indexed.")
    print("Ask a question, or type quit.\n")
    while True:
        question = input("You: ").strip()
        if question.lower() in ("quit", "exit", ""):
            print("Bot: Bye!")
            break
        answer(question)
        print()


if __name__ == "__main__":
    main()
