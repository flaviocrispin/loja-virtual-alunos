import pytest

from cep import cep_valido


@pytest.mark.parametrize("cep, esperado", [
    ("01310-100", True),
    ("01310100", True),
    ("1310-100", False),
    ("ABCDE-FGH", False),
])
def test_cep_valido(cep, esperado):
    assert cep_valido(cep) is esperado
