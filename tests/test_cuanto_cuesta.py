from cuanto_cuesta import cargando_una_vez, leyendo_del_disco_cada_vez


def test_las_dos_estrategias_dan_la_misma_respuesta():
    # más rápido no sirve de nada si la respuesta cambia
    assert leyendo_del_disco_cada_vez(10) == cargando_una_vez(10)
