import streamlit as st
import pandas as pd
from views import View

class ManterClienteUI:
    @staticmethod
    def main():
        st.header("Cadastro de Clientes")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with tab1:
            clientes = View.cliente_listar()
            if clientes: st.dataframe(pd.DataFrame([{"ID": c.get_id(), "Nome": c.get_nome(), "E-mail": c.get_email(), "Telefone": c.get_fone()} for c in clientes]), hide_index=True)
            else: st.info("Nenhum cliente cadastrado.")
        with tab2:
            nome = st.text_input("Nome", key="cli_ins_nome")
            email = st.text_input("E-mail", key="cli_ins_email")
            fone = st.text_input("Telefone", key="cli_ins_fone")
            senha = st.text_input("Senha", type="password", key="cli_ins_senha")
            if st.button("Inserir Cliente"):
                try:
                    View.cliente_inserir(nome, email, fone, senha)
                    st.success("Cliente inserido!")
                    st.rerun()
                except Exception as e: st.error(str(e))
        with tab3:
            clientes = View.cliente_listar()
            if clientes:
                op = st.selectbox("Selecione o cliente", clientes, key="cli_upd_sel")
                nome = st.text_input("Novo nome", value=op.get_nome(), key="cli_upd_nome")
                email = st.text_input("Novo e-mail", value=op.get_email(), key="cli_upd_email")
                fone = st.text_input("Novo telefone", value=op.get_fone(), key="cli_upd_fone")
                senha = st.text_input("Nova senha", value=op.get_senha(), type="password", key="cli_upd_senha")
                if st.button("Atualizar Cliente"):
                    View.cliente_atualizar(op.get_id(), nome, email, fone, senha)
                    st.success("Cliente atualizado!")
                    st.rerun()
        with tab4:
            clientes = [c for c in View.cliente_listar() if c.get_email() != "admin"]
            if clientes:
                op = st.selectbox("Selecione o cliente para excluir", clientes, key="cli_del_sel")
                if st.button("Excluir Cliente"):
                    View.cliente_excluir(op.get_id())
                    st.success("Cliente excluído!")
                    st.rerun()
