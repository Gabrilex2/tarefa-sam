from datetime import date
from contato import Contato

class Evento:
    _total_eventos = 0

    def __init__(self, descricao, data_inicio, data_fim, contato):
        if not isinstance(data_inicio, date) or not isinstance(data_fim, date):
            raise ValueError("As datas devem ser datetime.date")

        if not isinstance(contato, Contato):
            raise ValueError("Contato inválido")

        self._descricao = descricao
        self._data_inicio = data_inicio
        self._data_fim = data_fim
        self._contato = contato

        Evento._total_eventos += 1

    def get_informacoes(self):
        return (
            f"Descrição: {self._descricao}\n"
            f"Início: {self._data_inicio.strftime('%d/%m/%Y')}\n"
            f"Fim: {self._data_fim.strftime('%d/%m/%Y')}\n"
            f"Contato: {self._contato.nome}"
        )

    @staticmethod
    def get_total_eventos():
        return Evento._total_eventos