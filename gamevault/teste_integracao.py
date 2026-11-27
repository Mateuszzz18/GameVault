"""Teste de integração do GameVault.

Roda com:  python teste_integracao.py
Ele só usa a "interface combinada" (nomes e assinaturas do README).
Quando as Pessoas 1 e 2 terminarem, deve imprimir "TUDO OK".
Se der erro, a mensagem indica qual parte do contrato quebrou.
"""
from jogos import JogoDigital, JogoFisico
from registros import Anotacao, SessaoJogo
from biblioteca import Biblioteca


def deve_falhar(funcao, excecao=ValueError):
    """Garante que a funcao lança a excecao esperada."""
    try:
        funcao()
    except excecao:
        return
    raise AssertionError("era esperado " + excecao.__name__)


def main():
    bib = Biblioteca("Equipe")
    zelda = JogoDigital("Zelda", "Switch", "Aventura", loja="eShop", tamanho_gb=16.0)
    fifa = JogoFisico("FIFA 24", "PS5", "Esporte", estado_midia="bom")
    bib.adicionar_jogo(zelda)
    bib.adicionar_jogo(fifa)
    assert bib.total_jogos() == 2

    # duplicado (mesmo título e plataforma) não pode entrar
    deve_falhar(lambda: bib.adicionar_jogo(
        JogoDigital("zelda", "switch", "Aventura", loja="eShop", tamanho_gb=1.0)))

    # composição: sessões e anotações dentro do jogo
    zelda.registrar_sessao(SessaoJogo(120))
    zelda.registrar_sessao(SessaoJogo(60))
    zelda.adicionar_anotacao(Anotacao("Mundo incrível", nota=10))
    zelda.adicionar_anotacao(Anotacao("Combate repetitivo", nota=8))
    assert zelda.total_minutos() == 180
    assert zelda.nota_media() == 9.0
    assert fifa.nota_media() is None

    # encapsulamento + validação
    zelda.status = "jogando"
    assert zelda.status == "jogando"
    deve_falhar(lambda: setattr(zelda, "status", "inexistente"))
    deve_falhar(lambda: setattr(zelda, "titulo", "   "))
    deve_falhar(lambda: SessaoJogo(0))
    deve_falhar(lambda: Anotacao("x", nota=11))

    # buscas e estatísticas
    assert bib.buscar_por_titulo("zel") == [zelda]
    assert bib.filtrar_por_status("jogando") == [zelda]
    assert bib.obter_jogo("fifa 24") is fifa
    assert bib.jogo_mais_jogado() is zelda
    assert bib.horas_totais() == 3.0
    assert bib.nota_media_geral() == 9.0
    resumo = bib.resumo_por_status()
    assert resumo["jogando"] == 1 and resumo["quero jogar"] == 1

    # polimorfismo: mesmo método, comportamentos diferentes
    textos = [j.exibir_info() for j in bib.listar()]
    assert "eShop" in textos[0] and "bom" in textos[1]

    # remoção
    assert bib.remover_jogo("FIFA 24") is True
    assert bib.remover_jogo("não existe") is False
    assert bib.total_jogos() == 1

    print("TUDO OK")


if __name__ == "__main__":
    main()
