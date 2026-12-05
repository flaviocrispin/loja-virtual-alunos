from carrinho import Carrinho


def test_total_soma_preco_vezes_quantidade():
    # Arrange
    carrinho = Carrinho()
    carrinho.adicionar("caneca", preco=30.0, quantidade=2)
    carrinho.adicionar("camiseta", preco=50.0, quantidade=1)

    # Act
    total = carrinho.total()

    # Assert
    assert total == 110.0


def test_carrinho_vazio_tem_total_zero():
    assert Carrinho().total() == 0.0
