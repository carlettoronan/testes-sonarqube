import sqlite3
from contextlib import closing


def buscar_cliente(nome):
    with closing(sqlite3.connect("loja.db")) as conn:
        cur = conn.cursor()
        cur.execute(
            "SELECT * FROM clientes WHERE nome = ?",
            (nome,)
        )
        return cur.fetchall()


def salvar_cliente(c, lista=None):
    if lista is None:
        lista = []

    lista.append(c)
    return lista