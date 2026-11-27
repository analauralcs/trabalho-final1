from atendimento import Atendimento

class AtendimentoEmergencia(Atendimento):
    def __init__(self, animal, profissional, data, horario):
        super().__init__(animal, profissional, data, horario)
        self._taxa_emergencia = 200.0

    def calcular_valor(self):
        valor_total = self._taxa_emergencia
        for procedimento in self.procedimentos:
            valor_total += procedimento.valor
        return valor_total
        