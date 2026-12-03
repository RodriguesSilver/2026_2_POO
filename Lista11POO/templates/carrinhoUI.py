import streamlit as st
import pandas as pd
from views import View

class CarrinhoUI:
    @staticmethod
    def main():
        st.header("Meu Carrinho de Compras")
        id_cliente = st.session_state["usuario_id"]
        carrinho, itens = View.carrinho_listar_itens(id_cliente)
        if not carrinho or not itens:
            st.info("Seu carrinho está vazio.")
            return
        dados = [{"Item ID": i.get_id(), "Produto": (View.produto_listar_id(i.get_id_produto()).get_descricao() if View.produto_listar_id(i.get_id_produto()) else f"Produto #{i.get_id_produto()}"), "Qtd": i.get_qtd(), "Preço Unit. (R$)": f"{i.get_preco():.2f}", "Subtotal (R$)": f"{i.get_qtd() * i.get_preco():.2f}"} for i in itens]
        st.dataframe(pd.DataFrame(dados), hide_index=True)
        st.subheader(f"Total do Carrinho: R$ {carrinho.get_total():.2f}")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Confirmar Compra (Comprar Carrinho)", type="primary"):
                try:
                    View.carrinho_comprar(id_cliente)
                    st.success("Compra realizada com sucesso!")
                    st.rerun()
                except Exception as e: st.error(str(e))
        with col2:
            item_remover = st.selectbox("Remover item", itens, format_func=lambda i: f"Item #{i.get_id()} (Qtd: {i.get_qtd()})")
            if st.button("Remover Item Selecionado"):
                View.carrinho_remover_item(item_remover.get_id(), id_cliente)
                st.success("Item removido!")
                st.rerun()
