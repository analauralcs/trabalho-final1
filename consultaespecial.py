from atendimento import Atendimento
class ConsultaEspecial(Atendimento):
    def __init__(self, nome_especialidade, taxa_especialidade, data, horario):
        super().__init__(data, horario)
        self.nome_especialidade = nome_especialidade
        self.taxa_especilidade = taxa_especialidade

    def calcula_valor(self, taxa_especialidade):
        valor_total = self._valor_base + self.taxa_espeacilidade
        for procedimento in self.procedimentos:
            valor_total += procedimento.valor
        return valor_total 