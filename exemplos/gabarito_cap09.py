"""Gabarito do Capítulo 9."""
from collections import Counter


def dois_ponteiros(ordenada, alvo):              # exercício 1
    i, j = 0, len(ordenada) - 1
    while i < j:
        soma = ordenada[i] + ordenada[j]
        if soma == alvo:
            return i, j
        if soma < alvo:
            i += 1
        else:
            j -= 1
    return None


def primeiro_unico(texto):                       # exercício 2
    vezes = Counter(texto)
    return next((c for c in texto if vezes[c] == 1), None)


def maior_media_3(temps):                        # exercício 3
    if len(temps) < 3:
        return None
    soma = melhor = sum(temps[:3])
    for i in range(3, len(temps)):
        soma += temps[i] - temps[i - 3]          # entra um, sai um
        melhor = max(melhor, soma)
    return melhor / 3


assert dois_ponteiros([2, 7, 11, 15], 18) == (1, 2)
assert primeiro_unico("arara azul") == " "
assert primeiro_unico("aabb") is None
assert maior_media_3([20, 25, 30, 35, 10]) == 30
