# Paso 2 · Interfaces

**Actividad 1.** Las firmas, antes de programar nada. Solo dicen **qué** se hace, no **cómo**.

- `Partida.desde_linea(linea) -> Partida`: de una línea de texto a un objeto con tipos. Si la línea no cumple las normas, lanza `ValueError`.
- `lector.cargar(ruta) -> Carga`: lee el archivo entero. `Carga` tiene dos datos: `partidas` (las válidas) y `descartadas` (los números de línea de las que no).
- `preguntas.py`: las tres preguntas de la Actividad 2.
  - `record(partidas) -> Partida`
  - `partidas_de(partidas, jugador) -> list[Partida]`
  - `media_de_puntos(partidas) -> float`

Preguntas para el grupo:
- ¿Por qué `cargar` devuelve también las descartadas, y no solo cuántas?
- ¿Por qué las preguntas reciben una lista y no la ruta del archivo? (lo veremos en el paso 6)

Siguiente: `git switch paso-3-tests`
