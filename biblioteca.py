"""Biblioteca de jogos: guarda os Jogos e calcula estatísticas.

RESPONSÁVEL: Pessoa 2.
Relacionamento: a Biblioteca AGREGA vários objetos Jogo (lista _jogos).
"""
from jogos import Jogo


class Biblioteca:
    """Coleção de jogos de um dono, com buscas, filtros e estatísticas."""

    def __init__(self, nome_dono: str) -> None:
        """Inicializa a biblioteca validando o nome do dono e criando a lista de jogos."""
        if not isinstance(nome_dono, str) or not nome_dono.strip():
            raise ValueError("O nome do dono da biblioteca não pode ser vazio.")
        self._nome_dono = nome_dono.strip()
        # Agregação: a biblioteca guarda referências para objetos Jogo criados externamente
        self._jogos: list[Jogo] = []

    @property
    def nome_dono(self) -> str:
        """Retorna o nome do dono da biblioteca (somente leitura)."""
        return self._nome_dono

    def adicionar_jogo(self, jogo: Jogo) -> None:
        """Adiciona um jogo à biblioteca, recusando duplicata de título e plataforma."""
        if not isinstance(jogo, Jogo):
            raise TypeError("Apenas objetos do tipo Jogo podem ser adicionados.")

        titulo_novo = jogo.titulo.strip().casefold()
        plataforma_nova = jogo.plataforma.strip().casefold()

        # Permite o mesmo jogo em plataformas diferentes, mas impede duplicata exata
        for existente in self._jogos:
            if (
                existente.titulo.strip().casefold() == titulo_novo
                and existente.plataforma.strip().casefold() == plataforma_nova
            ):
                raise ValueError(
                    f"O jogo '{jogo.titulo}' para '{jogo.plataforma}' já está na biblioteca."
                )

        self._jogos.append(jogo)

    def remover_jogo(self, titulo: str) -> bool:
        """Remove o primeiro jogo com o título exato (ignora maiúsculas) e indica sucesso."""
        if not isinstance(titulo, str) or not titulo.strip():
            return False

        alvo = titulo.strip().casefold()
        for indice, jogo in enumerate(self._jogos):
            if jogo.titulo.strip().casefold() == alvo:
                self._jogos.pop(indice)
                return True

        return False

    def obter_jogo(self, titulo: str):
        """Retorna o primeiro jogo com o título exato (ignora maiúsculas), ou None."""
        if not isinstance(titulo, str) or not titulo.strip():
            return None

        alvo = titulo.strip().casefold()
        for jogo in self._jogos:
            if jogo.titulo.strip().casefold() == alvo:
                return jogo

        return None

    def buscar_por_titulo(self, trecho: str) -> list:
        """Retorna os jogos cujo título contém o trecho informado (ignora maiúsculas)."""
        if not isinstance(trecho, str) or not trecho.strip():
            return []

        termo = trecho.strip().casefold()
        return [jogo for jogo in self._jogos if termo in jogo.titulo.casefold()]

    def filtrar_por_status(self, status: str) -> list:
        """Retorna os jogos que estão exatamente no status informado."""
        if not isinstance(status, str) or not status.strip():
            return []

        alvo = status.strip().casefold()
        return [
            jogo for jogo in self._jogos
            if jogo.status.strip().casefold() == alvo
        ]

    def listar(self) -> list:
        """Retorna uma cópia da lista de jogos na ordem de cadastro."""
        # Devolve cópia para proteger o encapsulamento da lista interna _jogos
        return list(self._jogos)

    def total_jogos(self) -> int:
        """Retorna a quantidade total de jogos cadastrados na biblioteca."""
        return len(self._jogos)

    def horas_totais(self) -> float:
        """Soma os minutos jogados em todos os jogos e converte o total para horas."""
        total_minutos = sum(jogo.total_minutos() for jogo in self._jogos)
        return total_minutos / 60.0

    def jogo_mais_jogado(self):
        """Retorna o jogo com mais minutos jogados, ou None se ninguém tiver sessões."""
        # Ignora jogos sem tempo jogado para devolver None quando não há sessões
        jogos_com_tempo = [
            jogo for jogo in self._jogos if jogo.total_minutos() > 0
        ]
        if not jogos_com_tempo:
            return None

        return max(jogos_com_tempo, key=lambda jogo: jogo.total_minutos())

    def nota_media_geral(self):
        """Calcula a média das notas médias dos jogos avaliados, ou None se não houver."""
        medias = [
            media for jogo in self._jogos
            if (media := jogo.nota_media()) is not None
        ]
        if not medias:
            return None

        return sum(medias) / len(medias)

    def resumo_por_status(self) -> dict:
        """Retorna um dicionário com a contagem de jogos para cada status válido."""
        # Garante que todos os status definidos em Jogo.STATUS_VALIDOS apareçam como chave
        resumo = {status: 0 for status in Jogo.STATUS_VALIDOS}
        for jogo in self._jogos:
            if jogo.status in resumo:
                resumo[jogo.status] += 1

        return resumo
