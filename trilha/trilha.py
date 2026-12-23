"""Regras do Trilha. Não conhece banco nem web."""
from collections import Counter
from dataclasses import dataclass, field
from datetime import date, timedelta

MAXIMO_MINUTOS = 720


@dataclass(frozen=True)
class Sessao:
    assunto: str
    minutos: int
    dia: date = field(default_factory=date.today)

    def __post_init__(self):
        if not isinstance(self.assunto, str) or not self.assunto.strip():
            raise ValueError("assunto é obrigatório")
        if len(self.assunto) > 60:
            raise ValueError("assunto deve ter até 60 letras")
        if type(self.minutos) is not int:
            raise ValueError("minutos deve ser número inteiro")
        if not 1 <= self.minutos <= MAXIMO_MINUTOS:
            raise ValueError(f"minutos deve ir de 1 a {MAXIMO_MINUTOS}")


def total_por_assunto(sessoes):
    totais = Counter()
    for s in sessoes:
        totais[s.assunto] += s.minutos
    return dict(totais.most_common())


def sequencia(dias, hoje):
    """Dias seguidos de estudo até hoje, ou até ontem."""
    dias = set(dias)
    atual = hoje if hoje in dias else hoje - timedelta(days=1)
    total = 0
    while atual in dias:
        total += 1
        atual -= timedelta(days=1)
    return total
