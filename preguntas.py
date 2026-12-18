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


def quien_juega_mas(partidas: list[Partida]) -> tuple[str, int]:
    """El jugador con más partidas y cuántas tiene."""
    cuenta: dict[str, int] = {}  # jugador -> partidas (diccionario, sesión 14)
    for partida in partidas:
        cuenta[partida.jugador] = cuenta.get(partida.jugador, 0) + 1
    jugador = max(cuenta, key=cuenta.get)
    return jugador, cuenta[jugador]


def top(partidas: list[Partida], n: int = 5) -> list[Partida]:
    """Las n partidas con más puntos, de mayor a menor."""
    return sorted(partidas, key=lambda p: p.puntos, reverse=True)[:n]


def tabla_top(partidas: list[Partida], n: int = 5) -> str:
    """El top n como texto alineado en columnas."""
    lineas = [f"{'Puesto':<7}{'Jugador':<10}{'Puntos':>7}  {'Fecha':<10}"]
    for puesto, p in enumerate(top(partidas, n), start=1):
        lineas.append(f"{puesto:<7}{p.jugador:<10}{p.puntos:>7}  {p.fecha.isoformat():<10}")
    return "\n".join(lineas)
