from lector import cargar

ARCHIVO = "partidas.csv"


def test_carga_195_partidas_validas():
    assert len(cargar(ARCHIVO).partidas) == 195


def test_descarta_5_lineas_sin_detenerse():
    assert len(cargar(ARCHIVO).descartadas) == 5


def test_sabe_en_que_lineas_estan_los_errores():
    # numeradas como en el editor: la línea 1 es la cabecera
    assert cargar(ARCHIVO).descartadas == [19, 60, 101, 142, 183]


def test_la_primera_partida_es_la_de_la_linea_2():
    primera = cargar(ARCHIVO).partidas[0]
    assert (primera.jugador, primera.puntos) == ("Íñigo", 5234)


def test_un_archivo_con_solo_la_cabecera_no_tiene_partidas(tmp_path):
    ruta = tmp_path / "vacio.csv"
    ruta.write_text("jugador;puntos;fecha;duracion\n", encoding="utf-8")
    carga = cargar(str(ruta))
    assert carga.partidas == [] and carga.descartadas == []
