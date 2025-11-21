class DataBaseConnection:
    _instance = None
    _allow_init = False  # bandera para controlar el uso del constructor
    _connected=False

    def __init__(self):
        if not self._allow_init:
            raise RuntimeError("Usa DataBaseConnection.get_instance() para obtener la instancia")


    #!Aquie se evalua si se retorna la misma instancia o una nueva
    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._allow_init = True       # permitir construir
            cls._instance = cls()        # llamar al constructor
            #cls._instance = DataBaseConnection()
            cls._allow_init = False      # volver a bloquear
            #cls._connected=True
            print("Engine de DB Creado")
        return cls._instance

    def connect(self):
        if self._connected:
            print("Ya existe una conexion existente")
            return
        self._connected=True
        print("Nueva Conexion a base de datos")
    
    def disconnect(self):
        if self._connected:
            self._connected=False
            print("Desconectados de base de datos")
            return
        print("No hay conexion activa")
        

def main():
    db1=DataBaseConnection.get_instance()
    db1.connect()
    db2=DataBaseConnection.get_instance()
    db2.connect()
    print(db1==db2)
    db1.disconnect()
    db2.disconnect()
    db2.connect()

main()