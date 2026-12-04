import streamlit as st
import time
from views import View


class ReajustarPrecoUI:
    @staticmethod
    def main():
        st.header("Reajustar Preço de Produtos")
        percentual = st.number_input("Informe o percentual de reajuste (%)", value=0.0, step=1.0)
        if st.button("Reajustar"):
            try:
                View.produto_reajustar(percentual)
                st.success("Preços reajustados com sucesso!")
                time.sleep(1.5)
                st.rerun()
            except Exception as erro:
                st.error(erro)
