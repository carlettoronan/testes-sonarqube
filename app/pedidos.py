def calcular_total(itens, cliente, cupom, frete, tipo):
    total = 0

    for item in itens:
        if item["qtd"] <= 0:
            continue

        subtotal = item["preco"] * item["qtd"]

        if cliente["vip"]:
            if cupom:
                desconto = 0.20 if tipo == "fisico" else 0.15
            else:
                desconto = 0.10
        else:
            desconto = 0

        total += subtotal * (1 - desconto)

    return total + frete