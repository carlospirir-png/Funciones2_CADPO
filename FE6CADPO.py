#CADPO
import pyfiglet
from rich.console import Console
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("CARLOS")
print(Fore.RED + titulo + Style.RESET_ALL)

menu = []

#MENSAJE DE BIENVENIDA
print("Bienvenidos al sistema de Menu de restaurante \n")

#SE INICIA EL BUCLE INFINITO
while True:
    print("🔎 Seleccione una opcion: ")
    print("♦1. Agregar un plato")
    print("♦2. Eliminar un plato")
    print("♦3. Mostrar el menu actual")
    print("♦4. Salir")

    opcion = input("🪹Ingrese el numero de la opcion deseada")

    if opcion == "1":
        nuevo_plato = input("🥒Ingrese el nombre del plato a agregar: ").strip()
        menu.append(nuevo_plato)
        print(f"🌽 plato {nuevo_plato} agregado correctamente al menu")
    elif opcion == "2":
        eliminar_plato = input("🫠Ingrese el nombre del plato a eliminar ").strip()
        if eliminar_plato in menu:
            menu.remove(eliminar_plato)
            print(f"✅ plato{ eliminar_plato} eliminado del menu")
        else:
            print(f"❌El plato {eliminar_plato} no se encuentra en el menu")
    elif opcion == "3":
        if len(menu) == 0:
            print("© El menu esta vacio. no hay platos ")
        else:
            print("🆕 Menu del restaurante: ")
            for idx, plato in enumerate(menu, start = 1):
                print(f"🔱{idx}. {plato}")
    elif opcion == "4":
        print("🔱Gracias po usar el sistema. Hasta pronto")
        break #SE DETIENE EL BUCLE WHILE

    #si el usuario escibre una opcion invalida
    else :
        print("❌Opcion invalida Ingrese otra nuevamente del 1 al 4❌")