
students = {
    "Alice": 92,
    "Brian": 85,
    "Carmen": 78,
    "David": 88,
    "Elena": 95
}

print(f"{'Student':<12}{'Grade':>8}")
print("-" * 20)

total = 0
for name, grade in students.items():
    print(f"{name:<12}{grade:>8}")
    total += grade

average = total / len(students)
print("-" * 20)
print(f"{'Class Avg':<12}{average:>8.2f}")