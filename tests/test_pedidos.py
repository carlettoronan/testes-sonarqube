from app.pedidos import calcular_total

def test_total_sem_desconto():
    itens = [{"preco": 10, "qtd": 2}]
    assert calcular_total(itens, {"vip": False}, None, 5, "fisico") == 25