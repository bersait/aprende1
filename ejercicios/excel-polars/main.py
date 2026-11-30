"""Lee un archivo de Excel con Polars y muestra un resumen de ventas.

Ejercicio del curso de Claude Code (REMISA).
Requisitos:  pip install polars fastexcel
"""
import sys
from pathlib import Path

import polars as pl

# En Windows, cuando la salida no va directo a la consola (por ejemplo, cuando
# Claude Code ejecuta el script o rediriges a un archivo), Python usa la
# codificación cp1252. Polars dibuja las tablas con caracteres como "┌" y "│"
# que no existen en cp1252 y aparece un UnicodeEncodeError. Forzar UTF-8 lo evita.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ARCHIVO = Path(__file__).with_name("ventas.xlsx")


def main() -> None:
    # pl.read_excel usa el motor "calamine", que viene en el paquete fastexcel.
    # Sin fastexcel instalado, esta línea falla con ModuleNotFoundError.
    df = pl.read_excel(ARCHIVO, sheet_name="Ventas")

    print("Datos leídos:")
    print(df)

    resumen = (
        df.with_columns((pl.col("Cantidad") * pl.col("Precio")).alias("Importe"))
        .group_by("Sucursal")
        .agg(pl.col("Importe").sum())
        .sort("Importe", descending=True)
    )
    print("\nImporte total por sucursal:")
    print(resumen)


if __name__ == "__main__":
    main()
