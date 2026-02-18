import random


class Player:
    def __init__(self, name):
        self.name = name
        self.health = 100
        self.level = 1
        self.xp = 0

    def attack(self):
        return random.randint(10, 20) * self.level

    def recieve_damage(self, damage):
        self.health -= damage
        if self.health <= 0:
            print(f"{self.name} was defeated")
        else:
            print(f"You have {self.health} health points left")

    def earn_xp(self, xp):
        print(f"{self.name} has earned {xp} xp points")
        self.xp += xp
        if self.xp >= 100:
            self.level += 1
            self.xp = 0
            print(f"{self.name} has leveled up to {self.level}!")
