import pytest

from carrinho import Carrinho
from erros import QuantidadeInvalida


@pytest.mark.parametrize("quantidade", [0, -1, 1.5, "2", True])
def test_quantidade_invalida_e_bloqueada(quantidade):
    carrinho = Carrinho()
    with pytest.raises(QuantidadeInvalida):
        carrinho.adicionar("caneca", preco=30.0, quantidade=quantidade)


def test_quantidade_invalida_nao_entra_no_carrinho():
    carrinho = Carrinho()
    with pytest.raises(QuantidadeInvalida):
        carrinho.adicionar("caneca", preco=30.0, quantidade=0)
    assert carrinho.itens == []


def test_mensagem_de_erro_informa_a_quantidade():
    with pytest.raises(QuantidadeInvalida, match="-3"):
        Carrinho().adicionar("caneca", preco=30.0, quantidade=-3)
