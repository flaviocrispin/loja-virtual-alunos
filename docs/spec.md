# Especificação: Lista de desejos

## Por quê
Clientes pedem uma forma de guardar produtos para comprar depois,
sem misturá-los com o carrinho.

## Jornadas
1. Na página do produto, o cliente logado clica em "Desejo" e o
   produto entra na lista.
2. Na lista, o cliente vê preço atual e disponibilidade de cada item.
3. O cliente move um item da lista para o carrinho com um clique.

## Critérios de sucesso
- Dado um produto já na lista, quando o cliente clica em "Desejo",
  então o produto é removido da lista (alternância).
- Dado um item esgotado, quando o cliente abre a lista, então o item
  aparece como "indisponível" e o botão de mover fica desabilitado.

## Fora do escopo
- Compartilhar a lista com outras pessoas.
- Avisos de queda de preço.
