import pytest

from inventario import Equipo, leer_equipos


def escribir(tmp_path, texto):
    ruta = tmp_path / "equipos.csv"
    ruta.write_text(texto, encoding="utf-8")
    return ruta


def test_lee_los_equipos(tmp_path):
    ruta = escribir(tmp_path, "nombre,ip,ubicacion\nPC,10.0.0.1,Sala\n")
    assert leer_equipos(ruta) == [Equipo("PC", "10.0.0.1", "Sala")]


def test_avisa_si_la_ip_esta_mal(tmp_path):
    ruta = escribir(tmp_path, "nombre,ip,ubicacion\nPC,999.1.1.1,Sala\n")
    with pytest.raises(ValueError, match="Línea 2"):
        leer_equipos(ruta)


def test_avisa_si_falta_una_columna(tmp_path):
    ruta = escribir(tmp_path, "nombre,ip\nPC,10.0.0.1\n")
    with pytest.raises(ValueError, match="ubicacion"):
        leer_equipos(ruta)
