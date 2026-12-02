import torch
from transformers import AutoModel, AutoTokenizer

NAME = "sentence-transformers/all-MiniLM-L6-v2"  # a small, free embedding model
tokenizer = AutoTokenizer.from_pretrained(NAME)
model = AutoModel.from_pretrained(NAME)


def embed(texts):
    batch = tokenizer(texts, padding=True, truncation=True, max_length=256, return_tensors="pt")
    with torch.no_grad():
        tokens = model(**batch).last_hidden_state  # numbers for every token
    mask = batch["attention_mask"].unsqueeze(-1)
    vectors = (tokens * mask).sum(1) / mask.sum(1)  # average them: one list per text
    return torch.nn.functional.normalize(vectors, dim=1)  # same length for every list
