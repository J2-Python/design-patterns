from datetime import datetime
from typing import Literal
from helpers.colors import Color, RESET

#! Salida esperada
#! Colocar colores de log según el nivel
# * [INFO:2025-10-21:07] Aplicación iniciada correctamente.
# * [WARNING:2025-10-21:07] El uso de memoria está alto.
# * [ERROR:2025-10-21:07] Error de conexión a la base de datos.


def format_date(date: datetime) -> str:
    return date.strftime("%Y-%m-%d %H:%M:%S")


# now=datetime.now()
# print(now)
# print(format_date(now))


def generate_logger(level: Literal["info", "warning", "error"]):
    def internal_function(message: str):
        timestamp = format_date(datetime.now())
        prefix = {"info": "INFO", "warning": "WARNING", "error": "ERROR"}

        log_color = {
            "info": Color.GREEN.value,
            "warning": Color.ORANGE.value,
            "error": Color.RED.value,
        }
        return f"{log_color[level]}[{prefix[level]}: {timestamp}]{RESET} {message}"

    return internal_function


# console.log(`%c[${prefix[level]}: ${timestamp}] ${message}`,logColor[level]);
def main():
    info_logger=generate_logger('info')
    warning_logger=generate_logger('warning')
    error_logger=generate_logger('error')
    
    print(info_logger("Sistema iniciado"))
    print(warning_logger("Disco al 75%"))
    print(error_logger("Base de datos fuera de linea"))
    
main()
