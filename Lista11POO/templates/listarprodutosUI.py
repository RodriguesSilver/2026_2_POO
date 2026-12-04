import streamlit as st
import pandas as pd
import time
from views import View


class ListarProdutosUI:
    @staticmethod
    def main():
        st.header("Produtos Disponíveis")
        produtos = View.produto_listar()
        if len(produtos) == 0:
            st.write("Nenhum produto disponível.")
            return

        dic = []
        for p in produtos:
            cat = View.categoria_listar_id(p.get_id_categoria())
            dic.append({
                "id": p.get_id(),
                "descricao": p.get_descricao(),
                "preco": p.get_preco(),
                "estoque": p.get_estoque(),
                "categoria": cat.get_descricao() if cat else ""
            })
        st.dataframe(pd.DataFrame(dic), hide_index=True)

        st.subheader("Inserir Produto no Carrinho")
        prod = st.selectbox("Selecione o produto", produtos)
        qtd = st.number_input("Quantidade", value=1, step=1)
        if st.button("Adicionar ao Carrinho"):
            try:
                View.carrinho_inserir_produto(st.session_state["cliente_id"], prod.get_id(), int(qtd))
                st.success("Produto adicionado ao carrinho!")
                time.sleep(1.5)
                st.rerun()
            except Exception as erro:
                st.error(erro)
