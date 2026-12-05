"""Validação de CEP."""

import re

_FORMATO_CEP = re.compile(r"\d{5}-?\d{3}")


def cep_valido(cep: str) -> bool:
    """True para CEP com 8 dígitos, com ou sem hífen (ex.: 01310-100)."""
    return _FORMATO_CEP.fullmatch(cep) is not None
