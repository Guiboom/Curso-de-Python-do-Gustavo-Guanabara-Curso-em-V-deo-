from rich import print, inspect


class Diario:
    def __init__(self, senha=""):
        self.__senha = senha
        self.__segredos = [] 

    def ler(self, senha):
        if self.__senha == senha:
            print(self.__segredos)
        else:
            print("Senha incorreta")

    def escrever(self, texto):
        if isinstance(texto, str) and len(texto) > 0:
            self.__segredos.append(texto.strip())
            
    @property
    def senha(self):
        return "Ninguem tem acesso a senha"



        
        


d= Diario("SenhaMinha")

d.escrever("Você é o cara") 
d.escrever("Você é legal")
d.escrever("Você é o melhor")
d.ler("SenhaMinha")
d.ler("SenhaMinha2")
#inspect(d)