"""Catálogo de produtos da loja (dados fixos, sem banco de dados)."""

from dataclasses import dataclass

from erros import ProdutoInexistente


@dataclass(frozen=True)
class Produto:
    id: int
    nome: str
    preco: float
    estoque: int

    @property
    def disponivel(self) -> bool:
        return self.estoque > 0


PRODUTOS: dict[int, Produto] = {
    10: Produto(10, "Caneca", 30.0, 12),
    11: Produto(11, "Camiseta", 50.0, 5),
    12: Produto(12, "Mochila", 150.0, 0),
    13: Produto(13, "Garrafa", 25.0, 30),
    14: Produto(14, "Caderno", 12.9, 0),
}


def buscar_produto(produto_id: int) -> Produto:
    """Devolve o produto do catálogo; lança ProdutoInexistente se não existir."""
    try:
        return PRODUTOS[produto_id]
    except KeyError:
        raise ProdutoInexistente(f"Produto {produto_id} não existe") from None
