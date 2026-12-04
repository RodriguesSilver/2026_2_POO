import streamlit as st
import pandas as pd
import time
from views import View


class ManterProdutoUI:
    @staticmethod
    def main():
        st.header("Cadastro de Produtos")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with tab1: ManterProdutoUI.listar()
        with tab2: ManterProdutoUI.inserir()
        with tab3: ManterProdutoUI.atualizar()
        with tab4: ManterProdutoUI.excluir()

    @staticmethod
    def listar():
        produtos = View.produto_listar()
        if len(produtos) == 0:
            st.write("Nenhum produto cadastrado.")
        else:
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
            df = pd.DataFrame(dic)
            st.dataframe(df, hide_index=True)

    @staticmethod
    def inserir():
        categorias = View.categoria_listar()
        if len(categorias) == 0:
            st.warning("Cadastre uma categoria antes de inserir produtos.")
            return
        descricao = st.text_input("Informe a descrição", key="prod_ins_desc")
        preco = st.number_input("Informe o preço", step=0.01, key="prod_ins_preco")
        estoque = st.number_input("Informe o estoque", step=1, key="prod_ins_est")
        cat = st.selectbox("Informe a categoria", categorias, key="prod_ins_cat")
        if st.button("Inserir", key="prod_ins_btn"):
            try:
                View.produto_inserir(descricao, preco, int(estoque), cat.get_id())
                st.success("Produto inserido com sucesso!")
                time.sleep(1.5)
                st.rerun()
            except Exception as erro:
                st.error(erro)

    @staticmethod
    def atualizar():
        produtos = View.produto_listar()
        categorias = View.categoria_listar()
        if len(produtos) == 0:
            st.write("Nenhum produto cadastrado.")
        else:
            op = st.selectbox("Atualização de Produtos", produtos, key="prod_att_sel")
            descricao = st.text_input("Nova descrição", op.get_descricao(), key="prod_att_desc")
            preco = st.number_input("Novo preço", value=float(op.get_preco()), step=0.01, key="prod_att_preco")
            estoque = st.number_input("Novo estoque", value=int(op.get_estoque()), step=1, key="prod_att_est")
            idx = next((i for i, c in enumerate(categorias) if c.get_id() == op.get_id_categoria()), 0)
            cat = st.selectbox("Nova categoria", categorias, index=idx, key="prod_att_cat")
            if st.button("Atualizar", key="prod_att_btn"):
                try:
                    View.produto_atualizar(op.get_id(), descricao, preco, int(estoque), cat.get_id())
                    st.success("Produto atualizado com sucesso!")
                    time.sleep(1.5)
                    st.rerun()
                except Exception as erro:
                    st.error(erro)

    @staticmethod
    def excluir():
        produtos = View.produto_listar()
        if len(produtos) == 0:
            st.write("Nenhum produto cadastrado.")
        else:
            op = st.selectbox("Exclusão de Produtos", produtos, key="prod_exc_sel")
            if st.button("Excluir", key="prod_exc_btn"):
                try:
                    View.produto_excluir(op.get_id())
                    st.success("Produto excluído com sucesso!")
                    time.sleep(1.5)
                    st.rerun()
                except Exception as erro:
                    st.error(erro)
