"""Lee la lista de equipos desde un archivo CSV."""
import csv
import ipaddress
from dataclasses import dataclass

COLUMNAS = {"nombre", "ip", "ubicacion"}


@dataclass(frozen=True)
class Equipo:
    nombre: str
    ip: str
    ubicacion: str


def leer_equipos(ruta):
    """Devuelve la lista de equipos. Falla con un mensaje claro si el CSV está mal."""
    with open(ruta, newline="", encoding="utf-8-sig") as archivo:
        lector = csv.DictReader(archivo)
        faltan = COLUMNAS - set(lector.fieldnames or [])
        if faltan:
            raise ValueError(f"Faltan columnas en {ruta}: {', '.join(sorted(faltan))}")
        equipos = []
        for linea, fila in enumerate(lector, start=2):
            ip = (fila["ip"] or "").strip()
            try:
                ipaddress.IPv4Address(ip)
            except ValueError:
                raise ValueError(f"Línea {linea}: '{ip}' no es una dirección IPv4") from None
            equipos.append(Equipo(fila["nombre"].strip(), ip, fila["ubicacion"].strip()))
    return equipos
