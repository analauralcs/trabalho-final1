from atendimento import Atendimento

class AtendimentoRotina(Atendimento):
    def __init__(self, data, horario):
        super().__init__(data, horario)
        self._valor_base = 100.0
        # self.animais = []
        # self.profissionais = []


    def calcular_valor(self):
        valor_total = self._valor_base
        for procedimento in self.procedimentos:
            valor_total += procedimento.valor
        return valor_total

    