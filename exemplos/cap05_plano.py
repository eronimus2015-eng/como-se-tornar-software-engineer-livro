"""Capítulo 5: semanas de estudo até a meta."""
def semanas_ate(horas_necessarias, horas_semana, folga=0.15):
    """Semanas de calendário, com uma folga para semanas perdidas."""
    efetivas = horas_semana * (1 - folga)
    return round(horas_necessarias / efetivas)


for h in (6, 12, 20, 30):
    s = semanas_ate(900, h)
    print(f"{h:2} h por semana: {s} semanas (~{s / 4.35:.0f} meses)")

assert semanas_ate(900, 12) == 88
