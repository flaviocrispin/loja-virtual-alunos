"""Cálculo de frete."""

from erros import PesoInvalido
from utils import arredonda_moeda

TARIFA_POR_KG = 2.5
FRETE_GRATIS_A_PARTIR_DE = 150.0


def calcula_frete(total: float, peso: float) -> float:
    """Frete, em reais, de um pedido com valor `total` e `peso` em kg.

    Pedidos a partir de R$ 150 têm frete grátis.
    Lança PesoInvalido (um ValueError) se o peso for negativo.
    """
    if peso < 0:
        raise PesoInvalido(f"Peso negativo: {peso}")
    if total >= FRETE_GRATIS_A_PARTIR_DE:
        return 0.0
    return arredonda_moeda(peso * TARIFA_POR_KG)
