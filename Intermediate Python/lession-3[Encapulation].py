# ─────────────────────────────────────────────
# INTERMEDIATE L3 — Encapsulation & Dunder Methods
# @property = controlled attribute access
# Dunder methods let objects work with built-in syntax
# ─────────────────────────────────────────────

class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius     # _prefix = private by convention

    @property
    def celsius(self):
        """Called when you READ temp.celsius"""
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        """Called when you SET temp.celsius = x"""
        if value < -273.15:
            raise ValueError("Below absolute zero!")
        self._celsius = value

    @property
    def fahrenheit(self):           # read-only computed property
        return (self._celsius * 9/5) + 32


temp = Temperature(25)
print(temp.celsius)     # 25
print(temp.fahrenheit)  # 77.0
temp.celsius = 100      # calls setter — validates
print(temp.fahrenheit)  # 212.0


class MathHelper:
    @staticmethod                   # no self or cls — pure utility
    def is_even(n):
        return n % 2 == 0

    @classmethod                    # cls = the class itself
    def info(cls):
        print(f"Class: {cls.__name__}")


print(MathHelper.is_even(4))   # True
MathHelper.info()              # Class: MathHelper


# ── Magic (Dunder) Methods ─────────────────────
class ShoppingCart:
    def __init__(self):
        self.items = []

    def add(self, name, price):
        self.items.append({"name": name, "price": price})

    def __str__(self):           # print(cart)
        return f"Cart with {len(self.items)} item(s)"

    def __len__(self):           # len(cart)
        return len(self.items)

    def __contains__(self, name):  # "item" in cart
        return any(i["name"] == name for i in self.items)

    def __add__(self, other):    # cart1 + cart2
        merged = ShoppingCart()
        merged.items = self.items + other.items
        return merged

    def total(self):
        return sum(i["price"] for i in self.items)


c1 = ShoppingCart()
c1.add("Python Book", 499)
c1.add("Keyboard", 1200)

print(c1)                    # Cart with 2 item(s)
print(len(c1))               # 2
print("Keyboard" in c1)      # True
print(c1.total())            # 1699