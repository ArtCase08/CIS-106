
class Employee:
    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + '.' + last + '@company.com'

    def bonus(self, rate):
        b = float(rate) * float(self.pay)
        return b


class Manager(Employee):
   
    def long_term_bonus(self):
        return 0.40 * float(self.pay)


empl1 = Employee('Artem', 'Kasich', 60000.00)
empl2 = Employee('Maria', 'Lopez', 52000.00)
mgr1 = Manager('Sarah', 'Kim', 95000.00)
mgr2 = Manager('David', 'Nowak', 110000.00)

print("===== Employees =====")
for e in [empl1, empl2]:
    print(f"{e.first} {e.last}  |  {e.email}  |  Pay: ${e.pay:,.2f}")
    print(f"   10% bonus: ${e.bonus(0.10):,.2f}")

print()
print("===== Managers =====")
for m in [mgr1, mgr2]:
    print(f"{m.first} {m.last}  |  {m.email}  |  Pay: ${m.pay:,.2f}")
    print(f"   10% bonus: ${m.bonus(0.10):,.2f}")
    print(f"   Long-term bonus (40%): ${m.long_term_bonus():,.2f}")