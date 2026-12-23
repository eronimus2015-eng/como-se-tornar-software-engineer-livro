# Como se tornar um Software Engineer: código do livro

Exemplos do livro *Como se tornar um Software Engineer*, de Luiz Cesar de Lima (dezembro de 2026). O texto do livro não está neste repositório.

## Executar

Requer Python 3.10 ou superior. Os exemplos usam só a biblioteca padrão.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install pytest
python -m pytest -q
```

## Trilha, o projeto-guia

Registra sessões de estudo, soma minutos por assunto e mostra a sequência de dias.

```bash
cd trilha
python servidor.py
```

Em outro terminal:

```bash
curl -s -X POST localhost:8000/sessoes \
     -H 'Content-Type: application/json' \
     -d '{"assunto": "SQL", "minutos": 45}'
curl -s localhost:8000/resumo
```

As regras (`trilha.py`) não conhecem banco nem web. O armazenamento fica em `armazem.py`, e a API, em `servidor.py`.

**Limites conhecidos:** um só usuário, sem login. O servidor usa `http.server`, que é didático e não serve para produção.

## Conteúdo

| Caminho | Assunto |
|---|---|
| `exemplos/` | Programas dos capítulos 5, 8, 9, 12, 20, 21 e 23, problemas e gabarito |
| `trilha/` | Projeto do Capítulo 15, com testes e contêiner |
| `web/` | Página do Capítulo 11. Precisa ser servida junto com a API |
| `sql/` | Esquema e consultas do Capítulo 12 |
| `scripts/copia.sh` | Cópia datada de uma pasta (Capítulo 7) |
