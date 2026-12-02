import textwrap

from brain import RULES, chat, read_call
from library import HANDBOOK, index, retrieve


def search_handbook(query: str) -> str:
    """Search the Example Co staff handbook for company rules.

    Args:
        query: What to look for, like "hotel limit".
    """
    return "\n".join(f"[{n}] {chunk}" for score, n, chunk in retrieve(query, library))


library = index(HANDBOOK)
rules = RULES + " Use the search_handbook tool to look up Example Co rules."
question = "Can I work from home on Fridays?"
messages = [{"role": "system", "content": rules}, {"role": "user", "content": question}]
reply = chat(messages, tools=[search_handbook])  # the model decides whether to search
call = read_call(reply)
print("Tool call:", call["name"], "->", call["arguments"]["query"])
messages.append({"role": "assistant", "content": reply})
messages.append({"role": "tool", "content": search_handbook(**call["arguments"])})
print(textwrap.fill("Answer: " + chat(messages, tools=[search_handbook]), 60))
