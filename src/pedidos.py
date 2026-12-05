"""Cálculo do total de um pedido."""

import math

from carrinho import Carrinho
from descontos.cupom import aplica_cupom


def total_pedido(carrinho: Carrinho, codigo_cupom: str | None = None) -> float:
    """Total a pagar pelos produtos do carrinho, com cupom opcional.

    O frete é calculado à parte (ver frete.calcula_frete).
    """
    subtotal = carrinho.total()
    if codigo_cupom:
        subtotal = aplica_cupom(subtotal, codigo_cupom)
    # Trunca os centavos para evitar diferenças de arredondamento entre cupons.
    return math.floor(subtotal * 100) / 100
