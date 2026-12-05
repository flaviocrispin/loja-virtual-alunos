"""Validação de CPF."""


def cpf_valido(cpf: str) -> bool:
    """True se `cpf` tiver 11 dígitos e dígitos verificadores corretos.

    Aceita o CPF com ou sem máscara. CPFs com todos os dígitos iguais
    (ex.: 111.111.111-11) passam no cálculo, mas são inválidos.
    """
    digitos = [int(c) for c in cpf if c.isdigit()]
    if len(digitos) != 11 or len(set(digitos)) == 1:
        return False
    for pos in (9, 10):
        soma = sum(d * peso for d, peso in zip(digitos[:pos], range(pos + 1, 1, -1)))
        dv = (soma * 10) % 11 % 10
        if digitos[pos] != dv:
            return False
    return True
