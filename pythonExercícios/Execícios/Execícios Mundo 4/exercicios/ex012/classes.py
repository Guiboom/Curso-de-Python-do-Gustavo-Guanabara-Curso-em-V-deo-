from abc import ABC, abstractmethod


class Animal(ABC):
    def __init__(self, nome:str = ""):
        self.nome = nome

    def emitir_som(self):
        print(f"{self.nome} é {self.__class__.__name__} e está emitindo um som")


class Pato(Animal):
    def emitir_som(self):
        print(f"{self.nome} é {self.__class__.__name__} e está grasnando")


class Cachorro(Animal):
    def emitir_som(self):
        print(f"{self.nome} é {self.__class__.__name__} e está latindo")
        
class Pitbull(Cachorro):
    def emitir_som(self):
        print(f"{self.nome} é {self.__class__.__name__} e está latindo")
        
class Spitz(Cachorro):
    def emitir_som(self):
        print(f"{self.nome} é {self.__class__.__name__} e está latindo")
        


class Gato(Animal):
    def emitir_som(self):
        print(f"{self.nome} é {self.__class__.__name__} e está miando")

class Galinha(Animal):
    #def emitir_som(self):
    #    print(f"{self.nome} é {self.__class__.__name__} e está cacarejar")
    pass

fiz até 26:30