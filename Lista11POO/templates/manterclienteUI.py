import streamlit as st
import pandas as pd
import time
from views import View


class ManterClienteUI:
    @staticmethod
    def main():
        st.header("Cadastro de Clientes")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with tab1: ManterClienteUI.listar()
        with tab2: ManterClienteUI.inserir()
        with tab3: ManterClienteUI.atualizar()
        with tab4: ManterClienteUI.excluir()

    @staticmethod
    def listar():
        clientes = View.cliente_listar()
        if len(clientes) == 0:
            st.write("Nenhum cliente cadastrado.")
        else:
            dic = [c.to_json() for c in clientes]
            df = pd.DataFrame(dic)
            st.dataframe(df, hide_index=True)

    @staticmethod
    def inserir():
        nome = st.text_input("Informe o nome", key="cli_ins_nome")
        email = st.text_input("Informe o e-mail", key="cli_ins_email")
        fone = st.text_input("Informe o fone", key="cli_ins_fone")
        senha = st.text_input("Informe a senha", type="password", key="cli_ins_senha")
        if st.button("Inserir", key="cli_ins_btn"):
            try:
                View.cliente_inserir(nome, email, fone, senha)
                st.success("Cliente inserido com sucesso!")
                time.sleep(1.5)
                st.rerun()
            except Exception as erro:
                st.error(erro)

    @staticmethod
    def atualizar():
        clientes = View.cliente_listar()
        if len(clientes) == 0:
            st.write("Nenhum cliente cadastrado.")
        else:
            op = st.selectbox("Atualização de Clientes", clientes, key="cli_att_sel")
            nome = st.text_input("Novo nome", op.get_nome(), key="cli_att_nome")
            email = st.text_input("Novo e-mail", op.get_email(), key="cli_att_email")
            fone = st.text_input("Novo fone", op.get_fone(), key="cli_att_fone")
            senha = st.text_input("Nova senha", op.get_senha(), type="password", key="cli_att_senha")
            if st.button("Atualizar", key="cli_att_btn"):
                try:
                    View.cliente_atualizar(op.get_id(), nome, email, fone, senha)
                    st.success("Cliente atualizado com sucesso!")
                    time.sleep(1.5)
                    st.rerun()
                except Exception as erro:
                    st.error(erro)

    @staticmethod
    def excluir():
        clientes = View.cliente_listar()
        if len(clientes) == 0:
            st.write("Nenhum cliente cadastrado.")
        else:
            op = st.selectbox("Exclusão de Clientes", clientes, key="cli_exc_sel")
            if st.button("Excluir", key="cli_exc_btn"):
                try:
                    View.cliente_excluir(op.get_id())
                    st.success("Cliente excluído com sucesso!")
                    time.sleep(1.5)
                    st.rerun()
                except Exception as erro:
                    st.error(erro)
