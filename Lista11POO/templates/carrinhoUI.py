import streamlit as st
import pandas as pd
import time
from views import View


class CarrinhoUI:
    @staticmethod
    def main():
        st.header("Visualizar Carrinho")
        id_cliente = st.session_state["cliente_id"]
        carrinho = View.carrinho_visualizar(id_cliente)
        if carrinho is None:
            st.write("Seu carrinho está vazio.")
            return

        itens = View.vendaitem_listar_venda(carrinho.get_id())
        if len(itens) == 0:
            st.write("Seu carrinho está vazio.")
            return

        dic = []
        for vi in itens:
            prod = View.produto_listar_id(vi.get_id_produto())
            dic.append({
                "produto": prod.get_descricao() if prod else "Desconhecido",
                "qtd": vi.get_qtd(),
                "preco_unitario": vi.get_preco(),
                "subtotal": vi.get_qtd() * vi.get_preco()
            })
        st.dataframe(pd.DataFrame(dic), hide_index=True)
        st.subheader(f"Total: R$ {carrinho.get_total():.2f}")

        col1, col2 = st.columns(2)
        with col1:
            if st.button("Comprar o Carrinho"):
                try:
                    View.carrinho_comprar(id_cliente)
                    st.success("Compra realizada com sucesso!")
                    time.sleep(1.5)
                    st.rerun()
                except Exception as erro:
                    st.error(erro)
        with col2:
            if st.button("Esvaziar Carrinho"):
                try:
                    View.carrinho_esvaziar(id_cliente)
                    st.success("Carrinho esvaziado!")
                    time.sleep(1.5)
                    st.rerun()
                except Exception as erro:
                    st.error(erro)
