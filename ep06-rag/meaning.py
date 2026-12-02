from embed import embed

MEMORIES = [  # the same six fake memories from episode 5
    "Asha is a vegetarian.",
    "Asha lives in Pune.",
    "Asha likes a window seat on the train.",
    "Asha's sister Meera lives in Delhi.",
    "Asha is learning the guitar.",
    "Asha has a team meeting every Friday.",
]
question = "What should I cook for dinner tonight?"

vectors = embed([question, *MEMORIES])
print(len(vectors[0]), "numbers, first four:", [round(x, 2) for x in vectors[0][:4].tolist()])
scores = (vectors[1:] @ vectors[0]).tolist()  # how close each memory is to the question
for score, memory in sorted(zip(scores, MEMORIES), reverse=True):
    print(f"{score:.2f}  {memory}")
