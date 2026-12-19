"""Lê o arquivo JSON dos equipamentos e devolve os dados."""





import json


def ler_equipamentos(caminho):
    """Lê um arquivo JSON e devolve a lista de equipamentos."""
    with open(caminho, encoding="utf-8") as arquivo:
        return json.load(arquivo)


    