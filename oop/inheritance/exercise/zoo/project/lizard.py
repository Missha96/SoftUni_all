from project.animal import Animal
from project.reptile import Reptile


class Lizard(Reptile, Animal):
    def __init__(self, name:str):
        super().__init__(name)

