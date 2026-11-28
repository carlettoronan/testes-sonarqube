import sqlite3

from app.clientes import buscar_cliente, salvar_cliente


def test_buscar_cliente_com_nome_comum(tmp_path, monkeypatch):
    banco = tmp_path / "loja.db"

    conn = sqlite3.connect(banco)
    conn.execute("CREATE TABLE clientes (nome TEXT)")
    conn.execute("INSERT INTO clientes VALUES ('João')")
    conn.commit()
    conn.close()

    monkeypatch.chdir(tmp_path)

    assert buscar_cliente("João") == [("João",)]


def test_buscar_cliente_com_tentativa_sql_injection(tmp_path, monkeypatch):
    banco = tmp_path / "loja.db"

    conn = sqlite3.connect(banco)
    conn.execute("CREATE TABLE clientes (nome TEXT)")
    conn.execute("INSERT INTO clientes VALUES ('João')")
    conn.commit()
    conn.close()

    monkeypatch.chdir(tmp_path)

    resultado = buscar_cliente("' OR '1'='1")
    assert resultado == []


def test_salvar_cliente_nao_compartilha_lista():
    lista1 = salvar_cliente("João")
    lista2 = salvar_cliente("Maria")

    assert lista1 == ["João"]
    assert lista2 == ["Maria"]