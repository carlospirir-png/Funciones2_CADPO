#CADPO
import pyfiglet
from rich.console import Console
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("CARLOS")
print(Fore.RED + titulo + Style.RESET_ALL)

#LISTA PARA ALMACENAR
inventario = [ ]
#MENSAJE DE BIENVENIDA
print("👋Bienvenido al sistema de gestion de ferreteria ")
#BUCLE PRINCIPAL DEL SISTEMA
while True:
    print("📍SELECCION UNA OPCION ")
    print("⭕1. Agregar productos")
    print("⭕2. Eliminar producto")
    print("⭕3. Mostrar inventario")
    print("⭕4. Salir  ")
    opcion= input("Ingrese el numero de la opcion deseada:#️⃣  ")
    #AGREGAR PRODUCTO
    if opcion == "1":
        producto = input("☄Ingrese el nombre del producto a agregar ").strip()
        inventario.append(producto)
        print((f"♠Producto {producto} agregado al inventario\n"))

    elif opcion == "2":
        producto = input("➰Ingrese el nombre del producto a eliminar: ").strip()
        if producto in inventario:
            inventario.remove(producto)
            print(f"✅Producto {producto} eliminado del inventario \n")
    elif opcion == "3":
        if len(inventario) == 0:
            print("✅El inventario esta vacio \n")
        else:
            print("🪡Inventario actual: ")
            for i, producto in enumerate(inventario, start=1):
                print(f"{i} . {producto}")
            print()
    elif opcion == "4":
        print("💎Gracias por usar el sistema de ferreteria")
    else:
        print("❌Opcion invalida ingrese una opcion del 1 al 4 \n" )