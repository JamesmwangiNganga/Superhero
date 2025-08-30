# Superhero Polymorphism Program 🦸

class Hero:
    def __init__(self, name, level):
        self.name = name
        self.__level = level  # private attribute (encapsulation)

    def get_level(self):
        return self.__level

    def set_level(self, new_level):
        if new_level > self.__level:
            self.__level = new_level
            print(f"{self.name} leveled up to {self.__level}! 🎉")
        else:
            print("New level must be higher than current level.")

    def attack(self):
        return f"{self.name} attacks in a generic way!"


# Subclasses with polymorphism
class Speedster(Hero):
    def attack(self):
        return f"{self.name} runs at lightning speed ⚡ to strike the enemy!"


class Strongman(Hero):
    def attack(self):
        return f"{self.name} smashes with super strength 💪!"


class Mage(Hero):
    def attack(self):
        return f"{self.name} casts a powerful spell 🔮!"


# Demo
if __name__ == "__main__":
    flash = Speedster("Flash", 5)
    hulk = Strongman("Hulk", 8)
    dr_strange = Mage("Doctor Strange", 10)

    team = [flash, hulk, dr_strange]

    print("=== Superhero Team in Action ===")
    for hero in team:
        print(hero.attack())

    print("\n=== Level Up Example ===")
    flash.set_level(7)
    print(f"Current level of {flash.name}: {flash.get_level()}")
