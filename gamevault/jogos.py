"""Hierarquia de jogos do GameVault.

RESPONSÁVEL: Pessoa 1.
Classes: Jogo (superclasse), JogoDigital e JogoFisico (subclasses).

Não importe registros.py aqui: o Jogo apenas RECEBE objetos Anotacao e
SessaoJogo (composição) e usa seus atributos .nota e .minutos.
"""


class Jogo:
    """Superclasse: um jogo da biblioteca.

    Atributos privados (use _ ou __): _titulo, _plataforma, _genero,
    _status, _anotacoes (lista), _sessoes (lista).

    Propriedades com @property e @setter (o setter valida e lança ValueError):
      - titulo, plataforma, genero: não podem ser vazios ou só espaços.
      - status: precisa estar em STATUS_VALIDOS.
    Propriedades somente leitura (devolvem CÓPIA da lista): anotacoes, sessoes.
    """

    STATUS_VALIDOS = ("quero jogar", "jogando", "zerado", "abandonado")

    def __init__(self, titulo: str, plataforma: str, genero: str,
                 status: str = "quero jogar") -> None:
        """Dica: use os setters aqui dentro, para a validação valer já na criação."""
        raise NotImplementedError

    def adicionar_anotacao(self, anotacao) -> None:
        """Guarda uma Anotacao (objeto de registros.py) na lista do jogo."""
        raise NotImplementedError

    def registrar_sessao(self, sessao) -> None:
        """Guarda uma SessaoJogo (objeto de registros.py) na lista do jogo."""
        raise NotImplementedError

    def total_minutos(self) -> int:
        """Soma os minutos de todas as sessões (0 se não houver)."""
        raise NotImplementedError

    def nota_media(self):
        """Média das notas das anotações que têm nota. None se não houver nenhuma."""
        raise NotImplementedError

    def exibir_info(self) -> str:
        """Texto de uma linha com os dados do jogo.

        Formato: 'Titulo [Plataforma] - Genero - status'
        As subclasses SOBRESCREVEM este método (polimorfismo).
        """
        raise NotImplementedError


class JogoDigital(Jogo):
    """Jogo comprado em loja digital (Steam, eShop, PSN...).

    Atributos extras: _loja (str), _tamanho_gb (float), com @property (leitura).
    """

    def __init__(self, titulo: str, plataforma: str, genero: str,
                 loja: str, tamanho_gb: float, status: str = "quero jogar") -> None:
        """Obrigatório: chamar super().__init__(...)."""
        raise NotImplementedError

    def exibir_info(self) -> str:
        """Sobrescreve: usa super().exibir_info() e acrescenta ' | Digital (loja, X GB)'."""
        raise NotImplementedError


class JogoFisico(Jogo):
    """Jogo em mídia física (disco ou cartucho).

    Atributo extra: _estado_midia (str: 'novo', 'bom', 'riscado'...), com @property.
    """

    def __init__(self, titulo: str, plataforma: str, genero: str,
                 estado_midia: str, status: str = "quero jogar") -> None:
        """Obrigatório: chamar super().__init__(...)."""
        raise NotImplementedError

    def exibir_info(self) -> str:
        """Sobrescreve: usa super().exibir_info() e acrescenta ' | Físico (mídia: estado)'."""
        raise NotImplementedError
