from pathlib import Path

from embed import embed

TEXT = Path("handbook.txt").read_text()  # a made-up staff handbook
HANDBOOK = [" ".join(part.split()) for part in TEXT.split("\n\n")]  # chunks: one per paragraph


def index(chunks):
    return chunks, embed(chunks)  # embed every chunk once, ahead of time


def retrieve(question, library, k=2):
    chunks, vectors = library
    scores = (vectors @ embed([question])[0]).tolist()
    ranked = sorted(zip(scores, range(1, len(chunks) + 1), chunks), reverse=True)
    return ranked[:k]  # the k closest chunks, as (score, number, text)
