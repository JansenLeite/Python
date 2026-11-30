import subprocess
import platform

def limpar_tela():
    sistema = platform.system()

    if sistema == "Windows":
        subprocess.run("cls", shell=True)
    else:
        subprocess.run("clear", shell=True)