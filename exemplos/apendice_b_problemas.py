"""Apêndice B: soluções dos problemas 20 e 25."""
def maior_lucro(precos):                  # problema 20, O(n)
    menor, melhor = float("inf"), 0
    for p in precos:
        menor = min(menor, p)             # melhor dia para comprar
        melhor = max(melhor, p - menor)   # vender hoje
    return melhor


assert maior_lucro([7, 1, 5, 3, 6, 4]) == 5
assert maior_lucro([5, 4, 3]) == 0
assert maior_lucro([]) == 0


from collections import OrderedDict


class CacheRecente:                       # problema 25, O(1)
    def __init__(self, capacidade):
        if capacidade < 1:
            raise ValueError("capacidade deve ser positiva")
        self._cap = capacidade
        self._dados = OrderedDict()

    def ler(self, chave, padrao=None):
        if chave not in self._dados:
            return padrao
        self._dados.move_to_end(chave)    # virou o mais recente
        return self._dados[chave]

    def gravar(self, chave, valor):
        self._dados[chave] = valor
        self._dados.move_to_end(chave)
        if len(self._dados) > self._cap:
            self._dados.popitem(last=False)   # sai o mais antigo


c = CacheRecente(2)
c.gravar("a", 1)
c.gravar("b", 2)
c.ler("a")
c.gravar("c", 3)                          # "b" era o mais antigo
assert c.ler("b") is None and c.ler("a") == 1 and c.ler("c") == 3
