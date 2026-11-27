from abc import ABC, abstractmethod
from erropersonalizadoum import ErroValorFixo
class CalcularValor(ABC):
    def __init__(self, valorfixo):
        self._valorfixo = valorfixo

    @property
    def fixovalor(self):
        return self._valorfixo
    @fixovalor.setter
    def fixovalor(self, valor):
        if float(valor) != self._valorfixo:
            raise ErroValorFixo("O valor fixo não pode ser alterado!")

    @abstractmethod
    def calcula_valor(self):
        pass