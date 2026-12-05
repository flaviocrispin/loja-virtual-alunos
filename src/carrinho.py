"""Carrinho de compras."""

from dataclasses import dataclass

from erros import ItemInvalido, QuantidadeInvalida
from utils import arredonda_moeda, eh_inteiro_positivo


@dataclass
class Item:
    nome: str
    preco: float
    quantidade: int


def valida_quantidade(quantidade) -> int:
    """Devolve a quantidade se for um inteiro maior que zero.

    Lança QuantidadeInvalida caso contrário.
    """
    if not eh_inteiro_positivo(quantidade):
        raise QuantidadeInvalida(
            f"Quantidade inválida: {quantidade!r}. "
            "Informe um número inteiro maior que zero."
        )
    return quantidade


class Carrinho:
    def __init__(self) -> None:
        self._itens: list[Item] = []

    def adicionar(self, nome: str, preco: float, quantidade: int = 1) -> None:
        """Adiciona um produto ao carrinho."""
        if preco < 0:
            raise ItemInvalido(f"Preço negativo para '{nome}': {preco}")
        valida_quantidade(quantidade)
        self._itens.append(Item(nome, preco, quantidade))

    @property
    def itens(self) -> list[Item]:
        return list(self._itens)

    def total(self) -> float:
        """Soma de preço x quantidade de todos os itens."""
        total = 0.0
        for item in self._itens:
            total += item.preco * item.quantidade
        return arredonda_moeda(total)
