"""Cupons de desconto percentual."""

from erros import CupomInvalido
from utils import arredonda_moeda

CUPONS = {
    "PROMO10": 0.10,
    "BEMVINDO5": 0.05,
    "PRIMEIRACOMPRA": 0.15,
}

CUPONS_SO_PRIMEIRO_PEDIDO = {"PRIMEIRACOMPRA"}


def aplica_cupom(valor: float, codigo: str, primeiro_pedido: bool = False) -> float:
    """Aplica o cupom `codigo` sobre `valor` e devolve o valor com desconto.

    O código não diferencia maiúsculas de minúsculas.
    Lança CupomInvalido se o cupom não existir ou se for exclusivo do
    primeiro pedido e `primeiro_pedido` for False.
    """
    codigo_normalizado = codigo.strip().upper()
    if codigo_normalizado not in CUPONS:
        raise CupomInvalido(f"Cupom inexistente: {codigo!r}")
    if codigo_normalizado in CUPONS_SO_PRIMEIRO_PEDIDO and not primeiro_pedido:
        raise CupomInvalido(f"Cupom {codigo_normalizado} vale só no primeiro pedido")
    desconto = CUPONS[codigo_normalizado]
    return arredonda_moeda(valor * (1 - desconto))
