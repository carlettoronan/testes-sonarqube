from app.relatorio import (
    gerar_relatorio,
    relatorio_mensal,
    relatorio_semanal,
)


def test_relatorio_com_vendas():
    vendas = [{"valor": 100}, {"valor": 200}]

    assert gerar_relatorio(vendas) == {
        "total": 300,
        "media": 150,
    }


def test_relatorio_sem_vendas():
    assert gerar_relatorio([]) == {
        "total": 0,
        "media": 0,
    }


def test_relatorios_mensal_e_semanal():
    vendas = [{"valor": 50}, {"valor": 150}]

    esperado = {"total": 200, "media": 100}

    assert relatorio_mensal(vendas) == esperado
    assert relatorio_semanal(vendas) == esperado