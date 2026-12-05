from frete import calcula_frete


def test_calcula_frete():
    assert calcula_frete(total=200, peso=3) is not None
