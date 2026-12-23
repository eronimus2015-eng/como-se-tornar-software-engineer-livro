import json
import threading
import urllib.error
import urllib.request

import pytest

from armazem import Armazem
from servidor import criar_servidor


@pytest.fixture
def base(tmp_path):
    s = criar_servidor(Armazem(tmp_path / "t.db"), porta=0)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{s.server_address[1]}"
    s.shutdown()
    s.server_close()


def chamar(url, corpo=None):
    dados = None if corpo is None else corpo.encode()
    try:
        with urllib.request.urlopen(url, data=dados, timeout=5) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        return e.code, json.load(e)


def test_registra_e_resume(base):
    for minutos in (45, 15):
        codigo, _ = chamar(f"{base}/sessoes", json.dumps(
            {"assunto": "SQL", "minutos": minutos}))
        assert codigo == 201
    assert chamar(f"{base}/resumo") == (
        200, {"totais": {"SQL": 60}, "sequencia": 1})


@pytest.mark.parametrize("corpo", [
    "isto não é json", "[]", "{}",
    '{"assunto": "SQL", "minutos": -5}',
    '{"assunto": "", "minutos": 30}',
])
def test_recusa_sem_gravar(base, corpo):
    codigo, resposta = chamar(f"{base}/sessoes", corpo)
    assert codigo == 400 and resposta["erro"]
    assert chamar(f"{base}/resumo")[1]["totais"] == {}


def test_caminho_desconhecido(base):
    assert chamar(f"{base}/nada")[0] == 404
