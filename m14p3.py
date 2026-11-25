
RATES = {
    "I": 250.00,  
    "O": 500.00,   
    "X": 800.00,   
}
RATES["G"] = RATES["I"]   


class Student:
    def __init__(self, first, last, district, credits):
        self.first = first
        self.last = last
        self.district = district.upper()
        self.credits = credits

    def tuition(self):
        return self.credits * RATES.get(self.district, RATES["O"])

students = [
    Student("Art", "Kasich", "I", 15),
    Student("Maria", "Lopez", "O", 12),
    Student("Kenji", "Tanaka", "X", 12),
    Student("Jordan", "Reed", "G", 9),
]

print(f"{'Name':<16}{'District':>9}{'Rate':>10}{'Credits':>9}{'Tuition':>13}")
print("-" * 57)
for s in students:
    name = s.first + " " + s.last
    rate = "$" + format(RATES.get(s.district, RATES["O"]), ",.2f")
    owed = "$" + format(s.tuition(), ",.2f")
    print(f"{name:<16}{s.district:>9}{rate:>10}{s.credits:>9}{owed:>13}")