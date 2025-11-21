from dataclasses import dataclass
@dataclass
class Document:
    title:str
    _content:str
    author:str
    
    def __init__(self,title:str,content:str,author:str):
        self.title=title
        self._content=content
        self.author=author
    
    def display_info(self):
        print(f""" 
              Title: {self.title}
              Content: {self._content}
              Author: {self.author}
              """)
        
    def clone(self):
        return Document(self.title,self._content,self.author)
    
    #! En lugar de __repr__ usamos @dataclass
    # def __repr__(self):
    #     return (
    #         f"Document(title={self.title!r}, content={self._content!r}, author={self.author!r})"
    #     )
    
    
def main():
    documento1=Document(title="Cotizacion",content="500 USD",author="Jota Collantes")
    print(documento1)
    documento1.display_info()
    
    #!Clonamos el objeto gracias al patron Prototype
    documento2=documento1.clone()
    documento2.title="Nueva cotizacion"
    print(documento2)
    documento2.display_info()
    
    documento1.display_info()

main()
    
