"""Cálculo de frete."""

from utils import arredonda_moeda

TARIFA_POR_KG = 2.5


def calcula_frete(total: float, peso: float) -> float:
    """Frete, em reais, de um pedido com valor `total` e `peso` em kg.

    Hoje o frete depende apenas do peso.
    """
    return arredonda_moeda(peso * TARIFA_POR_KG)
