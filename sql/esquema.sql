CREATE TABLE assunto (
  id    INTEGER PRIMARY KEY,
  nome  TEXT NOT NULL UNIQUE
);

CREATE TABLE sessao (
  id          INTEGER PRIMARY KEY,
  assunto_id  INTEGER NOT NULL REFERENCES assunto(id),
  minutos     INTEGER NOT NULL CHECK (minutos > 0),
  dia         TEXT    NOT NULL
);
