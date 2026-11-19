from project.animal import Animal
from project.mammal import Mammal


class Gorilla(Mammal, Animal):
    def __init__(self, name:str):
        super().__init__(name)