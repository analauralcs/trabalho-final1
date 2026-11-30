from atendimento import Atendimento
from consultaespecial import ConsultaEspecial
from emergencia import AtendimentoEmergencia
from atendimentorotina import AtendimentoRotina
from errotipoatendimento import ErroTipoAtendimento
from errolistavazia import ErroListaVazia
from erroatendimentofinalizado import ErroAtendimentoFinalizado

class Gerenciador:
    def __init__(self):
        self.lista_atendimentos = []

    def agendar_atendimento(self, animal, profissional, data, horario, tipo_atendimento):
        if tipo_atendimento.lower() == "especial":
            novo_atendimento = ConsultaEspecial(animal, profissional, data, horario)
        elif tipo_atendimento.lower() == "rotina":
            novo_atendimento = AtendimentoRotina(animal, profissional, data, horario)
        elif tipo_atendimento.lower() == "emergencia":
            novo_atendimento = AtendimentoEmergencia(animal, profissional, data, horario)
        else:
            raise ErroTipoAtendimento("tipo de atendimento não encontrado!")
        self.lista_atendimentos.append(novo_atendimento)
        print(f"Atendimento do tipo; {tipo_atendimento} agendado para o animalzinho {animal.nome}!")

    def registrar_procedimento(self, nome_procedimento, valor):
        if not self.lista_atendimentos:
            raise ErroListaVazia("Não há atendimentos agendados para registrar procedimentos.")
        else:
            ultimo_atendimento =self.lista_atendimentos[-1]
            if ultimo_atendimento.status in ["finalizado", "cancelado"]:
                raise ErroAtendimentoFinalizado("Não é possível registrar procedimentos em um atendiemento {ultimo_atendimento.status}")
            ultimo_atendimento.procedimentos.append({"nome:": nome_procedimento, "valor:": valor})
            print(f"Procedimento {nome_procedimento} registrado no atendimento do animal {ultimo_atendimento.animal}")
