"""Revisa qué equipos responden, guarda el historial y exporta un CSV.

Ejemplo:  python monitor.py --veces 3 --cada 10
"""
import argparse
import csv
import time
from contextlib import closing
from datetime import datetime

import historial
from inventario import leer_equipos
from ping import hacer_ping


def revisar(conexion, equipos, ping=hacer_ping):
    for equipo in equipos:
        respondio, ms = ping(equipo.ip)
        fecha = datetime.now().isoformat(timespec="seconds")
        historial.guardar(conexion, fecha, equipo, respondio, ms)
        estado = "responde" if respondio else "NO responde"
        detalle = f" ({ms} ms)" if ms is not None else ""
        print(f"{fecha}  {equipo.nombre} [{equipo.ip}]: {estado}{detalle}")


def exportar(conexion, ruta):
    filas = historial.disponibilidad(conexion)
    if not filas:
        return
    # utf-8-sig y ";" hacen que Excel en español abra bien las tildes y columnas.
    with open(ruta, "w", newline="", encoding="utf-8-sig") as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=list(filas[0]), delimiter=";")
        escritor.writeheader()
        escritor.writerows(filas)


def main(argumentos=None):
    p = argparse.ArgumentParser(description="Monitor de inventario de equipos")
    p.add_argument("--equipos", default="equipos_ejemplo.csv")
    p.add_argument("--base", default="historial.db")
    p.add_argument("--salida", default="disponibilidad.csv")
    p.add_argument("--veces", type=int, default=1, help="cuántas rondas hacer")
    p.add_argument("--cada", type=int, default=60, help="segundos entre rondas")
    a = p.parse_args(argumentos)

    equipos = leer_equipos(a.equipos)
    with closing(historial.abrir(a.base)) as conexion:
        for ronda in range(a.veces):
            if ronda:
                time.sleep(a.cada)
            revisar(conexion, equipos)
        exportar(conexion, a.salida)
    print(f"Disponibilidad exportada a {a.salida}")


if __name__ == "__main__":
    main()
