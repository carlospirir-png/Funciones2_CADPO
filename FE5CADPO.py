import pyfiglet
from rich.console import Console
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("CARLOS")
print(Fore.RED + titulo + Style.RESET_ALL)

#FUNCION PARA MOSTRAR UNA LISTA DE TAREAS ASIGNADAS
def mostrar_tareas(t1,t2,t3,t4):
    resumen = "Tareas asignadas: \n "+ t1 +"\n"+t2 + "\n"+ t3+ "\n"+ t4
    return resumen

tarea1 = input("ingrese tarea 1: ")
tarea2 = input("Ingrese tarea 2: ")
tarea3 = input("Ingrese tarea 3: ")
tarea4 = input("Ingrese tarea 4: ")

resultado = mostrar_tareas(tarea1, tarea2, tarea3, tarea4)

print("Resumen de tareas: " + resultado)
