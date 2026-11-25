
class Employee:
    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + '.' + last + '@company.com'

    def bonus(self, rate):
        b = float(rate) * float(self.pay)
        return b

empl1 = Employee('Artem', 'Kasich', 60000.00)

print(empl1.email)
print(empl1.first)
print(empl1.last)
print(empl1.pay)
print(empl1.bonus(0.10))
print(empl1.bonus(0.20))

print()
rate = float(input("Enter a bonus rate (example: 0.10 for 10%): "))
print(f"{empl1.first} {empl1.last}'s bonus at a rate of {rate} is ${empl1.bonus(rate):,.2f}")