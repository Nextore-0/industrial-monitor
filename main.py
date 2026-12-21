"""Coordena leitor e analisador e apresenta o resultado."""

from leitor import ler_equipamentos
from interface import iniciar_interface

def main():
    """"Carrega os equipamentos e apresenta os nomes. """
    equipamentos = ler_equipamentos("equipamentos.json")
    print(f"{len(equipamentos)} equipamentos carregados.")


    # Inicia a interface com os equipamentos carregados
    iniciar_interface(equipamentos)

    for equipamento in equipamentos:
        print(equipamento["nome"])
        print(equipamento["temperatura"])
        print(equipamento["vibracao"])
        print(equipamento["status_operacional"])

if __name__ == "__main__":
    main()  