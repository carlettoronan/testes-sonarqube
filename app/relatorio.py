def gerar_relatorio(vendas):
    if not vendas:
        return {"total": 0, "media": 0}

    total = sum(venda["valor"] for venda in vendas)
    media = total / len(vendas)

    return {"total": total, "media": media}


def relatorio_mensal(vendas):
    return gerar_relatorio(vendas)


def relatorio_semanal(vendas):
    return gerar_relatorio(vendas)