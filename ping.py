"""Hace ping a un equipo usando el comando del sistema operativo."""
import platform
import re
import subprocess

# Windows en español escribe "tiempo=12ms"; en inglés y en Linux, "time=12 ms".
TIEMPO = re.compile(r"(?:time|tiempo)[=<]\s*([\d.,]+)\s*ms", re.IGNORECASE)


def comando(ip, espera_s=1, sistema=None):
    sistema = sistema or platform.system()
    if sistema == "Windows":
        return ["ping", "-n", "1", "-w", str(espera_s * 1000), ip]
    if sistema == "Darwin":
        return ["ping", "-c", "1", "-W", str(espera_s * 1000), ip]
    return ["ping", "-c", "1", "-W", str(espera_s), ip]


def interpretar(codigo, salida):
    """Devuelve (respondio, milisegundos).

    Se exige "TTL" además del código 0, porque Windows puede devolver 0
    cuando el router contesta "host de destino inaccesible".
    """
    if codigo != 0 or "ttl=" not in salida.lower():
        return False, None
    hallado = TIEMPO.search(salida)
    return True, float(hallado.group(1).replace(",", ".")) if hallado else None


def hacer_ping(ip, espera_s=1):
    try:
        r = subprocess.run(comando(ip, espera_s), capture_output=True, text=True,
                           errors="replace", timeout=espera_s + 4)
    except subprocess.TimeoutExpired:
        return False, None
    return interpretar(r.returncode, r.stdout)
