from helpers.colors import RESET, Color
from dataclasses import dataclass
@dataclass
class Pokemon:
    # name: str
    # type: str
    # level: int
    # attacks: list[str]
    def __init__(self,name:str,type:str,level:int,attacks:list[str]) -> None:
        self.name=name
        self.type=type
        self.level=level
        self.attacks=attacks
    def clone(self):
        return Pokemon(name=self.name,type=self.type,level=self.level,attacks=[*self.attacks])
    
    def display_info(self):
        print(f"""
              Nombre {self.name}
              Tipo: {self.type}
              Nivel: {self.level}
              Attacks: {', '.join(self.attacks)}
              """)
def main():
    pokemon_base=Pokemon("Charmander",'Fuego',1,['Llamarada','Arañazo'])
    print(pokemon_base)
    
    clone1=pokemon_base.clone()
    print(clone1)
    clone1.name="Charmaleon"
    clone1.level=16
    clone1.attacks.append("Lanzallamas")
    print(clone1)
    
    print(f"{Color.ORANGE.value}Charmander{RESET}")
    pokemon_base.display_info()
    
    print(f"{Color.RED.value}Charmaleon{RESET}")
    clone1.display_info()

main()