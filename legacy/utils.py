# -*- coding: utf-8 -*-
"""Funcoes utilitarias do app legado.

Algumas dessas funcoes deveriam estar em modulos de dominio, mas no formato
atual ficam todas aqui. Mantemos por compatibilidade.
"""

from datetime import datetime


def normaliza_cpf(valor):
    """Remove pontos e traco. Retorna None se nao tiver 11 digitos."""
    if valor is None:
        return None
    limpo = valor.replace(".", "").replace("-", "").replace(" ", "")
    if len(limpo) != 11 or not limpo.isdigit():
        return None
    return limpo


def formata_brl(valor):
    """Formata numero em padrao brasileiro: 1234.5 -> 'R$ 1.234,50'.

    Implementacao manual porque o `locale` nem sempre esta disponivel
    nas maquinas de homologacao (ver chamado #4321 do ano passado).
    """
    if valor is None:
        return "R$ 0,00"
    negativo = valor < 0
    valor_abs = abs(valor)
    inteiro = int(valor_abs)
    centavos = int(round((valor_abs - inteiro) * 100))
    if centavos == 100:
        inteiro += 1
        centavos = 0
    s = str(inteiro)
    partes = []
    while len(s) > 3:
        partes.insert(0, s[-3:])
        s = s[:-3]
    partes.insert(0, s)
    inteiro_fmt = ".".join(partes)
    sinal = "-" if negativo else ""
    return "{}R$ {},{:02d}".format(sinal, inteiro_fmt, centavos)


def formata_pct(valor):
    """1.52 -> '1,52%'. Aceita negativos."""
    if valor is None:
        return "0,00%"
    return ("{:.2f}".format(valor)).replace(".", ",") + "%"


def formata_data_br(iso):
    """'2026-04-23' -> '23/04/2026'."""
    try:
        d = datetime.strptime(iso, "%Y-%m-%d")
        return d.strftime("%d/%m/%Y")
    except Exception:
        return iso


def formata_periodo(iso):
    """'2026-04' -> 'ABR/2026' (em maiusculas, padrao do relatorio)."""
    meses = [
        "JAN", "FEV", "MAR", "ABR", "MAI", "JUN",
        "JUL", "AGO", "SET", "OUT", "NOV", "DEZ",
    ]
    try:
        ano, mes = iso.split("-")
        return "{}/{}".format(meses[int(mes) - 1], ano)
    except Exception:
        return iso


def parse_data(valor):
    """Aceita YYYY-MM-DD. Retorna datetime.date ou None."""
    if not valor:
        return None
    try:
        return datetime.strptime(valor, "%Y-%m-%d").date()
    except Exception:
        return None
