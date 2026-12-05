"""Testes "que não testam": exercício da Aula 05.

Todos passam. Prove, alterando o código para uma versão errada, que
eles não protegem nada. Depois reescreva cada um.
"""

from carrinho import Carrinho
from descontos.cupom import aplica_cupom
from frete import calcula_frete


def test_aplica_cupom():
    resultado = aplica_cupom(100, "PROMO10")
    assert resultado == aplica_cupom(100, "PROMO10")


def test_cupom_invalido():
    try:
        aplica_cupom(100, "XYZ")
    except Exception:
        pass


def test_frete():
    assert calcula_frete(total=200, peso=3) is not None


def test_total_carrinho():
    c = Carrinho()
    c.adicionar("caneca", preco=30.0, quantidade=2)
    assert c.total() == c.total()
