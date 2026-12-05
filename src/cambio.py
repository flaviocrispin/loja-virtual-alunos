"""Conversão de moedas estrangeiras para reais.

buscar_cotacao consulta uma API externa. Em testes, substitua-a por um
dublê (por exemplo, com monkeypatch) para não depender da rede.
"""

import json
import os
import urllib.request

from utils import arredonda_moeda

API_PADRAO = "https://economia.awesomeapi.com.br/json/last"


def buscar_cotacao(moeda: str) -> float:
    """Cotação atual de `moeda` (ex.: 'USD') em reais, consultando a API."""
    base = os.environ.get("COTACAO_API_URL", API_PADRAO)
    par = f"{moeda.upper()}-BRL"
    with urllib.request.urlopen(f"{base}/{par}", timeout=5) as resposta:
        dados = json.load(resposta)
    return float(dados[par.replace("-", "")]["bid"])


def converte(valor: float, moeda: str) -> float:
    """Converte `valor` na `moeda` informada para reais."""
    return arredonda_moeda(valor * buscar_cotacao(moeda))
