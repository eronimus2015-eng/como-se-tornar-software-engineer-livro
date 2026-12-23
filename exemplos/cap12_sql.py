"""Capítulo 12: SQLite, transação e agregação."""
import sqlite3

con = sqlite3.connect(":memory:")
con.execute("PRAGMA foreign_keys = ON")
con.executescript("""
CREATE TABLE assunto (id INTEGER PRIMARY KEY,
                      nome TEXT NOT NULL UNIQUE);
CREATE TABLE sessao (id INTEGER PRIMARY KEY,
  assunto_id INTEGER NOT NULL REFERENCES assunto(id),
  minutos INTEGER NOT NULL CHECK (minutos > 0),
  dia TEXT NOT NULL);
""")


def registrar(con, assunto, minutos, dia):
    with con:                               # transação
        con.execute(
            "INSERT INTO assunto(nome) VALUES (?) "
            "ON CONFLICT(nome) DO NOTHING", (assunto,))
        con.execute(
            "INSERT INTO sessao(assunto_id, minutos, dia) "
            "SELECT id, ?, ? FROM assunto WHERE nome = ?",
            (minutos, dia, assunto))


registrar(con, "SQL", 45, "2027-01-04")
registrar(con, "SQL", 30, "2027-01-05")
registrar(con, "Git", 20, "2027-01-05")
linhas = con.execute("""
  SELECT a.nome, SUM(s.minutos) FROM sessao s
  JOIN assunto a ON a.id = s.assunto_id
  GROUP BY a.nome ORDER BY 2 DESC""").fetchall()
assert linhas == [("SQL", 75), ("Git", 20)]

try:
    registrar(con, "Redes", -5, "2027-01-06")
    raise SystemExit("deveria recusar")
except sqlite3.IntegrityError:
    pass
# a transação desfez também a criação do assunto
assert con.execute("SELECT COUNT(*) FROM assunto").fetchone()[0] == 2
