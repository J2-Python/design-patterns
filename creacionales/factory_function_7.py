from typing import Literal
def generate_greeting(lang:Literal['es','en','fr']):
    def gretting(name:str):
        messages={
            'es':f"Hola {name}",
            'en':f"hello {name}",
            'fr':f"bonjour {name}"
        }
        return messages[lang]
    return gretting

def main():
    saludo=generate_greeting('fr')
    print(saludo("juan"))

main()