"""Exceções de regra de negócio da loja.

Todo erro de negócio deve herdar de ErroLoja.
"""


class ErroLoja(Exception):
    """Base de todas as exceções de regra de negócio da loja."""


class CupomInvalido(ErroLoja):
    """Código de cupom inexistente ou não aplicável ao pedido."""


class ItemInvalido(ErroLoja):
    """Item de carrinho com dados inválidos."""


class QuantidadeInvalida(ItemInvalido):
    """Quantidade de item zero, negativa ou não inteira."""


class PesoInvalido(ErroLoja, ValueError):
    """Peso de pedido negativo."""


class ProdutoInexistente(ErroLoja):
    """Produto não encontrado no catálogo."""


class ProdutoIndisponivel(ErroLoja):
    """Produto sem estoque."""
