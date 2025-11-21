from abc import ABC, abstractmethod
from helpers.colors import RESET, Color


class Hamburger(ABC):
    @abstractmethod
    def prepare(self):
        pass

class Drink(ABC):
    @abstractmethod
    def pour(self):
        pass

#chicken hamburger
class ChickenBurger(Hamburger):
    def prepare(self):
        print(f"Preparando hamburguesa de {Color.ORANGE.value} pollo {RESET}")

#beef hamburger
class BeefBurger(Hamburger):
    def prepare(self):
        print(f"Preparando hamburguesa de {Color.RED.value} RES {RESET}")

#water
class Water(Drink):
    def pour(self):
        print(f"Sirviendo {Color.BLUE.value} Agua {RESET}")
#soda
class Soda(Drink):
    def pour(self):
        print(f"Sirviendo {Color.CYAN.value} Soda {RESET}")
        
class RestaurantFactory(ABC):
    @abstractmethod
    def create_hamburger(self)->Hamburger:
        pass
    @abstractmethod
    def create_drink(self)->Drink:
        pass

class FastFoodFactory(RestaurantFactory):
    def create_hamburger(self) -> Hamburger:
        return BeefBurger()
    def create_drink(self) -> Drink:
        return Soda()
    
class HealthyFoodFactory(RestaurantFactory):
    def create_hamburger(self) -> Hamburger:
        return ChickenBurger()
    def create_drink(self) -> Drink:
        return Water()


def main(factory:RestaurantFactory):
    hamburger=factory.create_hamburger()
    drink=factory.create_drink()
    hamburger.prepare()
    drink.pour()
    
print(f"{Color.RED.value}Menu comida rapida: {RESET}")
print(main(FastFoodFactory()))
print(f"\n")
print(f"{Color.GREEN.value}Menu comida saludable: {RESET}")
print(main(HealthyFoodFactory()))