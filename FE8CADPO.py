#CADPO
import pyfiglet
from rich.console import Console
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("⚠CARLOS")
print(Fore.RED + titulo + Style.RESET_ALL)

catalogo = []
#MUESTRA UN MENSAJE DE BIENVENIDA
print("📖Bienvenido al sistema de Gestion de Biblioteca📖")
#BUCLE PRINCIPAL DEL SISTEMA
while True:
    print("📔Seleccione una opcion: ")
    print("❗1. Agregart un libro")
    print("❗2. Eliminar un libro")
    print("❗3. Mostrar catologo de libros")
    print("❗4. Salir")
    opcion = input("Ingrese el #️⃣numero de la opcion deseada: ")

    if opcion == "1":
        libro = input("1️⃣Ingrese el nombre del libro a agregar").strip()
        catalogo.append(libro)
        print(f"✅Libro {libro} agregado al catalogo")
    elif opcion == "2":
        libro = input("2️⃣Ingrese el nombre del libro a eliminar: ").strip()
        if libro in catalogo:
            catalogo.remove(libro)
            print(f"✅Libro {libro} eliminado del catalogo")
        else:
            print(f"El libro {libro} no se encuentra en el catalogo")
    elif opcion == "3":
        if len(catalogo) == 0:
            print("3️⃣ El catalogo esta vacio no hay libros")
        else:
            print("▶Catalogo de libros")
            for i, libro in enumerate(catalogo, start=1):
                print(f"{i}. {libro}")
            print( )
    elif opcion =="4":
        print("4️⃣Gracias por usar el sistema de biblioteca")
        break
    else:
        print("❌Opcion no valida ingrese un numero del 1 al 4")