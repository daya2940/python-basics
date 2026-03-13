class Enemy:
    def __init__(self, type_of_enemy="goblin", health_points=3, attack_points=1):
        self.__type_of_enemy = type_of_enemy
        self.__health_points = health_points
        self.__attack_points = attack_points

    # Getters
    def get_type_of_enemy(self):
        return self.__type_of_enemy

    def get_health_points(self):
        return self.__health_points

    def get_attack_points(self):
        return self.__attack_points

    # Setters
    def set_type_of_enemy(self, type_of_enemy):
        self.__type_of_enemy = type_of_enemy

    def set_health_points(self, health_points):
        if health_points > 0:
            self.__health_points = health_points
        else:
            print("Health points must be positive")

    def set_attack_points(self, attack_points):
        if attack_points > 0:
            self.__attack_points = attack_points
        else:
            print("Attack points must be positive")

    def walk(self):
        print("The enemy is walking")

    def attack(self):
        print("The enemy is attacking")

    def defend(self):
        print("The enemy is defending")