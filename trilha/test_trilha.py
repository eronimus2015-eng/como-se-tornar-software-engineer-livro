from datetime import date

import pytest

from trilha import Sessao, sequencia, total_por_assunto

HOJE = date(2027, 3, 10)


def dia(n):
    return date(2027, 3, n)


def test_soma_e_ordena_do_maior_para_o_menor():
    s = [Sessao("Git", 20), Sessao("SQL", 30), Sessao("SQL", 15)]
    total = total_por_assunto(s)
    assert list(total.items()) == [("SQL", 45), ("Git", 20)]


@pytest.mark.parametrize("minutos", [0, -1, 721, 1.5, "30", True])
def test_recusa_minutos_invalidos(minutos):
    with pytest.raises(ValueError):
        Sessao("SQL", minutos)


@pytest.mark.parametrize("assunto", ["", "   ", None, "x" * 61])
def test_recusa_assunto_invalido(assunto):
    with pytest.raises(ValueError):
        Sessao(assunto, 30)


@pytest.mark.parametrize("dias, esperado", [
    ([], 0),
    ([dia(10)], 1),
    ([dia(8), dia(9), dia(10)], 3),
    ([dia(8), dia(9)], 2),                # ainda não estudou hoje
    ([dia(7), dia(8)], 0),                # pulou ontem
    ([dia(10), dia(10), dia(9)], 2),      # duas sessões no mesmo dia
    ([dia(6), dia(9), dia(10)], 2),       # buraco no meio
])
def test_sequencia(dias, esperado):
    assert sequencia(dias, HOJE) == esperado
