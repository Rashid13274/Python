# ─────────────────────────────────────────────
# INTERMEDIATE L2 — Inheritance & Polymorphism
# Inheritance: child class gets all parent code.
# Polymorphism: same method name, different result.
# ─────────────────────────────────────────────

class Animal:
    def __init__(self, name, species):
        self.name    = name
        self.species = species

    def eat(self):
        print(f"{self.name} is eating.")

    # Will be OVERRIDDEN by child classes
    def speak(self):
        print(f"{self.name} makes a sound.")

    def __str__(self):
        return f"{self.species}: {self.name}"


class Dog(Animal):             # inherits from Animal
    def __init__(self, name, breed):
        # super() calls Animal's __init__
        # Without this, self.name won't be set!
        super().__init__(name, species="Dog")
        self.breed = breed

    # OVERRIDE parent's speak()
    def speak(self):
        print(f"{self.name} says: Woof!")

    def fetch(self, item):     # Dog-only method
        print(f"{self.name} fetched {item}!")


class Cat(Animal):
    def __init__(self, name):
        super().__init__(name, species="Cat")

    def speak(self):
        print(f"{self.name} says: Meow~")


# ── Polymorphism in action ─────────────────────
# One loop handles all animal types uniformly
animals = [Dog("Rex","German Shepherd"), Cat("Luna"), Dog("Buddy","Poodle")]

for animal in animals:
    animal.speak()    # each calls its OWN version
# Rex says: Woof!
# Luna says: Meow~
# Buddy says: Woof!

print(isinstance(Dog("x","y"), Animal))  # True — Dog IS-A Animal