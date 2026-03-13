from Enemy import *

enemy1=Enemy() # constructing an object of the Enemy class
print(enemy1.type_of_enemy)
print(enemy1.health_points)
print(enemy1.attack_points)

print(f'{enemy1.type_of_enemy} has {enemy1.health_points} health points and {enemy1.attack_points} attack points')

enemy1.walk()
enemy1.attack()
enemy1.defend()
