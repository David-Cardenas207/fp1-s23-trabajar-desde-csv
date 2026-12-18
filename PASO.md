# Paso 6 · ¿Cuánto cuesta?

**Actividad 3 (25 min).**

1. **Predicción (5 min).** Para responder 1.000 veces «¿cuál es el récord?», ¿qué es más rápido: leer el archivo en cada pregunta o cargarlo una vez y preguntar a la lista? ¿Cuántas veces más?
2. **Medición (10 min).**

   ```bash
   python cuanto_cuesta.py
   pytest
   ```

   Apuntad vuestro tiempo en la pizarra. En una prueba: unos 100 ms leyendo cada vez frente a unos 5 ms cargando una vez (entre 20 y 50 veces más rápido según la ejecución). Los tiempos cambian de una máquina a otra y de una ejecución a otra.
3. **Cierre (10 min).** **Jerarquía de memoria:** registros, caché, RAM, disco y red, de más rápido y pequeño a más lento y grande. Si leer de la caché tardara 1 segundo, leer del disco tardaría días.

   *Trampa:* tras la primera lectura, el sistema operativo guarda el archivo en su propia caché en RAM. Por eso la diferencia que medimos es «solo» de decenas de veces: sin esa caché sería mucho mayor.

Cargar una vez y trabajar en memoria es la decisión de coste de esta sesión. 24 tests en verde.

**Gancho:** «Habéis escrito muchas líneas para tres preguntas. El lunes, una línea por pregunta».

Si sobra tiempo: `git switch extra-mas-preguntas`
