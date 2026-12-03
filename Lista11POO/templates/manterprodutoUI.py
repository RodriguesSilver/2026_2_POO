import streamlit as st
import pandas as pd
from views import View

class ManterProdutoUI:
    @staticmethod
    def main():
        st.header("Cadastro de Produtos")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with tab1:
            prods = View.produto_listar()
            if prods:
                dados = [{"ID": p.get_id(), "Descrição": p.get_descricao(), "Preço (R$)": f"{p.get_preco():.2f}", "Estoque": p.get_estoque(), "Categoria": (View.categoria_listar_id(p.get_id_categoria()).get_descricao() if View.categoria_listar_id(p.get_id_categoria()) else "Sem categoria")} for p in prods]
                st.dataframe(pd.DataFrame(dados), hide_index=True)
            else: st.info("Nenhum produto cadastrado.")
        with tab2:
            cats = View.categoria_listar()
            if not cats: st.warning("Cadastre uma categoria antes de inserir produtos.")
            else:
                desc = st.text_input("Descrição", key="prod_ins_desc")
                preco = st.number_input("Preço", min_value=0.0, step=0.50, key="prod_ins_preco")
                estoque = st.number_input("Estoque", min_value=0, step=1, key="prod_ins_est")
                cat = st.selectbox("Categoria", cats, key="prod_ins_cat")
                if st.button("Inserir Produto"):
                    try:
                        View.produto_inserir(desc, preco, estoque, cat.get_id())
                        st.success("Produto inserido!")
                        st.rerun()
                    except Exception as e: st.error(str(e))
        with tab3:
            prods = View.produto_listar()
            cats = View.categoria_listar()
            if prods and cats:
                op = st.selectbox("Selecione o produto", prods, key="prod_upd_sel")
                desc = st.text_input("Nova descrição", value=op.get_descricao(), key="prod_upd_desc")
                preco = st.number_input("Novo preço", value=float(op.get_preco()), min_value=0.0, step=0.50, key="prod_upd_preco")
                estoque = st.number_input("Novo estoque", value=int(op.get_estoque()), min_value=0, step=1, key="prod_upd_est")
                cat = st.selectbox("Nova categoria", cats, key="prod_upd_cat")
                if st.button("Atualizar Produto"):
                    View.produto_atualizar(op.get_id(), desc, preco, estoque, cat.get_id())
                    st.success("Produto atualizado!")
                    st.rerun()
        with tab4:
            prods = View.produto_listar()
            if prods:
                op = st.selectbox("Selecione o produto para excluir", prods, key="prod_del_sel")
                if st.button("Excluir Produto"):
                    View.produto_excluir(op.get_id())
                    st.success("Produto excluído!")
                    st.rerun()
