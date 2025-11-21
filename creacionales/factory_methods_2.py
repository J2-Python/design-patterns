from abc import ABC,abstractmethod
from typing import Protocol

from helpers.colors import RESET, Color

#! Equivalente a una interface
class Hamburger(ABC):
    @abstractmethod
    def prepare(self):
        pass

class ChickenHamburger(Hamburger):
    def prepare(self):
        print(f"Preparando hamburguesas de {Color.BLUE.value}pollo {RESET}")
    


class BeefHamburger(Hamburger):
    def prepare(self):
        print(f"Preparando hamburguesas de {Color.RED.value}carne{RESET}")

class BeenHamburger(Hamburger):
    def prepare(self):
        print(f"Preparando hamburguesas de {Color.BROWN.value}frijoles{RESET}")

class Restaurant(ABC):
    @abstractmethod
    def create_hamburger(self)->Hamburger:
        pass
    def order_hamburger(self):
        hamburger=self.create_hamburger()
        hamburger.prepare()
    
class ChickenRestaurant(Restaurant):
    #! Sobreescribimos el metodo create_hamburger()
    def create_hamburger(self) -> Hamburger:
        return ChickenHamburger()

class BeefRestaurant(Restaurant):
    def create_hamburger(self) -> Hamburger:
        return BeefHamburger()

class BeenRestaurant(Restaurant):
    def create_hamburger(self) -> Hamburger:
        return BeenHamburger()

def main():
    restaurant:Restaurant
    burguer_type=input("Que tipo de hamburguesa desea: chicken/beef/been: ")
    match(burguer_type):
        case("chicken"):
            restaurant=ChickenRestaurant()
        case("beef"):
            restaurant=BeefRestaurant()
        case("been"):
            restaurant=BeenRestaurant()
        case _:
            raise ValueError(f"Ingrediente desconocido {burguer_type}")
    
    restaurant.order_hamburger()
        

main()