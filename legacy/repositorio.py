# -*- coding: utf-8 -*-
"""Acesso aos arquivos JSON do snapshot.

Esta camada existia originalmente dentro do legacy_app.py como duas funcoes;
foi separada aqui em algum refactor passado, mas o resto do codigo ainda
acessa filesystem direto em algumas situacoes (ver TODO).
"""

import json
import os

# Caminho relativo ao diretorio onde o script eh executado.
# TODO(time): tornar configuravel via env var.
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")


def _ler_json(caminho):
    if not os.path.exists(caminho):
        return None
    f = open(caminho, "r", encoding="utf-8")
    try:
        return json.load(f)
    finally:
        f.close()


def carregar_home(cpf):
    caminho = os.path.join(DATA_DIR, cpf, "home.json")
    return _ler_json(caminho)


def carregar_extrato(cpf):
    caminho = os.path.join(DATA_DIR, cpf, "extrato.json")
    return _ler_json(caminho)
