class Restaurant:
    def __init__(self, name, cuisine_type):
        self.name = name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"{self.name} serves wonderful {self.cuisine_type}.")

    def open_restaurant(self):
        print(f"{self.name} is open. Come on in!")

restaurant1 = Restaurant("Mama Mia's", "Italian")
restaurant1.describe_restaurant()
restaurant1.open_restaurant()