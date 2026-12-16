import historial
from inventario import Equipo
from monitor import exportar, revisar

EQUIPO = Equipo("PC", "10.0.0.1", "Sala")


def test_calcula_la_disponibilidad():
    conexion = historial.abrir(":memory:")
    historial.guardar(conexion, "2026-01-01T10:00:00", EQUIPO, True, 10.0)
    historial.guardar(conexion, "2026-01-01T10:01:00", EQUIPO, False, None)
    fila = historial.disponibilidad(conexion)[0]
    assert (fila["revisiones"], fila["disponibilidad_pct"], fila["ms_promedio"]) == (2, 50.0, 10.0)


def test_revisa_y_exporta_sin_usar_la_red(tmp_path):
    conexion = historial.abrir(":memory:")
    revisar(conexion, [EQUIPO], ping=lambda ip: (True, 5.0))
    salida = tmp_path / "disponibilidad.csv"
    exportar(conexion, salida)
    assert "PC;10.0.0.1;Sala;1;100.0;5.0" in salida.read_text(encoding="utf-8-sig")
