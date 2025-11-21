#  ! Patrón Builder:
#  Es un patrón de diseño creacional que nos permite construir objetos complejos
#  paso a paso.

#  El patrón nos permite producir distintos tipos y representaciones
#  de un objeto empleando el mismo código de construcción.

#  Es útil cuando necesitamos construir un objeto complejo con muchas partes
#  y queremos que el proceso de construcción sea independiente de las partes
#  que lo componen.

#  https://refactoring.guru/es/design-patterns/builder
from typing import Optional

from ..helpers.colors import RESET, Color




class Computer:
    cpu:str='cpu - not defined'
    ram:str='ram - not defined'
    storage:str='storage - not defined'
    gpu:Optional[str|None]=None
    
    
    def displayConfiguration(self):
        message=f"""
        Confirguracion de la computadora:
        CPU: {self.cpu}
        RAM: {self.ram}
        Almacenamiento: {self.storage}
        GPU: {self.gpu or "N/A"}
        """
        print(message)

class ComputerBuilder:
    _computer:Computer
    def __init__(self):
        self._computer=Computer()
    
    def setCPU(self,cpu:str):
        self._computer.cpu=cpu
        return self
    
    def setRAM(self,ram:str):
        self._computer.ram=ram
        return self
    
    def setStorage(self,storage:str):
        self._computer.storage=storage
        return self
    
    def setGPU(self,gpu:str):
        self._computer.gpu=gpu
        return self
    
    def build(self)-> Computer:
        return self._computer
        
    
def main():
    #build() retorna una propiedad de tipo Computer, coincide con la firma de my_pc
    basic_pc:Computer=ComputerBuilder().setCPU("Intel Core 2 Duo").setRAM("4GB").setStorage('256GB').build()
    print(f"{Color.BLUE.value}Computadora basica{RESET}")
    print(basic_pc.displayConfiguration())
    
    
    #build() retorna una propiedad de tipo Computer, coincide con la firma de my_pc
    gaming_pc:Computer=ComputerBuilder().setCPU("Intel i9").setRAM("64GB").setStorage('1TB M2').setGPU("Nvidia RTX 5090").build()
    print(f"{Color.CYAN.value}Computadora gamer{RESET}")
    print(gaming_pc.displayConfiguration())
    
    
    
main()        