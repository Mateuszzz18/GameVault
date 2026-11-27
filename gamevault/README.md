# GameVault – Biblioteca pessoal de jogos

Projeto da 2ª VA de Programação Orientada a Objetos (Python).
Entrega: antes da aula de **01/12/2026**. Apresentação: 10 minutos por grupo.

## O que o sistema faz

O GameVault é uma **biblioteca pessoal de jogos usada pelo terminal**. O jogador:

- cadastra jogos (digitais ou físicos);
- acompanha o status de cada um: *quero jogar*, *jogando*, *zerado* ou *abandonado*;
- registra sessões de jogo (quanto tempo jogou em cada dia);
- escreve anotações com nota de 0 a 10;
- busca e filtra jogos e vê estatísticas (horas totais, jogo mais jogado, nota média, jogos por status).

## Como ele funciona

Tudo é feito com classes em Python, sem bibliotecas externas:

```
Biblioteca ──(agrega)──► Jogo ◄── JogoDigital
                          │   ◄── JogoFisico
                          ├──(contém)──► Anotacao
                          └──(contém)──► SessaoJogo
main.py  ──►  menu no terminal que usa a Biblioteca
```

| Requisito da prova | Onde aparece |
|---|---|
| 3 ou mais classes | Jogo, JogoDigital, JogoFisico, Anotacao, SessaoJogo, Biblioteca |
| Herança com `super()` | JogoDigital e JogoFisico herdam de Jogo |
| Encapsulamento | atributos `_privados` com `@property` e `@setter` |
| Polimorfismo | `exibir_info()` sobrescrito nas subclasses |
| Relacionamento entre objetos | Biblioteca agrega Jogos; Jogo contém Anotacoes e Sessoes |
| Menu no terminal | `main.py` |

## O que o sistema NÃO fará

Se alguém se empolgar, **anote a ideia no fim deste arquivo** em vez de implementar. Fora do escopo:

- **Launcher**: abrir ou executar os jogos.
- **Internet**: Steam, APIs, preços, capas de jogos.
- **Interface gráfica ou site**: só terminal.
- **Banco de dados** e **gravação em arquivo**: os dados ficam na memória e somem ao fechar (persistência só é exigida na 3ª VA). Digam isso na apresentação, como limitação conhecida.
- **Login ou vários usuários**: uma biblioteca por execução.
- **Classe abstrata (`abc`) e exceção personalizada**: só são exigidas na 3ª VA.
- **Mais classes do que as 6 já definidas.**

## Estrutura do repositório

```
jogos.py            Pessoa 1: Jogo, JogoDigital, JogoFisico
registros.py        Pessoa 2: Anotacao, SessaoJogo
biblioteca.py       Pessoa 2: Biblioteca
main.py             Pessoa 3: menu no terminal
teste_integracao.py Teste que confere se as partes se encaixam
docs/               Diagramas e PDF
TAREFAS.md          O que cada pessoa faz, dificuldade e prazos
```

## A interface combinada (contrato)

Os nomes de classes, métodos e parâmetros que estão nos arquivos **não podem ser mudados** sem avisar o grupo. Cada pessoa trabalha por dentro; por fora, tudo precisa ficar igual.
Quando as Pessoas 1 e 2 terminarem, rode:

```
python teste_integracao.py
```

Se aparecer `TUDO OK`, as partes se encaixam.

## Fluxo de trabalho no Git

1. O dono do repositório mantém a `main`. **Ninguém faz commit direto na `main`.**
2. Cada pessoa cria a sua branch: `feature/jogos`, `feature/biblioteca` ou `feature/menu`.
3. Só mexa nos **seus** arquivos (evita conflito).
4. Antes de começar o dia: `git pull origin main`.
5. Ao terminar, `git push` e abra um **Pull Request** para a `main`. O dono revisa e aceita.
6. Commits pequenos e claros, por exemplo: `adiciona herança JogoDigital`.

## Convenções de código

- Python 3.10 ou superior, sem bibliotecas externas.
- Nomes em português, `snake_case` para funções e variáveis, `CamelCase` para classes.
- Comentários e docstrings em português, explicando o **porquê**.
- Cada método deve ter uma docstring de uma linha.

## Ideias futuras (anotem aqui, não implementem)

-
