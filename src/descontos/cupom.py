"""Cupons de desconto."""

from erros import CupomInvalido
from utils import arredonda_moeda

CUPONS = {
    "PROMO10": 0.10,
    "BEMVINDO5": 0.05,
}

CUPONS_VALOR_FIXO = {
    "DEZREAIS": 10.0,
}


def aplica_cupom(valor: float, codigo: str) -> float:
    """Aplica o cupom `codigo` sobre `valor` e devolve o valor com desconto.

    Cupons percentuais descontam uma fração do valor; cupons de valor fixo
    descontam um valor em reais, sem deixar o total negativo.
    O código não diferencia maiúsculas de minúsculas.
    Lança CupomInvalido se o cupom não existir.
    """
    codigo_normalizado = codigo.strip().upper()
    if codigo_normalizado in CUPONS_VALOR_FIXO:
        return arredonda_moeda(max(valor - CUPONS_VALOR_FIXO[codigo_normalizado], 0.0))
    if codigo_normalizado not in CUPONS:
        raise CupomInvalido(f"Cupom inexistente: {codigo!r}")
    desconto = CUPONS[codigo_normalizado]
    return arredonda_moeda(valor * (1 - desconto))
