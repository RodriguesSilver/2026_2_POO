import streamlit as st
import pandas as pd
from views import View


class MinhasComprasUI:
    @staticmethod
    def main():
        st.header("Minhas Compras")
        id_cliente = st.session_state["cliente_id"]
        vendas = View.venda_listar_cliente(id_cliente)
        if len(vendas) == 0:
            st.write("Você ainda não realizou nenhuma compra.")
            return

        for v in vendas:
            with st.expander(f"Pedido #{v.get_id()} — {v.get_data().strftime('%d/%m/%Y %H:%M')} — Total: R$ {v.get_total():.2f}"):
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
