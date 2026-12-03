import streamlit as st
import pandas as pd
from views import View

class MinhasComprasUI:
    @staticmethod
    def main():
        st.header("Minhas Compras Realizadas")
        id_cliente = st.session_state["usuario_id"]
        vendas = View.vendas_listar_cliente(id_cliente)
        if not vendas:
            st.info("Você ainda não realizou nenhuma compra.")
            return
        for v in vendas:
            with st.expander(f"Pedido #{v.get_id()} | Data: {v.get_data().strftime('%d/%m/%Y %H:%M')} | Total: R$ {v.get_total():.2f}"):
                itens = View.venda_listar_itens(v.get_id())
                dados = [{"Produto": (View.produto_listar_id(i.get_id_produto()).get_descricao() if View.produto_listar_id(i.get_id_produto()) else f"Produto #{i.get_id_produto()}"), "Quantidade": i.get_qtd(), "Preço Unit. (R$)": f"{i.get_preco():.2f}", "Subtotal (R$)": f"{i.get_qtd() * i.get_preco():.2f}"} for i in itens]
                st.dataframe(pd.DataFrame(dados), hide_index=True)
