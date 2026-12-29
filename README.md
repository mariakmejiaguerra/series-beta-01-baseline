# Series Beta · idea 001 . mini harness mejorado 

Minimo ejemplo.

| Pieza | Archivo | Qué es |
|---|---|---|
| El while | `bin/agent_loop.py` | llama al modelo, ejecuta herramientas, repite |
| Roles | `assets/explorer.txt`, `assets/critic.txt` | prompts versionados |
| Herramientas | `bin/mini_harness.py` | el Critic calcula (count_motif, check_alphabet) |
| Memoria | `results/<run>/notebook.md` | cuaderno por corrida |
| Datos | `data/toy_sequences.json` | patrón real (seq_002) y patrón por azar (seq_004); `truth` no se muestra a los agentes |
| Vista | `bin/tui_harness.py` | solo pinta eventos |

## Correr
Asumimos que ya leíste [`series-beta-00-while`](https://github.com/mariakmejiaguerra/series-beta-00-while) y tienes el entorno `series-beta`. Este post añade dependencias, así que primero actualízalo:
```
conda env update -f bin/environment.yaml --prune && conda activate series-beta
ant auth login                 # inicia sesión; o: export ANTHROPIC_API_KEY=... (ver .env.example)
python bin/tui_harness.py      # o: python bin/mini_harness.py
```
Cada corrida crea `results/<fecha>_<hash>/` con `meta.json`, `events.jsonl`, `notebook.md`, `summary.json`.
El modelo por defecto es `claude-sonnet-5-5`; cámbialo con la variable `HARNESS_MODEL` (queda registrado en `meta.json`).

### ¿Sin API key?
- Sin clave, con `ant auth login`, o con una clave de API: [`docs/api-key.md`](docs/api-key.md). Los créditos de la Console hacen falta en ambos casos.
- Para probar todo sin API ni costo: `pytest` (un cliente falso hace de modelo y comprueba que las piezas funcionan juntas; también desde el panel de pruebas de VSCode).
- Para ver el TUI en movimiento sin API: `python bin/tests/demo_tui.py` (`--delay 2` imita la latencia del modelo real).

## Qué pasó al correrlo
![Corrida 3 del TUI](docs/figures/corrida-tres.gif)

Tres corridas reales, cada una con un cambio: las respuestas se cortaban, el veredicto del Critic medía otra cosa, y al arreglarlo aparecieron dos problemas nuevos. Todo está en la [bitácora](docs/log.md).

## Inspiración
Un harness mínimo, en la línea de la arquitectura de agentes de:

Yoon PH, Athukoralage JS, Ameisen E, et al. Autonomous AI agents discover reverse transcriptases with tandem repeat arrays. bioRxiv (2026). https://doi.org/10.64898/2026.10.05.755809

Los `repeat_array` de `data/toy_sequences.json` aluden a los arrays de repeticiones en tándem que describe.

## Cómo se hizo
Autoría y dirección: María Katherine Mejía Guerra. Definió la idea, la estructura del
repo y el diseño del experimento, tomó las decisiones, escribió borradores del código.

Asistencia: Claude (Anthropic) trabajó como asistente de programación. Revisó el código, escribió pruebas y leyó los resultados de cada corrida para la bitácora ([`docs/log.md`](docs/log.md)).
