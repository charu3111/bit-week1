from datetime import datetime

questions = [
    ("Type of 3.5 in Python? (int/float/str) ", "float"),
    ("Output of 7 // 2 ? ", "3"),
    ("How many times does range(5) loop? ", "5"),
    ("If x = 10, is x > 5 and x < 8? (True/False) ", "False"),
    ("Average of 2, 4, 9 ? ", "5"),
]

score = 0
for q, ans in questions:
    if input(q).strip().lower() == ans.lower():
        score += 1

print("BASELINE REVIEW")
print("Date:", datetime.now().strftime("%d-%m-%Y %H:%M"))
print(f"Score: {score}/{len(questions)}")

# My baseline score: 4/5 (27-12-2026)
