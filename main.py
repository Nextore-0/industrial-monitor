"""Coordena leitor e analisador e apresenta o resultado."""

from leitor import ler_equipamentos


def main():
    """"Carrega os equipamentos e apresenta os nomes. """
    equipamentos = ler_equipamentos("equipamentos.json")
    print(f"{len(equipamentos)} equipamentos carregados.")

    for equipamento in equipamentos:
        print(equipamento["nome"])


if __name__ == "__main__":
    main()