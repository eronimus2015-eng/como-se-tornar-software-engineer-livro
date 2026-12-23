"""Capítulo 21: juntar intervalos."""
def juntar(intervalos):
    resultado = []
    for inicio, fim in sorted(intervalos):
        if resultado and inicio <= resultado[-1][1]:
            anterior = resultado[-1]
            resultado[-1] = (anterior[0], max(anterior[1], fim))
        else:
            resultado.append((inicio, fim))
    return resultado


assert juntar([(9, 10), (13, 14), (9, 11)]) == [(9, 11), (13, 14)]
assert juntar([]) == []
assert juntar([(9, 10), (10, 11)]) == [(9, 11)]      # encostadas
assert juntar([(9, 17), (10, 11)]) == [(9, 17)]      # uma dentro
