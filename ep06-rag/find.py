from library import HANDBOOK, index, retrieve

library = index(HANDBOOK)
print(len(HANDBOOK), "chunks in the library")
for question in ["Can I get a cab to the airport?", "What can I spend on dinner on a work trip?"]:
    print(question)
    for score, number, chunk in retrieve(question, library):
        print(f"  {score:.2f} [{number}] {chunk[:42]}...")
