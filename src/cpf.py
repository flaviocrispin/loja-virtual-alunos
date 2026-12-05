"""Validação de CPF."""


def cpf_valido(cpf: str) -> bool:
    digitos = [int(c) for c in cpf if c.isdigit()]
    if len(digitos) != 11:
        return False
    for pos in (9, 10):
        soma = sum(d * peso for d, peso in zip(digitos[:pos], range(pos + 1, 1, -1)))
        dv = (soma * 10) % 11 % 10
        if digitos[pos] != dv:
            return False
    return True
