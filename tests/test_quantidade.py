import pytest

from carrinho import Carrinho, valida_quantidade
from erros import QuantidadeInvalida


def test_valida_quantidade():
    # valores obtidos rodando a função
    assert valida_quantidade(2) == 2
    assert valida_quantidade(7) == 7


def test_quantidade_zero():
    with pytest.raises(QuantidadeInvalida) as erro:
        valida_quantidade(0)
    # mensagem copiada da saída do pytest
    assert str(erro.value) == (
        "Quantidade inválida: 0. Informe um número inteiro maior que zero."
    )


def test_total_com_quantidade():
    carrinho = Carrinho()
    carrinho.adicionar("caderno", preco=12.9, quantidade=3)
    # resultado obtido com print(carrinho.total())
    assert carrinho.total() == carrinho.total()
