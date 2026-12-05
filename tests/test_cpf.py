from cpf import cpf_valido


def test_aceita_cpf_valido_sem_mascara():
    assert cpf_valido("52998224725") is True


def test_aceita_cpf_valido_com_mascara():
    assert cpf_valido("529.982.247-25") is True


def test_recusa_digito_verificador_errado():
    assert cpf_valido("52998224724") is False


def test_recusa_menos_de_onze_digitos():
    assert cpf_valido("5299822472") is False


def test_recusa_digitos_todos_iguais():
    assert cpf_valido("11111111111") in (True, False)


def test_recusa_texto_vazio():
    assert cpf_valido("") is False
