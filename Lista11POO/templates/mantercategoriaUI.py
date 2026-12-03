import streamlit as st
import pandas as pd
from views import View

class ManterCategoriaUI:
    @staticmethod
    def main():
        st.header("Cadastro de Categorias")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with tab1:
            cats = View.categoria_listar()
            if cats: st.dataframe(pd.DataFrame([{"ID": c.get_id(), "Descrição": c.get_descricao()} for c in cats]), hide_index=True)
            else: st.info("Nenhuma categoria cadastrada.")
        with tab2:
            desc = st.text_input("Descrição", key="cat_ins_desc")
            if st.button("Inserir Categoria"):
                try:
                    View.categoria_inserir(desc)
                    st.success("Categoria inserida!")
                    st.rerun()
                except Exception as e: st.error(str(e))
        with tab3:
            cats = View.categoria_listar()
            if cats:
                op = st.selectbox("Selecione a categoria", cats, key="cat_upd_sel")
                desc = st.text_input("Nova descrição", value=op.get_descricao(), key="cat_upd_desc")
                if st.button("Atualizar Categoria"):
                    View.categoria_atualizar(op.get_id(), desc)
                    st.success("Categoria atualizada!")
                    st.rerun()
        with tab4:
            cats = View.categoria_listar()
            if cats:
                op = st.selectbox("Selecione a categoria para excluir", cats, key="cat_del_sel")
                if st.button("Excluir Categoria"):
                    View.categoria_excluir(op.get_id())
                    st.success("Categoria excluída!")
                    st.rerun()
