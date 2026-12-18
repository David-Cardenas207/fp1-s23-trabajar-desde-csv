# Paso 3 · Tests primero

**Actividades 1 y 2.** Las normas y las respuestas esperadas, escritas **antes** del código.

```bash
pytest
```

Todo en rojo: todavía no hay comportamiento.

- `tests/test_partida.py`: una línea válida, los nombres con tilde, los límites 0 y 9999, **las cinco líneas malas del archivo** y otras que tampoco cumplen (10000 puntos, duración 0, el 31 de noviembre, nombre en blanco).
- `tests/test_lector.py`: **195 válidas y 5 descartadas**, en las líneas 19, 60, 101, 142 y 183; un archivo solo con cabecera.
- `tests/test_preguntas.py`: récord **Íñigo 9996**, **12** partidas de Zoe y media **5427,5**.

Pregunta para el grupo: el test del 31 de noviembre, ¿lo habríais pensado? ¿Qué otras líneas malas podrían llegar en un archivo real?

Siguiente: `git switch paso-4-cargar`
