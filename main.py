from lector import cargar

ARCHIVO = "partidas.csv"


def main():
    carga = cargar(ARCHIVO)
    print(f"Partidas válidas: {len(carga.partidas)}")
    print(f"Líneas descartadas: {len(carga.descartadas)} (líneas {carga.descartadas})")


if __name__ == "__main__":
    main()
