import random

from clases.enemy import Enemy
from clases.player import Player


def main():
    player_name = input("Welcome to the Space, Please enter your name: ")
    player = Player(player_name)

    enemies = [Enemy("Alien", 50, 10), Enemy("Robot", 30, 5), Enemy("Monster", 70, 15)]

    defeated_enemies = []

    print("The adventure begins!")

    while enemies:
        current_enemy = random.choice(enemies)
        if current_enemy in defeated_enemies:
            continue

        print(f"You encountered with {current_enemy.name} on your way")

        while current_enemy.health > 0:
            action = input("What do you want to do? ATTACK/FLEE: ").lower()
            if action == "attack":
                player_damage = player.attack()
                print(
                    f"You attacked {current_enemy.name}, you inflicted {player_damage} of damage"
                )
                current_enemy.receive_damage(player_damage)

                if current_enemy.health > 0:
                    enemy_damage = current_enemy.attack()
                    print(
                        f"{current_enemy.name} attacked you and inflicted {enemy_damage} of damage on you"
                    )
                    player.recieve_damage(enemy_damage)
            elif action == "flee":
                print(f"{player.name} decieded to flee, COWARD!")
                break

        if player.health <= 0:
            print("Game Over, you lost")
            enemies.remove(current_enemy)
            break

        if current_enemy.health <= 0:
            defeated_enemies.append(current_enemy)
            enemies.remove(current_enemy)

        player.earn_xp(20)

        want_to_contiunue = input("Do you want to keep exploring? YES/NO: ").lower()

        if want_to_contiunue != "yes":
            print("Thank you for playing TheGame")
            break

    if not enemies:
        print(f"There's not enemies left. Congrats! {player_name} has defeated everyone")

if __name__ == "__main__":
    main()
