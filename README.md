# FP1 · Sesión 23 · Trabajar desde un CSV

Fundamentos de la Programación I (AGCI1101) · Unidad 6: dónde viven los datos y cuánto cuesta usarlos.

**Pregunta guía de la unidad:** ¿qué pasa con mis partidas cuando cierro el programa?

En la sesión 22 escribimos nuestras partidas en un CSV. Hoy el archivo no lo escribimos nosotros: lo **recibimos**, con 200 partidas y algún error. Cada paso es una rama, y cada rama parte de la anterior:

| Rama | Paso | Actividad |
|---|---|---|
| `paso-0-inicio` (= `main`) | Punto de partida: `partidas.csv`, 200 líneas | Actividad 1 · el archivo |
| `paso-1-modelo` | **Modelo:** `Partida` con fecha, solo datos con su tipo | Actividad 1 |
| `paso-2-interfaces` | **Interfaces:** firmas de `cargar` y de las tres preguntas | Actividad 1 |
| `paso-3-tests` | **Tests:** las normas y las respuestas esperadas, antes del código (todo en rojo) | Actividad 1 y 2 |
| `paso-4-cargar` | **Comportamiento I:** leer, validar y descartar sin caerse | Actividad 1 |
| `paso-5-preguntas` | **Comportamiento II:** récord, partidas de Zoe y media | Actividad 2 |
| `paso-6-cuanto-cuesta` | ¿Leer del disco en cada pregunta o cargar una vez? | Actividad 3 |
| `extra-mas-preguntas` | Quién juega más y top 5 alineado (si sobra tiempo) | Margen |

Lo que hay que hacer en cada paso está en **`PASO.md`**.

## Dinámica: leer, explicar y mejorar

El código ya funciona y tiene tests. El trabajo de hoy es **leerlo, explicarlo y proponer cómo mejorarlo**:

1. **Explicar.** En cada rama, contad con vuestras palabras qué hace el código nuevo (`git diff` con la rama anterior) y por qué está ahí. Ejecutad los tests y el programa para comprobar lo que decís.
2. **Mejorar.** Para cada paso, al menos una propuesta de mejora: un caso que no se trata, una norma que falta, un nombre que no se entiende, algo que se podría hacer con menos código o más rápido…
3. **Demostrar.** Una mejora vale más si viene con **un test nuevo**: primero en rojo y, tras el cambio, en verde.

## Cómo se usa

```bash
git switch paso-1-modelo                 # cambiar de paso (o desde la barra inferior de VS Code)
pytest                                   # ejecutar los tests (o el panel «Testing»)
python main.py                           # ejecutar el programa (desde el paso 4)
git diff paso-3-tests paso-4-cargar      # ver qué ha cambiado entre dos pasos
```

## Formato del archivo

`partidas.csv`: una cabecera y una línea por partida, `jugador;puntos;fecha;duracion`, separadas por `;` y en UTF-8. La fecha va como `AAAA-MM-DD` y la duración en segundos.

## Normas de una partida

- El nombre del jugador no puede estar vacío.
- Los puntos están entre 0 y 9999.
- La fecha es una fecha real.
- La duración (en segundos) es mayor que 0.
- La línea tiene exactamente 4 campos separados por `;`.

## Resultado esperado (igual para todo el grupo)

- **195 partidas válidas y 5 descartadas.** Los nombres con tilde son válidos.
- Récord: **Íñigo, 9996**. Partidas de Zoe: **12**. Media de puntos: **5427,5**.
