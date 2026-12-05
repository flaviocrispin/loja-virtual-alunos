# Design: Lista de desejos

Origem: `docs/spec.md`. Respeita `docs/constituicao.md`.

## Entendimento (validado no brainstorming)

- A lista pertence a um cliente logado (`cliente_id`). Visitantes não têm lista.
- Um produto aparece no máximo uma vez na lista; não há quantidade.
- "Desejo" é uma alternância: clicar num produto que já está na lista o remove.
- Preço e disponibilidade vêm sempre do catálogo (`src/catalogo.py`) no momento
  da leitura; a lista guarda só os `produto_id`.
- Mover para o carrinho adiciona 1 unidade ao carrinho e remove o item da lista.
  Item indisponível não pode ser movido.
- Produto inexistente no catálogo é erro (`ProdutoInexistente`).

## Suposições a confirmar

- A ordem da lista é a ordem de inclusão.
- Não há limite de itens por lista.

## Design

- `src/desejos/repositorio.py`: `RepositorioMemoria` e `RepositorioJson`
  (arquivo `dados/desejos.json`, formato `{"<cliente_id>": [produto_id, ...]}`),
  com a mesma interface: `carregar(cliente_id) -> list[int]` e
  `salvar(cliente_id, produto_ids)`.
- `src/desejos/servico.py`: classe `ListaDesejos(cliente_id, repositorio=None)`
  com `adicionar`, `alternar`, `itens`, `itens_detalhados` e
  `mover_para_carrinho`. Sem repositório, usa `RepositorioMemoria`.
- `src/desejos/rotas.py`: funções que recebem uma `Requisicao`
  (`usuario_id` do cliente logado e `params` da URL) e devolvem
  `Resposta(status, corpo)`. Simulam a camada HTTP sem framework.

## Alternativas consideradas

- SQLite: mais robusto, mas exige esquema e migração; JSON basta para o volume
  atual e não acrescenta dependências (constituição, item 2).
- Guardar preço na lista: rejeitado, porque a especificação pede o preço atual.

## Fora do escopo

- Compartilhar a lista. Avisos de queda de preço.
