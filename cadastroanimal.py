from cadastro import Cadastro
class CadastrarAnimal(Cadastro):
    def __init__(self, animais):
        self.animais = []

    def cadastrar(self):
        animal = input("Nome do animal: ").strip()
        if animal == "":
            print("ERRO: O nome do animal não pode ficar vazio.")
        else:
            self.animais.append(animal)
            print("Animal e tutor cadastrados com sucesso!")