class Avaliacao:
    def __init__(self, nome, disciplina, nota=0):
        self.nome = nome
        self.disciplina = disciplina
        self._nota = nota # Atributo Protected # 
     
    # Criando Atributo Valiável
    @property
    def nota(self): #Getter
        return self._nota

    @nota.setter
    def nota(self, valor): #Setters
        if valor < 0 or valor > 10:
            print("Nota inválida!")
        else:
            self._nota = valor
            
    @nota.deleter
    def nota(self): #Deleters
        print("Deletando Atributo")
        del self._nota




        