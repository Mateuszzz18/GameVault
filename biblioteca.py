"""Biblioteca de jogos: guarda os Jogos e calcula estatísticas.

RESPONSÁVEL: Pessoa 2.
Relacionamento: a Biblioteca AGREGA vários objetos Jogo (lista _jogos).
"""
from jogos import Jogo


class Biblioteca:
    """Coleção de jogos de um dono.

    Atributos privados: _nome_dono (str), _jogos (lista de Jogo).
    @property (somente leitura): nome_dono.

    Buscas por texto ignoram maiúsculas/minúsculas.
    """

    def __init__(self, nome_dono: str) -> None:
        raise NotImplementedError

    def adicionar_jogo(self, jogo: Jogo) -> None:
        """Lança ValueError se já existir jogo com o mesmo título E plataforma
        (comparação sem diferenciar maiúsculas/minúsculas)."""
        raise NotImplementedError

    def remover_jogo(self, titulo: str) -> bool:
        """Remove o primeiro jogo com esse título exato (sem diferenciar
        maiúsculas). Devolve True se removeu, False se não achou."""
        raise NotImplementedError

    def obter_jogo(self, titulo: str):
        """Devolve o primeiro Jogo com esse título exato, ou None."""
        raise NotImplementedError

    def buscar_por_titulo(self, trecho: str) -> list:
        """Jogos cujo título CONTÉM o trecho."""
        raise NotImplementedError

    def filtrar_por_status(self, status: str) -> list:
        """Jogos com exatamente esse status."""
        raise NotImplementedError

    def listar(self) -> list:
        """Cópia da lista de jogos, na ordem de cadastro."""
        raise NotImplementedError

    def total_jogos(self) -> int:
        raise NotImplementedError

    def horas_totais(self) -> float:
        """Soma dos minutos de todos os jogos, convertida para horas."""
        raise NotImplementedError

    def jogo_mais_jogado(self):
        """Jogo com mais minutos jogados, ou None se ninguém tem sessões."""
        raise NotImplementedError

    def nota_media_geral(self):
        """Média das notas médias dos jogos que têm nota. None se não houver."""
        raise NotImplementedError

    def resumo_por_status(self) -> dict:
        """Ex.: {'quero jogar': 3, 'jogando': 1, 'zerado': 2, 'abandonado': 0}.
        Todos os status de Jogo.STATUS_VALIDOS devem aparecer como chave."""
        raise NotImplementedError
