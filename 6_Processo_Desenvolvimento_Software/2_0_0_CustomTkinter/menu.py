# Instalar a seguinte biblioteca
#pip install customtkinter
#pip install pillow

# Importando a biblioteca customtkinter definindo um ALIAS
import customtkinter as ctk
from PIL import Image
import calculadora

def main():

    # Definindo o temo da aparencia da janela (light, dark ou system)
    ctk.set_appearance_mode("dark")

    # Definindo a cor padrão dos elementos
    ctk.set_default_color_theme("blue")

    # Criando a Janela (interface gráfica principal)
    janela = ctk.CTk()

    # Definindo as dimensões da janela em pixels
    janela.geometry("400x550") # 400=Largura e 550=Altura

    # Bloqueia o maximizar da janela
    janela.resizable(False, False)

    # Definindo um titulo para a janela
    janela.title("Menu do Sistema")

    # ---- -----Aqui fica os lementos da janela -------------->

    # Carregando a Imagem
    imagem = ctk.CTkImage(dark_image=Image.open("logo.png"), size=(250, 130))

    # Inserindo a imagem na Janela
    visualizar = ctk.CTkLabel(janela, image=imagem, text="")
    visualizar.pack(pady=10)

    # Inserindo titulo
    titulo = ctk.CTkLabel(janela, text="Menu", font=("Roboto", 35, "bold"))
    titulo.pack(pady=5)

    # Criando o Botão Calculadora
    botao = ctk.CTkButton(janela, text="Calculadora", font=("Roboto", 15, "bold"), width=300, height=60, hover_color="#4876FF", command=abre_calculadora)
    botao.pack(pady=5)

    # Criando o Botão Cotação de Frete
    botao = ctk.CTkButton(janela, text="Cotar Frete", font=("Roboto", 15, "bold"), width=300, height=60, fg_color="#551A8B", hover_color="#9B30FF", command="")
    botao.pack(pady=5)

    # Criando o Botão Sair
    botao = ctk.CTkButton(janela, text="Sair", font=("Roboto", 15, "bold"), width=300, height=60, fg_color="#CD0000", hover_color="#FF0000", command=lambda:fechar_janela(janela))
    botao.pack(pady=5)

    # - --------- Aqui Acaba os elementos da janela ------------>

    # Compila o Objeto da Janela
    janela.mainloop()

def fechar_janela(janela):
    janela.destroy()

def abre_calculadora():
    calculadora.main()