from app.pedidos import calcular_total


def test_total_sem_desconto():
    itens = [{"preco": 10, "qtd": 2}]
    assert calcular_total(itens, {"vip": False}, None, 5, "fisico") == 25


def test_desconto_cliente_vip():
    itens = [{"preco": 100, "qtd": 1}]
    assert calcular_total(itens, {"vip": True}, None, 0, "fisico") == 90


def test_desconto_vip_com_cupom():
    itens = [{"preco": 100, "qtd": 1}]
    assert calcular_total(itens, {"vip": True}, "CUPOM", 0, "fisico") == 80


def test_item_com_quantidade_zero():
    itens = [{"preco": 100, "qtd": 0}]
    assert calcular_total(itens, {"vip": False}, None, 5, "fisico") == 5