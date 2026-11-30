"""Hierarquia de jogos do GameVault.

RESPONSÁVEL: Pessoa 1.
Classes: Jogo (superclasse), JogoDigital e JogoFisico (subclasses).

O Jogo recebe objetos Anotacao e SessaoJogo, sem importar registros.py.
Assim, mantém a composição sem criar dependência circular entre módulos.
"""


class Jogo:
    """Superclasse que representa um jogo cadastrado na biblioteca."""

    STATUS_VALIDOS = ("quero jogar", "jogando", "zerado", "abandonado")

    def __init__(
        self,
        titulo: str,
        plataforma: str,
        genero: str,
        status: str = "quero jogar",
    ) -> None:
        # Os setters realizam as validações dos atributos.
        self.titulo = titulo
        self.plataforma = plataforma
        self.genero = genero
        self.status = status

        # Composição: cada jogo mantém suas próprias anotações e sessões.
        self._anotacoes = []
        self._sessoes = []

    @property
    def titulo(self) -> str:
        return self._titulo

    @titulo.setter
    def titulo(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O título não pode ser vazio.")
        self._titulo = valor.strip()

    @property
    def plataforma(self) -> str:
        return self._plataforma

    @plataforma.setter
    def plataforma(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("A plataforma não pode ser vazia.")
        self._plataforma = valor.strip()

    @property
    def genero(self) -> str:
        return self._genero

    @genero.setter
    def genero(self, valor: str) -> None:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O gênero não pode ser vazio.")
        self._genero = valor.strip()

    @property
    def status(self) -> str:
        return self._status

    @status.setter
    def status(self, valor: str) -> None:
        if not isinstance(valor, str):
            raise ValueError(
                "Status inválido. Escolha: " + ", ".join(self.STATUS_VALIDOS)
            )

        status = valor.strip().casefold()

        if status not in self.STATUS_VALIDOS:
            raise ValueError(
                "Status inválido. Escolha: " + ", ".join(self.STATUS_VALIDOS)
            )

        self._status = status

    @property
    def anotacoes(self) -> list:
        """Retorna uma cópia da lista de anotações."""
        return list(self._anotacoes)

    @property
    def sessoes(self) -> list:
        """Retorna uma cópia da lista de sessões."""
        return list(self._sessoes)

    def adicionar_anotacao(self, anotacao) -> None:
        """Adiciona uma anotação ao jogo."""
        if not hasattr(anotacao, "nota"):
            raise TypeError("A anotação deve ser um objeto válido de Anotacao.")

        nota = anotacao.nota

        if nota is not None:
            if isinstance(nota, bool) or not isinstance(nota, (int, float)):
                raise ValueError("A nota deve ser um número entre 0 e 10.")

            if nota < 0 or nota > 10:
                raise ValueError("A nota deve estar entre 0 e 10.")

        self._anotacoes.append(anotacao)

    def registrar_sessao(self, sessao) -> None:
        """Adiciona uma sessão de jogo."""
        if not hasattr(sessao, "minutos"):
            raise TypeError("A sessão deve ser um objeto válido de SessaoJogo.")

        minutos = sessao.minutos

        if (
            isinstance(minutos, bool)
            or not isinstance(minutos, int)
            or minutos <= 0
        ):
            raise ValueError(
                "A duração da sessão deve ser um inteiro maior que 0."
            )

        self._sessoes.append(sessao)

    def total_minutos(self) -> int:
        """Soma os minutos de todas as sessões registradas."""
        return sum(sessao.minutos for sessao in self._sessoes)

    def nota_media(self):
        """Calcula a média das notas informadas nas anotações."""
        notas = [
            anotacao.nota
            for anotacao in self._anotacoes
            if anotacao.nota is not None
        ]

        if not notas:
            return None

        return sum(notas) / len(notas)

    def exibir_info(self) -> str:
        """Retorna os dados básicos do jogo."""
        return (
            f"{self.titulo} [{self.plataforma}] - "
            f"{self.genero} - {self.status}"
        )


class JogoDigital(Jogo):
    """Representa um jogo adquirido em uma loja digital."""

    def __init__(
        self,
        titulo: str,
        plataforma: str,
        genero: str,
        loja: str,
        tamanho_gb: float,
        status: str = "quero jogar",
    ) -> None:
        super().__init__(titulo, plataforma, genero, status)

        if not isinstance(loja, str) or not loja.strip():
            raise ValueError("A loja digital não pode ser vazia.")

        if (
            isinstance(tamanho_gb, bool)
            or not isinstance(tamanho_gb, (int, float))
        ):
            raise ValueError("O tamanho do jogo deve ser um número válido.")

        if (
            tamanho_gb < 0
            or tamanho_gb == float("inf")
            or tamanho_gb == float("-inf")
            or tamanho_gb != tamanho_gb
        ):
            raise ValueError(
                "O tamanho do jogo deve ser um número finito e não negativo."
            )

        self._loja = loja.strip()
        self._tamanho_gb = float(tamanho_gb)

    @property
    def loja(self) -> str:
        return self._loja

    @property
    def tamanho_gb(self) -> float:
        return self._tamanho_gb

    def exibir_info(self) -> str:
        """Sobrescreve o método para exibir os dados específicos do jogo digital."""
        return (
            f"{super().exibir_info()} | "
            f"Digital ({self.loja}, {self.tamanho_gb:g} GB)"
        )


class JogoFisico(Jogo):
    """Representa um jogo adquirido em mídia física."""

    def __init__(
        self,
        titulo: str,
        plataforma: str,
        genero: str,
        estado_midia: str,
        status: str = "quero jogar",
    ) -> None:
        super().__init__(titulo, plataforma, genero, status)

        if not isinstance(estado_midia, str) or not estado_midia.strip():
            raise ValueError("O estado da mídia não pode ser vazio.")

        self._estado_midia = estado_midia.strip()

    @property
    def estado_midia(self) -> str:
        return self._estado_midia

    def exibir_info(self) -> str:
        """Sobrescreve o método para exibir os dados específicos do jogo físico."""
        return (
            f"{super().exibir_info()} | "
            f"Físico (mídia: {self.estado_midia})"
        )