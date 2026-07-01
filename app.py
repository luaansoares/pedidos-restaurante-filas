"""
Sistema de Pedidos de Restaurante
Estrutura de Dados I - 3a Avaliacao

Estrutura escolhida: FILA (Queue) - logica FIFO (First In, First Out)
Justificativa: pedidos devem ser preparados na ordem em que chegam,
garantindo que o primeiro cliente a pedir seja o primeiro a ser atendido.

- Registrar pedido      -> enqueue (insere no final da fila)
- Cozinhar proximo pedido -> dequeue (remove o primeiro da fila)
- Exibir todos os pedidos -> percorre a fila do inicio ao fim
"""

import streamlit as st
from collections import deque
from datetime import datetime

st.set_page_config(page_title="Sistema de Pedidos - Restaurante", page_icon="🍽️")


# ---------------------------------------------------------------------------
# Estrutura de dados: Fila (FIFO) usando collections.deque
# ---------------------------------------------------------------------------
class FilaDePedidos:
    def __init__(self):
        self.fila = deque()
        self.contador = 0
        self.historico_finalizados = []

    def registrar_pedido(self, cliente: str, item: str) -> dict:
        """Insere um novo pedido no final da fila (enqueue)."""
        self.contador += 1
        pedido = {
            "id": self.contador,
            "cliente": cliente,
            "item": item,
            "hora": datetime.now().strftime("%H:%M:%S"),
        }
        self.fila.append(pedido)
        return pedido

    def cozinhar_proximo_pedido(self):
        """Remove e retorna o pedido mais antigo da fila (dequeue)."""
        if self.fila:
            pedido = self.fila.popleft()
            self.historico_finalizados.append(pedido)
            return pedido
        return None

    def exibir_todos_os_pedidos(self):
        """Retorna a fila completa, na ordem de atendimento."""
        return list(self.fila)

    def esta_vazia(self):
        return len(self.fila) == 0


# ---------------------------------------------------------------------------
# Estado da sessao
# ---------------------------------------------------------------------------
if "fila_pedidos" not in st.session_state:
    st.session_state.fila_pedidos = FilaDePedidos()

fila = st.session_state.fila_pedidos

st.title("🍽️ Sistema de Pedidos de Restaurante")
st.caption("Estrutura de dados: **Fila (FIFO)** — Estrutura de Dados I")

st.divider()

# ---------------------------------------------------------------------------
# 1) Registrar pedido
# ---------------------------------------------------------------------------
st.subheader("1. Registrar pedido")
with st.form("form_pedido", clear_on_submit=True):
    col1, col2 = st.columns(2)
    cliente = col1.text_input("Nome do cliente")
    item = col2.text_input("Item do pedido (ex: X-Burguer, Refrigerante...)")
    enviado = st.form_submit_button("Registrar pedido")

    if enviado:
        if cliente.strip() and item.strip():
            pedido = fila.registrar_pedido(cliente.strip(), item.strip())
            st.success(f"Pedido #{pedido['id']} de {pedido['cliente']} registrado com sucesso!")
        else:
            st.warning("Preencha o nome do cliente e o item do pedido.")

st.divider()

# ---------------------------------------------------------------------------
# 2) Cozinhar próximo pedido
# ---------------------------------------------------------------------------
st.subheader("2. Cozinhar próximo pedido")
if st.button("👨‍🍳 Cozinhar próximo pedido", disabled=fila.esta_vazia()):
    pedido = fila.cozinhar_proximo_pedido()
    if pedido:
        st.success(
            f"Pedido #{pedido['id']} de **{pedido['cliente']}** "
            f"({pedido['item']}) está sendo preparado agora!"
        )
    else:
        st.info("Não há pedidos na fila.")

if fila.esta_vazia():
    st.caption("Não há pedidos aguardando no momento.")

st.divider()

# ---------------------------------------------------------------------------
# 3) Exibir todos os pedidos
# ---------------------------------------------------------------------------
st.subheader("3. Pedidos na fila (ordem de atendimento)")
pedidos_atuais = fila.exibir_todos_os_pedidos()

if pedidos_atuais:
    st.table(
        [
            {
                "Posição": idx + 1,
                "ID": p["id"],
                "Cliente": p["cliente"],
                "Item": p["item"],
                "Hora do pedido": p["hora"],
            }
            for idx, p in enumerate(pedidos_atuais)
        ]
    )
else:
    st.info("A fila de pedidos está vazia.")

# ---------------------------------------------------------------------------
# Histórico de pedidos finalizados (extra, apenas para acompanhamento)
# ---------------------------------------------------------------------------
with st.expander("📜 Histórico de pedidos já cozinhados"):
    if fila.historico_finalizados:
        st.table(
            [
                {
                    "ID": p["id"],
                    "Cliente": p["cliente"],
                    "Item": p["item"],
                    "Hora do pedido": p["hora"],
                }
                for p in fila.historico_finalizados
            ]
        )
    else:
        st.caption("Nenhum pedido finalizado ainda.")
