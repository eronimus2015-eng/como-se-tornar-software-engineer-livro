"""Capítulo 20: diagnóstico da busca de vagas."""
def diagnosticar(candidaturas, conversas, tecnicas, propostas):
    """Aponta a primeira etapa fora da referência deste livro."""
    if candidaturas < 30:
        return "Poucos dados: continue até 30 candidaturas."
    if conversas / candidaturas < 0.05:
        return "Currículo ou alvo: poucas viram conversa."
    if conversas >= 5 and tecnicas / conversas < 0.4:
        return "Primeira conversa: treine a apresentação."
    if tecnicas >= 5 and propostas == 0:
        return "Etapa técnica: treine problemas e explicação."
    return "Funil saudável: mantenha o ritmo."


assert "alvo" in diagnosticar(80, 2, 1, 0)
assert "apresentação" in diagnosticar(60, 8, 2, 0)
assert "técnica" in diagnosticar(60, 9, 6, 0)


def chance(n, p):
    return 1 - (1 - p) ** n


for n in (10, 50, 100, 150):
    print(f"{n:3} candidaturas: {chance(n, 0.02):.0%}")

assert round(chance(50, 0.02), 2) == 0.64
assert round(chance(50, 0.04), 2) == 0.87
