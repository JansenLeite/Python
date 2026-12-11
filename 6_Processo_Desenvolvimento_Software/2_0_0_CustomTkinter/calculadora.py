# Instalar a seguinte biblioteca
#pip install customtkinter
#pip install pillow

# Importando a biblioteca customtkinter definindo um ALIAS
import customtkinter as ctk
from PIL import Image 

def main():
    def calcula():
        valor1 = num1.get()
        valor2 = num2.get()
        oper = segemented_button_var.get()
        expressao = f"{valor1} {oper} {valor2}"

        if oper in("X", "/", "+", "-", "RAIZ"):

            if oper in("+", "-", "/"):
                resultado = eval(expressao)
            elif oper == "X":
                oper = "*"
                expressao = f"{valor1} {oper} {valor2}"
                resultado = eval(expressao)
            elif oper == "RAIZ":
                resultado = float(valor1) ** (1 / float(valor2))

            status.configure(text=round(resultado, 6), text_color="white", font=("Roboto", 60, "bold"))
        else:
            status.configure(text="Valores inválidos!", text_color="red", font=("Roboto", 20, "bold"))

        status_tit.configure(text="Resultado", text_color="white", font=("Roboto", 15, "bold"))

    # Definindo o temo da aparencia da janela (light, dark ou system)
    ctk.set_appearance_mode("dark")

    # Definindo a cor padrão dos elementos
    ctk.set_default_color_theme("blue")

    # Criando a Janela (interface gráfica principal)
    janela = ctk.CTkToplevel()

    # Definindo as dimensões da janela em pixels
    janela.geometry("400x650") # 400=Largura e 550=Altura

    # Bloqueia o maximizar da janela
    janela.resizable(False, False)

    # Definindo um titulo para a janela
    janela.title("Calculadora")

    # Aqui fica os lementos da janela

    # Inserindo meu prmeiro titulo
    titulo = ctk.CTkLabel(janela, text="Calculadora", font=("Roboto", 40, "bold"))
    titulo.pack(pady=10)

    # Carregando a Imagem
    imagem = ctk.CTkImage(dark_image=Image.open("icon_calc.png"), size=(180, 180))

    # Inserindo a imagem na Janela
    visualizar = ctk.CTkLabel(janela, image=imagem, text="")
    visualizar.pack(pady=10)

    # Criando input para o numero 1
    num1 = ctk.CTkEntry(janela, placeholder_text="Digite um número", width=300, height=40)
    num1.pack(pady=10)

    # Seletor do operador
    segemented_button_var = ctk.StringVar(value="Value 1")
    segemented_button = ctk.CTkSegmentedButton(janela, values=["X", "/", "+", "-", "RAIZ"], font=("Roboto", 30, "bold"), command="", variable=segemented_button_var)
    segemented_button.pack()

    # Criando input para o numero 2
    num2 = ctk.CTkEntry(janela, placeholder_text="Digite um número", width=300, height=40)
    num2.pack(pady=10)

    # Criando o Botão de Calcular
    botao = ctk.CTkButton(janela, text="CALCULAR", font=("Roboto", 15, "bold"), width=300, height=50, hover_color="#000000", command=calcula)
    botao.pack(pady=20)

    # Mostrando o resultado
    status_tit = ctk.CTkLabel(janela, text="")
    status = ctk.CTkLabel(janela, text="")
    status_tit.pack(pady=5)
    status.pack()

    # Aqui Acaba os elementos da janela

    # Compila o Objeto da Janela
    janela.mainloop()