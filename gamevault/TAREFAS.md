# Divisão de tarefas

Prazo geral: **terça, 01/12/2026**, antes da aula.
Na arguição, **todos** respondem sobre o código inteiro e sobre os 4 diagramas. Na segunda, cada um explica a sua parte aos outros dois.

## Visão geral

| | Pessoa 1 | Pessoa 2 | Pessoa 3 |
|---|---|---|---|
| Arquivos | `jogos.py` | `registros.py`, `biblioteca.py` | `main.py` |
| Dificuldade | Fácil a média | Média | Média |
| Código (estimativa) | 2 a 3 h | 3 a 4 h | 3 a 4 h |
| Diagramas | Classes | Sequência e atividades | Casos de uso e PDF |
| Total estimado | 3 a 4 h | 5 a 6 h | 5 a 7 h |

---

## Pessoa 1 – Hierarquia de jogos

**Dificuldade: fácil a média.** É a parte com os conceitos centrais da prova (herança, encapsulamento e polimorfismo), mas o código é curto.

**O que fazer em `jogos.py`:**
- Implementar `Jogo` com atributos privados, `@property` e `@setter` com validação (`ValueError`).
- Implementar `JogoDigital` e `JogoFisico` herdando de `Jogo`, com `super().__init__()`.
- Sobrescrever `exibir_info()` nas duas subclasses, reaproveitando `super().exibir_info()`.
- Implementar `total_minutos()` e `nota_media()` usando as listas de sessões e anotações.

**Pronto quando:** as classes não têm mais `NotImplementedError` e o status e os campos vazios são validados.

**Diagrama (na segunda):** **diagrama de classes** com as 6 classes, atributos, métodos, visibilidade (`+`, `-`, `#`), multiplicidades, herança, agregação e composição. Deve ser feito **a partir do código final**.

---

## Pessoa 2 – Registros e Biblioteca

**Dificuldade: média.** São mais métodos e mais lógica (buscas, filtros e estatísticas), mas todos são simples.

**O que fazer:**
- `registros.py`: `Anotacao` e `SessaoJogo`, com `@property` e `@setter` e validações (nota de 0 a 10, minutos maiores que 0), e o `__str__` de cada uma.
- `biblioteca.py`: todos os métodos da `Biblioteca` (adicionar sem duplicar, remover, buscar, filtrar, e as estatísticas).

**Pronto quando:** `python teste_integracao.py` passa (junto com a Pessoa 1).

**Diagramas (na segunda):**
- **Diagrama de sequência** de um fluxo principal, por exemplo "Registrar sessão de jogo" (Usuário, menu, Biblioteca, Jogo e SessaoJogo).
- **Diagrama de atividades** de um processo, por exemplo "Cadastrar jogo e acompanhar até zerar", com decisões e estado inicial e final.

---

## Pessoa 3 – Menu, integração e PDF

**Dificuldade: média.** O menu é longo e exige cuidado com as entradas inválidas; a integração e o PDF dão trabalho de organização.

**O que fazer em `main.py`:**
- Menu em loop com as 11 opções listadas no topo do arquivo, mais a opção de sair.
- Tratar entradas inválidas com `try/except` (letras no lugar de números, opção inexistente, nota fora de 0 a 10 etc.).
- Opção de **carregar dados de exemplo**, para a demonstração de 10 minutos.
- Pode começar sem esperar os colegas, programando contra a interface combinada.

**Também fica com:**
- Revisar os Pull Requests e manter a `main`, se for o dono do repositório.
- **Diagrama de casos de uso** (ator Jogador, casos de uso com `<<include>>` e/ou `<<extend>>`).
- Montar o **PDF único**: identificação dos integrantes, breve descrição do escopo e os 4 diagramas legíveis.

**Pronto quando:** o sistema roda do início ao fim sem exceção não tratada.

---

## Cronograma

| Dia | O que acontece |
|---|---|
| Sexta (27/11) | Clonar o repositório, criar a branch e começar |
| Sábado (28/11) | Abrir o Pull Request com o básico funcionando |
| Domingo (29/11) | Juntar tudo, rodar `teste_integracao.py` e o menu completo; corrigir bugs |
| Segunda (30/11) | Diagramas a partir do código final, PDF e ensaio da apresentação |
| Terça (01/12) | Entrega no AVA antes da aula e apresentação |

## Dicas para a arguição

Cada um deve conseguir explicar, com as próprias palavras:
- onde está a herança e por que se usa `super()`;
- o que é o encapsulamento aqui (`_atributo` com `@property`);
- qual método é sobrescrito e como o polimorfismo aparece;
- a diferença entre agregação (Biblioteca → Jogo) e composição (Jogo → Anotacao/SessaoJogo);
- como cada diagrama bate com o código.
