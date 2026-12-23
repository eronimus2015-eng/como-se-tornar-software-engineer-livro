"""Capítulo 9: busca, dicionário, pilha e recursão."""
def busca_binaria(ordenada, alvo):
    ini, fim = 0, len(ordenada) - 1
    while ini <= fim:
        meio = (ini + fim) // 2
        if ordenada[meio] == alvo:
            return meio
        if ordenada[meio] < alvo:
            ini = meio + 1
        else:
            fim = meio - 1
    return None


v = [2, 5, 8, 12, 23, 38]
assert busca_binaria(v, 23) == 4
assert busca_binaria(v, 7) is None
assert busca_binaria([], 1) is None


def dois_lento(nums, alvo):                 # O(n²)
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == alvo:
                return i, j
    return None


def dois_rapido(nums, alvo):                # O(n)
    visto = {}
    for i, n in enumerate(nums):
        if alvo - n in visto:
            return visto[alvo - n], i
        visto[n] = i
    return None


for f in (dois_lento, dois_rapido):
    assert f([2, 7, 11, 15], 9) == (0, 1)
    assert f([3, 3], 6) == (0, 1)
    assert f([1, 2], 10) is None


def equilibrado(texto):
    pares = {")": "(", "]": "[", "}": "{"}
    pilha = []
    for c in texto:
        if c in pares.values():
            pilha.append(c)
        elif c in pares:
            if not pilha or pilha.pop() != pares[c]:
                return False
    return not pilha


assert equilibrado("f(a[0], {b: 1})")
assert not equilibrado("(]")
assert not equilibrado("((")


def tamanho(no):
    """no é um arquivo (int) ou uma pasta (dict)."""
    if isinstance(no, int):
        return no
    return sum(tamanho(filho) for filho in no.values())


pasta = {"a.txt": 10, "fotos": {"1.jpg": 200, "2.jpg": 300}}
assert tamanho(pasta) == 510
