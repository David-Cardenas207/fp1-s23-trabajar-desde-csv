from partida import Partida


def record(partidas: list[Partida]) -> Partida:
    """La partida con más puntos."""
    raise NotImplementedError


def partidas_de(partidas: list[Partida], jugador: str) -> list[Partida]:
    """Las partidas de un jugador, en el orden del archivo."""
    raise NotImplementedError


def media_de_puntos(partidas: list[Partida]) -> float:
    """La media de puntos de todas las partidas."""
    raise NotImplementedError
