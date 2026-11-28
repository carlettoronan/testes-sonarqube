def relatorio_mensal(vendas):
    total = 0
    for v in vendas:
        total += v["valor"]
    media = total / len(vendas)  # quebra se a lista for vazia
    return {"total": total, "media": media}

def relatorio_semanal(vendas):  # cópia quase idêntica
    total = 0
    for v in vendas:
        total += v["valor"]
    media = total / len(vendas)
    return {"total": total, "media": media}