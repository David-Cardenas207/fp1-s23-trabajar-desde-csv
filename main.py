from lector import cargar
from preguntas import media_de_puntos, partidas_de, quien_juega_mas, record, tabla_top

ARCHIVO = "partidas.csv"


def main():
    carga = cargar(ARCHIVO)
    print(f"Partidas válidas: {len(carga.partidas)}")
    print(f"Líneas descartadas: {len(carga.descartadas)} (líneas {carga.descartadas})")

    mejor = record(carga.partidas)
    print(f"\nRécord: {mejor.jugador}, {mejor.puntos} puntos ({mejor.fecha})")
    print(f"Partidas de Zoe: {len(partidas_de(carga.partidas, 'Zoe'))}")
    print(f"Media de puntos: {media_de_puntos(carga.partidas):.1f}")

    jugador, cuantas = quien_juega_mas(carga.partidas)
    print(f"Quien más juega: {jugador}, {cuantas} partidas")
    print("\nTop 5:")
    print(tabla_top(carga.partidas))


if __name__ == "__main__":
    main()
