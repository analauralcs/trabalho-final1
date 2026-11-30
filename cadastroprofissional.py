from cadastro import Cadastro
class CadastrarProfissional(Cadastro):
    def __init__(self, profissionais):
        self.profissionais = []

    def cadastrar(self):
        profissional = input("Nome do Profissional: ").strip()
        if profissional == "":
            print("Erro! O nome do profissional não pode estar vazio.")
        else:
            self.profissionais.append(profissional)
            print("Profissional cadastrado com sucesso!")