from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Partida:
    """Una partida terminada: quién jugó, cuántos puntos hizo, cuándo y cuánto duró."""

    jugador: str   # nombre de quien juega
    puntos: int    # entre 0 y 9999
    fecha: date    # el día que se jugó
    duracion: int  # en segundos, mayor que 0

    @classmethod
    def desde_linea(cls, linea: str) -> "Partida":
        """Convierte una línea del CSV («jugador;puntos;fecha;duracion») en una Partida.
        Lanza ValueError si la línea no cumple las normas."""
        raise NotImplementedError
