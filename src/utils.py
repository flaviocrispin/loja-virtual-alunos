"""Funções auxiliares usadas em todo o projeto."""

from decimal import ROUND_HALF_UP, Decimal


def arredonda_moeda(valor: float) -> float:
    """Arredonda um valor em reais para duas casas decimais (meio para cima)."""
    return float(Decimal(str(valor)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def formata_moeda(valor: float) -> str:
    """Formata no padrão brasileiro: 1234.5 -> 'R$ 1.234,50'."""
    texto = f"{arredonda_moeda(valor):,.2f}"
    return "R$ " + texto.replace(",", "X").replace(".", ",").replace("X", ".")


def eh_inteiro_positivo(valor) -> bool:
    """True se `valor` for um int (bool não conta) maior que zero."""
    return isinstance(valor, int) and not isinstance(valor, bool) and valor > 0
