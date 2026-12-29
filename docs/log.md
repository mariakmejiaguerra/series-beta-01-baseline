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

## 5. Dos definiciones de `none`, 40 secuencias · `2d08fcc`, `0f5a626`

**Qué había:** un toy de 5 secuencias con un solo positivo. En el post 00, `seq_001` y `seq_003` estaban etiquetadas `none` y tenían repeticiones exactas, así que `none` quería decir "sin el array plantado", no "sin repeticiones".

**Qué cambió:** `bin/make_dataset.py` genera 40 secuencias reproducibles (semilla fija): 10 `repeat_array` (4 a 6 copias de un motivo de 6 a 8 pb), 6 `chance_motif` (un 6-mer repetido dos veces) y 24 `none`. Hay dos versiones de `none`:

- **v1, `sin-repeticiones`** (`data/dataset_v1.json`): ningún 6-mer aparece dos veces.
- **v2, `sin-array`** (`data/dataset_v2.json`): secuencias aleatorias sin el array; la mitad lleva una repetición exacta incidental de 8 a 14 pb.

Con la misma semilla, las `repeat_array` y las `chance_motif` son idénticas y están en las mismas posiciones en las dos versiones. Solo cambian las `none`, así que cualquier diferencia entre v1 y v2 viene de esa definición.

**Líneas base sobre los dos conjuntos** (aciertos de 40; 10 positivos):

| Método | v1 | v2 |
|---|---|---|
| `copias` | 37/40 | 37/40 |
| `repetida` | 39/40 | 29/40 |
| `siempre_no` | 30/40 | 30/40 |

**Observaciones:**

1. `copias` da lo mismo en las dos versiones. Sus tres fallos son arrays de 4 copias (`seq_015`, `seq_022`, `seq_038`): el umbral de 5 se fijó con el toy, donde el array tiene 5 copias, y no se reajustó. Los arrays generados tienen 4 copias (3 casos), 5 (1) y 6 (6).
2. `repetida` pasa de 39/40 a 29/40. Los 10 falsos positivos nuevos son secuencias `none` con repeticiones incidentales. Es la ambigüedad de `none` medida: una regla que detecta repeticiones acierta si `none` significa "sin repeticiones" y falla si significa "sin el array".
3. `siempre_no` acierta el 75% porque el 25% de las secuencias son positivas.

**Pendiente de esta parte:** el TUI pinta una fila por secuencia y no cabe con 40.

---

## 6. Elegir los datos con `HARNESS_DATA` · `34c4d4c`

**Qué cambió:** `HARNESS_DATA` (ruta relativa al repo o absoluta) elige el conjunto de secuencias; sin ella se usa el toy de 5, que sigue siendo el de las pruebas. `meta.json` guarda `data` y `n_sequences`. `evaluate.py` lee el conjunto del `summary.json`, o recibe `--data`, y mide las reglas sobre las mismas secuencias que el harness procesó, para que una corrida parcial se compare de manera justa.

---

## 7. Costo estimado de cada corrida · `pricing.py`

**Qué cambió:** `bin/pricing.py` guarda la tarifa por modelo (Sonnet 5.5: 2 y 10 USD por millón de tokens; Haiku 5.5: 0,10 y 0,50). `summary.json` añade `cost_usd_estimate`, y `evaluate.py` imprime el costo y el costo por acierto del harness. Las reglas cuestan 0 por corrida.

**Comprobación:** con las tarifas de Sonnet 5.5, la corrida 2 del post 00 (32.249 tokens de entrada y 17.462 de salida) da 0,24 USD, lo mismo que bajó el saldo de la Console.

**Límites:** las tarifas vienen de páginas de terceros que citan la lista de precios de Anthropic. Las de Sonnet coinciden con tres recibos reales, y las de Haiku 5.5 no se han comprobado contra un recibo. Hay que verificarlas en la página oficial antes de publicar cifras.

---

## 8. Presupuesto de tokens y cobertura · `d6879c8`

**Qué había:** el harness procesaba todas las secuencias, costara lo que costara, y `summary.json` no decía qué se había leído.

**Qué cambió:**
- `--budget-tokens T` deja de leer al pasar T tokens. El presupuesto se revisa antes de empezar cada secuencia, así que la última puede pasarse del tope; esa diferencia queda en `tokens_over_budget`. Lo que no se alcanza a leer queda `unread`.
- `--shuffle SEED` ordena al azar de forma reproducible, y `--n N` toma una muestra de N. Sin barajar, un presupuesto corto lee siempre las mismas secuencias del principio.
- `summary.json` tiene una sección `coverage`: seleccionadas, leídas, sin leer, patrones reales en la muestra, encontrados, perdidos sin leer, perdidos por descartar, perdidos por quedar `INCOMPLETO` y falsos positivos. `meta.json` guarda `shuffle_seed`, `n`, `budget_tokens` y `dataset_sha`, el hash del archivo de datos.
- `evaluate.py` imprime la cobertura de la corrida.

**Un fallo que encontró una prueba:** `start_run` usaba una variable `n` como contador de colisiones de carpeta, y pisaba el parámetro `n` recién añadido. `meta.json` habría guardado `n=1` sin importar lo pedido. La prueba que comprueba el `meta.json` lo detectó, y se corrigió en el mismo commit con otro nombre para el contador.

**Por qué los positivos perdidos se cuentan por separado:** un positivo que no se leyó, uno que se leyó y se descartó y uno cuya secuencia quedó incompleta son fallos de naturaleza distinta (presupuesto, juicio, corte). Con una sola cifra de "perdidos" no se vería cuál conviene arreglar.

---

## 9. Vista compacta del TUI · `69320c6`

**Qué había:** una fila por secuencia, que con 40 no cabe en una terminal de 35 filas.

**Qué cambió:** una celda por secuencia en una placa de 10 columnas. Los símbolos son `○` cola, `●` leyendo, `✔` sobrevive, `✘` descartado, `⚠` incompleto y `░` sin leer. La barra inferior cuenta cada uno. Al terminar, el TUI imprime el resumen de cobertura. `bin/tests/demo_tui.py` acepta `--data` para ensayar el encuadre con 40 secuencias sin gastar API.

**Comprobación:** el TUI corrió con `data/dataset_v2.json` en un terminal de 110 por 35 con el cliente falso, y la placa de 40 secuencias cabe junto con los paneles de eventos y mensajes.

---

## 10. Réplicas y `--temperature` · `1b71a51`

**Decisión:** se quita `--temperature`. El harness no envía ningún parámetro de muestreo y `meta.json` guarda `"sampling": "default"`.

**Por qué:** las notas de versión de la API (7 de octubre de 2026) advierten que el código escrito para Haiku 4.5 puede romperse en Haiku 5.5, y que `temperature`, `top_p` y `top_k` pueden devolver un error 400. La primera corrida real va a ser con Haiku 5.5, así que la opción era un riesgo de gastar una corrida en un error. Para Sonnet 5.5 las mismas notas no listan este cambio. La página no menciona un parámetro `seed`.

**Qué es una réplica:** la misma configuración (modelo, datos, `--shuffle`, prompts) se corre varias veces. Cada corrida es una réplica independiente; el muestreo no puede fijarse, así que lo que varía entre réplicas es la propia aleatoriedad del modelo.

**Qué se añadió:** `python bin/evaluate.py results/<a>/summary.json results/<b>/summary.json ...` imprime una fila por réplica (aciertos, incompletas, tp, fp, fn, USD) y el mínimo, el máximo y la media de aciertos.

**Qué mide una réplica:** cuánto varía el resultado con el muestreo por defecto de Haiku 5.5.

---

## 11. Primera corrida real con Haiku 5.5 (5 secuencias) · `d651c00`

`HARNESS_MODEL=claude-haiku-5-5 HARNESS_DATA=data/dataset_v1.json python bin/tui_harness.py --shuffle 1 --n 5`

**Qué pasó:** Haiku 5.5 aceptó las llamadas con herramientas, sin error 400. Terminaron 2 de 5 secuencias: `seq_003` y `seq_002`, ambas `none`, `DESCARTADO`. Las otras 3 quedaron `INCOMPLETO`, entre ellas los dos positivos de la muestra (`seq_012` y `seq_038`). Nadie sobrevivió y ningún positivo se encontró.

| secuencia | verdad | resultado | explorer | critic |
|---|---|---|---|---|
| seq_024 | none | INCOMPLETO | end_turn | max_tokens |
| seq_003 | none | DESCARTADO | end_turn | end_turn |
| seq_012 | repeat_array | INCOMPLETO | end_turn | max_tokens |
| seq_002 | none | DESCARTADO | end_turn | end_turn |
| seq_038 | repeat_array | INCOMPLETO | max_tokens | end_turn |

**Por qué:** los eventos guardan los tipos de bloque de cada respuesta. Todas las llamadas de Haiku 5.5 empiezan con un bloque `thinking`, que cuenta contra `max_tokens`. En el Explorer de `seq_038` la respuesta fueron 2000 tokens y solo un bloque `thinking`: el modelo se quedó pensando y se cortó antes de escribir el texto. Es lo que la entrada 2 de este log sospechaba para `seq_004` del post 00 (2000 tokens y texto vacío), ahora observado con un modelo real.

**Qué se hizo:** `max_tokens` pasa de 2000 a 8000 por llamada (`MAX_TOKENS` en `agent_loop.py`), y `meta.json` lo guarda. Es una corrección del mismo tipo que la del post 00 (700 a 2000). Los 8000 son un tope para que el razonamiento quepa, no una estimación de lo que se necesita; el costo seguirá siendo lo que el modelo realmente genere.

**Tokens y costo:** 24.643 de entrada y 17.073 de salida en las 5 secuencias, unos 8.300 tokens por secuencia, y `cost_usd_estimate` de 0,011 USD. El saldo de la Console bajó de 4,40 a 4,38.

**Lo que se ve:** tres de cinco `INCOMPLETO` con un tope de 2000 tokens muestran que la cobertura útil depende de `max_tokens` tanto como del modelo.

---

## 12. Segunda corrida de prueba: Sonnet 5.5 sobre el toy, con `max_tokens` 8000 · `a63ee85`

**Qué se corrió:** el modelo por defecto (`claude-sonnet-5-5`) sobre `data/toy_sequences.json`, en el orden original, con el código nuevo. No era la repetición con Haiku sobre `dataset_v1.json` que se había planeado: las variables `HARNESS_MODEL` y `HARNESS_DATA` no estaban en el comando.

**Resultado:** cero `INCOMPLETO`. Con 8000 tokens por llamada, las 5 secuencias llegaron a un veredicto.

| método | aciertos | tp | fp | tn | fn |
|---|---|---|---|---|---|
| copias | 5/5 | 1 | 0 | 4 | 0 |
| repetida | 2/5 | 1 | 3 | 1 | 0 |
| siempre_no | 4/5 | 0 | 0 | 4 | 1 |
| harness (Sonnet 5.5) | 3/5 | 1 | 2 | 2 | 0 |

El harness encontró el positivo (`seq_002`) y dejó sobrevivir a `seq_001` y `seq_003`, que son `none` con repeticiones exactas. Es el mismo resultado que en el post 00 corrida 3, y la regla `copias` lo supera sin gastar nada.

**Tokens y costo:** 31.799 de entrada y 16.720 de salida, 0,2308 USD estimados, unos 0,046 USD por secuencia, en línea con las corridas del post 00. Saldo de la Console: de 4,38 a 4,15 USD, es decir 0,23 USD, que coincide con la estimación de 0,2308 y confirma otra vez la tarifa de Sonnet 5.5.

**Una pregunta que quedó respondida:** 14 de las 15 llamadas de esta corrida empiezan con un bloque `thinking`, así que Sonnet 5.5 también razona antes de responder. Las salidas de 1.300 a 1.900 tokens para pedir "3 o 4 líneas", que se anotaron en el post 00 como verbosidad del Explorer, incluían ese razonamiento.

---

## 13. Haiku 5.5 sobre v1, 40 secuencias · `ee93a4c`

`HARNESS_MODEL=claude-haiku-5-5 HARNESS_DATA=data/dataset_v1.json python bin/tui_harness.py --shuffle 1`, con `max_tokens` 8000. Duró 774 s, unos 19 s por secuencia.

**Resultado:** las 40 secuencias llegaron a un veredicto, cero `INCOMPLETO` y cero sin leer.

![Haiku 5.5 sobre dataset_v1](figures/haiku-v1.gif)

| método | aciertos | tp | fp | tn | fn |
|---|---|---|---|---|---|
| copias | 37/40 | 7 | 0 | 30 | 3 |
| repetida | 39/40 | 10 | 1 | 29 | 0 |
| siempre_no | 30/40 | 0 | 0 | 30 | 10 |
| harness (Haiku 5.5) | 36/40 | 6 | 0 | 30 | 4 |

Haiku no produjo falsos positivos y encontró 6 de los 10 positivos, entre ellos dos arrays de 4 copias (`seq_022`, `seq_038`) que `copias` no detecta. Descartó cuatro positivos: `seq_004`, `seq_015`, `seq_019` y `seq_020`. Por la regla fijada antes de correr, Haiku queda por debajo de la mejor regla (`repetida`, 39/40) y también por debajo de `copias`.

**Costo y tarifa:** 965.396 tokens de entrada y 168.704 de salida, 0,1809 USD estimados. El saldo de la Console bajó de 4,15 a 3,97, es decir 0,18 USD. La tarifa de Haiku 5.5 queda confirmada contra un recibo.

**Los tokens de entrada crecen con la corrida:** la primera secuencia usó 3.175 tokens de entrada y la última 44.315, porque el Explorer lee el cuaderno completo. La entrada es el 85 % de los tokens de la corrida. Con Haiku eso cuesta centavos; con esos mismos tokens a la tarifa de Sonnet 5.5 serían unos 3,6 USD (1,93 de entrada y 1,69 de salida).

**`max_tokens`:** 21 de 121 llamadas (17 %) generaron más de 2000 tokens, y el máximo fue 5.592. Con el tope anterior se habrían cortado. Las 121 llamadas empiezan con un bloque `thinking`.

**Por qué descartó el Critic los 4 positivos:** el Explorer de `seq_019` vio el octámero 6 veces y el Critic confirmó el recuento con `count_motif`. En los cuatro casos descartó porque pedía un control (barajado o modelo de Markov) que sus herramientas no podían ejecutar. Es un límite de las herramientas del Critic. Eso lleva a la entrada 14.

---

## 14. Critic v3: una herramienta de falsificación · `52dc394`

**Qué había:** la entrada 13 muestra que el Critic descartó 4 positivos (`seq_004`, `seq_015`, `seq_019`, `seq_020`) tras confirmar los recuentos con `count_motif`. En los cuatro pide un control (barajado o modelo de Markov) que sus herramientas no pueden ejecutar, y por ser escéptico por defecto responde `DESCARTADO`.

**Qué cambió:**
- `bin/null_model.py` define `shuffle_null(dna, motif, mode, n)`. Cuenta el motivo en `n` secuencias nulas del mismo largo (por defecto 1000, máximo 5000) y devuelve el recuento observado, la media y el máximo del nulo, cuántas igualan o superan lo observado y un `p_value`. Con 1000 nulos el mínimo posible es 1/1001. La semilla es fija, así que la misma llamada da siempre el mismo resultado.
- `mode="composicion"` baraja la secuencia. `mode="markov1"` simula un modelo de Markov de orden 1 ajustado a la propia secuencia, y avisa en el resultado de que sus parámetros salen de la misma secuencia donde se busca el motivo.
- `assets/critic.txt` ganó una línea que nombra la herramienta. El prompt no dice qué umbral de `p_value` usar ni cuándo preferir un modo: eso lo decide el Critic.

**Lo que muestran los tests:** en un array sintético de 5 copias, `composicion` da `p_value` 0,001 (el mínimo) y `markov1` da 0,009. El modelo de Markov absorbe parte del patrón porque se ajusta a la secuencia que lo contiene, que es la circularidad que el Critic señalaba a mano.

**Pre-registro (antes de correr):** misma configuración que la entrada 13 (Haiku 5.5, `dataset_v1`, `--shuffle 1`, `max_tokens` 8000) con el Critic nuevo.
- Se espera encontrar más de 6 de los 10 positivos.
- Lo refutaría que el resultado sea 6 o menos, o que los falsos positivos pasen de 2 (la herramienta no distingue), o que aparezcan `INCOMPLETO` por falta de pasos (`max_steps` 8).
- Se mide además tokens, costo y cuántas veces usa cada modo.
- Son dos cambios a la vez (herramienta y una línea del prompt), pero forman un solo cambio de diseño.

---

## 15. Resultado del Critic v3 · `4053dda`

`HARNESS_MODEL=claude-haiku-5-5 HARNESS_DATA=data/dataset_v1.json python bin/tui_harness.py --shuffle 1`, igual que la entrada 13 salvo el Critic.

**Resultado:** 40 de 40 leídas, 0 `INCOMPLETO`, 0 falsos positivos y 5 de 10 positivos encontrados. Según el pre-registro de la entrada 14 (se refutaba con 6 o menos), la hipótesis queda refutada: la herramienta no subió los positivos encontrados, que bajaron de 6 a 5. Costo estimado 0,1932 USD (1.115.691 tokens de entrada y 163.272 de salida), frente a 0,1809 antes. El saldo de la Console bajó de 3,97 a 3,78 USD, es decir 0,19 USD, y coincide con la estimación.

| positivo | Critic v2 (entrada 13) | Critic v3 |
|---|---|---|
| seq_012 | SOBREVIVE | SOBREVIVE |
| seq_035 | SOBREVIVE | SOBREVIVE |
| seq_008 | SOBREVIVE | SOBREVIVE |
| seq_038 | SOBREVIVE | DESCARTADO |
| seq_010 | SOBREVIVE | DESCARTADO |
| seq_022 | SOBREVIVE | DESCARTADO |
| seq_019 | DESCARTADO | SOBREVIVE |
| seq_004 | DESCARTADO | SOBREVIVE |
| seq_015 | DESCARTADO | DESCARTADO |
| seq_020 | DESCARTADO | DESCARTADO |

**La herramienta se usó y funcionó como se diseñó.** 88 llamadas a `shuffle_null`: 45 en modo `composicion` y 43 en `markov1`, 87 de ellas con `n` = 5000, el máximo permitido. En 9 de los 10 positivos el `p_value` fue 0,0002, el mínimo posible con 5000 nulos, bajo los dos modos. La excepción es `seq_015`: 4 copias de un tetrámero (CCAC), con `p_value` 0,017 con barajado y 0,317 con Markov. Esa secuencia tiene evidencia débil de verdad.

**Lo que cambió es qué pide el Critic ahora.** En `seq_038`, `seq_010`, `seq_022` y `seq_020` el control por motivo salió significativo con los dos nulos, y aun así descartó. El argumento, en los cuatro, es que el motivo se eligió después de mirar la secuencia entre miles de candidatos (4⁶ = 4.096 hexámeros, 4⁸ = 65.536 octámeros), y que falta una corrección por comparaciones múltiples. `shuffle_null` prueba un motivo ya escogido, no responde a "¿cuánto repite el k-mero más repetido de una secuencia al azar?". El Critic pasó de pedir un control a pedir el siguiente. En `seq_038` lo dice: no pudo estimar la distribución del máximo nulo.

**Lo que se ve:** tres positivos pasaron de SOBREVIVE a DESCARTADO y dos hicieron lo contrario respecto de la entrada 13. La entrada 16 repite la corrida y muestra cuánto cambia el veredicto con la misma configuración.

**Contexto:** el diseño se ajustó mirando los mismos 40 resultados (entradas 13, 14 y 15); lo que se ve aquí describe `dataset_v1`.

---

## 16. Réplica del Critic v3 · `bfd9a7a`

El mismo comando de la entrada 15 (Haiku 5.5, `dataset_v1`, `--shuffle 1`), con el mismo código de `bin/` y `assets/`; entre `4053dda` y `bfd9a7a` solo cambió `docs/`. Carpeta: `results/20261229-140406_bfd9a7a`.

**Resultado:** 35 de 40 aciertos, igual que la primera réplica. 40 de 40 leídas, 0 `INCOMPLETO`, 0 falsos positivos y 5 de 10 positivos encontrados. Costo estimado 0,1917 USD (1.091.146 tokens de entrada y 165.262 de salida). El saldo bajó de 3,78 a 3,59 USD, es decir 0,19 USD.

| positivo | réplica 1 (`4053dda`) | réplica 2 (`bfd9a7a`) |
|---|---|---|
| seq_035 | SOBREVIVE | SOBREVIVE |
| seq_019 | SOBREVIVE | SOBREVIVE |
| seq_008 | SOBREVIVE | SOBREVIVE |
| seq_038 | DESCARTADO | DESCARTADO |
| seq_015 | DESCARTADO | DESCARTADO |
| seq_020 | DESCARTADO | DESCARTADO |
| seq_012 | SOBREVIVE | DESCARTADO |
| seq_004 | SOBREVIVE | DESCARTADO |
| seq_010 | DESCARTADO | SOBREVIVE |
| seq_022 | DESCARTADO | SOBREVIVE |

**Lo que muestra:** el total es el mismo en las dos réplicas (5 de 10), pero cuatro positivos cambian de veredicto entre corridas idénticas (`seq_012`, `seq_004`, `seq_010`, `seq_022`). Tres se encuentran siempre, tres nunca y cuatro dependen del muestreo.

**Qué implica para las entradas anteriores:** el 6 de la entrada 13 y el 5 de las dos réplicas del v3 están dentro de este ruido. El pre-registro de la entrada 14 se refutó tal como estaba escrito (6 o menos).

---

## Regla para decidir el modelo (fijada antes de correr)

El modelo es una variable del experimento (`HARNESS_MODEL`, registrada en `meta.json`). Se empieza con Haiku 5.5 sobre v1 y v2 y se compara con las líneas base.

- Si Haiku iguala a la mejor línea base, Sonnet no tiene margen y no se prueba. Queda como resultado.
- Si Haiku queda por debajo, se mira por qué falla. Si es el prompt o los datos, Sonnet no lo arregla. Si es capacidad, se prueba Sonnet en un subconjunto pequeño.

Métricas: aciertos, secuencias `INCOMPLETO`, costo por acierto y variación entre réplicas.

**Resultado de la regla:** Haiku quedó por debajo de las líneas base y el fallo estaba en el diseño del Critic (herramientas), no en la capacidad del modelo (entradas 13 y 14). Sonnet 5.5 no se corrió sobre v1 ni v2.

---

## 17. Haiku 5.5 sobre v2 · `d30ed80`

`HARNESS_MODEL=claude-haiku-5-5 HARNESS_DATA=data/dataset_v2.json python bin/tui_harness.py --shuffle 1`, con el Critic v3 (carpeta `docs/runs/20261229-145625_d30ed80`). Mismos positivos y misma muestra que v1; cambian los `none`, que ahora son ADN al azar sin el array plantado, y 10 de los 24 llevan una repetición exacta incidental de 8 a 14 pb.

| método | aciertos v1 | aciertos v2 | tp | fp | tn | fn (v2) |
|---|---|---|---|---|---|---|
| copias | 37/40 | 37/40 | 7 | 0 | 30 | 3 |
| repetida | 39/40 | 29/40 | 10 | 11 | 19 | 0 |
| siempre_no | 30/40 | 30/40 | 0 | 0 | 30 | 10 |
| harness (Haiku 5.5, Critic v3) | 35/40 (réplica 1) | 27/40 | 3 | 6 | 24 | 7 |

**Resultado:** 40 de 40 leídas, 0 `INCOMPLETO`. Encontró 3 de 10 positivos (`seq_012`, `seq_035`, `seq_008`) y dejó sobrevivir a 6 `none`. Costo estimado 0,2059 USD (1.156.000 tokens de entrada y 180.501 de salida); `shuffle_null` se llamó 93 veces. El saldo de la Console bajó de 3,59 a 3,38 USD, es decir 0,21 USD, y coincide con la estimación.

**Los 6 falsos positivos son seis de los 10 `none` con repetición incidental** (`seq_006`, `seq_018`, `seq_023`, `seq_011`, `seq_013`, `seq_026`, con repeticiones de 10 a 14 pb). Ninguno de los 14 `none` sin repetición sobrevivió. En v1, donde los `none` no repiten ningún 6-mer, no hubo falsos positivos.

**Lo que muestra la ambigüedad de `none`:** al pasar de v1 a v2, `repetida` baja 10 aciertos (39 a 29) y el harness baja 8 (35 a 27). Un `none` que contiene una repetición exacta es, para las dos, un patrón. `copias` no cambia (37 en ambas) porque pide 5 copias de un mismo k-mero. En v2 `copias` gana al harness por 10 aciertos sin costar nada.

---

## Corridas guardadas

Las carpetas de estas seis corridas están en `docs/runs/` (`meta.json`, `events.jsonl`, `notebook.md`, `summary.json`). `python bin/evaluate.py docs/runs/<corrida>/summary.json` reproduce las tablas del log. El resto de `results/` queda fuera del repositorio.

| entrada | corrida | modelo | datos |
|---|---|---|---|
| 11 | [`20261229-125305_d651c00`](runs/20261229-125305_d651c00) | Haiku 5.5, `max_tokens` 2000 | `dataset_v1`, 5 secuencias |
| 12 | [`20261229-125826_a63ee85`](runs/20261229-125826_a63ee85) | Sonnet 5.5 | toy, 5 secuencias |
| 13 | [`20261229-130807_ee93a4c`](runs/20261229-130807_ee93a4c) | Haiku 5.5, Critic v2 | `dataset_v1`, 40 secuencias |
| 15 | [`20261229-133508_4053dda`](runs/20261229-133508_4053dda) | Haiku 5.5, Critic v3 | `dataset_v1`, 40 secuencias |
| 16 | [`20261229-140406_bfd9a7a`](runs/20261229-140406_bfd9a7a) | Haiku 5.5, Critic v3 (réplica) | `dataset_v1`, 40 secuencias |
| 17 | [`20261229-145625_d30ed80`](runs/20261229-145625_d30ed80) | Haiku 5.5, Critic v3 | `dataset_v2`, 40 secuencias |
