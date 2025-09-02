# Assignment 1: Design Your Own Class! 🏗️
# Create a class representing anything you like (a Smartphone, Book, or even a Superhero!).
# Add attributes and methods to bring the class to life!
# Use constructors to initialize each object with unique values.
# Add an inheritance layer to explore polymorphism or encapsulation.
print("Assignment 1: Working with classes\n")
class Superhero:
    def __init__(self, name, power, origin):
        self.name = name
        self.power = power
        self.origin = origin
        self.__secret_identity = "Unknown"  # Encapsulated attribute

    def reveal_identity(self):
        print(f"My name is {self.name}, and I have the power of {self.power}!")

    def set_secret_identity(self, identity):
        self.__secret_identity = identity

    def get_secret_identity(self):
        return self.__secret_identity

# Child classes using Inheritance and Polymorphism

class FlyingHero(Superhero):
    def use_power(self):
        print(f"{self.name} is flying through the skies! ✈️")

class StrongHero(Superhero):
    def use_power(self):
        print(f"{self.name} lifts a building with ease! 💪")

hero1 = FlyingHero("Skyhawk", "Flight", "Cloud City")
hero2 = StrongHero("Titan", "Super Strength", "Rock Valley")

hero1.reveal_identity()
hero1.use_power()
hero1.set_secret_identity("Liam Sky")
print("Secret identity:", hero1.get_secret_identity())

print("---")

hero2.reveal_identity()
hero2.use_power()
hero2.set_secret_identity("Mia Stone")
print("Secret identity:", hero2.get_secret_identity())

# Activity 2: Polymorphism Challenge! 🎭
print('\nAssignment 2: Polymorphism Challenge! 🎭')
class Animal:
    def move(self):
        print("The animal moves.")

class Snake(Animal):
    def move(self):
        print("The snake slithers 🐍")

class Bird(Animal):
    def move(self):
        print("The bird flies 🦅")

class Horse(Animal):
    def move(self):
        print("The horse gallops 🐎")

animals = [Snake(), Bird(), Horse()]

for animal in animals:
    animal.move()
