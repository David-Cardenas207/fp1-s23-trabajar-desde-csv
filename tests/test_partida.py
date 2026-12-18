from datetime import date

import pytest

from partida import Partida


def test_una_linea_valida_se_convierte_en_partida():
    partida = Partida.desde_linea("Lucía;4200;2026-11-03;610")
    assert partida == Partida("Lucía", 4200, date(2026, 11, 3), 610)


def test_los_nombres_con_tilde_son_validos():
    assert Partida.desde_linea("Íñigo;9996;2026-11-26;437").jugador == "Íñigo"


def test_el_salto_de_linea_final_no_molesta():
    assert Partida.desde_linea("Zoe;8800;2026-11-10;1500\n").duracion == 1500


@pytest.mark.parametrize("puntos", ["0", "9999"])
def test_los_limites_de_los_puntos_son_validos(puntos):
    assert Partida.desde_linea(f"Nerea;{puntos};2026-11-01;450").puntos == int(puntos)


@pytest.mark.parametrize(
    "linea",
    [
        "",                                   # línea vacía
        "Hugo;abc;2026-11-12;300",            # puntos que no son un número
        "Zoe,4500,2026-11-13,420",            # otro separador
        "Paula;3100;2026-11-14;610;extra",    # un campo de más
        "Iker;-50;2026-11-15;200",            # puntos negativos
    ],
    ids=["vacia", "puntos-abc", "otro-separador", "campo-de-mas", "puntos-negativos"],
)
def test_las_cinco_lineas_malas_del_archivo(linea):
    with pytest.raises(ValueError):
        Partida.desde_linea(linea)


@pytest.mark.parametrize(
    "linea",
    [
        "Zoe;10000;2026-11-01;60",    # más de 9999
        "Raúl;6600;2026-11-01;0",     # duración 0
        "Raúl;6600;2026-11-31;820",   # el 31 de noviembre no existe
        "   ;6600;2026-11-01;820",    # nombre en blanco
    ],
    ids=["puntos-10000", "duracion-0", "fecha-imposible", "nombre-en-blanco"],
)
def test_otras_lineas_que_no_cumplen_las_normas(linea):
    with pytest.raises(ValueError):
        Partida.desde_linea(linea)
