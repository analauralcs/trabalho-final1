from atendimento import Atendimento
class ConsultaEspecial(Atendimento):
    def __init__(self, animal, profissional, nome_especialidade, taxa_especialidade, data, horario):
        super().__init__(self, animal, profissional, data, horario)
        self.nome_especialidade = nome_especialidade
        self.taxa_especilidade = taxa_especialidade

    def calcula_valor(self):
        valor_total = self._valor_base + self.taxa_especilidade
        for procedimento in self.procedimentos:
            valor_total += procedimento.valor
        return valor_total 