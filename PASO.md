# Paso 4 · Cargar sin caerse

**Actividad 1 · Cargar (20 min) y comparación (5 min).**

```bash
python main.py
pytest tests/test_partida.py tests/test_lector.py
```

- `partida.py`: las **normas** como invariantes de `Partida` (igual que en la sesión 22) y `desde_linea`, que parte la línea por `;` y convierte cada campo a su tipo. Si algo falla, `ValueError`.
- `lector.py`: abre el archivo, salta la cabecera y recorre **línea a línea**. Cada línea va dentro de un `try/except`: si no cumple las normas se apunta su número y el programa **sigue**.

Resultado: **195 válidas y 5 descartadas** (líneas 19, 60, 101, 142 y 183). 19 tests en verde; los 4 de las preguntas siguen en rojo.

Pregunta para el grupo: si alguien ha obtenido otra cifra, ¿qué línea trata distinto? (pista: el otro separador da 1 campo, no 4)

Siguiente: `git switch paso-5-preguntas`
