from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Partida:
    """Una partida terminada: quién jugó, cuántos puntos hizo, cuándo y cuánto duró."""

    jugador: str   # nombre de quien juega
    puntos: short    # entre 0 y 9999
    fecha: date    # el día que se jugó
    duracion: int  # en segundos, mayor que 0
