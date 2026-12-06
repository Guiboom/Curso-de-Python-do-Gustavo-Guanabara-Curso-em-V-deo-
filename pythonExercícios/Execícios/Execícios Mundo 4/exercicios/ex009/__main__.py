from ex009 import Avaliacao
from rich import print, inspect

def main():
    av1 = Avaliacao("Pedro", "Matemática", 9.5)
    av1.set_nota = 2
    inspect(av1, private=True)
    print(f"{av1.nome} Tirou {av1.get_nota()} na {av1.disciplina}")

    
if __name__ == "__main__":
    main()
