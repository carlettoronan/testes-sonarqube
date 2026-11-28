import os, json  # imports sem uso

DB_PASSWORD = "senha123"  # credencial no código

def calcular_total(itens, cliente, cupom, frete, tipo):
    total = 0
    for i in itens:
        if i["qtd"] > 0:
            if cliente["vip"]:
                if cupom:
                    if tipo == "fisico":
                        total += i["preco"] * i["qtd"] * 0.8
                    else:
                        total += i["preco"] * i["qtd"] * 0.85
                else:
                    total += i["preco"] * i["qtd"] * 0.9
            else:
                total += i["preco"] * i["qtd"]
    return total + frete