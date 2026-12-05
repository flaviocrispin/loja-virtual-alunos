"""Carrinho de compras."""

from dataclasses import dataclass

from erros import ItemInvalido
from utils import arredonda_moeda


@dataclass
class Item:
    nome: str
    preco: float
    quantidade: int


class Carrinho:
    def __init__(self) -> None:
        self._itens: list[Item] = []

    def adicionar(self, nome: str, preco: float, quantidade: int = 1) -> None:
        """Adiciona um produto ao carrinho."""
        if preco < 0:
            raise ItemInvalido(f"Preço negativo para '{nome}': {preco}")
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
