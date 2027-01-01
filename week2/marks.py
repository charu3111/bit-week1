marks = []
for i in range(1, 6):
    marks.append(int(input(f"Enter mark {i}: ")))

print("Marks:", marks)
print("Average:", sum(marks) / len(marks))
print("Highest:", max(marks))
print("Lowest:", min(marks))

for m in marks:
    if m >= 50:
        print(m, "Pass")
    else:
        print(m, "Fail")
