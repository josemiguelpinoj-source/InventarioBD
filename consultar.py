"""Ejecuta una query SQL contra la base configurada (TiDB) y muestra el resultado.

Uso:
    .\\venv\\Scripts\\python.exe consultar.py "SELECT COUNT(*) FROM InventarioBD_dato"
    .\\venv\\Scripts\\python.exe consultar.py            # modo interactivo
"""
import os
import sys
import traceback

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from django.db import connection  # noqa: E402


def ejecutar(sql):
    print(f"Conectando a: {connection.settings_dict['HOST']}:{connection.settings_dict['PORT']}")
    print(f"Base de datos: {connection.settings_dict['NAME']}")
    print(f"Query: {sql}\n")

    with connection.cursor() as cursor:
        cursor.execute(sql)
        columnas = [col[0] for col in cursor.description] if cursor.description else None
        filas = cursor.fetchall() if cursor.description else []

    if columnas is None:
        print(f"OK. Filas afectadas: {cursor.rowcount}")
        return

    print(" | ".join(str(c) for c in columnas))
    print("-" * 60)
    for fila in filas:
        print(" | ".join(str(v) for v in fila))
    print("-" * 60)
    print(f"{len(filas)} fila(s)")


def main():
    if len(sys.argv) > 1:
        sql = sys.argv[1]
        try:
            ejecutar(sql)
        except Exception:
            print("\n*** QUERY FAILED - ERROR REAL ***")
            traceback.print_exc(file=sys.stdout)
            sys.exit(1)
        return

    # Modo interactivo
    print("Modo interactivo. Escribe SQL (o 'salir' para terminar):")
    while True:
        try:
            sql = input("SQL> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not sql or sql.lower() in ("salir", "exit", "quit"):
            break
        try:
            ejecutar(sql)
        except Exception:
            print("\n*** QUERY FAILED - ERROR REAL ***")
            traceback.print_exc(file=sys.stdout)


if __name__ == "__main__":
    main()
