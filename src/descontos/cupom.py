"""Cupons de desconto percentual."""

from erros import CupomInvalido
from utils import arredonda_moeda

CUPONS = {
    "PROMO10": 0.10,
    "BEMVINDO5": 0.05,
}


def aplica_cupom(valor: float, codigo: str) -> float:
    """Aplica o cupom `codigo` sobre `valor` e devolve o valor com desconto.

    O código não diferencia maiúsculas de minúsculas.
    Lança CupomInvalido se o cupom não existir.
    """
    codigo_normalizado = codigo.strip().upper()
    if codigo_normalizado not in CUPONS:
        raise CupomInvalido(f"Cupom inexistente: {codigo!r}")
    desconto = CUPONS[codigo_normalizado]
    return arredonda_moeda(valor * (1 - desconto))
