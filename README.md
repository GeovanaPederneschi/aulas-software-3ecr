# 📁 Portfólio — Engenharia de Software | FIAP 2026

## Sobre este repositório

Portfólio individual desenvolvido ao longo do semestre na disciplina de **Engenharia de Software** — Engenharia de Computação 3º Ano | FIAP.  
Cada pasta corresponde a uma aula e contém os exercícios práticos realizados: diagramas UML, códigos Python e prints de execução.

**Aluna:** Geovana Pederneschi  
**Prof:** Hercules Ramos  
**Checkpoint:** CP3

---

## Como executar os exercícios

### Pré-requisitos

- Python 3.10+
- Nenhuma biblioteca externa necessária (apenas módulos padrão da linguagem)
- Figma

### Instalação

```bash
# Clone o repositório
git clone https://github.com/GeovanaPederneschi/aulas-software-3ecr.git
cd aulas-software-3ecr

# Execute qualquer arquivo diretamente
python aula-03-requisitos/gymtrack_validador.py
```

---

## Exercícios por Aula

---

### Aula 03 — Requisitos Funcionais vs. Não-Funcionais

#### 💻 Código

Arquivo: [`aula-03-requisitos/gymtrack_validador.py`](aula-03-requisitos/gymtrack_validador.py)

> O código implementa o **GymTrack**, um validador de treino que aplica requisitos funcionais (validar nome do exercício, peso entre 1–300kg, repetições entre 1–50) e não-funcionais (tempo de registro abaixo de 200ms). Cada validação é identificada com seu código RF ou RNF, conectando diretamente o código ao documento de requisitos.

#### 🖥️ Execução

![Output da Aula 03](aula-03-requisitos/aula3.output.png)

> O terminal exibe as validações em sequência: exercício válido, peso dentro do limite, repetições aceitas e tempo de resposta dentro do requisito não-funcional de 200ms.

---

### Aula 04 — Documento SRS

#### 💻 Código

Arquivo: [`aula-04-srs/srs_marketplace.py`](aula-04-srs/srs_marketplace.py)

> O código modela o SRS do **FIAP Marketplace** usando `dataclasses` e `Enum`. Implementa as classes `Prioridade` (enum), `RequisitoFuncional`, `RequisitoNaoFuncional` e `SRS` com os métodos `adicionar_rf()`, `adicionar_rnf()` e `relatorio()`. Inclui 3 RF (Cadastro de Produto, Busca por Categoria, Checkout) e 2 RNF (Disponibilidade 99,9% e Conformidade LGPD), além da função `validar_requisito()` que verifica descrição, pré-condição e mensurabilidade de cada requisito.

#### 🖥️ Execução

![Output da Aula 04](aula-04-srs/aula4.output.png)

> O terminal exibe a adição dos 5 requisitos, o relatório completo do SRS e a análise crítica de cada RF com os resultados de validação (descrição, pré-condição e mensurabilidade).

---

### Aula 05 — UML e Diagramas de Casos de Uso

#### 🗺️ Diagrama

![Diagrama de Casos de Uso](aula-05-casos-de-uso/diagrama-casos-de-uso.png)

> O diagrama modela o **Sistema de Biblioteca Digital** com os atores Leitor, Bibliotecário e Sistema de Pagamento. Inclui os relacionamentos `<<include>>` (Emprestar Livro → Verificar Disponibilidade) e `<<extend>>` (Devolver Livro → Aplicar Multa), com a fronteira do sistema claramente delimitada.

#### 💻 Código

Arquivo: [`aula-05-casos-de-uso/biblioteca_digital.py`](aula-05-casos-de-uso/biblioteca_digital.py)

> Implementa os casos de uso do diagrama em Python usando listas e dicionários: UC-01 Listar Catálogo, UC-02 Buscar Livro, UC-03 Emprestar Livro (com verificação de disponibilidade como `<<include>>`) e UC-04 Devolver Livro (com aplicação de multa como `<<extend>>`). Cada bloco de código corresponde diretamente a um caso de uso modelado no Miro.

#### 🖥️ Execução

![Output da Aula 05](aula-05-casos-de-uso/aula5.output.png)

> O terminal exibe o catálogo inicial, a busca por "clean", o empréstimo bem-sucedido e o estado final após a devolução — cobrindo os fluxos principal e alternativo do diagrama.

---

### Aula 06 — Diagramas de Atividades

#### 🗺️ Diagrama

![Diagrama de Atividades](aula-06-atividades/diagrama-atividades.png)

> O diagrama modela o fluxo de **Cadastro e Aprovação de Usuário** com swimlanes divididas entre Usuário e Sistema. Contém nó inicial, nó final, duas decisões (`[e-mail válido?]` e `[já cadastrado?]`), atividades rotuladas e transições identificadas — criado no Miro e exportado em PNG.

#### 💻 Código

Arquivo: [`aula-06-atividades/cadastro_usuario.py`](aula-06-atividades/cadastro_usuario.py)

> Implementa o fluxo do diagrama em Python: valida o formato do e-mail, verifica duplicidade no cadastro, cria a conta, envia confirmação e libera ou expira o acesso. Cada `if` no código corresponde a uma decisão do diagrama de atividades, tornando a relação entre diagrama e código direta e rastreável.

#### 🖥️ Execução

![Output da Aula 06](aula-06-atividades/aula6.output.png)

> O terminal exibe três cenários: cadastro bem-sucedido, e-mail inválido e e-mail já existente — cobrindo o fluxo principal e os dois fluxos alternativos modelados no diagrama.

---

### Aula 07 — Diagramas de Sequência

#### 🗺️ Diagrama

![Diagrama de Sequência](aula-07-sequencia/diagrama-sequencia.png)

> O diagrama modela o fluxo de **Transferência no App Nubank** com quatro participantes: Usuário, App Nubank, Servidor Nubank e Banco de Dados. Inclui lifelines, barras de ativação, mensagens síncronas e o fragmento `[alt]` para tratar saldo suficiente vs. saldo insuficiente.

#### 💻 Código

Arquivo: [`aula-07-sequencia/transferencia_nubank.py`](aula-07-sequencia/transferencia_nubank.py)

> Cada classe Python representa um participante do diagrama: `BancoDeDados` verifica saldo e debita, `ServidorNubank` processa a transferência implementando o fragmento `[alt]` (saldo suficiente vs. insuficiente), e `AppNubank` inicia a operação e exibe o feedback ao usuário. Os métodos mapeiam diretamente as mensagens síncronas do diagrama de sequência.

#### 🖥️ Execução

![Output da Aula 07](aula-07-sequencia/aula7.output.png)

> O terminal exibe três testes: transferência aprovada com saldo atualizado (R$300), recusada por saldo insuficiente, e múltiplas transferências consecutivas com saldo se esgotando — validando o fragmento `[alt]` do diagrama.

---

### Aula 08 — Diagramas de Classes

#### 🗺️ Diagrama

![Diagrama de Classes](aula-08-classes/diagrama-classes.png)

> O diagrama modela o **Sistema de Streaming** com as classes `Plataforma`, `Catalogo`, `Filme`, `Usuario` e `Avaliacao`. Os relacionamentos aplicados foram: Composição (Plataforma ◆ Catálogo), Agregação (Catálogo ◇ Filme) e Associação (Usuário → Avaliação → Filme) — a decisão de usar Composição para Catálogo se deve ao fato de ele não existir sem a Plataforma.

#### 💻 Código

Arquivo: [`aula-08-classes/streaming_netflix.py`](aula-08-classes/streaming_netflix.py)

> Implementa todas as classes do diagrama em Python com OOP. Os relacionamentos se traduzem diretamente no código: Composição via instanciação interna, Agregação via lista de objetos externos e Associação via referência. Inclui os métodos `add_filme`, `listar_filmes`, `avaliar` e `ver_avaliacoes`.

#### 🖥️ Execução

![Output da Aula 08](aula-08-classes/aula8.output.png)

> O terminal exibe a criação da plataforma Netflix, adição de filmes ao catálogo, avaliação de um filme pelo usuário e a listagem final do catálogo com todos os status.

---

### Aula 09 — Arquitetura MVC

#### 🗺️ Diagrama MVC

![Diagrama MVC](aula-09-arquitetura/todo_mvc.png)

> O diagrama modela a arquitetura do **To-Do List** no padrão MVC: a VIEW (`View_ListaTarefas` e `View_AdicionarTarefa`) responde ao que o usuário vê, o CONTROLLER (`TarefaController`) processa as ações de adicionar, concluir e excluir, e o MODEL (`ListaTarefas` + `Tarefa`) gerencia os dados. A escolha de separar `ListaTarefas` de `Tarefa` segue o princípio de responsabilidade única.

#### 🗺️ Protótipo Figma

![Telas Figma](aula-09-arquitetura/telas-figma.png)

> Protótipo mobile (390×844px) com duas telas conectadas via prototype link: `View_ListaTarefas` exibe a lista de tarefas com botão "+" e `View_AdicionarTarefa` apresenta o formulário com campo de título, descrição opcional e botão "GUARDAR TAREFA". Os layers foram nomeados com prefixos `[MVC]` conforme a nomenclatura da aula.

---

## Links

- 🔗 [Repositório GitHub](https://github.com/GeovanaPederneschi/aulas-software-3ecr)
