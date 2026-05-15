from enum import Enum

class DrinkType(Enum):
    COFFEE = 1
    TEA = 2
    JUICE = 3

from abc import ABC, abstractmethod
class Drink(ABC):
    def __init__(self, size):
        self.size = size
    @abstractmethod
    def prepare(self): ...

class Coffee(Drink):
    def prepare(self):
        print(f"Brewing {self.size} coffee ☕")
    
class Tea(Drink):
    def prepare(self):
        print(f"Steeping {self.size} tea 🍵")

class Juice(Drink):
    def prepare(self):
        print(f"Squeezing {self.size} juice 🧃")
    
class DrinkFactory:
    _types = {DrinkType.COFFEE: Coffee,
              DrinkType.TEA: Tea,
              DrinkType.JUICE: Juice,
              }
    @staticmethod
    def create(self, kind, size):
        if kind in DrinkFactory._types:
            return DrinkFactory._types[kind](size)
        else:
            raise ValueError(f"Unknown drink: {kind}")

orders = [
    (DrinkType.COFFEE, "large"),
    (DrinkType.TEA, "small"),
    (DrinkType.JUICE, "medium"),
    (DrinkType.COFFEE, "small"),
]

for kind, size in orders:
    drink = DrinkFactory.create(kind, size)
    drink.prepare()
