
class Student:
    def __init__(self, first, last, district, credits):
        self.first = first
        self.last = last
        self.district = district.upper()
        self.credits = credits

    def tuition(self):
        if self.district == "I":
            return self.credits * 250.00
        else:
            return self.credits * 500.00

students = [
    Student("Art", "Kasich", "I", 15),
    Student("Maria", "Lopez", "O", 12),
]

print(f"{'Name':<16}{'District':>9}{'Credits':>9}{'Tuition':>13}")
print("-" * 47)
for s in students:
    name = s.first + " " + s.last
    print(f"{name:<16}{s.district:>9}{s.credits:>9}{'$' + format(s.tuition(), ',.2f'):>13}")