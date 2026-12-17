# RAG Chatbot in Python - Chat With Your Own PDF (Free, Local)

A retrieval-augmented chatbot that answers questions from your PDF
and cites the page. Everything runs on your machine: no API key,
no cloud, no cost. Answers are quoted from the document, so the
bot cannot invent facts - and it says so when the document does
not contain the answer.

## How it works

1. `ingest.py` reads a PDF with pypdf, splits it into overlapping
   chunks (keeping page numbers), embeds each chunk locally with
   fastembed (BAAI/bge-small-en-v1.5, ONNX on CPU), and saves
   `index.npz` + `chunks.json`.
2. `ask.py` embeds your question with the same model, finds the
   closest chunks by cosine similarity (NumPy), and prints the
   best matching sentences with page sources and scores.
3. If the best match scores below `MIN_SCORE`, it honestly replies
   that the answer is not in the document.

## Run it

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python make_sample_pdf.py   # creates handbook.pdf (sample)
.venv/bin/python ingest.py handbook.pdf
.venv/bin/python ask.py
```

Swap `handbook.pdf` for your own PDF and re-run ingest. The first
run downloads the embedding model once (about 130 MB); after that
it works fully offline.

## Tuning

- `MIN_SCORE` in ask.py: raise it to refuse more, lower it to
  answer more. Calibrate with questions you know the answers to.
- `CHUNK_SIZE` / `OVERLAP` in ingest.py: smaller chunks give
  sharper citations, bigger chunks give richer context.

## Upgrade path

Want fluent rewritten answers instead of quotes? Send the retrieved
chunks to a local language model (for example Ollama) with a prompt
that says "answer only from this context". The retrieval code here
stays exactly the same. At very large scale, swap the NumPy search
for a vector database such as Chroma or FAISS.

From the Simplified Dev Code Camp video:
"Stop Letting AI Guess: Build a RAG Chatbot in Python to Chat
With Your PDF (Free and Local)"
