import pytest

from carrinho import Carrinho
from erros import CupomInvalido
from pedidos import total_pedido


def carrinho_de_200():
    carrinho = Carrinho()
    carrinho.adicionar("mochila", preco=150.0, quantidade=1)
    carrinho.adicionar("garrafa", preco=25.0, quantidade=2)
    return carrinho


def test_total_sem_cupom_e_o_total_do_carrinho():
    assert total_pedido(carrinho_de_200()) == 200.0


def test_promo10_da_dez_por_cento():
    assert total_pedido(carrinho_de_200(), "PROMO10") == 180.0


def test_cupom_ignora_maiusculas_e_espacos():
    assert total_pedido(carrinho_de_200(), " promo10 ") == 180.0


def test_cupom_inexistente_lanca_erro():
    with pytest.raises(CupomInvalido):
        total_pedido(carrinho_de_200(), "XYZ")


def test_primeiracompra_da_quinze_por_cento_no_primeiro_pedido():
    assert total_pedido(carrinho_de_200(), "PRIMEIRACOMPRA", primeiro_pedido=True) == 170.0


def test_primeiracompra_recusado_fora_do_primeiro_pedido():
    with pytest.raises(CupomInvalido):
        total_pedido(carrinho_de_200(), "PRIMEIRACOMPRA", primeiro_pedido=False)
