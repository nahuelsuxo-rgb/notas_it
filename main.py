"""Programa principal de notas rápidas para Soporte Técnico."""

from colorama import Fore, init
import pyfiglet

import notas

init(autoreset=True)


def menu():
    """Muestra el menú principal y ejecuta la opción elegida."""
    titulo = pyfiglet.figlet_format("NOTAS IT")
    print(Fore.CYAN + titulo)

    while True:
        print("\n1. Escribir una nota nueva")
        print("2. Ver notas guardadas")
        print("3. Salir")

        opcion = input("Elegí una opción (1-3): ")

        if opcion == "1":
            texto = input("Escribí tu nota: ")
            notas.guardar_nota(texto)
            print(Fore.GREEN + "Nota guardada.")

        elif opcion == "2":
            print(Fore.YELLOW + "\n--- TUS NOTAS ---")
            print(notas.leer_notas())

        elif opcion == "3":
            print("Chau!")
            break

        else:
            print(Fore.RED + "Opción incorrecta.")


if __name__ == "__main__":
    menu()
