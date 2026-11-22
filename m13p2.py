
students = {
    "Alice": [92, 88, 95],
    "Brian": [85, 79, 90],
    "Carmen": [78, 84, 81],
    "David": [88, 91, 86],
    "Elena": [95, 97, 93]
}


def student_averages(grade_dict):
    """Return a list of [name, average] for each student."""
    averages = []
    for name, grades in grade_dict.items():
        avg = sum(grades) / len(grades)
        averages.append([name, avg])
    return averages


def class_averages(grade_dict):
    """Return a list with the class average for grade 1, 2, and 3."""
    totals = [0, 0, 0]
    for grades in grade_dict.values():
        for i in range(3):
            totals[i] += grades[i]
    return [total / len(grade_dict) for total in totals]



print("STUDENT GRADE REPORT")
print("=" * 46)
print(f"{'Student':<10}{'Grade 1':>9}{'Grade 2':>9}{'Grade 3':>9}{'Average':>9}")
print("-" * 46)

for name, avg in student_averages(students):
    g = students[name]
    print(f"{name:<10}{g[0]:>9}{g[1]:>9}{g[2]:>9}{avg:>9.2f}")


c = class_averages(students)
print("-" * 46)
print(f"{'Class Avg':<10}{c[0]:>9.2f}{c[1]:>9.2f}{c[2]:>9.2f}{sum(c) / 3:>9.2f}")
print("=" * 46)