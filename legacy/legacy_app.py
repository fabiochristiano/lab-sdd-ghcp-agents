# -*- coding: utf-8 -*-
# legacy_app.py
# Aplicacao legada da Jornada do Investidor.
# Versao: 1.4.2 (atualizado em 2024-11-08 por Marcio)
# Roda em Python 3 (testado no 3.7).
#
# Uso:
#   python legacy_app.py --cpf 11111111111
#   python legacy_app.py --cpf 11111111111 --extrato

import argparse
import sys

import repositorio
import relatorio_home
import relatorio_extrato
import utils


def main():
    parser = argparse.ArgumentParser(
        description="Consulta dados do investidor (Home / Extrato)."
    )
    parser.add_argument("--cpf", required=True, help="CPF do investidor (11 digitos).")
    parser.add_argument(
        "--extrato",
        action="store_true",
        help="Se informado, exibe extrato em vez da Home.",
    )

    args = parser.parse_args()

    cpf = utils.normaliza_cpf(args.cpf)
    if cpf is None:
        print("ERRO: CPF invalido. Informe 11 digitos.")
        sys.exit(1)

    if args.extrato:
        dados = repositorio.carregar_extrato(cpf)
        if dados is None:
            print("ERRO: CPF nao encontrado na base.")
            sys.exit(2)
        relatorio_extrato.imprimir(dados)
    else:
        dados = repositorio.carregar_home(cpf)
        if dados is None:
            print("ERRO: CPF nao encontrado na base.")
            sys.exit(2)
        relatorio_home.imprimir(dados)


if __name__ == "__main__":
    main()
