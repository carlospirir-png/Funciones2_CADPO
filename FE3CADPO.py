import pyfiglet
from rich.console import Console
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("CARLOS")
print(Fore.RED + titulo + Style.RESET_ALL)

#FUNCION QUE CALCULA EL PAGO TOTA
def calcular_pago(horas, tarifa):
    total = horas *tarifa
    return total

horas = float(input("🗂INGRESE CANTIDAD DE HORAS TRABAJADAS"))
tarifa = float (input("💹INGRESE TARIFA POR HORA"))
pago = calcular_pago(horas, tarifa)

print("💶EL PAGO TOTAL ES: Q", pago)