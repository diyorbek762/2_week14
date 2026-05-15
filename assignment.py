class GridLog:
    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.entries = []
        return cls._instance
    
    def publish(self, text):
        self.entries.append(text)
        print(f"@ {text}")

from enum import Enum
from abc import ABC, abstractmethod
class PlantKind(Enum):
    GENERATOR = 1
    RESERVE = 2
    INSPECTOR = 3
class Policy(ABC):
    @abstractmethod
    def react(self, load): ...

class BoostIfHeavy(Policy):
    def __init__(self, limit):
        self.limit = limit
    def react(self, load):
        if load > self.limit:
            return "BOOST"
        return None
    
class CutIfLight(Policy):
    def __init__(self, limit):
        self.limit = limit
    def react(self, load):
        if load < self.limit:
            return "CUT"
        return None

class Hold(Policy):
    def react(self, load):
        return None

class Station(ABC):
    @abstractmethod
    def cope(self, load): ...

class Plant(Station):
    def __init__(self, name, policy:Policy):
        self.name = name
        self.policy = policy
    def cope(self, load):
        result = self.policy.react(load)
        if result == None:
            pass
        else:
            GridLog().publish(f"{self.name} {result} (load={load}MW)")
class Grid:
    _plants = []
    def attach(self, plant:Plant):
        Grid._plants.append(plant)
    def report(self, load):
        GridLog().publish(f"load={load}MW")
        for plant in Grid._plants:
            plant.cope(load)

def make_generator(name):
    return Plant(name, BoostIfHeavy(80))
        
def make_reserve(name):
    return Plant(name, CutIfLight(10))

def make_inspector(name):
    return Plant(name, Hold())

class PlantFactory:
    _builders = {
        PlantKind.GENERATOR: make_generator,
        PlantKind.RESERVE: make_reserve,
        PlantKind.INSPECTOR: make_inspector
    }
    @staticmethod
    def create(kind, name):
        if kind not in PlantFactory._builders:
            raise ValueError(f"Unknown plant: {kind}")
        return PlantFactory._builders[kind](name)
    
grid = Grid()
grid.attach(PlantFactory.create(PlantKind.GENERATOR, "Hydro-1"))
grid.attach(PlantFactory.create(PlantKind.RESERVE, "Solar-2"))
grid.attach(PlantFactory.create(PlantKind.INSPECTOR, "Wind-3"))

for load in [40, 95, 5, 70]:
    grid.report(load)

print(f"Total entries: {len(GridLog().entries)}")
