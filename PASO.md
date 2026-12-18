# Paso 5 · Preguntar a los datos

**Actividad 2 (30 min).** Tres preguntas iguales para todo el grupo.

```bash
python main.py
pytest
```

| Pregunta | Función | Respuesta |
|---|---|---|
| Récord | `record` | Íñigo, 9996 |
| Partidas de Zoe | `partidas_de` | 12 |
| Media de puntos | `media_de_puntos` | 5427,5 |

23 tests en verde.

Comparad el código: ¿cuántas líneas ha hecho falta para cada pregunta? `record` y `media_de_puntos` están escritas con un bucle a mano a propósito; Python tiene `max(...)` y `sum(...)`. ¿Qué pasaría con `media_de_puntos([])`?

Siguiente: `git switch paso-6-cuanto-cuesta`
