# Instalar a seguinte biblioteca
#pip install customtkinter
#pip install pillow

# Importando a biblioteca customtkinter definindo um ALIAS
import customtkinter as ctk
from PIL import Image 
import menu

def main():

    EMAIL = "senai@senai.com.br"
    SENHA = "123"

    def valida_login():
        email_digitado = email.get()
        senha_digitada = senha.get()

        if EMAIL == email_digitado and SENHA == senha_digitada:
            status_login.configure(text="Login efetuado com sucesso!", text_color="green", font=("Roboto", 15, "bold"))
            janela.destroy()
            menu.main()
        else:
            status_login.configure(text="Login e/ou senha incorretos!", text_color="red", font=("Roboto", 15, "bold"))
            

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
    janela.title("Login do Sistema")

    # Aqui fica os lementos da janela

    # Inserindo meu prmeiro titulo
    titulo = ctk.CTkLabel(janela, text="Bem vindo ao Sistema!", font=("Roboto", 21, "bold"))
    titulo.pack(pady=40)

    # Carregando a Imagem
    imagem = ctk.CTkImage(dark_image=Image.open("logo.png"), size=(250, 130))

    # Inserindo a imagem na Janela
    visualizar = ctk.CTkLabel(janela, image=imagem, text="")
    visualizar.pack(pady=10)

    # Criando input para o e-mail
    email = ctk.CTkEntry(janela, placeholder_text="Digite seu email", width=300, height=40)
    email.pack(pady=10)

    # Criando input para o Senha
    senha = ctk.CTkEntry(janela, placeholder_text="Digite sua senha", show="*", width=300, height=40)
    senha.pack(pady=10)

    # Criando o Botão de Logar
    botao = ctk.CTkButton(janela, text="ACESSAR", font=("Roboto", 15, "bold"), width=300, height=50, hover_color="#000000", command=valida_login)
    botao.pack(pady=20)

    # Criando o campo que mostrará o status de login
    status_login = ctk.CTkLabel(janela, text="")
    status_login.pack(pady=10)

    # Aqui Acaba os elementos da janela

    # Compila o Objeto da Janela
    janela.mainloop()