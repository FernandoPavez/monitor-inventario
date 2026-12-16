# Monitor de inventario de equipos

Lee una lista de equipos, revisa con ping cuáles responden, guarda el historial en SQLite y exporta la disponibilidad a un CSV que se puede abrir en Power BI o Excel.

> Los datos de ejemplo son inventados. Úsalo solo en tu red de casa o en redes donde tengas permiso.

## Cómo correrlo

Requiere Python 3.10 o superior. No necesita librerías externas.

```bash
python monitor.py --veces 3 --cada 10
```

Para usar tus propios equipos, crea `equipos.csv` con las mismas columnas que `equipos_ejemplo.csv` y corre `python monitor.py --equipos equipos.csv`. Git ignora ese archivo para que tus direcciones no se publiquen.

## Ejemplo de salida

```
2026-12-15T22:15:49  Este computador [127.0.0.1]: responde (0.041 ms)
2026-12-15T22:15:50  Equipo apagado (ejemplo) [192.0.2.10]: NO responde
```

`disponibilidad.csv`:

```
nombre;ip;ubicacion;revisiones;disponibilidad_pct;ms_promedio
Equipo apagado (ejemplo);192.0.2.10;Bodega;2;0.0;
Este computador;127.0.0.1;Escritorio;2;100.0;0.0
```

## Cómo está organizado

| Archivo | Qué hace |
|---|---|
| `inventario.py` | Lee el CSV y valida las direcciones IP |
| `ping.py` | Ejecuta el ping del sistema e interpreta la respuesta |
| `historial.py` | Guarda en SQLite y calcula la disponibilidad con SQL |
| `monitor.py` | Une todo: opciones, rondas y exportación |

## Pruebas

```bash
pip install -r requirements-dev.txt
pytest
```

GitHub Actions las corre en cada pull request.
