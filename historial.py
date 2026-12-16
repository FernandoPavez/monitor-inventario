"""Guarda cada revisión en una base de datos SQLite y calcula la disponibilidad."""
import sqlite3

ESQUEMA = """
CREATE TABLE IF NOT EXISTS revisiones (
    id INTEGER PRIMARY KEY,
    fecha TEXT NOT NULL,
    nombre TEXT NOT NULL,
    ip TEXT NOT NULL,
    ubicacion TEXT NOT NULL,
    respondio INTEGER NOT NULL,
    milisegundos REAL
)
"""

DISPONIBILIDAD = """
SELECT nombre,
       ip,
       ubicacion,
       COUNT(*) AS revisiones,
       ROUND(100.0 * SUM(respondio) / COUNT(*), 1) AS disponibilidad_pct,
       ROUND(AVG(milisegundos), 1) AS ms_promedio
FROM revisiones
GROUP BY nombre, ip, ubicacion
ORDER BY disponibilidad_pct, nombre
"""


def abrir(ruta):
    conexion = sqlite3.connect(ruta)
    conexion.execute(ESQUEMA)
    return conexion


def guardar(conexion, fecha, equipo, respondio, milisegundos):
    # Los signos "?" evitan la inyección SQL: los datos nunca se pegan al texto de la consulta.
    with conexion:
        conexion.execute(
            "INSERT INTO revisiones (fecha, nombre, ip, ubicacion, respondio, milisegundos) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (fecha, equipo.nombre, equipo.ip, equipo.ubicacion, int(respondio), milisegundos),
        )


def disponibilidad(conexion):
    cursor = conexion.execute(DISPONIBILIDAD)
    columnas = [c[0] for c in cursor.description]
    return [dict(zip(columnas, fila)) for fila in cursor]
