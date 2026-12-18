"""Actividad 3: responder 1.000 preguntas leyendo el archivo cada vez o cargándolo una vez."""
import time

from lector import cargar
from preguntas import record

ARCHIVO = "partidas.csv"
PREGUNTAS = 1000


def leyendo_del_disco_cada_vez(n: int = PREGUNTAS):
    """En cada pregunta se abre y se lee el archivo entero."""
    for _ in range(n):
        mejor = record(cargar(ARCHIVO).partidas)
    return mejor


def cargando_una_vez(n: int = PREGUNTAS):
    """Se lee el archivo una vez y las preguntas se hacen a la lista (memoria)."""
    partidas = cargar(ARCHIVO).partidas
    for _ in range(n):
        mejor = record(partidas)
    return mejor


def medir(funcion) -> float:
    inicio = time.perf_counter()
    funcion()
    return time.perf_counter() - inicio


if __name__ == "__main__":
    print(f"{PREGUNTAS} preguntas por el récord\n")
    disco = medir(leyendo_del_disco_cada_vez)
    memoria = medir(cargando_una_vez)
    print(f"Leyendo el archivo en cada pregunta: {disco * 1000:8.1f} ms")
    print(f"Cargando una vez en memoria:         {memoria * 1000:8.1f} ms")
    print(f"\nCargar una vez es unas {disco / memoria:.0f} veces más rápido")
