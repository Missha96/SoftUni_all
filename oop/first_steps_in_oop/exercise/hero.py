class Hero:
    def __init__(self, name, health: int):
        self.name = name
        self.health = health

    def defend(self, damage):
        self.health -= damage
        was_defended = False
        if self.health <= 0:
            was_defended = True
            self.health = 0
        return f'{self.name} was defeated' if was_defended else None

    def heal(self, amount):
        self.health += amount



hero = Hero("Peter", 100)
print(hero.defend(50))
hero.heal(50)
print(hero.defend(99))
print(hero.defend(1))
