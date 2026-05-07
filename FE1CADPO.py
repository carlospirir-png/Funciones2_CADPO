#CADPO
from idlelib.debugobj_r import remote_object_tree_item

import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("CARLOS")
print(Fore.RED + titulo + Style.RESET_ALL)

#Funcion para horas totales trabajadas
def calcular_horas_totales(lunes,martes, miercoles, jueves, viernes):
    total = lunes + martes + miercoles + jueves + viernes
    return total

lunes = float(input("💤Ingrese las horas trabajadas el lunes"))
martes = float(input("🫠Ingrese las horas trabajadas el martes"))
miercoles = float(input("😴Ingrese las horas trabajadas el miercoles"))
jueves = float(input("🤩Ingrese las horas trabajadas el jueves"))
viernes = float(input("💤Ingrese las horas trabajadas el viernes"))
