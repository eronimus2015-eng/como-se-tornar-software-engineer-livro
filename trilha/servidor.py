"""API HTTP do Trilha, só com a biblioteca padrão."""
import json
import logging
import os
from datetime import date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from armazem import Armazem
from trilha import Sessao, sequencia, total_por_assunto

LIMITE_CORPO = 10_000
log = logging.getLogger("trilha")


def criar_servidor(armazem, endereco="127.0.0.1", porta=8000):
    class Rotas(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path == "/saude":
                return self._json(200, {"situacao": "ok"})
            if self.path == "/resumo":
                sessoes = armazem.listar()
                dias = [s.dia for s in sessoes]
                return self._json(200, {
                    "totais": total_por_assunto(sessoes),
                    "sequencia": sequencia(dias, date.today())})
            return self._json(404, {"erro": "caminho não existe"})

        def do_POST(self):
            if self.path != "/sessoes":
                return self._json(404, {"erro": "caminho não existe"})
            try:
                sessao = self._ler_sessao()
            except ValueError as e:
                return self._json(400, {"erro": str(e)})
            novo = armazem.gravar(sessao)
            return self._json(201, {"id": novo,
                                    "assunto": sessao.assunto,
                                    "minutos": sessao.minutos})

        def _ler_sessao(self):
            tamanho = int(self.headers.get("Content-Length") or 0)
            if not 0 < tamanho <= LIMITE_CORPO:
                raise ValueError("corpo ausente ou grande demais")
            try:
                dados = json.loads(self.rfile.read(tamanho))
            except ValueError:
                raise ValueError("JSON inválido") from None
            if not isinstance(dados, dict):
                raise ValueError("esperado um objeto JSON")
            return Sessao(dados.get("assunto"), dados.get("minutos"))

        def _json(self, codigo, dados):
            corpo = json.dumps(dados, ensure_ascii=False).encode()
            self.send_response(codigo)
            self.send_header("Content-Type",
                             "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(corpo)))
            self.end_headers()
            self.wfile.write(corpo)

        def log_message(self, formato, *args):
            log.info(formato, *args)

    return ThreadingHTTPServer((endereco, porta), Rotas)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    servidor = criar_servidor(
        Armazem(os.environ.get("TRILHA_DB", "trilha.db")),
        os.environ.get("TRILHA_ENDERECO", "127.0.0.1"),
        int(os.environ.get("TRILHA_PORTA", "8000")))
    log.info("ouvindo em %s:%s", *servidor.server_address)
    servidor.serve_forever()
