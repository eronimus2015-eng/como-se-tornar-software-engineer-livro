"""Gabarito do Capítulo 8."""
def senha_fraca(s):
    problemas = []
    if len(s) < 12:
        problemas.append("tem menos de 12 caracteres")
    if s.isalpha():
        problemas.append("tem só letras")
    if s.lower() == "senha123456":
        problemas.append("está entre as mais comuns")
    return problemas


assert senha_fraca("abc") == ["tem menos de 12 caracteres",
                              "tem só letras"]
assert senha_fraca("quatro-palavras-ao-acaso") == []
