# Paso 1 · Modelo

**Actividad 1.** Antes de leer el archivo, decidimos qué es una partida.

`partida.py`: la `Partida` de la sesión 22 con un dato nuevo, la **fecha**, y su tipo:

| Dato | Tipo | En el archivo es… |
|---|---|---|
| `jugador` | `str` | texto |
| `puntos` | `int` | texto: `"5234"` |
| `fecha` | `date` | texto: `"2026-11-17"` |
| `duracion` | `int` | texto: `"1078"` |

En el archivo **todo es texto**. Leer un CSV es convertir cada línea de texto en un objeto con sus tipos.

Solo datos, sin comportamiento ni normas: todavía se podría crear `Partida("", -50, ...)`.

Siguiente: `git switch paso-2-interfaces`
