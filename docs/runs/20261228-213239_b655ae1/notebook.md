## seq_001
**Explorer:** **Hallazgo modesto, con una repetición clara pero corta (50 pb).**

- **Repetición directa:** `GTAGCTAGCATCG` (13 pb) aparece en las posiciones 22-34 y 38-50, separada por `ATC`. Equivale a una unidad de ~16 pb (`GTAGCTAGCATCGATC`) repetida 1,8 veces. Además, `GCATCG` aparece 3 veces (17-22, 29-34, 45-50).
- **Palíndromos:** hay varios sitios de 6 pb que son su propio complemento inverso: `CGTACG` (4-9), `GCATGC` (13-18), `GCTAGC` (25-30 y 41-46) y `ATCGAT` (31-36). Con solo 4 letras y 50 pb, esto puede ser azar, y no lo marcaría por sí solo.
- **Conclusión:** la repetición en tándem es real, pero con 50 pb y solo dos copias su significancia es baja. Merece una revisión de baja prioridad si hay contexto genómico más largo, y no hay evidencia de algo más raro.

**Critic:** **Qué calculé**
- `check_alphabet`: la secuencia es válida. Solo tiene A, C, G y T, así que no hay artefactos por caracteres raros.
- `count_motif`: la herramienta devuelve posiciones base 0. Al pasarlas a base 1, todas las coordenadas del Explorer coinciden.

| Motivo | Resultado (base 1) | ¿Coincide con el Explorer? |
|---|---|---|
| `GTAGCTAGCATCG` | 2 copias, en 22 y 38 | Sí |
| `GCATCG` | 3 copias, en 17, 29 y 45 | Sí |
| `CGTACG` | 1 copia, en 4 | Sí |
| `GCATGC` | 1 copia, en 13 | Sí |
| `GCTAGC` | 2 copias, en 25 y 41 | Sí |
| `ATCGAT` | 1 copia, en 31 | Sí |
| `GTAGCTAGCATCGATC` (unidad de 16 pb) | 1 copia, en 22 | Matiz, ver abajo |

**Intentos de falsificación**
- **Repetición:** es real y exacta, no es un error de conteo. Las dos copias empiezan a 16 pb de distancia (22 y 38), lo que es coherente con una unidad de 16 pb.
- **Unidad de 16 pb:** la unidad completa aparece solo una vez. La segunda copia queda cortada por el final de la secuencia, con 13 de 16 pb. Por eso lo correcto es hablar de "1,8 repeticiones" y no de dos unidades completas.
- **Palíndromos:** no son independientes. Dos de los sitios `GCTAGC` y el `ATCGAT` están dentro de la región repetida, así que la repetición los duplica. El Explorer ya dijo que esto puede ser azar y no lo usó como evidencia.
- **Significancia:** con 50 pb y solo 2 copias, la evidencia estadística es débil. No calculé un valor p, así que eso es una valoración cualitativa.

**Conclusión:** no logré refutar el hallazgo. Los datos lo respaldan y el Explorer lo presentó como modesto y de baja prioridad. Sobrevive solo con esa formulación modesta. No aguantaría una afirmación más fuerte.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_002
**Explorer:** **Sí, hay algo que vale la pena investigar.** `GATTACA` (7 pb) aparece 5 veces exactas en la secuencia de 53 pb, en las posiciones 6, 16, 26, 36 y 47 (base 1).

- **Estructura:** las copias están separadas por espaciadores cortos, `GTC`, `TTC`, `CGA` y `TGCA` (3, 3, 3 y 4 pb). El periodo es casi regular, de unos 10 pb (10, 10, 10 y 11). Es una repetición en tándem imperfecta con espaciadores variables, y la secuencia empieza con `ATGCG` como flanco 5'.
- **Significancia:** un 7-mer concreto tiene una probabilidad de ~1/16384 por posición, así que se esperaría ~0,003 copias al azar en 53 pb. Cinco copias exactas no parecen casualidad, aunque es una estimación aproximada con composición uniforme y sin un valor p formal.
- **Contraste con seq_001:** esta repetición es más fuerte que la de seq_001, que tenía solo dos copias. Los palíndromos allí eran poco informativos, y aquí no hay nada llamativo en ese sentido.

Recomiendo que el Critic verifique las coordenadas con `count_motif` y compruebe si hay variantes cercanas, por ejemplo `ATTACA` sin la G inicial, en los espaciadores.

**Critic:** **Qué calculé**
- `check_alphabet`: la secuencia es válida y solo tiene A, C, G y T.
- `count_motif` con `GATTACA`: hay 5 copias. La herramienta da posiciones 0-based (5, 15, 25, 35, 46), que en base 1 son 6, 16, 26, 36 y 47. Coinciden con lo que dijo el Explorer.
- `count_motif` con `ATTACA`, la variante sin G inicial: también hay 5 copias, en las posiciones 6, 16, 26, 36 y 47. Cada `ATTACA` es entonces la cola de un `GATTACA`. No hay variantes cercanas ocultas en los espaciadores.
- Reconstruí la secuencia a mano: `ATGCG`+`GATTACA`+`GTC`+`GATTACA`+`TTC`+`GATTACA`+`CGA`+`GATTACA`+`TGCA`+`GATTACA` suman 53 pb. Los espaciadores `GTC`, `TTC`, `CGA` y `TGCA` y los periodos (10, 10, 10, 11) son correctos.

**Intentos de falsificación**
- **Coordenadas:** no hay error. Las copias no se solapan y no hay conteos inflados.
- **Ruido o azar:** con 47 posiciones posibles y una probabilidad de 1/16384 por posición, se esperan unas 0,003 copias. Cinco copias exactas y casi equiespaciadas no son plausibles por azar. La estimación asume composición uniforme y no es un valor p formal, pero el margen es enorme.
- **Sesgo post hoc:** `GATTACA` es un motivo muy conocido, pero la repetición existe igual con cualquier motivo. Ese sesgo no la invalida.
- **Interpretación:** "repetición en tándem imperfecta" es correcto, porque los espaciadores son de 3 a 4 pb y no son idénticos. Que sea funcional o biológicamente relevante no se puede decir con estas herramientas. Parece una secuencia sintética o de prueba.
- **Comparación con seq_001:** no la verifiqué, porque no tengo esa secuencia. No afecta al hallazgo principal.

El hallazgo se mantiene en lo verificable: 5 copias exactas, posiciones correctas y una repetición muy improbable por azar.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_003
**Explorer:** **Sí, hay algo moderado que vale la pena revisar.** La secuencia mide 51 pb (base 1), y lo verifiqué a mano, sin herramientas.

- **Repetición directa en los extremos:** `GCTAGCTAGG` (10 pb) aparece en 10-19 y en 42-51, con la segunda copia terminando justo en el extremo 3'. Dentro de cada copia hay además un `CTAGCTAG` (tándem de `CTAG`). Por azar es improbable, ya que dos 10-meros idénticos tienen probabilidad ~1/10⁶ por par de posiciones.
- **Tándem interno:** `ATCG` se repite 3 veces seguidas en 28-39 (`ATCGATCGATCG`). Es un motivo autocomplementario: `ATCGAT` y `CGATCG` son palíndromos.
- **Palíndromos:** también hay `CCATGG` (5-10, sitio NcoI) y `GCTAGC` (10-15 y 42-47). Los palíndromos de 6 pb pueden salir por azar, así que no los usaría como evidencia por sí solos.

Se parece a seq_001, que también tenía `GCTAGC`, `ATCGAT` y bloques `GTAGCTAGC`, así que puede ser de la misma familia sintética. El hallazgo es modesto y no hay evidencia de función. El Critic debería comprobar con `count_motif` las posiciones de `GCTAGCTAGG` y `ATCG`.

**Critic:** **Qué calculé**
- `check_alphabet`: la secuencia es válida y solo tiene A, C, G y T.
- `count_motif` para `GCTAGCTAGG`: 2 apariciones, en las posiciones 9 y 41. Las posiciones son base 0, es decir, 10-19 y 42-51 en base 1. Coincide con lo que dijo el Explorer, y la segunda copia termina en el extremo 3'.
- `count_motif` para `ATCG`: 3 apariciones, en 27, 31 y 35 (base 0). Son consecutivas y sin hueco, es decir, 28-39 en base 1. Coincide con `ATCGATCGATCG`.
- `count_motif` para `GCTAGC`: 2 apariciones, en 9 y 41 (base 0). Están dentro de las dos copias del 10-mero.
- `count_motif` para `CCATGG`: 1 aparición, en 4 (base 0), es decir, 5-10 en base 1. Es el sitio NcoI que citó el Explorer.

**Lectura escéptica**
- Todas las posiciones que dio el Explorer son correctas, así que no hay error de conteo.
- La probabilidad que dio el Explorer, ~1/10⁶, es demasiado optimista. Ese valor es para un solo par de posiciones. Con unas 42 posiciones de inicio hay unos 900 pares posibles, así que lo esperado por azar sería ~10⁻³. Eso sigue siendo bajo, pero menos llamativo de lo que él sugirió.
- Los palíndromos de 6 pb (`GCTAGC`, `CCATGG`) son comunes por azar. Además, `GCTAGC` no es independiente: es parte del mismo 10-mero repetido, así que no suma evidencia.
- El tándem `ATCG`×3 es real, pero 3 copias de un 4-mero son poca evidencia estadística.
- La secuencia parece sintética, y el Explorer también lo notó. En ese caso las repeticiones pueden venir del diseño y no de un proceso biológico. El hallazgo no dice nada sobre función, y el Explorer tampoco lo afirma.

**Veredicto:** El hallazgo es descriptivo y modesto, y las herramientas lo confirman. La repetición directa de 10 pb en los extremos y el tándem `ATCG` son reales. Solo habría que corregir la estimación de probabilidad y no leer la repetición como señal funcional. Con esas reservas, no logré falsificarlo.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_004
**Explorer:** **Hallazgo modesto, sin nada realmente raro (49 pb, base 1).**

- **Repetición:** `GCCGTA` aparece 3 veces, en 3, 14 y 32. Las dos primeras copias se extienden a `CCGTAG` (4-9 y 15-20), separadas por 11 pb. La tercera diverge en la última base (`CCGTAT`, 33-38). Es una repetición dispersa y no en tándem, con ~11 y ~18 pb entre copias.
- **Sitios palindrómicos:** `GGATCC` (BamHI, 20-25) y `GCTAGC` (28-33), contiguos y casi solapados con `CATG` (25-28). Con 49 pb, dos palíndromos de 6 pb no son evidencia por sí solos.
- **Valoración:** con 3 copias de un 6-mer, una de ellas imperfecta, la significancia es baja, sobre todo tras buscar el motivo post hoc. Comparte motivos de aspecto sintético con seq_001 y seq_003 (`GCTAGC`, `GTAG`, `ATCG`), pero no tiene un patrón tan marcado como `GATTACA` en seq_002. Como mucho merece prioridad baja, y no hay base para afirmar función.

**Critic:** Los cálculos confirman las coordenadas y los conteos del EXPLORER. No encontré ningún error que invalide su hallazgo.

**Qué calculé**
- **`check_alphabet`:** la secuencia es válida, solo tiene A, C, G y T. Mide 49 pb, como dice el EXPLORER.
- **`GCCGTA`:** aparece 3 veces. Las posiciones 0-based son 2, 13 y 31, es decir, 3, 14 y 32 en base 1. Coincide con lo propuesto.
- **`CCGTAG`:** aparece 2 veces, en 3 y 14 en 0-based (4 y 15 en base 1). La tercera copia no lo cumple, porque termina en `CCGTAT`. Esto confirma que la tercera copia diverge en la última base.
- **`CCGTA`:** aparece 3 veces, en 3, 14 y 32 en 0-based (4, 15 y 33 en base 1). Esto confirma que el núcleo de 5 pb es perfecto y que solo el sexto nucleótido varía.
- **`GGATCC`:** aparece 1 vez, en 19 en 0-based (20–25 en base 1).
- **`GCTAGC`:** aparece 1 vez, en 27 en 0-based (28–33 en base 1).

**Evaluación escéptica**
- Los datos no contradicen ninguna afirmación factual del EXPLORER.
- Su interpretación ya es cauta. Reconoce que el motivo se buscó post hoc, que una copia es imperfecta y que dos palíndromos de 6 pb en 49 pb no prueban nada. También asigna prioridad baja y no atribuye función.
- Yo tampoco puedo reforzar el hallazgo con estos datos. Tres copias de un 6-mer en 49 pb podrían ser casualidad. La secuencia parece sintética o de juguete, y no calculé ningún valor esperado por azar.
- No hay un error que falsifique el hallazgo. Lo que queda es un hallazgo débil, descrito como débil.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_005
**Explorer:** **No veo nada que valga la pena investigar en seq_005 (50 pb, base 1, alfabeto ACGT).**

- **Lo único con forma de motivo:** un sitio BamHI `GGATCC` (5-10) y un `CATG` (24-27), ambos palíndromos cortos que son normales por azar. También hay `TAGCA` dos veces (12-16 y 37-41) y `GTCA` dos veces (17-20 y 22-25). Con 50 pb, un par de 5-meros repetidos es lo esperado por azar (~1 par).
- **Lo que no hay:** no hay repeticiones en tándem, ni repeticiones largas, ni regiones de baja complejidad. Tampoco hay sesgo de composición, y no encuentro nada comparable a `GATTACA` de seq_002 ni al tándem `ATCG` de seq_003.
- **Conclusión:** la secuencia parece ruido o una secuencia aleatoria, y no marcaría ningún hallazgo. No la relaciono con las otras por `GCTAGC` o `GTAG`, porque esos motivos de 4-6 pb aparecen en casi cualquier secuencia corta. No lo verifiqué con herramientas, solo a mano.

**Critic:** **Qué calculé**
- `check_alphabet`: la secuencia es válida y solo tiene A, C, G y T. No hay caracteres raros.
- `count_motif` confirma todos los motivos que citó el EXPLORER. Las posiciones de la herramienta van en base 0, así que coinciden con las suyas en base 1.

| Motivo | Resultado de la herramienta | Posiciones (base 1) |
|---|---|---|
| `GGATCC` | 1 vez | 5-10 |
| `CATG` | 1 vez | 24-27 |
| `TAGCA` | 2 veces | 12-16 y 37-41 |
| `GTCA` | 2 veces | 17-20 y 22-25 |
| `GTAG` | 1 vez | 36-39 |
| `GCTAGC` | 0 veces | no aparece |

**Intento de falsificación**
- **Sitio BamHI (`GGATCC`):** es el único dato que podría llamar la atención. Un 6-mer concreto aparece por azar en unas 45 de 4096 posiciones, o sea ~1%. Es una sola copia, sin contexto ni repetición. Entre los muchos motivos que se podrían mirar en 50 pb, un acierto así no es significativo.
- **`CATG`, `TAGCA` y `GTCA`:** son motivos de 4-5 pb. Que aparezcan una o dos veces en 50 pb es esperable por azar.
- **Error menor del EXPLORER:** dijo que `GCTAGC` aparece "en casi cualquier secuencia corta". En esta secuencia no aparece. Solo hay `GCTAGG` al inicio. Esto no cambia la conclusión, porque solo descartaba una relación con otras secuencias.
- **Limitación:** no verifiqué con herramientas la ausencia de tándems ni el sesgo de composición. Las repeticiones encontradas (`TAGCA` y `GTCA`) no son adyacentes, así que no forman tándem.

**Conclusión:** la afirmación nula del EXPLORER ("no hay nada que investigar") resiste la verificación. No encontré ningún motivo con evidencia de que no sea ruido.

SOBREVIVE

**Estado final:** SOBREVIVE

