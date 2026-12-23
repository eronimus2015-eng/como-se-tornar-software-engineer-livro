"""Capítulo 23: pacote anual CLT e equivalente PJ (valores brutos)."""
def pacote_clt(salario, beneficios_mes=0):
    """Valor bruto anual: 12 salários, 13º, terço e FGTS."""
    salarios = salario * (12 + 1 + 1 / 3)
    fgts = salarios * 0.08
    return salarios + fgts + beneficios_mes * 12


def pj_equivalente(salario, beneficios_mes=0, meses_pagos=11):
    """Nota mensal que iguala o bruto, com 1 mês sem faturar."""
    return pacote_clt(salario, beneficios_mes) / meses_pagos


assert round(pacote_clt(5000)) == 72000
assert round(pj_equivalente(5000)) == 6545
assert round(pj_equivalente(5000, beneficios_mes=1200)) == 7855
