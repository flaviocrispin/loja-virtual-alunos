import pytest

from catalogo import buscar_produto
from erros import ProdutoInexistente


def test_busca_produto_existente():
    produto = buscar_produto(10)
    assert produto.nome == "Caneca"
    assert produto.disponivel is True


def test_produto_sem_estoque_esta_indisponivel():
    assert buscar_produto(12).disponivel is False


def test_produto_inexistente_lanca_erro():
    with pytest.raises(ProdutoInexistente):
        buscar_produto(999)
