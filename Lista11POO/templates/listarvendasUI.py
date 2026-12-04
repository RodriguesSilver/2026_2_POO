import streamlit as st
import pandas as pd
from views import View


class ListarVendasUI:
    @staticmethod
    def main():
        st.header("Vendas Realizadas")
        vendas = View.venda_listar()
        if len(vendas) == 0:
            st.write("Nenhuma venda realizada até o momento.")
            return

        for v in vendas:
            cli = View.cliente_listar_id(v.get_id_cliente())
            nome_cli = cli.get_nome() if cli else "Cliente removido"
            with st.expander(f"Venda #{v.get_id()} — Cliente: {nome_cli} — {v.get_data().strftime('%d/%m/%Y %H:%M')} — Total: R$ {v.get_total():.2f}"):
                itens = View.vendaitem_listar_venda(v.get_id())
                dic = []
                for vi in itens:
                    prod = View.produto_listar_id(vi.get_id_produto())
                    dic.append({
                        "produto": prod.get_descricao() if prod else "Desconhecido",
                        "qtd": vi.get_qtd(),
                        "preco_unitario": vi.get_preco(),
                        "subtotal": vi.get_qtd() * vi.get_preco()
                    })
                st.dataframe(pd.DataFrame(dic), hide_index=True)
