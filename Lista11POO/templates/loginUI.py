import streamlit as st
from views import View

class LoginUI:
    @staticmethod
    def main():
        st.header("Entrar no Sistema")
        email = st.text_input("E-mail")
        senha = st.text_input("Senha", type="password")
        if st.button("Entrar"):
            usuario = View.cliente_autenticar(email, senha)
            if usuario is None: st.error("E-mail ou senha inválidos.")
            else:
                st.session_state["usuario_id"] = usuario["id"]
                st.session_state["usuario_nome"] = usuario["nome"]
                st.session_state["usuario_email"] = usuario["email"]
                st.rerun()
