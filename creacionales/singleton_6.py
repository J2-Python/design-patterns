class DragonBalls:
    _instance = None
    _allow_init = False  # bandera para controlar el uso del constructor

    def __init__(self):
        if not self._allow_init:
            raise RuntimeError("Usa DragonBalls.get_instance() para obtener la instancia")

        self._balls_collected = 0

    #!Aquie se evalua si se retorna la misma instancia o una nueva
    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._allow_init = True       # permitir construir
            cls._instance = cls()        # llamar al constructor
            cls._allow_init = False      # volver a bloquear
            print("Las pelotas del Dragón han sido creadas!")
        return cls._instance

    def collect_ball(self):
        if self._balls_collected < 7:
            self._balls_collected += 1
            print(f"Pelota recolectada. Total de esferas: {self._balls_collected}")
        else:
            print("Ya se han recolectado las 7 esferas del Dragón! Invoca a Shenlong")

    def summon_shenlong(self):
        if self._balls_collected == 7:
            print("Shenlong ha sido invocado, pide tu deseo!")
            self._balls_collected = 0
        else:
            print(f"Aún faltan {7 - self._balls_collected} pelotas para invocar a Shenlong")

def main():
    goku_dragon_balls=DragonBalls.get_instance()
    goku_dragon_balls.collect_ball()
    goku_dragon_balls.collect_ball()
    goku_dragon_balls.collect_ball()
    goku_dragon_balls.summon_shenlong()
    vegeta_dragon_balls=DragonBalls.get_instance()
    vegeta_dragon_balls.collect_ball()
    vegeta_dragon_balls.summon_shenlong()
    goku_dragon_balls.collect_ball()
    goku_dragon_balls.collect_ball()
    goku_dragon_balls.collect_ball()
    vegeta_dragon_balls.summon_shenlong()
    goku_dragon_balls.summon_shenlong()

main()