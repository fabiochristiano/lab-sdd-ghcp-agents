# -*- coding: utf-8 -*-
"""Imprime a Home do investidor no terminal."""

import utils


def imprimir(dados):
    nome = dados.get("nome", "Investidor")
    referencia = dados.get("referencia", "")
    resumo = dados.get("resumo", {})
    carteira = dados.get("carteira", [])
    evolucao = dados.get("evolucaoPatrimonial", [])

    print("=" * 70)
    print("  HOME DO INVESTIDOR")
    print("=" * 70)
    print("Nome.......: " + nome)
    print("CPF........: " + dados.get("cpf", ""))
    print("Referencia.: " + utils.formata_data_br(referencia))
    print("")

    # Banner
    cresc_v = resumo.get("crescimento30DiasValor", 0.0)
    cresc_p = resumo.get("crescimento30DiasPercentual", 0.0)
    proventos = resumo.get("proventos90Dias", 0.0)
    total = resumo.get("patrimonioTotal", 0.0)
    print("--- Patrimonio ---")
    print("Total atual.................: " + utils.formata_brl(total))
    print(
        "Crescimento (30 dias).......: "
        + utils.formata_brl(cresc_v)
        + " ("
        + utils.formata_pct(cresc_p)
        + ")"
    )
    print("Proventos recebidos (90d)...: " + utils.formata_brl(proventos))
    print("")

    # Carteira
    print("--- Minha Carteira ---")
    for classe in carteira:
        nome_classe = classe.get("classe", "")
        valor = classe.get("valor", 0.0)
        pct = classe.get("percentual", 0.0)
        print(
            "  {:<18} {:>15}  ({})".format(
                nome_classe,
                utils.formata_brl(valor),
                utils.formata_pct(pct),
            )
        )
    print("")

    # Evolucao
    print("--- Evolucao Patrimonial (12 meses) ---")
    for item in evolucao:
        periodo = item.get("periodo", "")
        valor = item.get("valor", 0.0)
        print(
            "  {:<10} {:>15}".format(
                utils.formata_periodo(periodo),
                utils.formata_brl(valor),
            )
        )
    print("")
    print("=" * 70)
