class Avaliacao:
    def __init__(self, nome, disciplina, nota=0):
        self.nome = nome
        self.disciplina = disciplina
        self._nota = nota # Atributo Protected # 
        
    #Métodos Acessores
    def get_nota(self): #Metodo Getters
        return self._nota

    def set_nota(self, valor): #Metodo Setters
        if valor < 0 or valor > 10:
            print("Nota inválida!")
        else:
            self._nota = valor


        