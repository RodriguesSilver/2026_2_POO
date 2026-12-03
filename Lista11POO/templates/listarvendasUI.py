import streamlit as st
import pandas as pd
from views import View
from models.cliente import ClienteDAO

class ListarVendasUI:
    @staticmethod
    def main():
        st.header("Relatório Geral de Vendas")
        vendas = View.vendas_listar_todas()
        if not vendas:
            st.info("Nenhuma venda realizada até o momento.")
            return
        for v in vendas:
            cliente = ClienteDAO.listar_id(v.get_id_cliente())
            nome_cliente = cliente.get_nome() if cliente else "Desconhecido"
            with st.expander(f"Pedido #{v.get_id()} | Cliente: {nome_cliente} | Data: {v.get_data().strftime('%d/%m/%Y %H:%M')} | Total: R$ {v.get_total():.2f}"):
                itens = View.venda_listar_itens(v.get_id())
                dados = [{"Produto": (View.produto_listar_id(i.get_id_produto()).get_descricao() if View.produto_listar_id(i.get_id_produto()) else f"Produto #{i.get_id_produto()}"), "Quantidade": i.get_qtd(), "Preço Unit. (R$)": f"{i.get_preco():.2f}", "Subtotal (R$)": f"{i.get_qtd() * i.get_preco():.2f}"} for i in itens]
                st.dataframe(pd.DataFrame(dados), hide_index=True)
