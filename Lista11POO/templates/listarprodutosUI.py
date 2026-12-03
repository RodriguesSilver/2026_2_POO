import streamlit as st
import pandas as pd
from views import View

class ListarProdutosUI:
    @staticmethod
    def main():
        st.header("Catálogo de Produtos")
        prods = View.produto_listar()
        if not prods:
            st.info("Nenhum produto disponível no momento.")
            return
        dados = [{"ID": p.get_id(), "Produto": p.get_descricao(), "Categoria": (View.categoria_listar_id(p.get_id_categoria()).get_descricao() if View.categoria_listar_id(p.get_id_categoria()) else "-"), "Preço (R$)": f"{p.get_preco():.2f}", "Estoque Disponível": p.get_estoque()} for p in prods]
        st.dataframe(pd.DataFrame(dados), hide_index=True)
        st.divider()
        st.subheader("Inserir Produto no Carrinho")
        prods_disponiveis = [p for p in prods if p.get_estoque() > 0]
        if not prods_disponiveis: st.warning("Todos os produtos estão sem estoque.")
        else:
            prod_sel = st.selectbox("Escolha o produto", prods_disponiveis)
            qtd = st.number_input("Quantidade", min_value=1, max_value=prod_sel.get_estoque(), step=1)
            if st.button("Adicionar ao Carrinho"):
                try:
                    View.carrinho_inserir_produto(st.session_state["usuario_id"], prod_sel.get_id(), qtd)
                    st.success(f"{qtd}x '{prod_sel.get_descricao()}' adicionado(s) ao carrinho!")
                except Exception as e: st.error(str(e))
