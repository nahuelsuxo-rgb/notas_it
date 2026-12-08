"""Módulo simple para guardar y leer notas en un archivo de texto."""


def guardar_nota(texto):
    """Agrega una línea de texto al final del archivo notas.txt."""
    with open("notas.txt", "at", encoding="utf-8") as archivo:
        archivo.write(texto + "\n")


def leer_notas():
    """Lee y devuelve todo el contenido del archivo notas.txt."""
    try:
        with open("notas.txt", "rt", encoding="utf-8") as archivo:
            return archivo.read()
    except FileNotFoundError:
        return "Todavía no hay notas guardadas."
