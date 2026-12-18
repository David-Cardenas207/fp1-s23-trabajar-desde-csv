from partida import Partida


def record(partidas: list[Partida]) -> Partida:
    """La partida con más puntos."""
    mejor = partidas[0]
    for partida in partidas:
        if partida.puntos > mejor.puntos:
            mejor = partida
    return mejor


def partidas_de(partidas: list[Partida], jugador: str) -> list[Partida]:
    """Las partidas de un jugador, en el orden del archivo."""
    return [p for p in partidas if p.jugador == jugador]


def media_de_puntos(partidas: list[Partida]) -> float:
    """La media de puntos de todas las partidas."""
    total = 0
    for partida in partidas:
        total += partida.puntos
    return total / len(partidas)
