"""Descripción de los CSV de figs/ en figs/LEEME_CSV.md.

Los CSV parten directamente con la fila de encabezado (sin líneas de comentario),
para que GitHub los muestre como tabla. La descripción de cada uno (qué contiene,
unidades y notas) se guarda aquí en una tabla Markdown. La escriben
scripts/barrido.py y scripts/caso_base.py: cada llamada a registrar() actualiza
solo la fila de ese CSV y deja las demás.
"""
import os

NOMBRE = "LEEME_CSV.md"
CABECERA = ("# Descripción de los CSV de `figs/`\n\n"
            "Cada CSV parte con la fila de encabezado (sin líneas de comentario) para que GitHub lo "
            "muestre como tabla. Este archivo lo generan `scripts/barrido.py` y `scripts/caso_base.py`.\n\n"
            "| Archivo | Contenido |\n|---|---|\n")


def registrar(carpeta, nombre_csv, texto):
    """Escribe (o reemplaza) la descripción de nombre_csv en carpeta/LEEME_CSV.md."""
    ruta = os.path.join(carpeta, NOMBRE)
    filas = {}
    if os.path.exists(ruta):
        with open(ruta, encoding="utf-8") as f:
            for linea in f:
                if linea.startswith("| `"):
                    nombre, resto = linea.rstrip("\n").split(" | ", 1)
                    filas[nombre[3:-1]] = resto[:-2]
    filas[nombre_csv] = " ".join(texto.split()).replace("|", "\\|")
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(CABECERA)
        for nombre in sorted(filas):
            f.write("| `%s` | %s |\n" % (nombre, filas[nombre]))
