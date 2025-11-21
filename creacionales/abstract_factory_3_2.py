from abc import ABC, abstractmethod
from helpers.colors import RESET, Color


#! 1. Interfaces para la implementacion de las clases de productos
class Vehicle(ABC):
    @abstractmethod
    def assemble(self):
        pass
    
class Engine(ABC):
    @abstractmethod
    def start(self):
        pass


#! 2. Implementacion de las clases de producto

#ElectriCar
class ElectricCar(Vehicle):
    
    def assemble(self):
        print(f"Ensamblando auto electrico")

#GasCar
class GasCar(Vehicle):
    def assemble(self):
        print(f"Ensamblando auto de combustion")
#ElectricEngine
class ElectricEngine(Engine):
    def start(self):
        print(f"Encendiendo motor electrico")

#GasEngine
class GasEngine(Engine):
    def start(self):
        print(f"Encendiendo motor a combustion")
        
#WaterCar
class WaterCar(Vehicle):
    def assemble(self):
        print(f"Ensamblando auto a agua")

#WaterEngine
class WaterEngine(Engine):
    def start(self):
        print(f"Encendiendo motor a agua")
        
#! 3. Implementacion de la clase para la fabrica abstracta
class VehicleFactory(ABC):
    @abstractmethod
    def create_vehicle(self)->Vehicle:
        pass
    
    @abstractmethod
    def create_engine(self)->Engine:
        pass
#! 4. IMplementacion de las clases de fabricas especificas que heredaran de la fabrica abstracta
class ElectricVehicleFactory(VehicleFactory):
    def create_vehicle(self) -> Vehicle:
        return ElectricCar()
    def create_engine(self) -> Engine:
        return ElectricEngine()

class GasVehicleFactory(VehicleFactory):
    def create_vehicle(self) -> Vehicle:
        return GasCar()
    def create_engine(self) -> Engine:
        return GasEngine()
class WaterVehicleFactory(VehicleFactory):
    def create_vehicle(self) -> Vehicle:
        return WaterCar()
    def create_engine(self) -> Engine:
        return WaterEngine()
    
def main(factory:VehicleFactory):
    vehicle=factory.create_vehicle()
    engine=factory.create_engine()
    vehicle.assemble()
    engine.start()

print(f"{Color.GREEN.value}Automoviles electricos{RESET}")
main(ElectricVehicleFactory())

print(f"{Color.RED.value}Automoviles a combustion{RESET}")
main(GasVehicleFactory())

print(f"{Color.BLUE.value}Automoviles a Agua{RESET}")
main(WaterVehicleFactory())