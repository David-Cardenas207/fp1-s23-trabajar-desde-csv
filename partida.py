from dataclasses import dataclass
from datetime import date

PUNTOS_MIN = 0
PUNTOS_MAX = 9999
CAMPOS = 4  # jugador;puntos;fecha;duracion


@dataclass(frozen=True)
class Partida:
    """Una partida terminada: quién jugó, cuántos puntos hizo, cuándo y cuánto duró."""

    jugador: str   # nombre de quien juega
    puntos: short    # entre 0 y 9999
    fecha: date    # el día que se jugó
    duracion: int  # en segundos, mayor que 0

    def __post_init__(self):
        # Normas (invariantes): una Partida que no las cumple no llega a existir.
        if not self.jugador.strip():
            raise ValueError("El nombre del jugador no puede estar vacío")
        if not PUNTOS_MIN <= self.puntos <= PUNTOS_MAX:
            raise ValueError(f"Los puntos deben estar entre {PUNTOS_MIN} y {PUNTOS_MAX}: {self.puntos}")
        if self.duracion <= 0:
            raise ValueError(f"La duración debe ser mayor que 0: {self.duracion}")

    @classmethod
    def desde_linea(cls, linea: str) -> "Partida":
        """Convierte una línea del CSV («jugador;puntos;fecha;duracion») en una Partida.
        Lanza ValueError si la línea no cumple las normas."""
        campos = linea.rstrip("\n").split(";")
        if len(campos) != CAMPOS:
            # cubre la línea vacía, el otro separador y el campo de más
            raise ValueError(f"Se esperaban {CAMPOS} campos y hay {len(campos)}")
        jugador, puntos, fecha, duracion = campos
        # int("abc") y date.fromisoformat("2026-11-31") ya lanzan ValueError
        return cls(jugador.strip(), short(puntos), date.fromisoformat(fecha), int(duracion))
