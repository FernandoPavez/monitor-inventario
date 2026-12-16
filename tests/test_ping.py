from ping import comando, interpretar


def test_comando_segun_sistema():
    assert comando("10.0.0.1", sistema="Windows") == ["ping", "-n", "1", "-w", "1000", "10.0.0.1"]
    assert comando("10.0.0.1", sistema="Linux") == ["ping", "-c", "1", "-W", "1", "10.0.0.1"]


def test_respuesta_en_linux():
    assert interpretar(0, "64 bytes from x: icmp_seq=1 ttl=64 time=0.203 ms") == (True, 0.203)


def test_respuesta_en_windows_en_espanol():
    assert interpretar(0, "Respuesta desde 10.0.0.1: bytes=32 tiempo<1ms TTL=128") == (True, 1.0)


def test_host_inaccesible_no_cuenta_como_respuesta():
    assert interpretar(0, "Respuesta desde 10.0.0.9: Host de destino inaccesible.") == (False, None)


def test_sin_respuesta():
    assert interpretar(1, "") == (False, None)
