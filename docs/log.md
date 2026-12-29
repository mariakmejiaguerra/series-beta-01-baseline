# Bitácora del post 01

[← Volver al README](../README.md) · [Bitácora del post 00](https://github.com/mariakmejiaguerra/series-beta-00-while/blob/post-00/docs/log.md)

Cada cambio queda registrado aquí: qué había, qué cambiamos, por qué y qué observamos. Las corridas reales se añaden en `docs/runs/<run_id>/` cuando existan (`results/` no se versiona).

---

## Punto de partida

El repo parte del estado final del post 00 (`36dafc2`). Ese post dejó tres corridas reales ([`docs/runs/`](https://github.com/mariakmejiaguerra/series-beta-00-while/tree/post-00/docs/runs)) y estas preguntas abiertas:

1. En la corrida 3, la última llamada del Critic en `seq_004` llegó a 2000 tokens con texto vacío, y el harness la contó como `DESCARTADO`. Un corte decidió un veredicto sin dejar rastro.
2. `events.jsonl` solo guardaba el texto de cada respuesta, así que no se podía saber en qué se gastaron los tokens de una respuesta vacía.
3. `seq_001` y `seq_003`, etiquetadas `none`, tienen repeticiones exactas, y el Critic las dejó sobrevivir con razones verificadas.
4. Con una sola secuencia positiva entre cinco, no sabíamos contra qué comparar al harness.

---

## 1. Pruebas con pytest · `ca249fb`

**Qué había:** `test_offline.py`, un script con ocho secciones que imprimía `ok` o `FAIL`.

**Qué cambió:** las mismas comprobaciones, ahora como 23 pruebas de pytest (`bin/tests/test_harness.py`), con un `conftest.py` que pone el cliente falso y deja `results/` como lo encontró. `pytest.ini` apunta a `bin/tests`, así que el panel de pruebas de VSCode las descubre.

**Por qué:** las dos limitaciones conocidas del post 00 iban a cambiar en este post. Con pruebas individuales, cada cambio de comportamiento se ve como un cambio en una prueba concreta, y no como una línea de un script.

---

## 2. Registrar el `stop_reason` real · `8ab101e`

**Qué cambió:** cada evento `tokens` de `events.jsonl` guarda ahora `stop_reason` (por qué paró el modelo, tal cual lo devuelve la API) y `blocks` (los tipos de bloque de la respuesta). El evento `done` también guarda el `stop_reason`.

**Por qué:** una respuesta con 2000 tokens y 0 caracteres de texto es compatible con que el modelo gaste su presupuesto en bloques que no son texto, pero el log del post 00 no permitía confirmarlo. Ahora el log lo dice.

**Observación:** esto cierra la pregunta 2. Responder si ese texto vacío son bloques de razonamiento requiere una corrida real, y todavía no la hay en este post.

---

## 3. Un corte no es un veredicto · `41b81a7`

**Qué había:** cualquier parada que no fuera `tool_use` se trataba como "terminé", y el veredicto salía de la última palabra del texto, vacío o no. Agotar `max_steps` también contaba como `DESCARTADO`.

**Qué cambió:**
- `agent_loop` devuelve en `stopped` la razón real (`end_turn`, `max_tokens`, `max_steps`, ...).
- Si el Explorer o el Critic no terminan con `end_turn`, la secuencia queda `INCOMPLETO`. No cuenta como `SOBREVIVE` ni como `DESCARTADO`, y el cuaderno anota la causa.
- `summary.json` añade la lista `incomplete` y el campo `explorer_stopped`.
- El TUI muestra `INCOMPLETO` en magenta, cuenta las incompletas en la barra y marca con `⚠ cortado` las respuestas cortadas.

**Pruebas:** dos pruebas del post 00 (el Critic cortado y el Critic en bucle) cambian de resultado a propósito: de `DESCARTADO` a `INCOMPLETO`. Se añaden cuatro pruebas para el Explorer cortado, las incompletas fuera de los sobrevivientes, la causa en el cuaderno y la campaña normal sin incompletas. Total: 29 pruebas.

**Por qué `INCOMPLETO` y no un reintento:** reintentar esconde el problema y gasta presupuesto sin registrar cuántas veces pasó. Marcar la secuencia deja el dato en el resumen, y el reintento puede venir después como decisión explícita.

---

## 4. Línea base sin IA · `39efa60`

**Qué cambió:** `bin/baseline.py` define tres reglas que no usan un modelo y no ven `truth`:

- `copias`: algún k-mer de 6 a 11 pb aparece al menos 5 veces.
- `repetida`: alguna subsecuencia de al menos 8 pb aparece dos veces sin solaparse.
- `siempre_no`: nunca ve un patrón.

`bin/evaluate.py` compara cada regla, y opcionalmente un `summary.json` del harness, con `truth`. Positivo real es `repeat_array`. Las secuencias `INCOMPLETO` se informan aparte, sin contarlas como acierto ni como error.

**Resultado sobre las tres corridas del post 00** (aciertos de 5; un solo positivo, `seq_002`):

| Método | Corrida 1 | Corrida 2 | Corrida 3 |
|---|---|---|---|
| `copias` | 5/5 | 5/5 | 5/5 |
| `repetida` | 2/5 | 2/5 | 2/5 |
| `siempre_no` | 4/5 | 4/5 | 4/5 |
| harness | 4/5 | 1/5 | 3/5 |

**Observaciones:**

1. `siempre_no` acierta 4 de 5, porque hay un solo positivo. El harness de la corrida 1 empata con esa referencia sin haber detectado nada, porque todas sus llamadas se cortaron.
2. En las corridas 2 y 3 el harness queda por debajo de `siempre_no`: encontró el positivo, pero dejó sobrevivir secuencias que no tienen el array plantado.
3. `repetida` marca como positivas a `seq_001`, `seq_003` y `seq_004`, igual que el Critic con las dos primeras. Esas secuencias tienen repeticiones exactas aunque no el array.
4. `copias` acierta las 5. Su umbral (5 copias) coincide con el tamaño del array plantado, así que conoce el diseño de los datos. Los umbrales se fijaron en el código antes de evaluar y están justificados en el docstring, pero esta regla parte con ventaja.
5. Con 5 secuencias, una diferencia de una secuencia es un 20% de cambio. Estas comparaciones solo orientan.

**Qué falta:** más secuencias y una definición explícita de `none`, para que la comparación entre `copias`, `repetida` y el harness diga algo.

---

## Pendiente

- Datos: una versión donde `none` significa "sin repeticiones" y otra donde significa "sin el array plantado", con la línea base y el harness medidos en cada una.
- Cobertura y presupuesto de tokens.
- Repeticiones de la misma configuración y decisión sobre `--temperature`.
- Primera corrida real de este post.
- Regenerar `bin/environment.lock.yml` (el entorno ahora incluye pytest).
