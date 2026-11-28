"""Registros ligados a um jogo: anotações e sessões de jogo.

RESPONSÁVEL: Pessoa 2.
"""
import datetime


class Anotacao:
    """Anotação do jogador sobre um jogo.

    Atributos privados: _texto, _nota, _data.
    @property/@setter:
      - texto: não pode ser vazio (ValueError).
      - nota: None ou número de 0 a 10 (ValueError fora disso).
    @property (somente leitura): data.
    Se data não for informada, usar datetime.date.today().
    """

    def __init__(self, texto: str, nota=None, data=None) -> None:
        raise NotImplementedError

    def __str__(self) -> str:
        """Ex.: '[15/11/2026] (nota 9) Mundo incrível'."""
        raise NotImplementedError


class SessaoJogo:
    """Uma sessão de jogo (quanto tempo se jogou em um dia).

    Atributos privados: _minutos, _data.
    @property/@setter: minutos (precisa ser maior que 0, senão ValueError).
    @property (somente leitura): data (padrão: datetime.date.today()).
    """

    def __init__(self, minutos: int, data=None) -> None:
        raise NotImplementedError

    def __str__(self) -> str:
        """Ex.: '[15/11/2026] 120 min'."""
        raise NotImplementedError
