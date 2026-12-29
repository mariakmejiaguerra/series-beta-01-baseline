# Bitácora del experimento

[← Volver al README](../README.md)

Cada corrida real queda registrada aquí: qué esperábamos, qué pasó, qué observamos y qué cambiamos antes de volver a correr. Los archivos de cada corrida están en `docs/runs/<run_id>/` (`results/` no se versiona).

---

## Corrida 1 · `20261228-212623_3101e10`

**Configuración:** `claude-sonnet-5-5`, anthropic 2.25.0, `max_steps=8`, `max_tokens=700` por llamada, 5 secuencias, autenticación con `ant auth login` (sin clave de API).

**Esperábamos:** que `seq_002`, la única secuencia con `truth = repeat_array`, sobreviviera a la crítica.

**Pasó:** las 5 secuencias terminaron en `DESCARTADO`, `seq_002` incluida. Costo según el saldo de la Console: de 5,00 a 4,88 USD, es decir 0,12 USD (17.816 tokens de entrada, 9.352 de salida).

**Observaciones** (datos de `events.jsonl`):

1. De 15 llamadas al modelo, 8 terminaron con exactamente 700 tokens de salida, que es el valor de `max_tokens`. Entre ellas están las 5 llamadas del Explorer, una por secuencia.
2. En 3 de las 5 secuencias (`seq_001`, `seq_003`, `seq_004`) el texto del Explorer llegó vacío. En `seq_002` y `seq_005` quedó cortado a media frase.
3. El Critic sí usó sus herramientas: llamó a `check_alphabet` y a `count_motif` en las 5 secuencias. En `seq_002` contó `GATTACA` 5 veces, en las posiciones 5, 15, 25, 35 y 46.
4. Después de ese conteo, la última llamada del Critic en `seq_002` terminó con 700 tokens y texto vacío. El veredicto nunca se escribió, y el harness lo registró como `DESCARTADO`.
5. En los 5 casos, `summary.json` dice `critic_stopped: end_turn`. El registro no guarda el `stop_reason` real de la API, así que desde `summary.json` no se distingue un veredicto de un corte.

**Lo que no sabemos:** si el texto vacío del Explorer se debe solo al límite de 700 tokens o si el modelo gastó parte del presupuesto en razonamiento que `events.jsonl` no registra. Tampoco sabemos qué habría decidido el Critic en `seq_002` y `seq_004` con espacio para terminar.

**Conclusión:** el resultado de esta corrida mide el límite de `max_tokens`, no la capacidad del Critic. Las 5 etiquetas `DESCARTADO` no se pueden interpretar como juicios.

**Cambio antes de la corrida 2:** subir `max_tokens` de 700 a 2000 en `bin/agent_loop.py`. Es un solo cambio, para que la diferencia entre corridas tenga una sola causa. Con las respuestas cerca de 700 tokens, 2000 deja un margen de casi tres veces.

**Pendiente para el post 02** (no se toca ahora): tratar `stop_reason == "max_tokens"` como error visible en lugar de como un final normal, y guardar el `stop_reason` real en `events.jsonl`.

---

## Corrida 2 · `20261228-213239_b655ae1`

**Configuración:** igual que la corrida 1, salvo `max_tokens=2000`.

**Esperábamos:** que las llamadas dejaran de cortarse, y que el Critic descartara las secuencias sin patrón real y dejara solo a `seq_002`.

**Pasó:** las 5 secuencias terminaron en `SOBREVIVE`. Tokens: 32.249 de entrada y 17.462 de salida. Costo según el saldo de la Console: de 4,88 a 4,64 USD, es decir 0,24 USD, el doble de la corrida 1 porque ya no se cortan las respuestas.

**Observaciones** (de `summary.json`, `events.jsonl` y `notebook.md`):

1. El límite dejó de ser el problema: 0 de 15 llamadas llegaron a 2000 tokens, y la más larga usó 1865. El cambio de la corrida 1 hizo lo que debía.
2. El Critic usó sus herramientas en las 5 secuencias: 29 llamadas, 5 a `check_alphabet` y 24 a `count_motif`. Todas las posiciones que dio el Explorer coinciden con las de la herramienta.
3. El Critic encontró errores del Explorer. En `seq_003` corrigió una probabilidad (el Explorer dio ~1/10⁶ para dos 10-meros idénticos y el Critic la estimó cerca de 10⁻³ al contar los pares posibles). En `seq_005` señaló que `GCTAGC`, que el Explorer llamó común, no aparece en esa secuencia.
4. `seq_005` sobrevivió aunque el Explorer escribió que no había nada que investigar. El Critic confirmó con herramientas que no había nada, y cerró con `SOBREVIVE`.
5. `seq_004` (`chance_motif`) sobrevivió con el Critic diciendo que el hallazgo es débil y está descrito como débil. `seq_001` y `seq_003` (`none`) también sobrevivieron.
6. El prompt del Critic pide intentar falsificar "el hallazgo" y terminar con `SOBREVIVE` o `DESCARTADO`. En esta corrida el veredicto respondió a la pregunta de si el Explorer describió bien lo que vio, que es distinta de si hay un patrón real.
7. A partir de `seq_003`, el Explorer compara con secuencias anteriores. Es consecuencia del cuaderno compartido en su prompt, y su entrada crece de 298 tokens en `seq_001` a 5520 en `seq_005`.
8. `seq_001`, etiquetada `none`, contiene un 13-mer exacto repetido dos veces (posiciones 22 y 38, confirmado por `count_motif`). En los datos, `none` significa que no tiene el array plantado, no que no tenga repeticiones.

**Conclusión:** el cambio a `max_tokens=2000` resolvió el corte, y deja a la vista la siguiente causa: con este prompt, `SOBREVIVE` no separa patrones reales de descripciones fieles. De las 5 secuencias, solo `seq_002` tiene el array plantado; las otras 4 sobrevivieron sin tenerlo, así que el Critic no distingue entre ellas.

**Cambio antes de la corrida 3:** reescribir la pregunta que responde el veredicto en `assets/critic.txt`, y nada más (el Explorer, el modelo y `max_tokens` quedan igual). Antes, el Critic intentaba falsificar "el hallazgo" y respondía `SOBREVIVE` o `DESCARTADO`. Ahora decide si hay un patrón real que el azar no explique:

- `SOBREVIVE` si el patrón es real y resiste los intentos de falsificación.
- `DESCARTADO` si el hallazgo es ruido o coincidencia, si el Explorer no encontró nada, o si el patrón es demasiado débil para distinguirlo del azar.
- Se añade que describir bien lo que se vio no basta para `SOBREVIVE`.

**Qué mirar en la corrida 3:** si `seq_005` y `seq_004` pasan a `DESCARTADO`, si `seq_002` sigue en `SOBREVIVE`, y qué hace el Critic con `seq_001` y `seq_003`, que tienen repeticiones exactas aunque no el array plantado.

---

## Corrida 3 · `20261228-214131_8311ad5`

**Configuración:** igual que la corrida 2, con el Critic v2 (`assets/critic.txt`). Es la corrida que se grabó:

![Corrida 3 del TUI](figures/corrida-tres.gif)

**Esperábamos:** `seq_002` en `SOBREVIVE`, y `seq_004` y `seq_005` en `DESCARTADO`. Con `seq_001` y `seq_003` no teníamos una expectativa clara.

**Pasó:**

| Secuencia | `truth` | Estado |
|---|---|---|
| `seq_001` | `none` | `SOBREVIVE` |
| `seq_002` | `repeat_array` | `SOBREVIVE` |
| `seq_003` | `none` | `SOBREVIVE` |
| `seq_004` | `chance_motif` | `DESCARTADO` |
| `seq_005` | `none` | `DESCARTADO` |

Tokens: 30.353 de entrada y 18.067 de salida. Costo según el saldo de la Console: de 4,64 a 4,40 USD, es decir 0,24 USD. Las tres corridas costaron 0,60 USD en total.

**Observaciones** (de `summary.json`, `events.jsonl` y `notebook.md`):

1. El cambio de prompt movió los veredictos en la dirección buscada. `seq_005`, donde el Explorer no encontró nada, pasó a `DESCARTADO`: el Critic revisó cuatro motivos con `count_motif` y no halló nada. Ese descarte es un juicio. `seq_002` se mantuvo en `SOBREVIVE`.
2. El descarte de `seq_004` no es un juicio. 3 de las 15 llamadas llegaron al tope de 2000 tokens: el Explorer en `seq_003`, el Explorer en `seq_004` y la última llamada del Critic en `seq_004`. Esa última terminó con texto vacío, y el harness la registró como `DESCARTADO`. El resultado coincide con la etiqueta `chance_motif`, pero por el corte y no porque el Critic lo decidiera.
3. Una llamada con 2000 tokens de salida y 0 caracteres de texto es compatible con que el modelo gaste su presupuesto en contenido que no es texto, por ejemplo razonamiento. `events.jsonl` solo guarda el texto, así que no podemos confirmarlo.
4. Los cortes del Explorer llegan al Critic. El Explorer de `seq_003` quedó cortado, y el Critic lo notó: escribió que no pudo verificar esa afirmación y que no la tuvo en cuenta.
5. `seq_001` y `seq_003`, etiquetadas `none`, sobrevivieron con razones verificadas. En `seq_001` el Critic corrigió al Explorer: no hay espaciador `AT`, la repetición es el 16-mer `ATCGTAGCTAGCATCG` en tándem exacto (posiciones 19-34 y 35-50). En `seq_003` el Critic confirmó un tándem `ATCG` de 12 pb y una repetición de 10 pb, y estimó para cada una una probabilidad por azar del orden de 10⁻³ o menor.
6. Las dos repeticiones de `seq_001` y `seq_003` existen. Con las herramientas actuales, el Critic no tiene cómo distinguir entre una repetición real en esas secuencias y el array plantado en `seq_002`. La etiqueta `none` quiere decir que no tienen el array, no que no tengan repeticiones.

**Conclusión:** con tres corridas, el harness llegó a un estado en el que 3 de las 5 etiquetas coinciden con `truth`, y una de esas 3 coincide por un corte. El Critic v2 hace lo pedido cuando termina de escribir. Los dos problemas que quedan (un corte que decide el veredicto sin dejar rastro, y secuencias `none` que contienen repeticiones exactas) son contenido del post 02.

---

## Pendientes para el post 02

- Tratar `stop_reason == "max_tokens"` como error visible, no como un final normal.
- Guardar en `events.jsonl` el `stop_reason` real y los tipos de bloque de cada respuesta, para saber en qué se gastan los tokens cuando el texto sale vacío.
- Revisar los datos: decidir si `none` debe significar "sin repeticiones" o "sin el array plantado", y ajustar `toy_sequences.json` o las etiquetas.
