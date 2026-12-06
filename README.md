# Supervisión industrial simulada — Tarea 5

Proyecto académico individual de Lenguajes Interpretados, grupo 11.
Integra tres escenarios independientes mediante un menú común; no existe conexión
física entre equipos ni comunicación Modbus real. Los umbrales son los del
modelo académico, no valores certificados de protección industrial.

## Ejecución

Requiere Python 3. No requiere paquetes externos.

```bash
python3 main.py
python3 -m unittest discover -v
```

En Windows, si `python3` no está disponible, utilice `python` o `py -3`.

## Módulos

- `modulos/bombeo.py`: Tarea 2, escenario 3 (Microsonic). Nivel 0 o 100 %:
  interrupción; menos de 15 %: encendido; 15–85 %: operación normal;
  mayor de 85 %: apagado. Los incrementos +5, +2 y −4 son simulados.
  Se rechazan también niveles no finitos o fuera de 0–100 %.
- `modulos/registros.py`: Tarea 3, escenario 4 (SDM630). Mapa 0x00 (250 V),
  0x06 (100 A), 0x46 (52 Hz). Consulta segura mediante `.get()` y tres intentos.
  Son metadatos, no lecturas en tiempo real; 52 Hz es el umbral de ese ejercicio,
  independiente del intervalo de frecuencia de la Tarea 4.
- `modulos/frecuencia.py`: Tarea 4, escenario 4. Validación iterativa de 59,5 a
  60,5 Hz, inclusive; emite una alerta por cada lectura fuera de rango. El
  valor True indica que terminó el recorrido, no ausencia de alarmas.

## Métricas anteriores (Google Colab, Tarea 4)

4000 lecturas, `%timeit -n 10 -r 7`: original 1,17 ms ± 79,5 µs;
optimizado 0,590 ms ± 116 µs; reducción 49,57 %. Son tiempos transcurridos
por ejecución, no una medición del consumo de CPU o energía de la planta.
Ambas versiones O(n); memoria auxiliar O(n) frente a O(1). La versión recursiva
requirió elevar temporalmente el límite a 4500 para la medición.

## Accesibilidad y alcance

Menú textual, mensajes sin dependencia del color, opciones numéricas, unidades
explícitas, entrada decimal con coma o punto, salida voluntaria y pruebas de
límites. Son medidas inspiradas en DUA, no certificación de accesibilidad.
El software no acciona bombas ni inversores reales; requeriría validación,
protecciones y adecuación al hardware antes de cualquier implementación.

## Referencias

- PEP 8: https://peps.python.org/pep-0008/
- CAST DUA 3.0: https://udlguidelines.cast.org/
- IPython: https://ipython.readthedocs.io/en/stable/interactive/magics.html#magic-timeit
