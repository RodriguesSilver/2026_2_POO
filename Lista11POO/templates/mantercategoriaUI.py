import streamlit as st
import pandas as pd
import time
from views import View


class ManterCategoriaUI:
    @staticmethod
    def main():
        st.header("Cadastro de Categorias")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with tab1: ManterCategoriaUI.listar()
        with tab2: ManterCategoriaUI.inserir()
        with tab3: ManterCategoriaUI.atualizar()
        with tab4: ManterCategoriaUI.excluir()

    @staticmethod
    def listar():
        categorias = View.categoria_listar()
        if len(categorias) == 0:
            st.write("Nenhuma categoria cadastrada.")
        else:
            dic = [c.to_json() for c in categorias]
            df = pd.DataFrame(dic)
            st.dataframe(df, hide_index=True)

    @staticmethod
    def inserir():
        descricao = st.text_input("Informe a descrição", key="cat_ins_desc")
        if st.button("Inserir", key="cat_ins_btn"):
            try:
                View.categoria_inserir(descricao)
                st.success("Categoria inserida com sucesso!")
                time.sleep(1.5)
                st.rerun()
            except Exception as erro:
                st.error(erro)

    @staticmethod
    def atualizar():
        categorias = View.categoria_listar()
        if len(categorias) == 0:
            st.write("Nenhuma categoria cadastrada.")
        else:
            op = st.selectbox("Atualização de Categorias", categorias, key="cat_att_sel")
            descricao = st.text_input("Nova descrição", op.get_descricao(), key="cat_att_desc")
            if st.button("Atualizar", key="cat_att_btn"):
                try:
                    View.categoria_atualizar(op.get_id(), descricao)
                    st.success("Categoria atualizada com sucesso!")
                    time.sleep(1.5)
                    st.rerun()
                except Exception as erro:
                    st.error(erro)

    @staticmethod
    def excluir():
        categorias = View.categoria_listar()
        if len(categorias) == 0:
            st.write("Nenhuma categoria cadastrada.")
        else:
            op = st.selectbox("Exclusão de Categorias", categorias, key="cat_exc_sel")
            if st.button("Excluir", key="cat_exc_btn"):
                try:
                    View.categoria_excluir(op.get_id())
                    st.success("Categoria excluída com sucesso!")
                    time.sleep(1.5)
                    st.rerun()
                except Exception as erro:
                    st.error(erro)
