from abc import ABC, abstractmethod

class Atendimento(ABC):
    def __init__(self, animal, profissional, data, horario):
        self.animal = animal
        self.profisional = profissional
        self.data = data
        self.horario = horario
        self.status = "agendada"
        self.procedimentos = []

    @abstractmethod
    def calcular_valor(self):
        pass

