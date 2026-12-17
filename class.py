'''Class
1. general info
2. ordinary & static
3, special methods'''

print("=== general info ===")
# class = blueprint for object creation
# structure = state constructor method


class Person:
    message = "static state property"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hi, I am {self.name}")

    def sol(self):
        print(f"{self.name} is {self.age}.")

    @classmethod
    def explain(cls):
        print("Static method property")


person1 = Person("Felix", 21)
person2 = Person("Cyrus", 30)

# ordinary state
print(person1.name)
print(person2.age)

# ordinary method
person1.sol()
person2.introduce()


print("=== ordinary & static ===")

# static state
xabar = Person.message
print("xabari nav", xabar)


# static method
Person.explain()


print("=== special methods ===")
# Most common special methods in Python:
# __str__, __init__, __new__, __call__, __len__


class Car():
    description = "car production"

    def __new__(cls, *args):
        print("__new__")
        return super().__new__(cls)

    def __init__(self, model, year):
        self.model = model
        self.year = year

    def start(self):
        print(f"{self.model} {self.year} started")

    def stop(self):
        print(f"{self.model} {self.year}  stopped")

    def __str__(self):
        return f"{self.model} was manufactured in {self.year}"

    def __call__(self):
        print("Onject called as function")
        return True


my_car = Car("Cobalt", 2015)
my_car.start()
my_car.stop()
print("===")

your_car = Car("Audi", 2024)
print(your_car)
your_car()
response = your_car()
print(response)
