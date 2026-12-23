"""Grava e lê sessões em SQLite."""
import sqlite3
from contextlib import closing
from datetime import date

from trilha import Sessao


class Armazem:
    def __init__(self, caminho):
        self._caminho = caminho
        with closing(self._abrir()) as con, con:
            con.execute("""
              CREATE TABLE IF NOT EXISTS sessao (
                id      INTEGER PRIMARY KEY,
                assunto TEXT    NOT NULL,
                minutos INTEGER NOT NULL CHECK (minutos > 0),
                dia     TEXT    NOT NULL)""")

    def _abrir(self):
        return sqlite3.connect(self._caminho, timeout=10)

    def gravar(self, s):
        with closing(self._abrir()) as con, con:
            cur = con.execute(
                "INSERT INTO sessao(assunto, minutos, dia) "
                "VALUES (?, ?, ?)",
                (s.assunto, s.minutos, s.dia.isoformat()))
            return cur.lastrowid

    def listar(self):
        with closing(self._abrir()) as con:
            linhas = con.execute(
                "SELECT assunto, minutos, dia FROM sessao "
                "ORDER BY dia, id").fetchall()
        return [Sessao(a, m, date.fromisoformat(d))
                for a, m, d in linhas]
