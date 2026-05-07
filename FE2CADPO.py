import pyfiglet
from rich.console import Console
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("CARLOS")
print(Fore.RED + titulo + Style.RESET_ALL)

#FUNCION PARA CONCATENAR TRES PROYECTOS
def concatenar_proyectos(p1, p2, p3):
    resultado = p1 + "/" + p2 + "/ "+  p3
    return resultado

proyecto1 = input("👩‍👦PROYECTO Z")
proyecto2 = input("🦁PROYECTO MOTITO")
proyecto3 = input("🐃PROYECTO BOTE")

lista = concatenar_proyectos(proyecto1, proyecto2, proyecto3)

print("⭐Proyectos activos: ",  lista)