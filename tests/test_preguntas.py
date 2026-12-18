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
