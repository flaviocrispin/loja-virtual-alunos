import pytest

from erros import PesoInvalido
from frete import calcula_frete


@pytest.mark.parametrize("total, esperado", [
    (149.99, 7.50),   # abaixo do limite: frete normal (3 kg x R$ 2,50)
    (150.00, 0.0),    # exatamente no limite: frete grátis
    (200.00, 0.0),    # acima do limite
])
def test_frete_gratis_a_partir_de_150(total, esperado):
    assert calcula_frete(total=total, peso=3) == esperado


def test_peso_zero_nao_cobra_frete():
    assert calcula_frete(total=50.0, peso=0) == 0.0


def test_peso_negativo_lanca_value_error():
    with pytest.raises(ValueError):
        calcula_frete(total=50.0, peso=-1)


def test_peso_negativo_usa_excecao_do_projeto():
    with pytest.raises(PesoInvalido):
        calcula_frete(total=50.0, peso=-1)
