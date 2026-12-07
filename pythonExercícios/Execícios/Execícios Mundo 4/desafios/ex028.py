from rich import print, inspect

class Termostato:
    def __init__(self, temperatura=24, ftemperatura = "24ºC"):
        self.__temperatura = temperatura
        self.ftemperatura = f"{temperatura}ºC"
        self.temperatura
        

    @property
    def temperatura(self):
        return self.__temperatura
    
    @temperatura.setter
    def temperatura(self, valor):
        if valor < 16 or valor > 30 or valor % 0.5 != 0:
            print("Temperatura inválida!")
        else:
            self.__temperatura = valor
            self.ftemperatura = f"{valor}ºC"
            




t = Termostato()
t.temperatura = 25.5
#print(t.temperatura)
#print(t.temperatura)
inspect(t, private=True, methods=True)