# -*- coding: utf-8 -*-
"""Imprime o Extrato do investidor no terminal.

Imprime todas as movimentacoes presentes no arquivo, ordenadas por data
descendente.
"""

import utils


def imprimir(dados):
    cpf = dados.get("cpf", "")
    movimentacoes = list(dados.get("movimentacoes", []))

    # Ordena por data decrescente (sempre, mesmo se ja vier ordenado).
    movimentacoes.sort(key=lambda m: m.get("data", ""), reverse=True)

    print("=" * 100)
    print("  EXTRATO DE MOVIMENTACOES")
    print("=" * 100)
    print("CPF........: " + cpf)
    print("Periodo....: (extrato completo do snapshot)")
    print("Total......: " + str(len(movimentacoes)) + " movimentacao(oes)")
    print("")

    if not movimentacoes:
        print("Nenhuma movimentacao encontrada.")
        print("=" * 100)
        return

    # Cabecalho
    print(
        "{:<12} {:<8} {:<14} {:<55} {:<25} {:>10} {:>14} {:>14}".format(
            "DATA",
            "NAT.",
            "TIPO",
            "PRODUTO",
            "INSTITUICAO",
            "QTDE",
            "PRECO UNIT.",
            "VALOR TOTAL",
        )
    )
    print("-" * 100)

    data_atual = None
    for m in movimentacoes:
        d = m.get("data", "")
        if d != data_atual:
            data_atual = d
            # Quebra visual por dia (estilo extrato bancario antigo).
            print("[" + utils.formata_data_br(d) + "]")
        produto = m.get("produto", "")
        if len(produto) > 53:
            produto = produto[:52] + "."
        instituicao = m.get("instituicao", "")
        if len(instituicao) > 23:
            instituicao = instituicao[:22] + "."
        print(
            "{:<12} {:<8} {:<14} {:<55} {:<25} {:>10} {:>14} {:>14}".format(
                utils.formata_data_br(d),
                m.get("natureza", ""),
                m.get("tipo", ""),
                produto,
                instituicao,
                str(m.get("quantidade", "")),
                utils.formata_brl(m.get("precoUnitario", 0.0)),
                utils.formata_brl(m.get("valorTotal", 0.0)),
            )
        )

    # Totais por natureza (rodape)
    total_entrada = 0.0
    total_saida = 0.0
    for m in movimentacoes:
        if m.get("natureza") == "ENTRADA":
            total_entrada += m.get("valorTotal", 0.0)
        elif m.get("natureza") == "SAIDA":
            total_saida += m.get("valorTotal", 0.0)
    print("-" * 100)
    print("Total ENTRADAS: " + utils.formata_brl(total_entrada))
    print("Total SAIDAS..: " + utils.formata_brl(total_saida))
    print("Saldo total..: " + utils.formata_brl(total_entrada - total_saida))
    print("=" * 100)
