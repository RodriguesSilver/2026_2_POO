import streamlit as st
from views import View

class ReajustarPrecoUI:
    @staticmethod
    def main():
        st.header("Reajustar Preço de Produtos")
        percentual = st.number_input("Percentual de reajuste (%)", value=10.0, step=1.0)
        if st.button("Aplicar Reajuste"):
            View.produto_reajustar(percentual)
            st.success(f"Preços reajustados em {percentual}%!")
