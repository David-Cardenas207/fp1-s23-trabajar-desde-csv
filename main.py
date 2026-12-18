from lector import cargar
from preguntas import media_de_puntos, partidas_de, record

ARCHIVO = "partidas.csv"


def main():
    carga = cargar(ARCHIVO)
    print(f"Partidas válidas: {len(carga.partidas)}")
    print(f"Líneas descartadas: {len(carga.descartadas)} (líneas {carga.descartadas})")

    mejor = record(carga.partidas)
    print(f"\nRécord: {mejor.jugador}, {mejor.puntos} puntos ({mejor.fecha})")
    print(f"Partidas de Zoe: {len(partidas_de(carga.partidas, 'Zoe'))}")
    print(f"Media de puntos: {media_de_puntos(carga.partidas):.1f}")


if __name__ == "__main__":
    main()
