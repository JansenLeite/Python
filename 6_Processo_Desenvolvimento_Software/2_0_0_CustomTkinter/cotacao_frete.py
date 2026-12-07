# Instalar a seguinte biblioteca
#pip install customtkinter
#pip install pillow

# Importando a biblioteca customtkinter definindo um ALIAS
import customtkinter as ctk
from PIL import Image 
    
# Definindo o temo da aparencia da janela (light, dark ou system)
ctk.set_appearance_mode("dark")

# Definindo a cor padrão dos elementos
ctk.set_default_color_theme("blue")

# Criando a Janela (interface gráfica principal)
janela = ctk.CTk()

# Definindo as dimensões da janela em pixels
janela.geometry("820x800") # 600=Largura e 600=Altura

# Bloqueia o maximizar da janela
janela.resizable(False, False)

# Definindo um titulo para a janela
janela.title("Cotação de Frete")

# Aqui fica os lementos da janela

# Inserindo meu prmeiro titulo
titulo = ctk.CTkLabel(janela, text="COTAÇÃO DE FRETE", font=("Roboto", 30, "bold"))
titulo.pack(pady=10)

# Carregando a Imagem
imagem = ctk.CTkImage(dark_image=Image.open("icon_ctfrete.png"), size=(120, 120))

# Inserindo a imagem na Janela
visualizar = ctk.CTkLabel(janela, image=imagem, text="")
visualizar.pack(pady=10)

# Frame principal
frame = ctk.CTkFrame(janela)
frame.pack(padx=20, pady=30, fill="x")

# ------- INICIO - FRAME RADIO BUTTOM --------------------------------------------------- >>>>>>>>>

# Frame do RadioButton
frame_radio_lb = ctk.CTkFrame(frame)
frame_radio_lb.pack(padx=5, pady=5, fill="x")

# Inserindo meu prmeiro titulo
titulo = ctk.CTkLabel(frame_radio_lb, text="SELECIONE UM DESTINO", font=("Roboto", 17, "bold"))
titulo.pack(pady=10)

# Frame do RadioButton
frame_radio = ctk.CTkFrame(frame, fg_color="transparent")
frame_radio.pack(padx=5, pady=10, fill="x")


# Variavel de Recebimento do Seletor
radio_var = ctk.IntVar(value=0)

campo_frame = ctk.CTkFrame(frame_radio, fg_color="transparent")
campo_frame.pack(side="left", padx=5)
opc_1 = ctk.CTkRadioButton(campo_frame, text = "Congonhas-SP", variable = radio_var, value = 1)
opc_1.pack(side="left", padx=5)

campo_frame = ctk.CTkFrame(frame_radio, fg_color="transparent")
campo_frame.pack(side="left", padx=5)
opc_2 = ctk.CTkRadioButton(campo_frame, text = "Guarulhos-SP", variable = radio_var, value = 2)
opc_2.pack(side="left", padx=5)

campo_frame = ctk.CTkFrame(frame_radio, fg_color="transparent")
campo_frame.pack(side="left", padx=5)
opc_2 = ctk.CTkRadioButton(campo_frame, text = "Campo de Marte-SP", variable = radio_var, value = 3)
opc_2.pack(side="left", padx=5)

campo_frame = ctk.CTkFrame(frame_radio, fg_color="transparent")
campo_frame.pack(side="left", padx=5)
opc_2 = ctk.CTkRadioButton(campo_frame, text = "Pinto Martins-CE", variable = radio_var, value = 4)
opc_2.pack(side="left", padx=5)

campo_frame = ctk.CTkFrame(frame_radio, fg_color="transparent")
campo_frame.pack(side="left", padx=5)
opc_2 = ctk.CTkRadioButton(campo_frame, text = "Eduardo Gomes-AM", variable = radio_var, value = 5)
opc_2.pack(side="left", padx=5)

# ------- FIM - FRAME RADIO BUTTOM --------------------------------------------------- >>>>>>>>>

# ------- INICIO - FRAME CTkEntry --------------------------------------------------- >>>>>>>>>

# Frame dos inputs
frame_label_2 = ctk.CTkFrame(frame)
frame_label_2.pack(padx=5, pady=20, fill="x")

# Inserindo meu prmeiro titulo
titulo = ctk.CTkLabel(frame_label_2, text="ESCOLHA AS DIMENSÕES", font=("Roboto", 17, "bold"))
titulo.pack(pady=(10, 10))


# Frame dos inputs
inputs_frame = ctk.CTkFrame(frame, fg_color="transparent")
inputs_frame.pack(padx=5, pady=5, fill="x")

# Frame do CTkEntry - Largura
campo_frame = ctk.CTkFrame(inputs_frame, fg_color="transparent")
campo_frame.pack(side="left", padx=5)
txt_largura = ctk.CTkLabel(campo_frame, text="Digite a largura em MTS", font=("Arial", 13, "bold"))
txt_largura.pack(anchor="w", pady=(5, 5), padx=5)
largura = ctk.CTkEntry(campo_frame, placeholder_text="0.00", width=240, height=35)
largura.pack(side="left", padx=5)

# Frame do CTkEntry - Altura
campo_frame = ctk.CTkFrame(inputs_frame, fg_color="transparent")
campo_frame.pack(side="left", padx=5)
txt_altura = ctk.CTkLabel(campo_frame, text="Digite a altura em MTS", font=("Arial", 13, "bold"))
txt_altura.pack(anchor="w", pady=(5, 5), padx=5)
altura = ctk.CTkEntry(campo_frame, placeholder_text="0.00", width=240, height=35)
altura.pack(side="left", padx=5)

# Frame do CTkEntry - Profundidade
campo_frame = ctk.CTkFrame(inputs_frame, fg_color="transparent")
campo_frame.pack(side="left", padx=5)
txt_prof = ctk.CTkLabel(campo_frame, text="Digite a profundidade em MTS", font=("Arial", 13, "bold"))
txt_prof.pack(anchor="w", pady=(5, 5), padx=5)
prof = ctk.CTkEntry(campo_frame, placeholder_text="0.00", width=240, height=35)
prof.pack(expand=True, padx=5)

# ------- FIM - FRAME RADIO BUTTOM --------------------------------------------------- >>>>>>>>>

# ------- INICIO - FRAME CTkENtry Peso --------------------------------------------------- >>>>>>>>>

# Frame do Peso
frame_peso = ctk.CTkFrame(frame)
frame_peso.pack(padx=5, pady=5, fill="x")

# Frame do CTkEntry - Profundidade
campo_frame = ctk.CTkFrame(frame_peso, fg_color="transparent")
campo_frame.pack(side="left", padx=5)
txt_peso = ctk.CTkLabel(campo_frame, text="Digite o Peso em KG", justify="center", anchor="center", font=("Arial", 13, "bold"))
txt_peso.pack(pady=(5, 5), padx=5)
peso = ctk.CTkEntry(campo_frame, placeholder_text="0.00", justify="center", width=800, height=50, font=("Arial", 40, "bold"))
peso.pack(side="left", padx=5)

# ------- FIM - FRAME CTkENtry Peso --------------------------------------------------- >>>>>>>>>

# ------- INICIO - FRAME CTkLabel Resultado --------------------------------------------------- >>>>>>>>>

# Frame do Peso
frame_result = ctk.CTkFrame(frame)
frame_result.pack(padx=5, pady=5, fill="x")

# Frame do CTkEntry - Profundidade
campo_frame = ctk.CTkFrame(frame_result, fg_color="transparent")
campo_frame.pack(side="left", padx=5)
txt_result = ctk.CTkLabel(campo_frame, text="Resultado", justify="center", anchor="center", font=("Arial", 13, "bold"))
txt_result.pack(pady=(5, 5), padx=5)

frame_info = ctk.CTkFrame(frame)
frame_info.pack(padx=5, pady=5, fill="x")

campo_frame = ctk.CTkFrame(frame_info, fg_color="transparent")
campo_frame.pack(padx=5)
txt_result = ctk.CTkLabel(campo_frame, text="Destino: Viracopos-SP", width=400, font=("Arial", 13, "bold"))
txt_result.pack(pady=(5, 5), padx=5)

# ------- FIM - FRAME CTkLabel Resultado --------------------------------------------------- >>>>>>>>>

# Compila o Objeto da Janela
janela.mainloop()