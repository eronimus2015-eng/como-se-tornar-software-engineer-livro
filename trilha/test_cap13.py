from trilha import Sessao, total_por_assunto
import pytest


def test_soma_minutos_do_mesmo_assunto():
    sessoes = [Sessao("SQL", 30), Sessao("SQL", 15)]
    assert total_por_assunto(sessoes) == {"SQL": 45}


def test_lista_vazia_devolve_vazio():
    assert total_por_assunto([]) == {}


@pytest.mark.parametrize("minutos", [0, -1])
def test_recusa_minutos_nao_positivos(minutos):
    with pytest.raises(ValueError):
        Sessao("SQL", minutos)
