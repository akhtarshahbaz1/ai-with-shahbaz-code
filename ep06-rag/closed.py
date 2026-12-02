import textwrap

from brain import RULES, chat

question = "At Example Co, how much can I spend on a hotel per night?"
reply = chat([{"role": "system", "content": RULES}, {"role": "user", "content": question}])
print(textwrap.fill(f"No documents: {reply}", 60))
