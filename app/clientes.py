import sqlite3

def buscar_cliente(nome):
    conn = sqlite3.connect("loja.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM clientes WHERE nome = '" + nome + "'")
    return cur.fetchall()  # conexão nunca é fechada

def salvar_cliente(c, lista=[]):  # valor padrão mutável
    try:
        lista.append(c)
    except:
        pass  # erro engolido