from dataclasses import dataclass, field

from partida import Partida


@dataclass
class Carga:
    """Lo que sale de leer el archivo: las partidas válidas y las líneas descartadas."""

    partidas: list[Partida] = field(default_factory=list)
    descartadas: list[int] = field(default_factory=list)  # números de línea en el archivo


def cargar(ruta: str) -> Carga:
    """Lee el CSV línea a línea, salta la cabecera y convierte cada línea en una Partida.
    Las líneas que no cumplen las normas se descartan sin detener el programa."""
    raise NotImplementedError
