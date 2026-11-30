"""Registros ligados a um jogo: anotações e sessões de jogo.

RESPONSÁVEL: Pessoa 2.
Relacionamento: cada Jogo CONTÉM (composição) listas de Anotacao e SessaoJogo.
"""
import datetime
import math


def _validar_data(data) -> datetime.date:
    """Retorna a data validada ou a data atual quando não informada."""
    if data is None:
        return datetime.date.today()

    # datetime é subclasse de date; normaliza para manter apenas dia/mês/ano
    if isinstance(data, datetime.datetime):
        return data.date()

    if not isinstance(data, datetime.date):
        raise ValueError("A data deve ser um objeto datetime.date válido.")

    return data


class Anotacao:
    """Anotação do jogador sobre um jogo, com nota opcional de 0 a 10."""

    def __init__(self, texto: str, nota=None, data=None) -> None:
        """Inicializa uma anotação validando texto, nota e data."""
        # Usa os setters para garantir que as regras de validação valham já na criação
        self.texto = texto
        self.nota = nota
        self._data = _validar_data(data)

    @property
    def texto(self) -> str:
        """Retorna o texto da anotação."""
        return self._texto

    @texto.setter
    def texto(self, valor: str) -> None:
        """Define o texto da anotação, recusando textos vazios."""
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O texto da anotação não pode ser vazio.")
        self._texto = valor.strip()

    @property
    def nota(self):
        """Retorna a nota da anotação (0 a 10) ou None se não informada."""
        return self._nota

    @nota.setter
    def nota(self, valor) -> None:
        """Define a nota da anotação, aceitando None ou número entre 0 e 10."""
        if valor is None:
            self._nota = None
            return

        # Em Python, bool herda de int; bloqueia True/False explicitamente
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise ValueError("A nota deve ser um número entre 0 e 10.")

        if not math.isfinite(valor) or valor < 0 or valor > 10:
            raise ValueError("A nota deve estar entre 0 e 10.")

        self._nota = valor

    @property
    def data(self) -> datetime.date:
        """Retorna a data de registro da anotação (somente leitura)."""
        return self._data

    def __str__(self) -> str:
        """Formata a anotação com data, nota opcional e texto."""
        data_formatada = self._data.strftime("%d/%m/%Y")
        if self._nota is None:
            return f"[{data_formatada}] {self._texto}"
        return f"[{data_formatada}] (nota {self._nota:g}) {self._texto}"


class SessaoJogo:
    """Uma sessão de jogo registrando quanto tempo foi jogado em um dia."""

    def __init__(self, minutos: int, data=None) -> None:
        """Inicializa uma sessão validando a duração em minutos e a data."""
        # Usa o setter para centralizar a validação de minutos positivos
        self.minutos = minutos
        self._data = _validar_data(data)

    @property
    def minutos(self) -> int:
        """Retorna a duração da sessão em minutos."""
        return self._minutos

    @minutos.setter
    def minutos(self, valor: int) -> None:
        """Define a duração da sessão, exigindo inteiro maior que zero."""
        if isinstance(valor, bool) or not isinstance(valor, int) or valor <= 0:
            raise ValueError("A duração da sessão deve ser um inteiro maior que 0.")
        self._minutos = valor

    @property
    def data(self) -> datetime.date:
        """Retorna a data em que a sessão foi registrada (somente leitura)."""
        return self._data

    def __str__(self) -> str:
        """Formata a sessão exibindo data e minutos jogados."""
        data_formatada = self._data.strftime("%d/%m/%Y")
        return f"[{data_formatada}] {self._minutos} min"
