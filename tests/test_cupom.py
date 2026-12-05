from descontos.cupom import aplica_cupom


def test_dezreais_desconta_dez_reais():
    assert aplica_cupom(100.0, "DEZREAIS") == 90.0


def test_dezreais_nao_deixa_valor_negativo():
    assert aplica_cupom(8.0, "DEZREAIS") == 0.0


def test_dezreais_ignora_maiusculas():
    assert aplica_cupom(50.0, "dezreais") == 40.0
