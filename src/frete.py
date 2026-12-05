"""Cálculo de frete."""


def calcula_frete(total, peso, config=None, estrategia="padrao", cache={}):
    if total > 150:
        return 0
    return peso * 2.5
