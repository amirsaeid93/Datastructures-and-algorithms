class User:
    def __init__(self, first_name, last_name, username, email, location):
        self.first_name = first_name
        self.last_name = last_name
        self.username = username
        self.email = email
        self.location = location

    def describe_user(self):
        print(f"Name: {self.first_name} {self.last_name}")
        print(f"Username: {self.username}")
        print(f"Email: {self.email}")
        print(f"Location: {self.location}")

    def greet_user(self):
        print(f"Welcome back {self.username}!")


user1 = User("John", "Doe", "johndoe123", "john@example.com", "New York")
user2 = User("Jane", "Smith", "janesmith", "jane@email.com", "London")


user1.describe_user()
user1.greet_user()

user2.describe_user()
user2.greet_user()