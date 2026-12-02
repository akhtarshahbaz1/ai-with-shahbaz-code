# Episode 6: RAG: How AI Reads Your Documents

The model only knows what it was trained on. Retrieval-augmented generation
(RAG) looks up the right pieces of your own documents and puts them in the
prompt, so the model can answer from them, with sources. Uses
**all-MiniLM-L6-v2** for search by meaning and **Qwen3-0.6B** to answer. Both
are free, open models that run on a CPU.

| File | What it is |
|---|---|
| `embed.py` | `embed()` turns text into 384 numbers that capture its meaning |
| `meaning.py` | Searching last episode's memories by meaning, not keywords |
| `brain.py` | `chat()` and `read_call()`, as in episode 5 |
| `closed.py` | A question the model can't know: it makes up a rule |
| `handbook.txt` | A made-up staff handbook for the fictional "Example Co" |
| `library.py` | Cutting the handbook into chunks, `index()` and `retrieve()` |
| `find.py` | The librarian: which chunks match a question |
| `answer.py` | `ask()`: retrieve, add to the prompt, answer with sources |
| `agentic.py` | Search as a tool the agent decides to call |
| `inject.py` | One planted line in a document changes the answer |

```bash
pip install -r requirements.txt
python meaning.py
python closed.py
python find.py
python answer.py
python agentic.py
python inject.py
```

Each `.out` file is the real output we got, shown in the video.

Notes:
- Run the files from inside this folder. `library.py` reads `handbook.txt`
  from the folder you run Python from.
- The handbook, the company and every rule in it are **fake**, written for
  the demo.
