"""Menu principal do GameVault.

RESPONSÁVEL: Pessoa 3.
A main coordena a interação com o usuário e chama os métodos
das classes, sem implementar regras de negócio.
"""

import math  # usado para recusar valores como nan e inf

from biblioteca import Biblioteca
from jogos import Jogo, JogoDigital, JogoFisico
from registros import Anotacao, SessaoJogo


# ---------------------------------------------------------------
# Funções de leitura (pedem um valor e só aceitam entradas válidas)
# ---------------------------------------------------------------

def ler_inteiro(mensagem: str) -> int:
    """Lê uma entrada e aceita somente números inteiros."""
    while True:
        entrada = input(mensagem).strip()

        try:
            return int(entrada)  # converte o texto em número inteiro
        except ValueError:
            # Não era número: avisa e pergunta de novo
            print("Entrada inválida! Digite apenas números inteiros.")


def ler_float(mensagem: str) -> float:
    """Lê uma entrada numérica, aceitando vírgula ou ponto."""
    while True:
        # troca vírgula por ponto, para aceitar "2,5" e "2.5"
        entrada = input(mensagem).strip().replace(",", ".")

        try:
            numero = float(entrada)

            # recusa nan e inf, que o float aceita mas não fazem sentido aqui
            if math.isfinite(numero):
                return numero

            print("Digite um número válido e finito.")

        except ValueError:
            print("Entrada inválida! Digite apenas números.")


# ---------------------------------------------------------------
# Menu e função auxiliar
# ---------------------------------------------------------------

def exibir_menu() -> None:
    """Exibe as opções do sistema."""
    print("\n========== GAMEVAULT ==========")
    print("1. Cadastrar jogo")
    print("2. Listar jogos")
    print("3. Buscar jogo por título")
    print("4. Filtrar jogos por status")
    print("5. Alterar status de um jogo")
    print("6. Registrar sessão de jogo")
    print("7. Adicionar anotação")
    print("8. Ver detalhes de um jogo")
    print("9. Ver estatísticas da biblioteca")
    print("10. Remover jogo")
    print("11. Carregar dados de exemplo")
    print("0. Sair")
    print("===============================")


def localizar_jogo(biblioteca: Biblioteca) -> Jogo | None:
    """Localiza um jogo pelo título (devolve None se não achar)."""
    titulo = input("Digite o título do jogo: ").strip()

    if not titulo:
        print("O título não pode ficar vazio.")
        return None

    jogo = biblioteca.obter_jogo(titulo)

    if jogo is None:
        print("Jogo não encontrado.")

    return jogo


# ---------------------------------------------------------------
# Opções do menu
# ---------------------------------------------------------------

def cadastrar_jogo(biblioteca: Biblioteca) -> None:
    """Cadastra um jogo digital ou físico."""
    print("\n--- Cadastro de jogo ---")
    print("1. Digital")
    print("2. Físico")

    tipo = ler_inteiro("Escolha o tipo: ")

    if tipo not in (1, 2):
        print("Tipo inválido!")
        return

    # Dados comuns aos dois tipos de jogo
    titulo = input("Título: ").strip()
    plataforma = input("Plataforma: ").strip()
    genero = input("Gênero: ").strip()

    # .lower() aceita "Jogando", "JOGANDO" etc.
    status = input(
        "Status (pressione Enter para 'quero jogar'): "
    ).strip().lower()

    if not status:
        status = "quero jogar"

    try:
        if tipo == 1:
            # Dados exclusivos do jogo digital
            loja = input("Loja digital: ").strip()
            tamanho = ler_float("Tamanho do jogo em GB: ")

            jogo = JogoDigital(
                titulo, plataforma, genero, loja, tamanho, status
            )
        else:
            # Dado exclusivo do jogo físico
            estado = input("Estado da mídia: ").strip()

            jogo = JogoFisico(
                titulo, plataforma, genero, estado, status
            )

        biblioteca.adicionar_jogo(jogo)
        print("Jogo cadastrado com sucesso!")

    except ValueError as erro:
        # As classes lançam ValueError quando um dado é inválido
        print(f"Não foi possível cadastrar: {erro}")


def listar_jogos(biblioteca: Biblioteca) -> None:
    """Lista todos os jogos cadastrados."""
    jogos = biblioteca.listar()

    if not jogos:
        print("A biblioteca está vazia.")
        return

    print("\n--- Jogos cadastrados ---")

    for jogo in jogos:
        # exibir_info() muda conforme o tipo (digital ou físico)
        print(jogo.exibir_info())


def buscar_jogo(biblioteca: Biblioteca) -> None:
    """Busca jogos pelo título ou parte dele."""
    trecho = input("Digite o título ou parte dele: ").strip()

    if not trecho:
        print("Digite um título para realizar a busca.")
        return

    resultados = biblioteca.buscar_por_titulo(trecho)

    if not resultados:
        print("Nenhum jogo encontrado.")
        return

    for jogo in resultados:
        print(jogo.exibir_info())


def filtrar_jogos(biblioteca: Biblioteca) -> None:
    """Filtra jogos de acordo com o status."""
    print("\n--- Status disponíveis ---")

    # Mostra os status numerados (1, 2, 3...)
    for indice, status in enumerate(Jogo.STATUS_VALIDOS, start=1):
        print(f"{indice}. {status}")

    opcao = ler_inteiro("Escolha o status: ")

    if opcao < 1 or opcao > len(Jogo.STATUS_VALIDOS):
        print("Opção inválida!")
        return

    # O número escolhido vira o texto do status (posição - 1)
    status = Jogo.STATUS_VALIDOS[opcao - 1]
    resultados = biblioteca.filtrar_por_status(status)

    if not resultados:
        print("Nenhum jogo encontrado nesse status.")
        return

    for jogo in resultados:
        print(jogo.exibir_info())


def alterar_status(biblioteca: Biblioteca) -> None:
    """Altera o status de um jogo."""
    jogo = localizar_jogo(biblioteca)

    if jogo is None:
        return

    print("\n--- Status disponíveis ---")

    for indice, status in enumerate(Jogo.STATUS_VALIDOS, start=1):
        print(f"{indice}. {status}")

    opcao = ler_inteiro("Novo status: ")

    if opcao < 1 or opcao > len(Jogo.STATUS_VALIDOS):
        print("Opção inválida!")
        return

    # O setter da classe Jogo valida o novo status
    jogo.status = Jogo.STATUS_VALIDOS[opcao - 1]
    print("Status alterado com sucesso!")


def registrar_sessao(biblioteca: Biblioteca) -> None:
    """Registra uma sessão de jogo."""
    jogo = localizar_jogo(biblioteca)

    if jogo is None:
        return

    minutos = ler_inteiro("Duração da sessão em minutos: ")

    try:
        sessao = SessaoJogo(minutos)  # recusa minutos menores ou iguais a 0
        jogo.registrar_sessao(sessao)
        print("Sessão registrada com sucesso!")

    except ValueError as erro:
        print(f"Não foi possível registrar a sessão: {erro}")


def adicionar_anotacao(biblioteca: Biblioteca) -> None:
    """Adiciona uma anotação a um jogo."""
    jogo = localizar_jogo(biblioteca)

    if jogo is None:
        return

    texto = input("Digite sua anotação: ").strip()
    entrada_nota = input(
        "Nota de 0 a 10 (Enter para não informar): "
    ).strip()

    try:
        if entrada_nota:
            # Converte a nota digitada (aceita vírgula ou ponto)
            try:
                nota = float(entrada_nota.replace(",", "."))
            except ValueError:
                raise ValueError("a nota deve ser um número.")

            if not math.isfinite(nota):
                raise ValueError("a nota precisa ser um número finito.")
        else:
            nota = None  # a nota é opcional

        # A classe Anotacao confere se a nota está entre 0 e 10
        anotacao = Anotacao(texto, nota)
        jogo.adicionar_anotacao(anotacao)

        print("Anotação adicionada com sucesso!")

    except ValueError as erro:
        print(f"Não foi possível adicionar a anotação: {erro}")


def ver_detalhes(biblioteca: Biblioteca) -> None:
    """Exibe informações, anotações e sessões de um jogo."""
    jogo = localizar_jogo(biblioteca)

    if jogo is None:
        return

    print("\n--- Detalhes do jogo ---")
    print(jogo.exibir_info())

    print("\nAnotações:")

    if jogo.anotacoes:
        for anotacao in jogo.anotacoes:
            print(anotacao)  # usa o __str__ da Anotacao
    else:
        print("Nenhuma anotação registrada.")

    print("\nSessões:")

    if jogo.sessoes:
        for sessao in jogo.sessoes:
            print(sessao)  # usa o __str__ da SessaoJogo
    else:
        print("Nenhuma sessão registrada.")


def ver_estatisticas(biblioteca: Biblioteca) -> None:
    """Exibe as estatísticas da biblioteca."""
    print("\n--- Estatísticas ---")
    print(f"Total de jogos: {biblioteca.total_jogos()}")
    print(f"Horas jogadas: {biblioteca.horas_totais():.2f}")

    mais_jogado = biblioteca.jogo_mais_jogado()

    if mais_jogado is not None:
        print(f"Jogo mais jogado: {mais_jogado.titulo}")
        print(f"Tempo: {mais_jogado.total_minutos()} minutos")
    else:
        print("Ainda não existem sessões registradas.")

    media = biblioteca.nota_media_geral()

    if media is not None:
        print(f"Média geral das notas: {media:.2f}")
    else:
        print("Ainda não existem notas registradas.")

    print("\nQuantidade por status:")

    resumo = biblioteca.resumo_por_status()

    for status, quantidade in resumo.items():
        print(f"{status}: {quantidade}")


def remover_jogo(biblioteca: Biblioteca) -> None:
    """Remove um jogo pelo título."""
    titulo = input("Digite o título do jogo que deseja remover: ").strip()

    if not titulo:
        print("O título não pode ficar vazio.")
        return

    # remover_jogo devolve True se removeu e False se não achou
    if biblioteca.remover_jogo(titulo):
        print("Jogo removido com sucesso!")
    else:
        print("Jogo não encontrado.")


def carregar_dados_exemplo(biblioteca: Biblioteca) -> None:
    """Adiciona jogos e registros para demonstração."""
    # Cada item: (jogo, minutos jogados, texto da anotação, nota)
    exemplos = [
        (
            JogoDigital(
                "Minecraft", "PC", "Sandbox",
                "Microsoft Store", 2.5, "jogando"
            ),
            120, "Mundo novo iniciado!", 9
        ),
        (
            JogoFisico(
                "The Last of Us Part II", "PS4", "Ação",
                "Bom", "zerado"
            ),
            300, "História excelente!", 10
        ),
        (
            JogoDigital(
                "Stardew Valley", "PC", "Simulação",
                "Steam", 0.5
            ),
            None, None, None  # sem sessão e sem anotação
        )
    ]

    adicionados = 0
    existentes = 0

    for jogo, minutos, texto, nota in exemplos:
        # Confere se o jogo já está na biblioteca (mesmo título e plataforma)
        ja_existe = any(
            existente.titulo.casefold() == jogo.titulo.casefold()
            and existente.plataforma.casefold() == jogo.plataforma.casefold()
            for existente in biblioteca.listar()
        )

        if ja_existe:
            existentes += 1
            continue  # pula para o próximo exemplo

        try:
            # Prepara e valida os registros antes de inserir o jogo na biblioteca.
            # Assim, um erro na sessão ou anotação não deixa o jogo parcialmente cadastrado.
            if minutos is not None:
                sessao = SessaoJogo(minutos)
                jogo.registrar_sessao(sessao)

            if texto is not None:
                anotacao = Anotacao(texto, nota)
                jogo.adicionar_anotacao(anotacao)

            biblioteca.adicionar_jogo(jogo)
            adicionados += 1

        except ValueError as erro:
            print(f"Não foi possível adicionar {jogo.titulo}: {erro}")

    print("\nCarregamento finalizado!")
    print(f"Jogos adicionados: {adicionados}")
    print(f"Jogos que já existiam: {existentes}")


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------

def main() -> None:
    """Controla a execução do GameVault."""
    print("================================")
    print("       BEM-VINDO AO GAMEVAULT   ")
    print(" Sua biblioteca pessoal de jogos")
    print("================================")

    # Pede o nome do dono da biblioteca (não aceita vazio)
    nome = input("\nDigite seu nome: ").strip()

    while not nome:
        print("O nome não pode ficar vazio.")
        nome = input("Digite seu nome: ").strip()

    biblioteca = Biblioteca(nome)

    print(
        f"\nOlá, {biblioteca.nome_dono}! "
        "Vamos organizar seus jogos."
    )

    # Repete o menu até o usuário escolher 0 (sair)
    while True:
        exibir_menu()
        opcao = ler_inteiro("Escolha uma opção: ")

        if opcao == 0:
            print(
                f"\nAté mais, {biblioteca.nome_dono}! "
                "Obrigado por usar o GameVault."
            )
            break

        elif opcao == 1:
            cadastrar_jogo(biblioteca)

        elif opcao == 2:
            listar_jogos(biblioteca)

        elif opcao == 3:
            buscar_jogo(biblioteca)

        elif opcao == 4:
            filtrar_jogos(biblioteca)

        elif opcao == 5:
            alterar_status(biblioteca)

        elif opcao == 6:
            registrar_sessao(biblioteca)

        elif opcao == 7:
            adicionar_anotacao(biblioteca)

        elif opcao == 8:
            ver_detalhes(biblioteca)

        elif opcao == 9:
            ver_estatisticas(biblioteca)

        elif opcao == 10:
            remover_jogo(biblioteca)

        elif opcao == 11:
            carregar_dados_exemplo(biblioteca)

        else:
            print("Opção inválida! Escolha um número de 0 a 11.")


# Só executa o menu quando o arquivo é rodado diretamente
if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C ou fim da entrada: encerra sem mostrar erro técnico
        print("\nPrograma encerrado.")