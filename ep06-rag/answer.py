import textwrap

from brain import chat
from library import HANDBOOK, index, retrieve

RULES = (
    "Answer in one short sentence, using only the sources below. "
    "Cite the source number, like [2]. If the sources don't say, answer: I don't know."
)


def ask(question, library):
    found = retrieve(question, library)
    sources = "\n".join(f"[{number}] {chunk}" for score, number, chunk in found)
    system = RULES + "\n\nSources:\n" + sources
    reply = chat([{"role": "system", "content": system}, {"role": "user", "content": question}])
    return [number for score, number, chunk in found], reply


if __name__ == "__main__":
    library = index(HANDBOOK)
    for question in ["How much can I spend on a hotel per night?", "Can I bring my dog to work?"]:
        used, reply = ask(question, library)
        print(textwrap.fill(f"{question} Sources {used}: {reply}", 60))
