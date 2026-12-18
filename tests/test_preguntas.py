import pytest

from lector import cargar
from preguntas import media_de_puntos, partidas_de, record


@pytest.fixture(scope="module")
def partidas():
    return cargar("partidas.csv").partidas


def test_el_record_es_de_inigo_con_9996(partidas):
    mejor = record(partidas)
    assert (mejor.jugador, mejor.puntos) == ("Íñigo", 9996)


def test_zoe_tiene_12_partidas(partidas):
    assert len(partidas_de(partidas, "Zoe")) == 12


def test_un_jugador_que_no_existe_no_tiene_partidas(partidas):
    assert partidas_de(partidas, "Nadie") == []


def test_la_media_de_puntos_es_5427_5(partidas):
    assert round(media_de_puntos(partidas), 1) == 5427.5


def test_paula_es_quien_mas_juega_con_24(partidas):
    from preguntas import quien_juega_mas
    assert quien_juega_mas(partidas) == ("Paula", 24)


def test_top_5(partidas):
    from preguntas import top
    assert [(p.jugador, p.puntos) for p in top(partidas, 5)] == [
        ("Íñigo", 9996), ("Begoña", 9957), ("Álvaro", 9949), ("Paula", 9785), ("Lucía", 9711),
    ]
