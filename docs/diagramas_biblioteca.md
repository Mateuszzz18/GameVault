# Diagramas UML — Registros e Biblioteca (Pessoa 2)

Este documento reúne os dois diagramas UML sob responsabilidade da **Pessoa 2** (`registros.py` e `biblioteca.py`), prontos para inclusão no PDF final da entrega e com o código-fonte editável (Mermaid e PlantUML).

Arquivos de imagem gerados nesta pasta (alta resolução, prontos para o PDF):
- `diagrama_sequencia.png` (e versão vetorial `diagrama_sequencia.svg`)
- `diagrama_atividades.png` (e versão vetorial `diagrama_atividades.svg`)

---

## 1. Diagrama de Sequência — Registrar Sessão de Jogo

Ilustra a troca de mensagens entre `Jogador`, `:Menu` (`main.py`), `:Biblioteca` (`biblioteca.py`), `jogo :Jogo` (`jogos.py`) e `sessao :SessaoJogo` (`registros.py`), contemplando o fluxo principal de sucesso e os fluxos alternativos (`jogo is None` e `ValueError` quando `minutos <= 0`).

![Diagrama de Sequência — Registrar Sessão de Jogo](./diagrama_sequencia.png)

### Alinhamento com o código
- `main.py` (`registrar_sessao` / `localizar_jogo`): lê o título, consulta `biblioteca.obter_jogo(titulo)`, lê os minutos, instancia `SessaoJogo(minutos)` dentro de `try/except ValueError` e chama `jogo.registrar_sessao(sessao)`.
- `biblioteca.py` (`Biblioteca.obter_jogo`): busca case-insensitive na lista `_jogos` (agregação).
- `registros.py` (`SessaoJogo.__init__` / `@minutos.setter`): valida `minutos > 0` e define `_data` com `datetime.date.today()`.
- `jogos.py` (`Jogo.registrar_sessao`): armazena a sessão em `_sessoes` (composição).

### Fonte Mermaid (editável)

```mermaid
sequenceDiagram
    autonumber
    actor Jogador
    participant Menu as :Menu (main.py)
    participant Bib as :Biblioteca
    participant Jogo as jogo :Jogo
    participant Sessao as sessao :SessaoJogo

    Jogador->>+Menu: escolher opção 6 (Registrar sessão)
    Jogador->>Menu: informar titulo do jogo
    Menu->>+Bib: obter_jogo(titulo)
    Bib-->>-Menu: retorna jogo ou None

    alt jogo is None
        Menu-->>Jogador: exibe "Jogo não encontrado."
    else jogo is not None
        Menu-->>Jogador: solicita duração em minutos
        Jogador->>Menu: informar minutos
        create participant Sessao as sessao :SessaoJogo
        Menu-->>+Sessao: <<create>> SessaoJogo(minutos)
        Sessao->>Sessao: validar minutos > 0

        alt minutos <= 0
            Sessao-->>Menu: lança ValueError
            Menu-->>Jogador: exibe erro de validação
        else minutos > 0
            Sessao-->>-Menu: retorna instancia sessao
            Menu->>+Jogo: registrar_sessao(sessao)
            Jogo-->>-Menu: sessão adicionada em _sessoes
            Menu-->>-Jogador: exibe "Sessão registrada com sucesso!"
        end
    end
```

---

## 2. Diagrama de Atividades — Cadastrar Jogo e Acompanhar até Zerar

Mapeia o fluxo completo de negócio desde o cadastro de um jogo (digital ou físico), passando pela validação dos atributos e verificação de duplicidade na `Biblioteca`, pelo ciclo iterativo de sessões (`SessaoJogo`) e anotações opcionais (`Anotacao`), até a atualização final do status (`zerado` ou `abandonado`) e consulta de estatísticas.

![Diagrama de Atividades — Cadastrar Jogo e Acompanhar até Zerar](./diagrama_atividades.png)

### Alinhamento com o código
- **Validação de campos e status**: setters de `Jogo`, `JogoDigital` e `JogoFisico` em `jogos.py`.
- **Verificação de duplicidade e agregação**: `Biblioteca.adicionar_jogo(jogo)` em `biblioteca.py` (impede mesmo título + plataforma, ignorando maiúsculas/minúsculas).
- **Ciclo de sessões e anotações**: `SessaoJogo(minutos)` e `Anotacao(texto, nota)` em `registros.py`, acoplados ao jogo via `registrar_sessao()` e `adicionar_anotacao()` (composição).
- **Estatísticas finais**: `horas_totais()`, `jogo_mais_jogado()`, `nota_media_geral()` e `resumo_por_status()` em `biblioteca.py`.

### Fonte Mermaid (editável)

```mermaid
flowchart TD
    Inicio((Início)) --> Informar["Escolher tipo (Digital ou Físico) e informar dados"]
    Informar --> Instanciar["Instanciar JogoDigital ou JogoFisico (validar campos e status)"]
    Instanciar --> D1{"Dados válidos?"}
    D1 -- "[Não]" --> Err1["Exibir erro de validação (ValueError)"]
    Err1 --> Informar
    D1 -- "[Sim]" --> Dup["Biblioteca.adicionar_jogo(jogo): verificar duplicidade"]
    Dup --> D2{"Já cadastrado?"}
    D2 -- "[Sim]" --> Err2["Exibir erro de duplicidade (ValueError)"]
    Err2 --> Informar
    D2 -- "[Não]" --> Add["Adicionar jogo em Biblioteca._jogos"]
    Add --> Jogando["Alterar status do jogo para 'jogando'"]
    Jogando --> Loop((" "))
    Loop --> RegSes["Registrar sessão de jogo (minutos)"]
    RegSes --> ValSes["Validar SessaoJogo(minutos > 0) e salvar em jogo._sessoes"]
    ValSes --> D3{"Adicionar anotação?"}
    D3 -- "[Sim]" --> EscAno["Escrever texto e nota opcional (0 a 10)"]
    EscAno --> ValAno["Validar Anotacao e salvar em jogo._anotacoes"]
    ValAno --> MergeAno((" "))
    D3 -- "[Não]" --> MergeAno
    MergeAno --> D4{"Concluiu ou abandonou?"}
    D4 -- "[Não: continuar jogando]" --> Loop
    D4 -- "[Sim]" --> FinStatus["Atualizar status para 'zerado' ou 'abandonado'"]
    FinStatus --> Stats["Exibir estatísticas: horas_totais, jogo_mais_jogado, nota_media_geral, resumo_por_status"]
    Stats --> Fim(((Fim)))
```
