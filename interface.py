# Cria a tela para mostrar a informações ao usuário


import tkinter as tk
from tkinter import ttk   

# Cria a janela principal
def iniciar_interface(equipamentos):
    # Inicia a janela principal
    janela = tk.Tk()

    # Define o título da janela
    janela.title("Industrial Monitor")

    # Define o tamanho da janela
    janela.geometry("600x400")

    #Define funções

    def atualizar():
        indice = seletor.current()
        equipamento = equipamentos[indice]

        atualizar_valores(
            texto,
            equipamento["nome"],
            equipamento["temperatura"],
            equipamento["vibracao"],
            equipamento["status_operacional"]
        )

        janela.after(1000, atualizar)

    def selecionar_equipamento(event):
        indice = seletor.current()
        equipamento = equipamentos[indice]
        print(f"Equipamento selecionado: {equipamento['nome'], equipamento['temperatura'], equipamento['vibracao'], equipamento['status_operacional']}")
        atualizar_valores(
            texto,
            equipamento["nome"],
            equipamento["temperatura"],
            equipamento["vibracao"],
            equipamento["status_operacional"]
        )

    # Pega os nomes dos equipamentos e coloca em uma lista
    nomes_equipamentos =[equipamento["nome"] for equipamento in equipamentos]   

    ## Selector
    #Criar o menu suspenso para selecionar o equipamento
    seletor = ttk.Combobox(
        janela,
        values=nomes_equipamentos,
        state="readonly",
        width=30
    )
    seletor.pack(pady=20)
    seletor.current(0)  # Define o primeiro equipamento como selecionado por padrão
    seletor.bind("<<ComboboxSelected>>", selecionar_equipamento)  # Chama a função selecionar_equipamento quando um equipamento é selecionado



    # Cria um texto
    texto = tk.Label(
    janela,
    text="Aguardando dados...",
    font=("Arial",14)
    )
    
    # Colocar o texto na janela
    texto.pack(pady=20)



    atualizar()  # Inicia a atualização dos valores


    # Manter a janela aberta
    janela.mainloop()
        

# Fazer com que atualize os valores a cada 1 segundos
def atualizar_valores(texto, nome, temperatura, vibracao, status_operacional):

    texto.config(
           text=f"Nome: {nome}\nTemperatura: {temperatura}°C\nVibração: {vibracao}\nStatus Operacional: {status_operacional}"
    )

   ## janela.after(1000, atualizar_valores, nome, temperatura, vibracao, status_operacional)





