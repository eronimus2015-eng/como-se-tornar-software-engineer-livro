"""Capítulo 8: gastos por categoria, armadilhas e objetos válidos."""
from decimal import Decimal, InvalidOperation


def ler_linha(linha):
    """'mercado;50,25' -> ('mercado', Decimal('50.25'))"""
    categoria, valor = linha.split(";")
    return categoria.strip().lower(), Decimal(valor.replace(",", "."))


def somar_por_categoria(linhas):
    totais, invalidas = {}, []
    for numero, linha in enumerate(linhas, start=1):
        if not linha.strip():
            continue
        try:
            categoria, valor = ler_linha(linha)
        except (ValueError, InvalidOperation):
            invalidas.append(numero)
            continue
        totais[categoria] = totais.get(categoria, Decimal(0)) + valor
    ordenado = sorted(totais.items(), key=lambda p: p[1], reverse=True)
    return ordenado, invalidas


dados = ["mercado;50,25", "Transporte;30,00", "",
         "mercado;49,75", "sem valor", "lazer;abc"]
totais, invalidas = somar_por_categoria(dados)
assert totais == [("mercado", Decimal("100.00")),
                  ("transporte", Decimal("30.00"))]
assert invalidas == [5, 6]


# 1. valor padrão mutável é criado uma vez só
def errado(item, lista=[]):
    lista.append(item)
    return lista


errado("a")
assert errado("b") == ["a", "b"]        # surpresa


def certo(item, lista=None):
    lista = [] if lista is None else lista
    lista.append(item)
    return lista


certo("a")
assert certo("b") == ["b"]

# 2. dois nomes, a mesma lista
x = [1, 2]
y = x
y.append(3)
assert x == [1, 2, 3]
z = list(x)                             # cópia
z.append(4)
assert x == [1, 2, 3]

# 3. o intervalo não inclui o fim
assert list(range(1, 4)) == [1, 2, 3]

# 4. "é igual" não é "é o mesmo"
a, b = [1], [1]
assert a == b and a is not b


from dataclasses import dataclass


@dataclass(frozen=True)
class Sessao:
    assunto: str
    minutos: int

    def __post_init__(self):
        if not self.assunto.strip():
            raise ValueError("assunto vazio")
        if self.minutos <= 0:
            raise ValueError("minutos deve ser positivo")


try:
    Sessao("SQL", 0)
    raise SystemExit("deveria recusar")
except ValueError as erro:
    assert "positivo" in str(erro)
