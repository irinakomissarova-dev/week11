with open("guild.txt", "w", encoding="utf-8") as file:
    file.write("The Ember Guild\n")

with open("heroes.txt", "a", encoding="utf-8") as file:
    file.write("Thor\n")

with open("weapons.txt", "w", encoding="utf-8") as file:
    file.write("Wooden Sword\n")
    file.write("Iron Dagger\n")
    file.write("Magic Wand\n")

hero = "Thor"
villain = "Loki"
damage = 17

with open("battle_history.txt", "a", encoding="utf-8") as file:
    file.write(hero + " defeated " + villain + " for " + str(damage) + " damage\n")

name = "Thor"
weapon = "Magic Wand"
health = 83

with open("save.txt", "w", encoding="utf-8") as file:
    file.write(name + "|" + weapon + "|" + str(health) + "\n")

with open("save.txt", "r", encoding="utf-8") as file:
    saved_data = file.read()

print(saved_data)

def save_battle(hero, villain):
    with open("battle_history.txt", "a", encoding="utf-8") as file:
        file.write(hero + " defeated " + villain + "\n")

save_battle("Superman", "Hela")
save_battle("Iron Man", "Loki")
