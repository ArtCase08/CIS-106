class Car:
    def __init__(self, make, model, sticker):
        self.make = make
        self.model = model
        self.sticker = sticker

    def get_make(self):
        return self.make

    def get_model(self):
        return self.model

    def get_sticker(self):
        return self.sticker

    def discount_price(self):
        return self.sticker * 0.90

class Sportcar(Car):
    def __init__(self, make, model, sticker):
        super().__init__(make, model, sticker)
        self.wheels = 'N'
        self.engine = 'N'
        self.interior = 'N'

    def sport_wheels(self, choice):
        self.wheels = choice

    def sport_engine(self, choice):
        self.engine = choice

    def sport_interior(self, choice):
        self.interior = choice

    def updated_price(self):
        price = self.sticker
        if self.wheels == 'Y':
            price += 1000.00
        if self.engine == 'Y':
            price += 3000.00
        if self.interior == 'Y':
            price += 2000.00
        return price


car1 = Car('Toyota', 'Camry', 28000.00)
car2 = Car('Honda', 'Civic', 24500.00)

for c in [car1, car2]:
    print(f"{c.get_make()} {c.get_model()}  Sticker: ${c.get_sticker():,.2f}  Discount: ${c.discount_price():,.2f}")

sport1 = Sportcar('Chevrolet', 'Corvette', 68000.00)
sport2 = Sportcar('Ford', 'Mustang', 42000.00)

for s in [sport1, sport2]:
    print()
    print(f"{s.get_make()} {s.get_model()}  Sticker: ${s.get_sticker():,.2f}  Discount: ${s.discount_price():,.2f}")
    for w in ['N', 'Y']:
        for e in ['N', 'Y']:
            for i in ['N', 'Y']:
                s.sport_wheels(w)
                s.sport_engine(e)
                s.sport_interior(i)
                print(f"   Wheels={w} Engine={e} Interior={i}  Updated price: ${s.updated_price():,.2f}")