class Person:
    def __init__(self, name):
        self.name = name
    def hello(self):
        print(f"Hello, my name is {self.name}.")

person1 = Person("Sasa")
person1.hello()

