# Series Beta · idea 001 . mini harness mejorado 

Minimo ejemplo.

| Pieza | Archivo | Qué es |
|---|---|---|
| El while | `bin/agent_loop.py` | llama al modelo, ejecuta herramientas, repite |
| Roles | `assets/explorer.txt`, `assets/critic.txt` | prompts versionados |
| Herramientas | `bin/mini_harness.py` | el Critic calcula y falsifica (`count_motif`, `check_alphabet`, `shuffle_null` en `bin/null_model.py`) |
| Memoria | `results/<run>/notebook.md` | cuaderno por corrida |
| Datos | `data/toy_sequences.json` | patrón real (seq_002) y patrón por azar (seq_004); `truth` no se muestra a los agentes |
| Vista | `bin/tui_harness.py` | solo pinta eventos |
| Línea base | `bin/baseline.py` | tres reglas sin IA contra las que se compara el harness (ver [Línea base](#línea-base)) |
| Evaluación | `bin/evaluate.py` | compara reglas y corridas con `truth`; las `INCOMPLETO` se informan aparte |

## Glosario

Los términos son los del [preprint de Anthropic](#inspiración), donde una campaña es una ejecución completa del harness.

| Término | Significa | En el código |
|---|---|---|
| Paso | una llamada al modelo y las herramientas que pida | una vuelta del `while` en `agent_loop` |
| Agente | un `while` de hasta `max_steps` pasos con un rol (Explorer o Critic) | `agent_loop` |
| Tarea | analizar una secuencia con un Explorer y luego un Critic | `process_sequence` |
| Corrida | una ejecución del harness; deja una carpeta con `meta.json`, `events.jsonl`, `notebook.md` y `summary.json` | `start_run`, `results/<corrida>/` |
| Campaña | todas las tareas de una corrida sobre un conjunto de datos | `run_campaign` |
| Réplica | la misma campaña (modelo, datos, `--shuffle`, prompts) lanzada otra vez; el muestreo no se puede fijar, así que cada réplica es independiente | `evaluate.py` con varios `summary.json` |
| Veredicto | `SOBREVIVE` o `DESCARTADO`, según la última palabra del Critic | `verdict()` |
| `INCOMPLETO` | el Explorer o el Critic no terminó con `end_turn` (corte por `max_tokens` o bucle por `max_steps`); no es acierto ni error | `process_sequence` |
| Sin leer | secuencia que el presupuesto de tokens dejó sin procesar | `unread` en `coverage` |
| Cobertura | qué se leyó, qué no y cuántos patrones reales se perdieron por cada causa | `coverage` en `summary.json` |
| Línea base | reglas sin IA que se miden sobre los mismos datos | `baseline.py` |

## Diagramas

Arquitectura del harness y de la línea base:

![Arquitectura](docs/figures/arquitectura_series_beta_01_es.svg)

Cuadrícula del experimento (lo punteado está por correr):

![Experimento](docs/figures/experimento_series_beta_01_es.svg)

Versión en inglés: [arquitectura](docs/figures/architecture_series_beta_01_en.svg) · [experimento](docs/figures/experiment_series_beta_01_en.svg).

## Línea base

La línea base son tres reglas sin IA (`bin/baseline.py`). Cada una lee la secuencia y responde si hay un patrón; no ve `truth`. Responder "hay patrón" equivale a `SOBREVIVE` en el harness. Las reglas no cuestan nada y dan siempre la misma respuesta, así que el harness se compara contra ellas.

| regla | qué hace | umbral |
|---|---|---|
| `copias` | hay patrón si algún k-mero (k de 6 a 11) aparece varias veces: detecta un array | 5 copias o más |
| `repetida` | hay patrón si una subsecuencia aparece dos veces sin solaparse: detecta cualquier repetición exacta | 8 pb o más |
| `siempre_no` | nunca ve patrón: con 10 positivos en 40 acierta 30, es el mínimo a superar | no tiene |

Los umbrales se fijaron una vez con el toy de cinco secuencias (donde el array tiene 5 copias) y no se reajustaron con los conjuntos de 40. Por eso `copias` no detecta los 3 arrays de 4 copias.

## Qué pasó al correrlo

Aciertos sobre 40 secuencias (10 positivos), con la línea base y con Haiku 5.5:

| método | qué hace | v1 `sin-repeticiones` | v2 `sin-array` | costo |
|---|---|---|---|---|
| `copias` | busca un k-mero repetido 5 o más veces | 37/40 | 37/40 | 0 |
| `repetida` | busca una repetición exacta de 8 pb o más | 39/40 | 29/40 | 0 |
| `siempre_no` | responde siempre "no hay patrón" | 30/40 | 30/40 | 0 |
| Haiku 5.5 | Explorer y Critic con `shuffle_null` | 35/40 (dos réplicas) | 27/40 | 0,19 a 0,21 USD |

- Con el tope de `max_tokens` en 2000, 3 de 5 secuencias de Haiku quedaron `INCOMPLETO`: sus bloques `thinking` gastaban el presupuesto. Con 8000, ninguna de 40.
- El Critic confirmaba los recuentos y descartaba por falta de un control. Con `shuffle_null` ese control existe y casi todos los positivos dan `p_value` 0,0002; el Critic pasó a pedir una corrección por comparaciones múltiples.
- Entre dos corridas idénticas el total se mantuvo (5 de 10 positivos) y cuatro positivos cambiaron de veredicto.
- En v2 los seis falsos positivos son `none` con una repetición exacta incidental: la ambigüedad de `none` medida.

La bitácora tiene cada corrida con sus números ([`docs/log.md`](docs/log.md)); las carpetas están en [`docs/runs/`](docs/runs). La placa de la corrida de Haiku sobre `dataset_v1`, con el Critic que solo cuenta motivos:

![Haiku 5.5 sobre dataset_v1](docs/figures/haiku-v1.gif)

## Correr
Asumimos que ya leíste [`series-beta-00-while`](https://github.com/mariakmejiaguerra/series-beta-00-while) y tienes el entorno `series-beta`. Este post añade dependencias, así que primero actualízalo:
```
conda env update -f bin/environment.yaml --prune && conda activate series-beta
ant auth login                 # inicia sesión; o: export ANTHROPIC_API_KEY=... (ver .env.example)
python bin/tui_harness.py      # o: python bin/mini_harness.py
```
Cada corrida crea `results/<fecha>_<hash>/` con `meta.json`, `events.jsonl`, `notebook.md`, `summary.json`.
Con el conjunto de 40 secuencias, otro modelo y un tope de gasto:

```bash
HARNESS_MODEL=claude-haiku-5-5 HARNESS_DATA=data/dataset_v1.json \
  python bin/tui_harness.py --shuffle 1 --budget-tokens 200000
```

- `--budget-tokens T`: deja de empezar secuencias al pasar T tokens; las que no se alcanzan quedan `sin leer`. La última puede pasarse del tope.
- `--shuffle SEED`: orden aleatorio reproducible. `--n N`: muestra de N secuencias.

Para compararla con la línea base: `python bin/evaluate.py results/<corrida>/summary.json` (incluye la cobertura de la corrida).

Para medir cuánto varía la misma configuración, corre el comando varias veces y pasa todas las corridas: `python bin/evaluate.py results/*/summary.json`. El harness no envía `temperature` ni otros parámetros de muestreo, porque Haiku 5.5 puede rechazarlos.
El modelo por defecto es `claude-sonnet-5-5`; cámbialo con la variable `HARNESS_MODEL` (queda registrado en `meta.json`).

### ¿Sin API key?
- Sin clave, con `ant auth login`, o con una clave de API: [`docs/api-key.md`](docs/api-key.md). Los créditos de la Console hacen falta en ambos casos.
- Para probar todo sin API ni costo: `pytest` (un cliente falso hace de modelo y comprueba que las piezas funcionan juntas; también desde el panel de pruebas de VSCode).
- Para ver el TUI en movimiento sin API: `python bin/tests/demo_tui.py` (`--delay 2` imita la latencia del modelo real).

## Bitácora
Cada cambio de este post, con lo que había, lo que cambió y por qué, está en [`docs/log.md`](docs/log.md). El punto de partida y las tres corridas reales del post 00 están en [`series-beta-00-while`](https://github.com/mariakmejiaguerra/series-beta-00-while/blob/post-00/docs/log.md).

## Inspiración
Un harness mínimo, en la línea de la arquitectura de agentes de:

Yoon PH, Athukoralage JS, Ameisen E, et al. Autonomous AI agents discover reverse transcriptases with tandem repeat arrays. bioRxiv (2026). https://doi.org/10.64898/2026.10.05.755809

Los `repeat_array` de `data/toy_sequences.json` aluden a los arrays de repeticiones en tándem que describe.

## Cómo se hizo
Autoría y dirección: María Katherine Mejía Guerra. Definió la idea, la estructura del
repo y el diseño del experimento, tomó las decisiones, escribió borradores del código.

Asistencia: Claude (Anthropic) trabajó como asistente de programación. Revisó el código, escribió pruebas y leyó los resultados de cada corrida para la bitácora ([`docs/log.md`](docs/log.md)).
