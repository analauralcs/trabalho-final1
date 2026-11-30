from cadastro import Cadastro
class CadastrarTutor(Cadastro):
    def __init__(self, tutores):
        self.tutores = []

    def cadastrar(self):
        tutor = input("Nome do tutor: ").strip()
        if tutor == "":
            print("ERRO: O nome do tutor não pode ficar vazio.")
        else:
            self.tutores.append(tutor)
            print("Tutor cadastrado com sucesso!")