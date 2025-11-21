from typing import Optional
from helpers.colors import RESET, Color
from dataclasses import dataclass, replace
from abc import ABC

class PlayerProps(ABC):
    name:str
    score:int
    level:int

#1. Clase inmutable
class Player:
    _name:str
    _score:int
    _level:int
    
    def __init__(self,**kwargs):
        self._name= kwargs.get('name',"")
        self._score= kwargs.get('score',0)
        self._level= kwargs.get('level',0)
        
    def copy_with(self,**kwargs):
        name = kwargs.get('name',self._name)
        score = kwargs.get('score',self._score)
        level = kwargs.get('level',self._level)
        return Player(name=name,score=score,level=level)
    
    def display_state(self):
        print(f"Jugador: {Color.GREEN.value}{self._name}{RESET}")
        print(f"Score: {Color.YELLOW.value}{self._score}{RESET}")
        print(f"Level: {Color.BLUE.value}{self._level}{RESET}")
        
    
    @property
    def name(self):
        return self._name
    
    @property
    def score(self):
        return self._score
    
    @property
    def level(self):
        return self._level

def main():
    player=Player(name="Jota",score=1,level=5)
    print(f"Estado Inicial")
    player.display_state()
    
    #Subir Nivel
    player=player.copy_with(level=6)
    print(f"Despues de subir nivel")
    player.display_state()
    
    #Cambiar de Nombre y score
    player=player.copy_with(name="Panchito",score=3)
    player.display_state()
    

main()