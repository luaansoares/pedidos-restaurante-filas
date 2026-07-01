# Sistema de Pedidos de Restaurante

Trabalho da disciplina **Estrutura de Dados I** — 3ª Avaliação
Bacharelado em Inteligência Artificial – 2º Período

## Problema

Sistema de Pedidos de Restaurante com as funcionalidades:
- Registrar pedido
- Cozinhar próximo pedido
- Exibir todos os pedidos

## Estrutura de dados utilizada: Fila (FIFO)

Um sistema de pedidos funciona na lógica **FIFO (First In, First Out)**: o
primeiro cliente que faz o pedido deve ser o primeiro a ser atendido. Por
isso, a estrutura ideal é a **Fila**:

- **Registrar pedido** → insere (enqueue) o pedido no final da fila.
- **Cozinhar próximo pedido** → remove (dequeue) o primeiro item da fila,
  garantindo que os clientes sejam atendidos em ordem.
- **Exibir todos os pedidos** → percorre a fila do início ao fim, sem alterá-la.

No código, a fila foi implementada com `collections.deque`, que oferece
inserção no final (`append`) e remoção no início (`popleft`) em tempo O(1).

## Como executar localmente

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Estrutura dos arquivos

- `app.py` — aplicação Streamlit com a lógica da fila e a interface.
- `requirements.txt` — dependências do projeto.

## Prompts utilizados para criar a solução

Abaixo estão os prompts utilizados na IA para gerar esta solução:

1. "Tenho um exercício de Estrutura de Dados sobre um Sistema de Pedidos de
   Restaurante com as funcionalidades: Registrar pedido, Cozinhar próximo
   pedido e Exibir todos os pedidos. Já identifiquei que a estrutura ideal é
   uma Fila (FIFO), pois os pedidos devem ser atendidos na ordem em que
   chegam. Crie a solução em Python usando Streamlit, implementando a fila
   com collections.deque, com registrar_pedido (enqueue), 
   cozinhar_proximo_pedido (dequeue) e exibir_todos_os_pedidos."

2. "Adicione uma interface simples em Streamlit com um formulário para
   registrar o pedido (nome do cliente e item), um botão para cozinhar o
   próximo pedido, e uma tabela mostrando os pedidos que ainda estão na fila
   em ordem de atendimento."

3. "Gere também o requirements.txt e um README.md explicando a escolha da
   estrutura de dados (Fila/FIFO) e como executar o projeto localmente e no
   Streamlit Community Cloud."

## Publicação

- Repositório GitHub: `<cole aqui o link do seu repositório>`
- Aplicação publicada no Streamlit Community Cloud: `<cole aqui o link do deploy>`
