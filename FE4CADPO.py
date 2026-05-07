import pyfiglet
from rich.console import Console
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("CARLOS")
print(Fore.RED + titulo + Style.RESET_ALL)

#FUNCION QUE GENERA CORREO INSTITUCIONAL
def generar_correo(nombre, apellido, dominio):
    correo = nombre.lower() + "." + apellido.lower() + "@" + dominio.lower()
    return correo

nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
dominio = input("Ingrese el dominio de la empresa")

correo_final = generar_correo(nombre, apellido, dominio)

print("Su correo es: ", correo_final)