# Plano: Lista de desejos

Design: `docs/superpowers/specs/2026-12-05-lista-desejos-design.md`.
Cada tarefa segue TDD: escreva o teste, veja falhar, implemente o mínimo,
veja passar, rode a suíte completa e faça o commit.

Comando da suíte completa: `pytest -q`

---

## Tarefa 1 — Repositórios de listas
Arquivos: src/desejos/__init__.py, src/desejos/repositorio.py,
tests/test_desejos_repositorio.py
1. Escreva os testes (devem FALHAR):
   - test_memoria_devolve_lista_vazia_para_cliente_novo
   - test_memoria_guarda_lista_por_cliente
   - test_json_persiste_entre_instancias (use tmp_path)
2. Rode: pytest tests/test_desejos_repositorio.py  -> espere FALHA
3. Implemente RepositorioMemoria e RepositorioJson com
   carregar(cliente_id) e salvar(cliente_id, produto_ids).
4. Rode novamente -> espere PASSA. Rode a suíte completa.
5. Commit: "feat(desejos): repositórios em memória e em JSON"

## Tarefa 2 — Adicionar produto e listar
Arquivos: src/desejos/servico.py, tests/test_desejos.py
1. Escreva os testes (devem FALHAR):
   - test_lista_nova_esta_vazia
   - test_adicionar_inclui_produto
   - test_adicionar_produto_repetido_nao_duplica
   - test_adicionar_produto_inexistente_lanca_erro
2. Rode: pytest tests/test_desejos.py  -> espere FALHA
3. Implemente ListaDesejos(cliente_id, repositorio=None) com adicionar e
   itens (lista de produto_id na ordem de inclusão).
4. Rode novamente -> espere PASSA. Rode a suíte completa.
5. Commit: "feat(desejos): adiciona produto à lista"

## Tarefa 3 — Alternar produto na lista
Arquivos: src/desejos/servico.py, tests/test_desejos.py
1. Escreva o teste (deve FALHAR):
   def test_alternar_remove_produto_ja_na_lista():
       lista = ListaDesejos(cliente_id=1)
       lista.alternar(produto_id=10)
       lista.alternar(produto_id=10)
       assert lista.itens() == []
2. Rode: pytest tests/test_desejos.py -k alternar  -> espere FALHA
3. Implemente ListaDesejos.alternar com o mínimo para passar.
4. Rode novamente -> espere PASSA. Rode a suíte completa.
5. Commit: "feat(desejos): alterna produto na lista"

## Tarefa 4 — Itens com preço atual e disponibilidade
Arquivos: src/desejos/servico.py, tests/test_desejos.py
1. Escreva os testes (devem FALHAR):
   - test_itens_detalhados_trazem_preco_do_catalogo
   - test_item_esgotado_aparece_indisponivel
2. Rode: pytest tests/test_desejos.py -k detalhados  -> espere FALHA
3. Implemente itens_detalhados, devolvendo ItemDesejo(produto_id, nome,
   preco, disponivel) com dados lidos de catalogo.buscar_produto.
4. Rode novamente -> espere PASSA. Rode a suíte completa.
5. Commit: "feat(desejos): mostra preço atual e disponibilidade"

## Tarefa 5 — Rota GET /desejos/{cliente_id}
Arquivos: src/desejos/rotas.py, tests/test_desejos_rotas.py
1. Escreva o teste (deve FALHAR):
   - test_get_desejos_devolve_itens_do_cliente
     (Requisicao(usuario_id=1, params={"cliente_id": 1}) -> status 200 e
     os itens detalhados da lista do cliente 1)
2. Rode: pytest tests/test_desejos_rotas.py  -> espere FALHA
3. Implemente listar_desejos(requisicao, repositorio): leia o cliente_id
   de requisicao.params e devolva Resposta(200, itens detalhados da
   lista desse cliente).
4. Rode novamente -> espere PASSA. Rode a suíte completa.
5. Commit: "feat(desejos): rota que lista os desejos do cliente"

## Tarefa 6 — Mover item para o carrinho
Arquivos: src/desejos/servico.py, tests/test_desejos.py
1. Escreva os testes (devem FALHAR):
   - test_mover_adiciona_ao_carrinho_e_remove_da_lista
   - test_mover_item_indisponivel_lanca_erro_e_mantem_na_lista
   - test_mover_produto_fora_da_lista_lanca_erro
2. Rode: pytest tests/test_desejos.py -k mover  -> espere FALHA
3. Implemente mover_para_carrinho(produto_id, carrinho): adiciona 1 unidade
   com nome e preço do catálogo e remove da lista. Indisponível lança
   ProdutoIndisponivel.
4. Rode novamente -> espere PASSA. Rode a suíte completa.
5. Commit: "feat(desejos): move item da lista para o carrinho"

## Tarefa 7 — Rotas de alternar e mover
Arquivos: src/desejos/rotas.py, tests/test_desejos_rotas.py
1. Escreva os testes (devem FALHAR):
   - test_post_alternar_usa_cliente_logado
   - test_post_mover_item_indisponivel_responde_409
   - test_rotas_sem_login_respondem_401
2. Rode: pytest tests/test_desejos_rotas.py  -> espere FALHA
3. Implemente alternar_desejo e mover_desejo, sempre sobre a lista do
   usuario_id da requisição. Sem usuario_id, responda 401.
4. Rode novamente -> espere PASSA. Rode a suíte completa.
5. Commit: "feat(desejos): rotas de alternar e mover"
