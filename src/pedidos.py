"""Cálculo do total de um pedido."""

from carrinho import Carrinho
from descontos.cupom import aplica_cupom
from utils import arredonda_moeda


def total_pedido(
    carrinho: Carrinho,
    codigo_cupom: str | None = None,
    primeiro_pedido: bool = False,
) -> float:
    """Total a pagar pelos produtos do carrinho, com cupom opcional.

    `primeiro_pedido` indica se é o primeiro pedido do cliente (exigido
    por alguns cupons). O frete é calculado à parte (ver frete.calcula_frete).
    """
    subtotal = carrinho.total()
    if codigo_cupom:
        subtotal = aplica_cupom(subtotal, codigo_cupom, primeiro_pedido)
    return arredonda_moeda(subtotal)
