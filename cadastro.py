from abc import ABC, abstractmethod
class Cadastro:
    def __init__(self):
        # self.animais = []
        # self.tutores = []
        pass

    
    @abstractmethod
    def cadastrar(self):
        pass
    # def cadastrar_animal_tutor(self):
    #     animal = input("Nome do animal: ").strip()
    #     tutor = input("Nome do tutor: ").strip()
        
    #     if animal == "":
    #         print("ERRO: O nome do animal não pode ficar vazio.")
        
    #     elif tutor == "":
    #         print("ERRO: O nome do tutor não pode ficar vazio.")
        
    #     else:
    #         self.animais.append(animal)
    #         self.tutores.append(tutor)
        
    #         print("Animal e tutor cadastrados com sucesso!")