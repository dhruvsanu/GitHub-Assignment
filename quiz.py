"""A short revision quiz on Git and GitHub."""

# Each pair contains a question and the expected answer.
questions = [
    ("Which tool tracks file versions locally?", "Git"),
    ("What is a saved snapshot in Git called?", "commit"),
    ("Which file introduces a GitHub project?", "README.md"),
]

score = 0
for question, answer in questions:
    print(question)
    # Ignore letter case and accidental spaces around the answer.
    if input().strip().lower() == answer.lower():
        score += 1
        print("Correct!")
    else:
        print("Answer:", answer)

# Derive the total from the list so new questions need no other edits.
print(f"Score: {score}/{len(questions)}")
