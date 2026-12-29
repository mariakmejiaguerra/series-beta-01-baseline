## seq_024
**Explorer:** Hay algo menor pero probablemente no relevante. La secuencia tiene 50 nt y contiene una repetición en tándem corta, **GAATC·GAATC** (posiciones ~28-37), de solo dos copias de una unidad de 5 nt. También aparece el sitio de restricción **CTCGAG** (XhoI, palíndromo) en la posición ~21-26 y varias ocurrencias de GATC. Ninguno de estos rasgos es raro ni estructuralmente inesperado en una secuencia de este tamaño, así que no lo recomendaría como hallazgo para investigar a fondo. Lo anotaría en el cuaderno como "descartado: repeticiones cortas y sitios de restricción comunes, sin estructura inusual".

**Critic:** **Qué calculé**

- **Alfabeto:** la secuencia es válida (solo A, C, G, T).
- **Conteos (posiciones 0-based, coinciden con el EXPLORER):**
  - GAATC aparece 2 veces, en 27 y 32. Son copias adyacentes, así que la repetición en tándem es real como cadena de letras.
  - CTCGAG aparece 1 vez, en 22.
  - GATC aparece **1 vez**, en 43.
- **Control por azar, GAATC:**
  - Barajado por composición (5000 réplicas): p = 0.0012.
  - Markov de orden 1 (5000 réplicas): p = 0.0042. La herramienta advierte que los parámetros se estiman de la misma secuencia.
- **Control por azar, CTCGAG:** Markov de orden 1 da p = 0.024 con 1 sola ocurrencia. Esto no tiene peso, porque una sola ocurrencia de un sitio de 6 nt en ~45 ventanas es lo esperable.

**Por qué el hallazgo no sobrevive**

1. **Selección post hoc.** GAATC no se eligió a priori. Se eligió porque era una repetición llamativa dentro de la misma secuencia. Hay 1024 pentámeros posibles. Si corrijo por haber buscado entre todos, el p-valor de 0.0012 pasa a ~1.2 y el de 0.0042 pasa a ~4.3. Con esa corrección, no se distingue del azar.
2. **Tamaño del efecto.** Dos copias de una unidad de 5 nt en 50 nt es una señal muy pequeña. El control por azar lo confirma solo en el sentido de que no es extraordinario por composición, pero no dice que sea funcionalmente relevante.
3. **Error en la descripción del EXPLORER.** Afirma "varias ocurrencias de GATC", pero solo hay una. Ese detalle es falso y no sostiene nada.
4. **CTCGAG.** Es un único sitio de restricción común. No aporta estructura que requiera investigación.

Coincido con el EXPLORER en que no hay nada que investigar a fondo, pero por razones algo distintas. La repetición tiene p bajo sin corregir, aunque se pierde al corregir por la búsqueda. El EXPLORER además describió mal un dato (GATC).

DESCARTADO

**Estado final:** DESCARTADO

## seq_003
**Explorer:** **Veredicto: no hay nada que valga la pena investigar.** La secuencia (50 nt) tiene como rasgo más llamativo un homopolímero de 5 G consecutivas (posiciones 4-8, GGGGG), que es común en ADN y no es raro. También hay una parte rica en C (CCTCCC, posiciones 12-17), igualmente poco distintiva. Encontré "ACGA" dos veces (posiciones 28 y 36), pero no están en tándem y es un motivo corto que aparece por azar en secuencias de este tamaño.

Propongo anotarla en el cuaderno como "descartado: homopolímero GGGGG y motivos cortos esperables, sin estructura inusual".

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida, solo contiene A, C, G y T.
- **count_motif**: el tool devuelve posiciones base 0. ACGA aparece 3 veces, en 0-based 27, 35 y 41 (1-based 28, 36 y 42). El EXPLORER reportó dos y omitió la tercera, en la posición 42. GGGGG aparece una vez (1-based 4-8).
- **shuffle_null, composición (5000 barajados)**: ACGA observado 3, media nula 0.30, p = 0.0026.
- **shuffle_null, markov1 (5000)**: ACGA observado 3, media nula 0.91, p = 0.063. El tool advierte que los parámetros se estiman de la misma secuencia.
- **shuffle_null, composición, GGGGG**: observado 1, media nula 0.07, p = 0.050. Es un límite, no una señal clara.

**Por qué el hallazgo no sobrevive**

1. **El control más honesto no es significativo.** El barajado por composición ignora la estructura de dinucleótidos. Con el modelo de Markov de orden 1, que preserva esa estructura, ACGA da p = 0.063. Solo el control más débil da p < 0.05.
2. **Hay múltiples pruebas.** Un 4-mer es uno de 256 posibles. Si se revisa a posteriori el motivo que más llama la atención, el p de 0.0026 no vale como evidencia independiente. Con corrección de Bonferroni por 256 pruebas, queda en ≈0.67.
3. **GGGGG es un homopolímero en una secuencia rica en G.** Su p de 0.050 es limítrofe y no se probó con el modelo de Markov. Además, el propio EXPLORER lo descartó.
4. **Lo único que podría interesar** es que ACGA aparece en 36 y 42, separados por 6 nt (ACGAGA·ACGA), una casi repetición. Es una observación post hoc sobre dos copias de un motivo corto, con p no significativo. Podría ser un candidato para una prueba con hipótesis fijada de antemano en otra secuencia, pero no alcanza para afirmar un patrón aquí.

**Corrección al EXPLORER:** omitió la tercera ocurrencia de ACGA (posición 42). El conteo no cambia la conclusión, pero el informe debería reflejarlo.

**Conclusión:** el patrón no resiste la falsificación con el control de Markov. Es consistente con azar y composición.

DESCARTADO

**Estado final:** DESCARTADO

## seq_012
**Explorer:** Sí, hay un patrón que vale la pena revisar: el motivo **GTCGG** aparece 6 veces (posiciones 0-based ~6, 17, 28, 40, 50, 61), con separación de unas 10-12 nt. Forma una repetición en tándem degenerada, con unidad aproximada GTCGGAA(G/T)TTG, de mayor número de copias que el caso GAATC de seq_024. Las copias no son idénticas y el espaciado es irregular, así que conviene tratarlo como hipótesis. Antes de considerarlo un hallazgo, habría que comparar el conteo con un control por barajado o Markov, como se hizo en el cuaderno.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia contiene solo A, C, G y T.
- **count_motif**: GTCGG aparece 6 veces, en las posiciones 6, 17, 28, 40, 50 y 61. Coincide con el conteo del EXPLORER.
- **shuffle_null, composición (5000 barajados)**: observado = 6, media nula = 0.13, máximo nulo = 2, p ≈ 0.0002. Es el límite inferior que permiten 5000 réplicas, así que el p real es como mucho de ese orden.
- **shuffle_null, Markov de orden 1 (5000 simulaciones)**: observado = 6, media nula = 0.58, máximo nulo = 5, p ≈ 0.0002. La herramienta advierte que los parámetros se estimaron de la misma secuencia donde busco el motivo, así que el control es menos independiente de lo deseable.

**Por qué intento falsificarlo**

1. **Motivo elegido a posteriori.** GTCGG se eligió porque ya se veía repetido en la secuencia. Los controles prueban GTCGG en particular, no "algún motivo repetido". Hay 4^5 = 1024 pentámeros posibles. Con una corrección de Bonferroni aproximada, 0.0002 × 1024 ≈ 0.2, que no es significativo. Un pentámero cualquiera podría llegar a 6 copias por azar en esta secuencia corta.
2. **Secuencia corta.** Con ~70 nt, el número esperado de copias de cualquier pentámero es de unas 0.07 bajo composición uniforme. El conteo 6 es raro, pero con tantos motivos posibles la rareza por sí sola no distingue el patrón.
3. **Estructura de repetición.** Las copias se solapan con variaciones (GTTGTCGG, GTCGGAA…), y el espaciado (11, 11, 12, 10, 11) es parecido pero no exacto. Eso es coherente con una repetición degenerada real, pero también con la acumulación de coincidencias en una secuencia que tiene una composición sesgada (muchos T y G).
4. **Qué sí resistiría.** Si GTCGG hubiera estado especificado antes de mirar la secuencia, el p ≈ 0.0002 sería un argumento sólido. Tampoco descarto una repetición biológica real, pero las pruebas actuales no la separan del azar después de corregir por la búsqueda de motivos.

**Veredicto**

No basta con que el conteo sea inusual para este motivo concreto. Tras corregir por haber buscado entre muchos pentámeros, la evidencia no distingue el patrón del azar, y la secuencia es demasiado corta para sostener una conclusión. El EXPLORER describió bien lo que vio, pero eso no basta.

DESCARTADO

**Estado final:** DESCARTADO

## seq_002
**Explorer:** **No hay nada que valga la pena investigar.** La secuencia (50 nt, solo A/C/G/T) no muestra una repetición en tándem ni una estructura inusual. Su rasgo más llamativo es un homopolímero de 5 T (posiciones ~13-17), común en ADN. También hay un par de motivos cortos similares, "CATCC" y "AATCC" (posiciones ~37-46), separados por pocos nucleótidos, pero es una coincidencia esperable en 50 nt y no está en tándem.

Lo anoto como **DESCARTADO: homopolímero TTTTT y motivos cortos esperables, sin estructura inusual.** No ejecuté controles de barajado ni de Markov, así que mi conclusión se basa en la inspección visual.

**Critic:** **Qué calculé:**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G, T.
- **count_motif:** "CATCC" aparece 1 vez (posición 36, base 0), "AATCC" aparece 1 vez (posición 41) y "TTTTT" aparece 1 vez (posición 12). El homopolímero está donde dijo el EXPLORER, y los dos motivos cortos no se repiten.
- **shuffle_null, barajado por composición (5000 réplicas):**
  - TTTTT: p = 0.139
  - CATCC: p = 0.073
- **shuffle_null, Markov de orden 1 (5000 réplicas):**
  - TTTTT: p = 0.318
  - AATCC: p = 0.141

  Este modo estima sus parámetros de la misma secuencia, así que sus p-valores son aproximados.

**Evaluación:** el EXPLORER describió bien lo que vio, pero su conclusión se basaba solo en inspección visual, y los controles ahora la confirman. Ningún motivo supera el umbral habitual de 0.05 en ningún modelo nulo. El homopolímero de 5 T y los pares CATCC/AATCC aparecen una sola vez cada uno, y su frecuencia es compatible con el azar dada la composición de la secuencia. No hay repetición en tándem ni una estructura que el azar no explique. Como el patrón es indistinguible del azar, no sobrevive a la falsificación.

DESCARTADO

**Estado final:** DESCARTADO

## seq_038
**Explorer:** **Sí, vale la pena investigarlo, pero no es un hallazgo confirmado.** El motivo **CCGCGG** (sitio SacII) aparece 4 veces, en las posiciones 4, 15, 26 y 37 (1-based), con espaciado exacto de 11 nt. Forma una repetición en tándem imperfecta de periodo 11, con un prefijo conservado CCGCGGTC y 3 nt variables (GTT, CAT, ACC, AAG). Es más estructurado que el caso GAATC de seq_024.

No he calculado p-valores, así que no lo llamaría patrón. Como en seq_012, el motivo se eligió a posteriori entre miles de hexámeros posibles; debe pasar controles de barajado y Markov antes de considerarlo hallazgo.

**Critic:** **Lo que calculé**

- **check_alphabet:** la secuencia solo contiene A, C, G y T.
- **count_motif:** CCGCGG aparece 4 veces, en posiciones 0-based 3, 14, 25 y 36. En 1-based son 4, 15, 26 y 37, así que coincide con el EXPLORER. El espaciado entre ocurrencias es de 11 nt.
- **shuffle_null, composición (n=5000):** observado 4, media nula 0,069, máximo nulo 2, ninguna simulación igual o superior. p ≈ 0,0002.
- **shuffle_null, Markov de orden 1 (n=5000):** observado 4, media nula 0,139, máximo nulo 3, ninguna simulación igual o superior. p ≈ 0,0002. La herramienta advierte que los parámetros se estiman de la misma secuencia donde se busca el motivo.

**Por qué no sobrevive la falsificación**

1. **Selección a posteriori.** El motivo se eligió entre unos 4096 hexámeros posibles, después de mirar los datos. El p ≈ 0,0002 es para un motivo fijado de antemano. Con corrección de Bonferroni por 4096 pruebas, el p resultante es ≈ 0,8. Aunque los hexámeros están correlacionados y el número efectivo de pruebas es menor, para quedar bajo 0,05 haría falta un número efectivo inferior a unas 250. No lo he demostrado.
2. **El p-valor está en el límite de resolución.** Con 5000 simulaciones, el mínimo posible es 1/5001 ≈ 0,0002. Lo que sé es que p < ~0,0002 para ese motivo, no el valor exacto.
3. **El nulo de Markov es débil para esta secuencia.** El fragmento es rico en GC y contiene CpG, y el modelo de orden 1 se ajusta a la misma secuencia que se analiza. La advertencia de la herramienta es relevante aquí.
4. **La "repetición en tándem de periodo 11" es una interpretación posterior.** Con solo 4 ocurrencias en 52 nt, el espaciado regular es una descripción de cuatro puntos. La estructura del resto del tándem (prefijo CCGCGGTC y las 3 posiciones variables) se identificó después de ver los datos y no se ha sometido a ningún control.
5. **Secuencia corta.** Con 52 nt, cualquier motivo repetido unas pocas veces puede parecer estructurado por casualidad.

**Conclusión**

La recurrencia de CCGCGG resiste los dos controles de barajado con p ≈ 0,0002 para ese motivo concreto. Pero el motivo se eligió entre miles de candidatos, y tras esa corrección el resultado no se distingue del azar. La interpretación de periodo 11 no tiene respaldo estadístico propio. Lo que procede es un p-valor corregido por todos los hexámeros (o por todos los motivos probados), que no he podido calcular con estas herramientas.

DESCARTADO

**Estado final:** DESCARTADO

## seq_033
**Explorer:** **No hay nada que valga la pena investigar.** La secuencia (50 nt, solo A/C/G/T) no muestra repetición en tándem ni estructura inusual. Sus rasgos más visibles son un homopolímero de 5 G (posiciones 8-12) y dos sitios de restricción comunes y de única copia: CTGCAG (PstI, posiciones 15-20) y GAGCTC (SacI, posiciones 33-38). Ninguno es raro en una secuencia de este tamaño, y no ejecuté controles de barajado, así que mi conclusión se basa en la inspección.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida, solo contiene A, C, G, T.
- **count_motif**: CTGCAG aparece 1 vez (posición 14, indexada desde 0, equivale a 15-20 en 1-based). GAGCTC aparece 1 vez (posición 32, o 33-38). GGGGG aparece 1 vez (posición 7, o 8-12). Esto confirma la localización que dio el EXPLORER.
- **shuffle_null** (barajado de composición, n=5000):
  - CTGCAG: observado 1, media nula 0.018, p = 0.018.
  - GGGGG: observado 1, media nula 0.041, p = 0.035.

**Por qué no sobrevive como patrón**

1. **Son apariciones únicas, no un patrón.** Cada motivo aparece una sola vez. Lo que el test mide es si existe al menos una copia, y no hay repetición, enriquecimiento ni organización espacial que sugiera función o estructura.
2. **El p-valor es marginal y no está corregido por comparaciones múltiples.** Hay 4096 hexámeros posibles y 1024 pentámeros. Al elegir a posteriori los motivos más llamativos (sitios de restricción, homopolímero), la probabilidad de que alguno dé p < 0.05 por azar es alta. Un p ≈ 0.02-0.04 con un solo hit no distingue nada.
3. **Los sitios de restricción son coincidencias esperables.** Con 50 nt, la probabilidad de encontrar al menos un sitio de 6 nt en una de las dos cadenas es considerable. El propio EXPLORER señaló que son comunes.
4. **El homopolímero GGGGG** es esperable en secuencias de composición sesgada y el barajado por composición no tiene en cuenta la dependencia entre vecinos. Por eso no he añadido un control markov1, porque no cambiaría la conclusión: el hallazgo ya es débil y no está corregido por múltiples pruebas.
5. **Riesgo de sobreinterpretación.** Describir bien lo visible no basta. El hallazgo del EXPLORER es correcto en lo descriptivo, pero la conclusión "no hay nada que investigar" es la respuesta que los datos sostienen. Ninguna señal supera el umbral de azar con la corrección necesaria.

**Veredicto:** los rasgos son coincidencias de baja significancia en una secuencia corta, sin repetición ni enriquecimiento que los haga distinguibles del azar.

DESCARTADO

**Estado final:** DESCARTADO

## seq_006
**Explorer:** No veo nada que valga la pena investigar en seq_006. La secuencia (50 nt, solo A/C/G/T) tiene un homopolímero de 4 T (posiciones 30-33) y el tetrámero GGAC en dos copias (posiciones 6-9 y 44-47), sin relación de tándem. Con 50 nt, un 4-mer se espera unas 0.18 veces por azar en promedio por motivo, así que dos copias no son extraordinarias, y además encontrar GGAC tras revisar la secuencia es una elección post hoc. Propondría anotarla como **DESCARTADO: homopolímero TTTT y tetrámero GGAC repetido sin estructura inusual**.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G, T.
- **count_motif, GGAC:** 2 apariciones, en las posiciones 5 y 43 (0-based), es decir 6-9 y 44-47 en notación 1-based. Coincide con lo que dijo el EXPLORER.
- **count_motif, TTTT:** 1 aparición, en la posición 29 (0-based), o sea 30-33. También coincide.
- **shuffle_null, composición (5000 barajados):** media nula 0.195, p = 0.0144 (71 secuencias igualan o superan lo observado).
- **shuffle_null, Markov orden 1 (5000 simulaciones):** media nula 0.193, p = 0.0154. La herramienta advierte que los parámetros se estiman de la misma secuencia, pero el resultado es prácticamente igual al de la barajada.

**Por qué el hallazgo no sobrevive**

1. **Corrección por comparaciones múltiples.** El p ≈ 0.015 es para un motivo fijado de antemano. Pero GGAC se eligió después de mirar la secuencia, entre 256 posibles 4-mers. Con una media de ~0.18 apariciones por 4-mer, la probabilidad de ver ≥2 copias de un 4-mer dado es ≈ 0.015. Esperamos unos 256 × 0.015 ≈ 4 tetrámeros con dos copias por puro azar. Con Bonferroni, 0.0144 × 256 ≈ 3.7, así que no es significativo. Este es el argumento decisivo.
2. **El TTTT no aporta nada.** Un homopolímero de 4 nt tiene probabilidad aproximada de 0.17 de aparecer al menos una vez en 50 nt. Es común y no hay evidencia de estructura especial.
3. **No hay tándem ni arreglo.** Las dos copias de GGAC están separadas por ~37 nt y no forman una repetición en tándem ni un patrón periódico.
4. **Sin señal biológica detectada.** Las herramientas no señalan una función, un motivo conocido ni una estructura inusual. Solo hay una coincidencia de conteo.

**Conclusión:** el EXPLORER describió bien lo que vio, pero lo que vio es compatible con el azar al considerar todos los motivos que pudo haber elegido. No hay un patrón que resista la falsificación.

DESCARTADO

**Estado final:** DESCARTADO

## seq_010
**Explorer:** Sí hay un patrón que merece revisión, aunque no lo considero un hallazgo. El motivo **CTAAAG** aparece 6 veces (posiciones 1-based ~5, 14, 24, 33, 43 y 53), con espaciado casi regular de ~10 nt (9-10-9-10-10). Es una repetición degenerada en tándem con unidad aproximada CTAAAGA(T/C)…, y es el caso más estructurado de este lote después de seq_012 y seq_038. No he ejecutado controles de barajado ni de Markov, así que no puedo dar un p-valor. Por el precedente de seq_012, habría que corregir por la búsqueda entre todos los hexámeros antes de considerarlo señal real. La composición rica en A y las rachas AAA pueden inflar el conteo esperado bajo un modelo de Markov, así que ese control es imprescindible.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia solo contiene A, C, G y T.
- **count_motif**: CTAAAG aparece 6 veces. Las posiciones devueltas son 0-based: 4, 13, 23, 32, 43, 52. El EXPLORER dio posiciones 1-based, que coinciden con estas al sumar 1. Los espaciados reales son 9, 10, 9, 11, 9, no "9-10-9-10-10" como escribió el EXPLORER. Es una diferencia menor.
- **shuffle_null, composición** (5000 barajados): media 0,036, máximo 1, ninguna simulación iguala o supera las 6 apariciones. p = 0,0002.
- **shuffle_null, Markov de orden 1** (5000 simulaciones): media 0,204, máximo 3, ninguna iguala o supera 6. p = 0,0002. El propio aviso de la herramienta indica que los parámetros se estiman de la misma secuencia, lo que es el procedimiento habitual, no un defecto. Este modelo ya recoge la riqueza en A y las rachas AAA, que era la objeción del EXPLORER, y aun así el conteo observado queda muy por encima.

**Intentos de falsificación**

1. *Composición o AT-riqueza*: descartado. Ambos nulos dan p = 0,0002 y el modelo de Markov tiene en cuenta la composición local.
2. *Búsqueda entre todos los hexámeros*: es la objeción más seria, porque CTAAAG se eligió tras mirar la secuencia. No pude ejecutar la búsqueda completa con las herramientas. Hago una estimación aproximada propia, no una salida de herramienta: con una Poisson con media 0,204 (Markov), P(≥6) ≈ 7·10⁻⁷; multiplicado por unos 4096 hexámeros da ≈ 0,003. Con el nulo de composición la corrección es aún más holgada. La estimación es cruda porque ignora el agrupamiento de las apariciones, pero sugiere que la corrección por comparaciones múltiples no elimina la señal.
3. *Resolución del p-valor*: con 5000 simulaciones el p mínimo posible es ≈ 0,0002. El valor está en el límite de resolución; decir que es "muy significativo" tiene límites. Sin embargo, ninguna simulación llegó ni cerca de 6.
4. *Ruido por longitud*: la secuencia tiene 70 nt, así que hay pocas apariciones y el espaciado irregular. Esto limita la interpretación biológica, pero no explica el exceso de copias frente a los nulos.

**Limitaciones que no resuelvo**

- Es una sola secuencia y corta; no hay replicación independiente.
- Que el motivo sea estadísticamente raro no demuestra función biológica.
- La corrección por hexámeros es una estimación mía, no un cálculo completo.

Los controles por azar descartan que el conteo sea consistente con composición o con un Markov de orden 1 ajustado a la secuencia, y la corrección aproximada por búsqueda múltiple no lo elimina.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_018
**Explorer:** **No veo nada que valga la pena investigar en seq_018.** La secuencia (50 nt, solo A/C/G/T) no tiene repeticiones en tándem ni estructura inusual.
Los motivos que encuentro son comunes y aparecen una o dos veces: GTCGG (una vez, en 28-32, el mismo motivo de seq_012 pero sin repetirse aquí), GCGC (dos veces, en 22-25 y 38-41, sin tándem) y rachas cortas como GGG y CCC.
No he ejecutado controles de barajado, así que esta conclusión se basa en la inspección, y lo anotaría como **DESCARTADO: motivos cortos esperables, sin repetición ni estructura inusual**.

**Critic:** **Qué calculé**

1. **check_alphabet**: la secuencia es válida, solo contiene A, C, G, T.
2. **count_motif**: GCGC aparece 2 veces (posiciones 21 y 37 en 0-based, o sea 22-25 y 38-41 en 1-based, como dijo el EXPLORER). GTCGG aparece 1 vez (posición 27, o 28-32). Coinciden con el EXPLORER. Además probé CACACGG, que aparece 1 vez.
3. **shuffle_null** (n = 5000 en cada prueba):
   - GCGC, barajado por composición: observado 2, media nula 0,48, p = 0,083.
   - GCGC, Markov de orden 1: observado 2, media nula 0,91, p = 0,237.
   - GTCGG, Markov de orden 1: observado 1, media nula 0,07, p = 0,073.

**Por qué no sobrevive**

- GCGC no supera el umbral habitual de 0,05 con ninguno de los dos modelos nulos. Un dinucleótido GC rico en una secuencia de 50 nt aparece por azar con frecuencia.
- GTCGG aparece una sola vez, así que no hay repetición que analizar. Su p-valor es el de una aparición única y tampoco es significativo.
- Las rachas GGG y CCC son esperables en una secuencia con este contenido de G/C.
- Las herramientas no detectan ningún patrón que resista la falsificación. Tampoco hay una estructura que el azar no pueda explicar.
- Una advertencia: en el modelo de Markov, los parámetros se estiman de la misma secuencia, lo que hace el control algo menos independiente. Esto no cambia la conclusión, porque la prueba por composición (que no usa esos parámetros) tampoco llega a significancia.

El EXPLORER llegó a la conclusión correcta, aunque sin controles. Lo anotaría como DESCARTADO, con la razón de que el patrón no es distinguible del azar.

DESCARTADO

**Estado final:** DESCARTADO

## seq_030
**Explorer:** **No hay nada que valga la pena investigar en seq_030.** La secuencia (50 nt, solo A/C/G/T) no tiene repeticiones en tándem ni estructura inusual. Lo más visible es el sitio XhoI **CTCGAG** (posiciones 20-25), que aparece una sola vez y está dentro del palíndromo CCTCGAGG. También hay un **GCGC** único (posiciones 36-39) y motivos cortos esperables.

No he ejecutado controles de barajado ni de Markov, así que esta conclusión se basa en la inspección manual. Propondría anotarla como **DESCARTADO: sitio de restricción único y motivos cortos esperables, sin repetición ni estructura inusual.**

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia de 50 nt contiene solo A, C, G y T.
- **count_motif:** CTCGAG aparece 1 vez (índice 0-based 19, es decir, posiciones 20-25 en base 1, como dice el EXPLORER). GCGC aparece 1 vez (índice 35, posiciones 36-39).
- **shuffle_null, composición (5000 barajados):** CTCGAG tiene p = 0.017. El valor nulo medio es 0.017, así que una aparición ya es poco común, pero no concluyente.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** GCGC tiene p = 0.28, compatible con azar. El propio resultado advierte que los parámetros se estiman de la misma secuencia.

**Falsificación**

1. **CTCGAG no sobrevive a la corrección por comparaciones.** Hay 4^6 = 4096 hexámeros posibles, o unos 256 si se consideran hebras complementarias. Buscar "el sitio de restricción más llamativo" entre todos ellos y encontrar uno con p ≈ 0.017 es esperable por azar. Con 256 pruebas, la corrección de Bonferroni deja p ≈ 4, muy lejos de cualquier umbral.
2. **Una sola ocurrencia en 50 nt no es un patrón.** La expectativa de un hexámero concreto en 50 nt es de unas 0.01 apariciones por posición, así que aparecer una vez es lo normal.
3. **GCGC no es significativo** (p = 0.28) bajo el modelo de Markov, que es el control más exigente para composición local.
4. **La descripción del EXPLORER es correcta** (posiciones, palíndromo CCTCGAGG), pero describir bien lo observado no convierte un motivo común en un hallazgo. El propio EXPLORER concluye que no hay nada que investigar.

**Veredicto:** no hay un patrón que resista la falsificación. Lo observado es coincidencia esperable de motivos cortos en una secuencia corta, sin repetición ni estructura inusual. Estoy de acuerdo con anotarlo como descartado.

DESCARTADO

**Estado final:** DESCARTADO

## seq_035
**Explorer:** Sí, hay un candidato que merece revisión, aunque no un hallazgo confirmado. El hexámero **AGAAAC** aparece **6 veces** (posiciones 1-based 6, 15, 24, 33, 44 y 54), con separaciones de 9, 9, 9, 11 y 10 nt. Forma una repetición en tándem degenerada, con espaciadores variables de 3 a 5 nt (GAC, CTC, GGC, GTAAC, TTTC). No he calculado p-valores, así que habría que someterlo a los mismos controles de barajado y Markov de orden 1 que los casos anteriores, y corregir por la búsqueda entre hexámeros, porque el motivo se eligió tras mirar la secuencia.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif:** AGAAAC aparece 6 veces, en las posiciones 1-based 6, 15, 24, 33, 44 y 54. Coincide con lo que dijo el EXPLORER.
- **shuffle_null, composición (5000 barajados):** observado = 6, media nula = 0.13, máximo nulo = 3, ninguna secuencia nula llega a 6. p ≈ 0.0002, que es el límite de resolución de 1/5000.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** observado = 6, media nula = 0.214, máximo nulo = 3, ninguna llega a 6. p ≈ 0.0002. La herramienta advierte que los parámetros se estiman de la misma secuencia, pero el resultado no cambia.

**Intentos de falsificación**

1. *Composición (A rica):* la composición sola no explica el conteo. Los barajados no lo reproducen.
2. *Markov de orden 1:* tampoco lo explica, aunque conserve las transiciones de la secuencia.
3. *Coincidencia por búsqueda entre hexámeros:* es el punto más débil. Elegí el motivo tras mirar la secuencia y hay 4096 hexámeros posibles. Mis controles no prueban la corrección por búsqueda. Con resolución 1/5000 solo tengo una cota superior de p, y Bonferroni con 4096 comparaciones da una cota de hasta ~0.8, así que no lo cierra. Un cálculo aproximado con Poisson bajo uniformidad (λ ≈ 0.015 por hexámero) da una probabilidad muchísimo menor, pero ese supuesto no vale para una secuencia tan sesgada en composición. Esto queda sin resolver con mis herramientas.
4. *Error de interpretación:* las separaciones (9, 9, 9, 11, 10) y los espaciadores (GAC, CTC, GGC, GTAAC, TTTC) son correctos. Pero el "tándem" no lo he sometido a prueba. Los controles evalúan solo el conteo del hexámero, no la regularidad del espaciado.
5. *Limitaciones de tamaño:* es una secuencia de 66 nt, con un único caso y sin replicación ni referencia externa. Aun así, el conteo no se explica por el azar en los dos modelos nulos que probé.

**Conclusión**

El conteo de AGAAAC resiste los dos controles por azar que pude ejecutar, con p ≈ 0.0002 en ambos. El punto no resuelto es la corrección por la búsqueda entre hexámeros, que exige un escaneo completo con su propio nulo. Tampoco he probado la regularidad del espaciado ni he visto validación externa. Por eso lo tomo como un candidato que sobrevive a la falsificación, no como un hallazgo confirmado.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_021
**Explorer:** No veo nada que justifique una investigación. La secuencia (50 nt) no tiene repetición en tándem ni estructura inusual. Lo único que se repite es el tetrámero GTAA (posiciones 8-11 y 22-25), y aparece dos veces en 50 nt, algo esperable por azar. Los demás rasgos (rachas GGG, AATCC una vez) son motivos comunes. Lo anotaría como **DESCARTADO**, aunque no hice controles de barajado ni de Markov.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida, solo contiene A, C, G y T.
- **count_motif** (GTAA): 2 apariciones, en las posiciones 7 y 21 con indexado desde 0 (8–11 y 22–25 con indexado desde 1). Coincide con lo que dijo el EXPLORER.
- **shuffle_null, composición** (5000 barajados): el valor observado es 2, la media nula es 0.27 y 130 secuencias igualan o superan lo observado. p = 0.026.
- **shuffle_null, Markov de orden 1** (5000 simulaciones): la media nula es 0.75 y 825 secuencias igualan o superan lo observado. p = 0.165. La herramienta advierte que los parámetros se estiman de la misma secuencia.

**Por qué el hallazgo no sobrevive**

1. **El control más exigente no lo distingue del azar.** Un barajado por composición ignora la estructura de dinucleótidos. La secuencia tiene composición y transiciones no uniformes (por ejemplo, GG, TA y AA son frecuentes), así que el control por composición tiende a sobreestimar la significancia. Con el modelo de Markov de orden 1, que conserva esa estructura, p = 0.165. No hay evidencia de sobrerrepresentación.
2. **Comparaciones múltiples.** Hay 256 tetrámeros posibles. GTAA se eligió por ser el que más se repetía, así que el p-valor de un motivo elegido a posteriori no es válido por sí solo. Con corrección por 256 comparaciones, incluso p = 0.026 no pasaría.
3. **Tamaño de muestra.** Con 50 nt y un conteo esperado de 0.3–0.7, dos apariciones no dan poder para distinguir un patrón de la variación normal.
4. **Los demás rasgos** (rachas GGG, AATCC una vez) no fueron sometidos a ningún control y no añaden evidencia.

Coincido con la conclusión del EXPLORER, aunque sus razones estaban incompletas: no había hecho controles y el único indicio, el p = 0.026 por composición, desaparece con el control más adecuado.

DESCARTADO

**Estado final:** DESCARTADO

## seq_039
**Explorer:** **No veo nada que valga la pena investigar en seq_039.** La secuencia (50 nt, solo A/C/G/T) no muestra repetición en tándem ni estructura inusual. Sus rasgos más visibles son rachas cortas comunes (GGG en 24-26, TTT en 43-45) y el palíndromo CTAG (14-17), todos esperables en una secuencia de este tamaño. No he ejecutado controles de barajado ni de Markov, así que la conclusión se basa en la inspección, y no conviene tomarla como prueba estadística.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia tiene solo A, C, G, T (válida).
- **count_motif** para CTAG: aparece 1 vez, en la posición 14 (1-based). Coincide con lo que dijo el EXPLORER.
- **count_motif** para GGG: aparece 1 vez, en la posición 24. También coincide.
- **shuffle_null** (composición, 5000 barajados) para CTAG: observado = 1, media nula = 0.197, máximo nulo = 3, p = 0.18.
- **shuffle_null** (Markov de orden 1, 5000 simulaciones) para GGG: observado = 1, media nula = 0.957, máximo nulo = 11, p = 0.49. El propio aviso de la herramienta indica que los parámetros se estiman de la misma secuencia, así que este control es algo circular.

**Falsificación**

- El CTAG aparece una sola vez y su frecuencia es la esperable por azar (p = 0.18). Además, es un palíndromo de ocho nucleótidos... perdón, de cuatro: es el tetranucleótido palindrómico habitual, así que no hay nada especial en él.
- GGG aparece una vez. Con el modelo de Markov, la probabilidad de verlo al menos así de frecuente es alta (p = 0.49).
- No encontré repetición en tándem ni ningún motivo repetido. Las rachas de TTT y GGG son de longitud corta y esperable en 50 nt. No comprobé TTT con la herramienta, pero no cambia la conclusión porque no hay ningún motivo repetido que sostener.
- La secuencia es demasiado corta (50 nt) para que cualquier motivo de 3–4 nt tenga poder estadístico. Cualquier "patrón" aquí sería ruido.

Coincido con el EXPLORER en que no hay nada que investigar, y su descripción es correcta. Lo que lo sostiene son los controles, que confirman que no hay señal por encima del azar.

DESCARTADO

**Estado final:** DESCARTADO

## seq_022
**Explorer:** **Sí hay un candidato que merece revisión, pero no es un hallazgo confirmado.** El octámero **AATCTCTG** aparece 4 veces en la secuencia de 54 nt (posiciones 1-based 5, 17, 29 y 39), con espaciados de 12, 12 y 10 nt. Forma una repetición en tándem degenerada, con variaciones en los segmentos intermedios (TTTAAA, CCCAAA, TCAA).

No he ejecutado controles de barajado ni de Markov, así que no tengo p-valores. La composición rica en T/C podría inflar el conteo bajo un modelo de composición, por lo que el control de Markov de orden 1 sería imprescindible. Además, el motivo se eligió tras mirar la secuencia, por lo que habría que corregir por la búsqueda entre octámeros antes de considerarlo señal.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia contiene solo A, C, G y T.
- **count_motif**: AATCTCTG aparece 4 veces, en las posiciones 0-based 4, 16, 28 y 38, es decir 5, 17, 29 y 39 en 1-based. Coincide con el EXPLORER.
- **shuffle_null, composición** (5000 barajados): 0 secuencias igualan o superan las 4 observadas (media nula 0.002, máximo nulo 1). p ≈ 0.0002.
- **shuffle_null, Markov de orden 1** (5000 simulaciones): 0 igualan o superan las 4 observadas (media nula 0.056, máximo nulo 2). p ≈ 0.0002. La herramienta advierte que los parámetros se estimaron de la misma secuencia, lo cual es el procedimiento esperado para este control.

**Intentos de falsificación**

- *Ruido por composición rica en T/C:* descartado por ambos controles. Ni el barajado ni la cadena de Markov de orden 1 producen este motivo con frecuencia comparable.
- *Error de conteo o de posiciones:* no hay error. El conteo y las posiciones coinciden.
- *Selección post hoc entre octámeros:* esta es la objeción más seria y no la pude cerrar del todo. Hay unos 65 000 octámeros posibles y mi test evalúa solo uno. El p ≈ 0.0002 está además en el límite de resolución de 5000 simulaciones (mínimo ≈ 1/5001). Una corrección estricta por comparaciones múltiples no es concluyente con estos datos. Mi estimación gruesa, usando la media nula de composición, sugiere que una coincidencia de 4 copias de cualquier octámero sería muy improbable, pero eso no sustituye un test de máximo sobre todos los motivos, que no ejecuté.
- *Secuencia corta:* 54 nt dan pocas oportunidades, lo que favorece el resultado frente al azar. Aun así, las cuatro copias comparten un núcleo TCTG muy repetido, así que la evidencia es de una repetición degenerada, no de cuatro eventos independientes.

**Veredicto**

El patrón resiste los dos nulos que probé, con p ≈ 0.0002 en ambos, y no encuentro errores de conteo ni de alfabeto. La selección post hoc no está corregida formalmente, así que esto es sostenimiento estadístico de un candidato, no confirmación. Su relevancia biológica no se puede juzgar con esta secuencia.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_028
**Explorer:** **No veo nada que valga la pena investigar en seq_028.** La secuencia (50 nt, solo A/C/G/T) no tiene repeticiones en tándem ni estructura inusual. El único motivo del cuaderno que aparece aquí es GTCGG, una sola vez (posiciones 25-29), sin copias que lo acompañen. Los demás rasgos, como TTAA, AATT o rachas de A y C, son comunes en 50 nt. No ejecuté controles de barajado ni de Markov, así que esta conclusión se basa en la inspección manual.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida, con solo A, C, G y T.
- **count_motif** (GTCGG): aparece **1 vez**, en la posición 24 en base 0 (25-29 en base 1), lo que coincide con lo que reportó el EXPLORER.
- **shuffle_null, composición (5000 barajados)**: 58 secuencias nulas igualan o superan lo observado, p = 0.012.
- **shuffle_null, Markov de orden 1 (5000 simulaciones)**: 23 igualan o superan lo observado, p = 0.0048. La herramienta advierte que los parámetros se estiman de la misma secuencia, así que este control es optimista.

**Por qué no sobrevive**

1. **Un solo caso no es un patrón.** Con 1 ocurrencia no hay repetición, agrupamiento ni enriquecimiento que se pueda evaluar. El p-valor mide "al menos una aparición", y lo que sí muestra es que un 5-mer aparece una vez en 50 nt, algo muy común.
2. **Hay selección post hoc.** GTCGG se tomó de la lista de motivos del cuaderno. Si se prueban varios motivos, algunos darán p < 0.05 por azar. El p-valor no corrige por esa multiplicidad.
3. **El p-valor bajo no basta.** Con la composición de esta secuencia, un 5-mer puede aparecer por azar con frecuencia moderada. El control de Markov ya indica que la estimación está sesgada hacia lo observado.
4. **El EXPLORER no encontró nada que investigar,** y no hay evidencia independiente (otra secuencia, réplica o función conocida) que respalde el motivo.

Los p-valores por debajo de 0.05 solo dicen que la ocurrencia única es algo menos típica de lo esperado. No demuestran un patrón real en un fragmento de 50 nt con una sola copia.

**DESCARTADO**

**Estado final:** DESCARTADO

## seq_023
**Explorer:** **No veo nada que merezca investigarse.** La secuencia (50 nt, solo A/C/G/T) contiene un microsatélite corto (TG)3 en torno a las posiciones 21-26 (TGTGTG), una racha TTTT en 16-19 y el motivo CGTG en 13-16. Son rasgos comunes en un fragmento de este tamaño.

No hay repetición en tándem larga, palíndromo notable ni estructura inusual. No ejecuté controles de barajado ni de Markov, así que esta conclusión se basa en la inspección manual. Si el cuaderno exige un criterio formal, podría probarse (TG)n con un control de Markov, pero no lo considero candidato.

**Estado sugerido: DESCARTADO** (repeticiones cortas esperables, sin estructura inusual).

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif:** TGTGTG aparece una vez (posición 20, base 0, es decir 21-26 en base 1). TG aparece 7 veces. TTTT aparece una vez (posición 15, base 0, es decir 16-19). No conté CGTG con la herramienta. Manualmente, CGTG está en 12-15 en base 1, no en 13-16 como dijo el EXPLORER. Es un error menor de coordenadas.
- **shuffle_null, composición (n=5000):** TGTGTG aparece 1 vez y la media nula es 0,028. Hay 133 secuencias con al menos 1 aparición, p = 0,027. Es nominalmente significativo.
- **shuffle_null, Markov de orden 1 (n=5000):** la media nula es 0,356 y hay 1244 secuencias con al menos 1 aparición, p = 0,249. La herramienta advierte que los parámetros se estiman de la misma secuencia, lo que haría el nulo más parecido a la secuencia observada, no menos.

**Por qué no sobrevive como patrón**

1. El barajado por composición da p ≈ 0,03, pero no conserva la estructura de dinucleótidos. Un modelo de Markov de orden 1, que sí la conserva, da p ≈ 0,25. Con ese control el motivo es indistinguible del azar.
2. Un solo TGTGTG en 50 nt es un evento esperable. El EXPLORER miró varios motivos (TG, TGTGTG, TTTT, CGTG) y eso aumenta la probabilidad de encontrar algo por casualidad.
3. No hay un patrón repetido o estructural que justifique seguir investigando. Las señales son débiles y el único control que las sostiene es el más laxo.

Aunque el EXPLORER no ejecutó controles y su descripción tiene un error de coordenadas, su conclusión de descartar se sostiene con las pruebas que hice.

DESCARTADO

**Estado final:** DESCARTADO

## seq_011
**Explorer:** **No veo nada que merezca investigarse en seq_011.** Lo más llamativo es un par de ATAT separados por AG (ATATAG·ATAT, posiciones ~6-15), que es una casi repetición de dos copias y periodo 6, del mismo tipo que el GAATC de seq_024. Hay además un CCCC (35-38) y dos sitios AGCT (26-29 y 42-45), todos comunes en 50 nt. No encuentro GAGCTC, CTCGAG ni GTCGG, así que no hay coincidencia con motivos ya señalados en el cuaderno.

No ejecuté controles de barajado ni de Markov, así que esta conclusión se basa en la inspección manual. Si alguien quisiera un criterio formal, el ATATAG·ATAT sería el único candidato, pero con dos copias cortas y motivo elegido a posteriori no creo que valga la pena el control.

**Estado sugerido: DESCARTADO** (repetición corta de dos copias y motivos comunes, sin estructura inusual).

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia solo tiene A, C, G, T.
- **count_motif:** ATAT aparece 2 veces, en las posiciones 5 y 11 (base 0). AGCT aparece 2 veces, en las posiciones 25 y 41. Esto coincide con lo que describió el EXPLORER (AGCT en 26-29 y 42-45 en base 1).
- **shuffle_null, composición (5000 barajados):** 2 observados, media nula 0,20, máximo nulo 4, p = 0,018.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** 2 observados, media nula 0,42, máximo nulo 5, p = 0,074. La herramienta advierte que los parámetros se estiman de la misma secuencia.

**Por qué no sobrevive**

1. **El efecto no resiste el modelo más realista.** Con barajado por composición, p = 0,018 parece significativo. Con Markov de orden 1, que conserva dinuclеótidos y es el control más exigente aquí, p = 0,074 y no alcanza 0,05.
2. **Selección a posteriori.** ATAT se eligió entre muchos 4-mers posibles (256 en total, y más si se consideran otras longitudes o motivos). Con esa cantidad de comparaciones, un p de 0,018 no es evidencia fuerte. Una corrección de Bonferroni sobre 256 da p ≈ 4,6, es decir, nada.
3. **Recuento bajo.** Con solo dos copias, cualquier par de motivos cortos repetidos a distancia corta aparece por azar con frecuencia. Que la distancia entre copias sea 6 tampoco aporta mucho, porque es una distancia muy común en 50 nt.
4. **AGCT y CCCC son motivos comunes.** Dos AGCT y un CCCC en 50 nt son lo esperable por azar. No hay una coincidencia con motivos ya señalados en el cuaderno.
5. **Dato no verificado.** La comparación con GAATC de seq_024 no la pude comprobar con las herramientas disponibles.

El EXPLORER describió bien lo que vio, pero lo que vio es compatible con azar. Ningún control formal lo separa del ruido de forma robusta.

DESCARTADO

**Estado final:** DESCARTADO

## seq_034
**Explorer:** **No veo nada que merezca investigarse en seq_034.** El único patrón repetido es el hexámero **ATGAAA**, en las posiciones 8-13 y 27-32 (1-based), separado por 13 nt y sin formar tándem. Con 4096 hexámeros posibles en 50 nt, que algún hexámero aparezca dos veces es bastante común por azar (estimo que ocurre en torno al 24 % de las secuencias de este tamaño). No ejecuté controles de barajado ni de Markov, así que esta conclusión se basa en la inspección y en ese cálculo aproximado.

Propongo anotarla como **DESCARTADO: hexámero ATGAAA repetido dos veces sin tándem, consistente con azar**.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif:** ATGAAA aparece 2 veces, en las posiciones 7 y 26 con índice 0, es decir 8 y 27 en 1-based. Coincide con lo que reportó el EXPLORER.
- **shuffle_null, composición (n=5000):** 0 secuencias barajadas igualan o superan las 2 apariciones (media nula 0,032, p = 0,0002).
- **shuffle_null, Markov de orden 1 (n=5000):** 31 de 5000 igualan o superan lo observado (media nula 0,117, p = 0,0064). La herramienta advierte que los parámetros se estiman de la misma secuencia donde se busca el motivo.

**Por qué no sobrevive**

1. **Selección a posteriori (look-elsewhere).** ATGAAA no se eligió antes de mirar; se eligió porque era el único hexámero repetido. Hay 4096 hexámeros posibles y 45 ventanas. El número esperado de pares de hexámeros iguales por azar es C(45,2)/4096 ≈ 0,24. Un cálculo rápido del tipo "algún hexámero se repite" da ≈ 21 %, cerca del 24 % que estimó el EXPLORER. Un p de 0,0064 para un motivo elegido entre ~4096 no es evidencia fuerte.
2. **Los p-values son para un motivo fijo, no para el que se eligió.** Corregido por ~4096 comparaciones, el p de Markov supera 1, y el de composición queda en torno a 0,8. Ninguno resiste esa corrección.
3. **El control de Markov es sensible a los parámetros.** Se estimó de la misma secuencia, lo que puede inflar o deflactar el nulo. Y con solo 2 apariciones el resultado depende mucho del tamaño muestral.
4. **No hay señal adicional.** Son solo dos copias separadas por 13 nt, sin tándem, sin posición ni contexto que sugiera función o estructura.

El EXPLORER describió bien lo que vio, pero su conclusión de "consistente con azar" es más fuerte de lo que sus datos sostienen. Los controles sí dan algo de señal (sobre todo el de composición), aunque esa señal no sobrevive a la corrección por haber elegido el motivo después de mirar. Por eso el hallazgo no sobrevive a la falsificación.

Anotaría: **DESCARTADO: hexámero ATGAAA repetido dos veces sin tándem; el valor de p es sensible a la selección post hoc (look-elsewhere) y a la estimación de Markov desde la misma secuencia, y no hay evidencia de patrón real.**

DESCARTADO

**Estado final:** DESCARTADO

## seq_019
**Explorer:** **Sí, hay algo que merece revisión.** El octámero **AGAGGCGC** aparece 6 veces en la secuencia de 76 nt (posiciones 0-based 4, 18, 29, 40, 51 y 62), con espaciado casi regular de unos 11 nt (14, 11, 11, 11, 11). Forma una repetición en tándem degenerada, con un núcleo GGCGCG conservado.

Es un caso comparable a AGAAAC de seq_035, que pasó los controles pero quedó como candidato. Aquí no he calculado p-valores, así que habría que correr barajado por composición y Markov de orden 1 y corregir por la búsqueda entre octámeros. La composición rica en GC puede inflar el conteo bajo un modelo de composición simple.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo tiene A, C, G, T.
- **count_motif (AGAGGCGC):** 6 apariciones en las posiciones 0-based **4, 16, 27, 38, 49, 60**. El EXPLORER dio 4, 18, 29, 40, 51, 62, que están desplazadas. Revisé a mano: AGAGGCGC empieza en 4 y el siguiente en 16. Los espaciados reales son 12, 11, 11, 11, 11, no 14, 11, 11, 11, 11.
- **shuffle_null, composición (5000 barajados):** observado 6, media nula 0,011, máximo nulo 2, ninguna simulación igual o superior. p ≈ 0,0002.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** observado 6, media nula 0,07, máximo nulo 2, ninguna igual o superior. p ≈ 0,0002. La herramienta advierte que los parámetros se estiman de la misma secuencia.

**Intentos de falsificación**

1. **Sesgo de selección.** El EXPLORER eligió este octámero entre unos 65.536 posibles. Los controles prueban el octámero concreto, no la búsqueda completa. El p ≈ 0,0002 es además el límite de resolución de 5000 simulaciones, así que el p real es menor, pero no lo he cuantificado. Con corrección por búsqueda tendría que ser del orden de 10⁻⁶ para sobrevivir, y no lo he verificado.
2. **Composición rica en GC.** El barajado por composición conserva el contenido de GC, así que no inflaría el conteo de forma obvia. Markov de orden 1 también da p bajo.
3. **Descripción del EXPLORER.** Las posiciones y los espaciados que reportó son incorrectos. Lo que sí es cierto es la estructura: la secuencia contiene seis copias de un núcleo AGAGGCGC(GC) con variaciones en el tramo final, separadas unos 11 nt. Eso es un patrón real en la cadena, aunque no demuestra función biológica.
4. **Comparación con seq_035.** No la he verificado con herramientas, así que no sirve como apoyo.

**Veredicto**

El patrón supera los dos controles de azar que he podido ejecutar, con una señal alta (6 frente a un máximo nulo de 2). No lo descarto como ruido. Lo que no está demostrado es que sea excepcional frente a todos los octámeros posibles, ni que tenga significado biológico. Es un candidato sólido, con las salvedades de selección post hoc y de datos del EXPLORER corregidos arriba.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_036
**Explorer:** **No veo nada que valga la pena investigar en seq_036.** La secuencia (50 nt, solo A/C/G/T) no tiene repeticiones en tándem ni una estructura inusual. Lo más repetido son motivos cortos comunes: TAG (posiciones 13-15 y 19-21), TCC (2-4 y 16-18) y el tramo GGGCGG (43-48).

No ejecuté controles de barajado ni de Markov, así que esta conclusión se basa en la inspección manual. Propondría anotarla como **DESCARTADO: motivos cortos de una o dos copias, sin tándem ni estructura inusual.**

**Critic:** **Qué calculé**

1. **check_alphabet**: la secuencia de 50 nt contiene solo A, C, G, T.
2. **count_motif** confirmó los conteos del EXPLORER. TAG aparece 2 veces, TCC 2 veces y GGGCGG 1 vez. Las posiciones de la herramienta son base 0; en base 1 corresponden a las que citó el EXPLORER.
3. **shuffle_null** (5000 réplicas cada una), que el EXPLORER no había hecho:
   - **TAG, barajado por composición**: observado 2, media nula 0,71, p = 0,15.
   - **TAG, Markov de orden 1**: observado 2, media nula 0,96, p = 0,25.
   - **TCC, Markov de orden 1**: observado 2, media nula 0,97, p = 0,26.
   - **GGGCGG, Markov de orden 1**: observado 1, media nula 0,025, p = 0,024.

**Por qué no sobrevive**

- TAG y TCC aparecen con la frecuencia que se espera al azar. Con p de 0,15 a 0,26, no hay señal de sobre-representación.
- GGGCGG tiene p = 0,024, pero es una sola copia. No hay repetición ni tándem que explicar. Lo que el test mide es que un hexámero concreto sea raro bajo un modelo ajustado a esta misma secuencia. Con 4^6 = 4096 hexámeros posibles, y sin haber fijado este motivo de antemano, encontrar al menos uno con p < 0,05 es esperable. Además, el propio aviso de la herramienta indica que los parámetros se estimaron de la misma secuencia, lo que sesga el resultado.
- Tampoco hay evidencia de estructura inusual. La secuencia es rica en G/C en su tramo final, pero eso es composición local, no un patrón.

El EXPLORER describió bien lo que vio, pero su conclusión "sin nada que investigar" se queda corta en un punto: el único valor nominalmente significativo (GGGCGG) no lo analizó. Al analizarlo, no resiste como hallazgo, porque es una coincidencia de una sola copia entre muchos motivos posibles.

**Recomendación:** anotar como DESCARTADO, con la justificación: motivos cortos sin sobre-representación (p ≥ 0,15) y GGGCGG como coincidencia de una copia sin tándem.

DESCARTADO

**Estado final:** DESCARTADO

## seq_040
**Explorer:** **No hay nada que valga la pena investigar en seq_040.** La secuencia de 50 nt no tiene repeticiones en tándem ni motivos repetidos. Sus rasgos son sitios de restricción comunes que aparecen una sola vez: CTAG (29-32), GATC (34-37), CGCG/GCGC (41-45) y CTTAAG (AflII, 45-50), además de CCGG (24-27).

Lo anotaría como **DESCARTADO: palíndromos y sitios de restricción únicos, sin repetición ni estructura inusual.** Esta conclusión se basa en la inspección manual, porque en este turno no ejecuté controles de barajado ni de Markov.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo tiene A, C, G, T.
- **count_motif:** cada motivo aparece exactamente una vez. CTAG en 29-32, GATC en 34-37, CGCG en 41-44, CTTAAG en 45-50 y CCGG en 24-27 (posiciones 1-based). Coinciden con lo que describió el EXPLORER.
- **shuffle_null, composición (n=5000):** observado 1, media nula 0.009, p = 0.0092.
- **shuffle_null, Markov de orden 1 (n=5000):** observado 1, media nula 0.010, p = 0.0102. La herramienta advierte que los parámetros se estiman de la misma secuencia, así que este control es menos independiente.

**Por qué el hallazgo no sobrevive**

1. **El p-valor mide la rareza de un motivo elegido después de mirar la secuencia.** El EXPLORER escogió CTTAAG porque es un sitio de restricción conocido. Un 6-mero cualquiera tiene 4096 variantes posibles. En una secuencia de 50 nt, por azar se espera que alrededor de 1% de los 6-meros aparezca al menos una vez, así que unos 40 de ellos aparecerían sin ningún significado. Encontrar uno o dos sitios de restricción en 50 nt no sorprende.
2. **Un solo conteo no es un patrón.** Las cinco coincidencias son apariciones únicas de motivos comunes. Ninguna se repite, no hay tándems ni estructura que las relacione, y el propio EXPLORER no encontró nada más.
3. **Corrección por comparaciones múltiples.** Si se contaran todas las coincidencias posibles entre los 4096 6-meros, el resultado ni siquiera distinguiría señal de ruido.
4. **Las afirmaciones de "palíndromos" no las probé.** No calculé ninguna estadística de palíndromos, así que esa parte del hallazgo queda sin respaldo.

No encontré ningún patrón que el azar no pueda explicar. La secuencia es compatible con una cadena aleatoria de esa composición.

DESCARTADO

**Estado final:** DESCARTADO

## seq_015
**Explorer:** Sí, hay un candidato que merece revisión, aunque no es un hallazgo confirmado. El hexámero **CCACCC** (o el núcleo **CCACCCC**) aparece 4 veces, en las posiciones 1-based 6, 17, 27 y 39, con separaciones de 11, 10 y 12 nt. Las copias forman una repetición degenerada, con unidad aproximada CCACCCC + variaciones (CGGT, CTTC, CGGC, CTTT). Como el motivo se eligió tras mirar la secuencia, hay que correr controles de barajado y Markov, y corregir por la búsqueda entre hexámeros, porque la composición rica en C puede inflar el conteo.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G, T.
- **count_motif:** CCACCC aparece 4 veces. La herramienta reporta posiciones 5, 16, 26, 38, que son 0-based. Contando a mano, la primera copia empieza en la posición 6 (1-based), así que las posiciones del EXPLORER (6, 17, 27, 39) son correctas.
- **shuffle_null, composición (n=5000):** p = 0.0002, con media nula 0.356. Este control no es adecuado aquí. Barajar destruye la estructura de vecindad, y una secuencia rica en C con runs de C produce más solapamientos de CCACCC que cualquier barajado, así que el resultado infla la significancia.
- **shuffle_null, Markov orden 1 (n=5000):** p = 0.021, con media nula 1.114. Es el control más apropiado, pero la propia herramienta advierte que los parámetros se estiman de la misma secuencia donde busco el motivo.

**Por qué el hallazgo no sobrevive**

1. **Selección post hoc.** El motivo se eligió tras mirar la secuencia. Si se buscaron todos los hexámeros (4096), el p = 0.021 no sobrevive a ninguna corrección por comparaciones múltiples. Con Bonferroni, el valor queda muy por encima de 1.
2. **El control que sirve da evidencia débil.** Con Markov1, el p = 0.021 solo indica que 4 copias son algo poco frecuentes bajo ese modelo. Con 52 nt y un modelo estimado sobre la misma secuencia, eso es una señal marginal.
3. **La "repetición degenerada" no está cuantificada.** Las variantes (CGGT, CTTC, CGGC, CTTT) se describen a ojo. No hay un test de la familia de unidades que muestre que la similitud supera lo esperable para una secuencia con esta composición.
4. **Composición sesgada.** Hay muchos runs de C (CCCCC, CCCCCC), que generan motivos parecidos por construcción. El EXPLORER lo reconoce, pero no lo corrigió.

Los controles de barajado sí muestran que las 4 copias no son triviales, pero no bastan para afirmar un patrón real: la significancia depende del control elegido y de un motivo escogido a posteriori, y no sobrevive a la corrección por búsqueda.

**Veredicto:** el patrón es demasiado débil y fue elegido post hoc. Lo que hay es una observación exploratoria, no un hallazgo.

DESCARTADO

**Estado final:** DESCARTADO

## seq_027
**Explorer:** **No hay nada que valga la pena investigar en seq_027.** La secuencia (50 nt, solo A/C/G/T) no tiene repeticiones en tándem ni estructura inusual. Lo único repetido es el trinucleótido GGT (posiciones 10-12 y 29-31), en dos copias separadas, y TGA aparece tres veces, algo esperable en 50 nt. El inicio ATG y el final TAA no son rasgos distintivos. Ningún motivo tiene recurrencia que sostener frente al azar, así que lo anotaría como **DESCARTADO: motivos cortos esperables, sin tándem ni estructura inusual**. Esta conclusión se basa en la inspección, sin controles de barajado ni de Markov.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G, T.
- **count_motif, GGT:** 2 apariciones, en las posiciones 0-based 9 y 28 (1-based 10-12 y 29-31). Coincide con el EXPLORER.
- **count_motif, TGA:** 3 apariciones, en las posiciones 0-based 1, 15 y 39. Coincide con el EXPLORER.
- **shuffle_null, composición (5000 barajados):**
  - GGT: observado 2, media nula 0.79, p = 0.172. Es decir, 2 o más ocurren en el 17% de las secuencias barajadas.
  - TGA: observado 3, media nula 0.985, p = 0.063. Queda por encima de 0.05 pero no está lejos.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** GGT, observado 2, p = 0.153. La herramienta advierte que los parámetros se estimaron de la misma secuencia, así que este control es menos independiente.

**Por qué el hallazgo no sobrevive**

1. Ningún motivo supera el umbral de 0.05. GGT tiene p ≈ 0.15-0.17 y TGA tiene p ≈ 0.06. Con 50 nt, dos o tres copias de un trinucleótido son lo que se espera por azar.
2. Hay 64 trinucleótidos posibles y varios motivos más. Si se busca "el repetido más llamativo", algún motivo saldrá con p bajo sin que haya nada real. Esto no se corrigió, pero solo refuerza el escepticismo.
3. La afirmación "esperable" del EXPLORER no estaba respaldada por su inspección. Los controles ahora sí la respaldan, pero el EXPLORER no lo sabía al concluir.
4. Al no haber tándem ni estructura, no hay otra señal que sostenga el hallazgo.

**Matiz:** la conclusión del EXPLORER es correcta, aunque su justificación fuera solo visual. Lo que cambia es que ahora hay evidencia de que nada de lo observado se distingue del azar. Un p de 0.063 para TGA no es un patrón; sería solo un indicio sin validación.

**Anotación recomendada:** DESCARTADO: motivos cortos sin significancia frente al azar (GGT p≈0.17; TGA p≈0.06), sin tándem ni estructura inusual.

DESCARTADO

**Estado final:** DESCARTADO

## seq_020
**Explorer:** **Sí, hay algo que merece revisión.** El hexámero **GTAAGT** aparece 4 veces exactas en la secuencia de 52 nt (posiciones 1-based 5, 15, 24 y 40), con separaciones de 10, 9 y 16 nt. Las copias van seguidas de variantes (GTAAGTTGAT, GTAAGTCAT, GTAAGTCGG, GTAAGTCTG, GTAAGTTAC), así que forman una repetición degenerada.

GTAAGT es el consenso del sitio donador 5' de intrones (5' splice site), lo que le da plausibilidad biológica. Un cálculo rápido sin herramientas (λ ≈ 0,011 por hexámero bajo uniformidad, P(≥4) ≈ 10⁻⁹, por 4096 hexámeros ≈ 10⁻⁶) sugiere que no es azar simple, pero esa estimación ignora la composición sesgada de A/T/G de la secuencia y la selección post hoc. Falta correr los controles de barajado y Markov de orden 1 antes de considerarlo señal.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida (solo A, C, G, T).
- **count_motif:** GTAAGT aparece **5** veces, no 4. Con posiciones 1-based, las copias empiezan en 5, 15, 24, 32 y 40. El EXPLORER omitió la copia en la posición 32 (`...CATGTAAGTC GG**GTAAGT**CTG...`), así que su descripción está incompleta.
- **shuffle_null, composición (n=5000):** ninguna secuencia barajada alcanzó 5 copias (máximo 2, media 0,04). p ≈ 0,0002, que es el mínimo que permite n=5000.
- **shuffle_null, Markov orden 1 (n=5000):** tampoco hubo ninguna con ≥5 copias (máximo 4, media 0,38). p ≈ 0,0002. La herramienta advierte que los parámetros se estimaron de la misma secuencia, lo cual es esperable en este control y no invalida el resultado.

**Falsificación**

1. **Corrección por selección post hoc.** Los controles prueban solo GTAAGT, pero el explorador revisó los 4096 hexámeros y se quedó con el que más repetía. Con p ≈ 0,0002 por hexámero, la corrección de Bonferroni da 0,0002 × 4096 ≈ 0,8. Es decir, con esa búsqueda cabría esperar casi un hexámero igual de extremo por puro azar. El hallazgo no supera la corrección.
2. **Longitud y potencia.** Son 52 nt. Con tan pocos datos, un motivo corto puede agruparse por casualidad y los controles tienen poca resolución.
3. **Plausibilidad biológica.** GTAAGT es el consenso del 5' splice site, pero eso es un argumento a favor solo si se hubiera planteado a priori. Encontrar un consenso conocido dentro de una secuencia corta no basta por sí solo para afirmar un sitio funcional. Además, las variantes que siguen a cada copia son degeneradas, así que no forman una repetición clara.

**Veredicto:** el recuento del EXPLORER es incorrecto (son 5 copias, no 4). Los controles de azar son significativos para GTAAGT tomado de forma aislada, pero esa comparación no corrige por haber buscado entre 4096 hexámeros. Tras la corrección, el patrón no se distingue del azar.

DESCARTADO

**Estado final:** DESCARTADO

## seq_014
**Explorer:** **No hay nada que valga la pena investigar en seq_014.** La secuencia de 50 nt no tiene repeticiones en tándem ni motivos recurrentes. Lo más llamativo son sitios de restricción únicos y comunes: GTTAAC (HpaI, posiciones 27-32), GATC (19-22) y un palíndromo ACGT (11-14).

El único indicio de repetición es TCTA en dos copias casi contiguas (35-38 y 40-43, separadas por una sola A). Con 50 nt, es una coincidencia esperable y no supera ningún criterio. Lo anotaría como **DESCARTADO: sitios de restricción únicos y un tetrámero repetido sin estructura, consistente con azar**. Esta conclusión se basa en la inspección manual, sin controles de barajado ni de Markov.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida y solo contiene A, C, G, T.
- **count_motif (TCTA):** 2 apariciones, en las posiciones 0-based 34 y 39. Son las copias 35-38 y 40-43 en base 1, tal como describió el EXPLORER.
- **shuffle_null, composición (5000 barajados):** 2 observadas, media nula 0.27, máximo nulo 3, p = 0.025.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** 2 observadas, media nula 0.47, máximo nulo 4, p = 0.072. La herramienta advierte que los parámetros se estiman de la misma secuencia, lo que hace este control menos independiente.

**Por qué el hallazgo no sobrevive**

1. **Significancia frágil.** Con el barajado por composición, p = 0.025 apenas pasa 0.05. Con el modelo de Markov, que conserva mejor la estructura local de la secuencia, p = 0.072 y ya no es significativo.
2. **Comparaciones múltiples.** TCTA se eligió a posteriori entre 256 tetrámeros posibles. Con esa cantidad de candidatos, encontrar uno con dos copias en 50 nt no es sorprendente, y el umbral de 0.025 no corrige por ello.
3. **Efecto muy pequeño.** La diferencia entre 2 observadas y una media nula de 0.27–0.47 es de una sola copia. No hay una estructura de repetición convincente.
4. **Sitios de restricción.** Las dianas GTTAAC, GATC y el palíndromo ACGT son motivos comunes que aparecen por azar en secuencias de este tamaño. No constituyen un patrón por sí mismos, y el EXPLORER no los sometió a ningún control.
5. **Descripción del EXPLORER.** Su lectura es correcta (posiciones, ausencia de repetición en tándem estricta), pero describir bien lo observado no demuestra que sea más que ruido.

Conclusión: el único candidato (TCTA) no supera el control de Markov y tiene evidencia marginal incluso en el control más simple. No hay un patrón que el azar no pueda explicar.

DESCARTADO

**Estado final:** DESCARTADO

## seq_013
**Explorer:** **No hay nada que valga la pena investigar en seq_013.** La secuencia de 50 nt solo tiene coincidencias cortas y comunes: el tándem exacto TGGTGG (posiciones 12-17, dos copias de un trinucleótido), GTG tres veces (3, 14 y 27) y el palíndromo ACGT en 1-4.

Esto es una inspección manual; no ejecuté controles de barajado ni de Markov. Con estos motivos tan cortos y tan pocas copias, cabe esperarlos por azar, como en los casos ya descartados del cuaderno. Propongo anotarla como **DESCARTADO: tándem corto de dos copias de TGG y motivos cortos esperables, sin estructura inusual.**

**Critic:** **Qué calculé:**

- **check_alphabet:** la secuencia es válida (solo A, C, G, T).
- **count_motif:**
  - TGGTGG: 1 aparición, en la posición 12 (1-based, posiciones 12-17). Es un solo hexámero, es decir, dos copias de TGG seguidas. El EXPLORER lo describió bien, aunque "dos copias" se refiere al trinucleótido, no a dos apariciones del hexámero.
  - GTG: 3 apariciones, en 3, 14 y 27. Coincide con el EXPLORER.
  - ACGT: 1 aparición, en la posición 1. Coincide con el EXPLORER.
- **shuffle_null (n=5000):**
  - Barajado por composición: observado = 1, media nula = 0.025, p = 0.024.
  - Markov de orden 1: observado = 1, media nula = 0.041, p = 0.039. La herramienta advierte que los parámetros se estiman de la misma secuencia.

**Por qué el hallazgo no sobrevive:**

1. **El conteo observado es 1.** Con una expectativa de 0.025–0.04 apariciones, el p-valor solo dice que un hexámero aparece al menos una vez en ~2–4% de las secuencias aleatorias. Eso describe un evento poco llamativo, no una estructura.
2. **Problema de comparaciones múltiples.** Hay 4096 hexámeros posibles y el EXPLORER eligió TGGTGG a posteriori por ser un tándem. Con esa cantidad de候选s, encontrar algún hexámero con p≈0.02–0.04 es esperable. No se corrigió por ello.
3. **El tándem es de 6 nt.** Dos copias de un trinucleótido de alta frecuencia en una secuencia de 50 nt son muy comunes. No hay longitud ni repetición que se salga de lo habitual.
4. **GTG ×3 y ACGT ×1** son conteos de motivos cortos que, con 50 nt, se esperan sin necesidad de ninguna explicación especial.
5. **Matiz sobre el EXPLORER:** su afirmación de que "cabe esperarlo por azar" queda algo sobrestimada según los nulos (p nominal < 0.05 en ambos). Aun así, el p nominal no basta, porque el motivo se eligió tras mirar la secuencia y no se corrigió por comparaciones múltiples. Lo que queda es una coincidencia débil sin evidencia de estructura.

**Veredicto:** el hallazgo es coincidencia de motivos cortos sin estructura que lo distinga del azar. Propongo anotarla como DESCARTADO, con la corrección de que el p-valor nominal es marginal y no se sostiene tras corregir por la búsqueda de motivos.

DESCARTADO

**Estado final:** DESCARTADO

## seq_001
**Explorer:** **No veo nada que merezca investigarse en seq_001.** La secuencia (50 nt, solo A/C/G/T) no tiene repetición en tándem ni estructura inusual.

Los rasgos más visibles son un homopolímero de 5 G (hacia las posiciones 36-40), los motivos cortos GATC, CCGG y GCGC, y ninguno se repite de forma llamativa. Son coincidencias esperables en 50 nt, y no he ejecutado controles de barajado ni de Markov, así que la conclusión se basa en la inspección manual.

Propongo anotarla como **DESCARTADO: homopolímero GGGGG y motivos cortos esperables, sin repetición ni estructura inusual.**

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida, solo contiene A, C, G, T.
- **count_motif**: cada motivo aparece una sola vez. GGGGG en la posición 35 (base 0, o sea 36-40 en base 1, como dice el EXPLORER). GATC en 22, CCGG en 33, GCGC en 42.
- **shuffle_null sobre GGGGG**, con 5000 secuencias nulas:
  - Barajado por composición: 388 de 5000 igualan o superan lo observado, p = 0.078. No es significativo.
  - Markov de orden 1: 221 de 5000, p = 0.044. Roza el umbral, pero la herramienta advierte que los parámetros se estiman de la misma secuencia donde se busca el motivo, así que este valor es optimista.

**Por qué no sobrevive**

1. El único motivo que examiné a fondo, el homopolímero GGGGG, no supera el control de composición (p = 0.078). Solo queda un p de 0.044 con el modelo de Markov, que está sesgado por construcción.
2. Los demás motivos (GATC, CCGG, GCGC) aparecen una vez cada uno. No los sometí a control de azar, pero con una sola aparición no hay evidencia de sobrerrepresentación.
3. Si se miran muchos k-meros, algún p bajo aparecería por azar. Eso refuerza que no hay un hallazgo específico.
4. El EXPLORER describió bien lo que vio, pero una descripción correcta no basta. Lo que vio son coincidencias esperables en 50 nt.

Mi veredicto es que el homopolímero GGGGG no es una señal que el azar no explique. La anotación propuesta, "DESCARTADO: homopolímero GGGGG y motivos cortos esperables, sin repetición ni estructura inusual", es correcta, ahora respaldada por los controles.

DESCARTADO

**Estado final:** DESCARTADO

## seq_016
**Explorer:** **No hay nada que valga la pena investigar en seq_016.** Los rasgos visibles son coincidencias comunes en 50 nt: el sitio XbaI TCTAGA (posiciones 27-32), un único GATC (36-39), el tetrámero CTCT en dos copias (8-11 y 26-29) y tres rachas de GGG. Ninguno se repite en tándem ni forma una estructura. Lo anotaría como **DESCARTADO** y no he ejecutado controles de barajado ni de Markov.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida (solo A, C, G, T).
- **count_motif:** las posiciones devueltas son base 0, y coinciden con las que cita el EXPLORER (TCTAGA en 27-32; CTCT en 8-11 y 26-29).
  - TCTAGA: 1 aparición.
  - CTCT: 2 apariciones.
  - GGG: 2 apariciones.
- **shuffle_null, composición, TCTAGA (n=5000):** observado 1, media nula 0,01, p = 0,0098.
- **shuffle_null, Markov de orden 1, CTCT (n=5000):** observado 2, media nula 0,87, p = 0,23. La herramienta avisa de que los parámetros se estiman de la misma secuencia.

**Por qué no sobrevive**

1. **TCTAGA es un sitio XbaI.** Es un motivo común de sitio de restricción y no un patrón con estructura. Es una sola aparición en 50 nt.
2. **El único resultado con p < 0,05 es débil y depende del nulo.** El barajado por composición ignora la dependencia de dinucleótidos. Para TCTAGA no hice el control de Markov, que es el nulo más adecuado. Ese vacío es una limitación real.
3. **Hay comparaciones múltiples.** TCTAGA, CTCT, GATC y GGG se eligieron a posteriori entre muchos motivos posibles. Con varios tests, un p ≈ 0,01 sobre una aparición no es suficiente.
4. **CTCT no es significativo** con el nulo de Markov (p = 0,23). Su doble aparición es lo esperable por azar.
5. **GGG y GATC no tienen control estadístico.** Dos apariciones de cada uno en 50 nt son compatibles con el azar, y no hay tándem ni estructura que las vincule.

El EXPLORER describió bien lo que vio, pero una descripción correcta no basta. Los rasgos son coincidencias, y el único con señal marginal es un sitio de restricción sin estructura asociada. No hay un patrón que el azar no explique.

DESCARTADO

**Estado final:** DESCARTADO

## seq_004
**Explorer:** **Sí hay algo que merece revisión.** El heptámero **CTTGTTG** aparece 5 veces (posiciones 1-based 6, 16, 26, 37 y 47) en esta secuencia de 60 nt, con espaciados casi regulares de 10, 10, 11 y 10 nt. Forma una repetición en tándem degenerada de unidad aproximada de 10 nt.

No he calculado p-valores, porque no dispongo de las herramientas de barajado aquí, así que no lo presento como hallazgo. Antes de considerarlo señal hay que correr controles por composición y Markov de orden 1, teniendo en cuenta que la secuencia es muy rica en T y G (lo que favorece los TTG repetidos) y que el motivo se eligió tras mirar los datos, lo que exige corregir por la búsqueda entre heptámeros.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida, solo tiene A, C, G y T. Mide 60 nt.
- **count_motif**: CTTGTTG aparece 5 veces, en las posiciones 0-based 5, 15, 25, 36 y 46. En 1-based son 6, 16, 26, 37 y 47, lo que coincide con el EXPLORER. Los espaciados son 10, 10, 11 y 10.
- **shuffle_null, composición** (5000 barajados): 0 secuencias igualan o superan las 5 ocurrencias. Media nula 0,019, máximo nulo 1, p ≈ 0,0002.
- **shuffle_null, Markov de orden 1** (5000 simulaciones): 0 secuencias igualan o superan lo observado. Media nula 0,138, máximo nulo 3, p ≈ 0,0002. La herramienta advierte que los parámetros se estimaron de la misma secuencia, así que este control es menos independiente.

**Por qué no falsifica el hallazgo**

Los dos controles rechazan el azar para un motivo fijo. Eso no basta, porque el motivo se eligió tras mirar los datos:

1. **Corrección por búsqueda múltiple.** Hay 4^7 = 16 384 heptámeros posibles. Si se toma el que tiene más ocurrencias, el p-valor relevante es el del máximo entre todos ellos, no el de uno fijo. Con p ≈ 0,0002 por heptámero, una corrección de Bonferroni da 0,0002 × 16 384 ≈ 3,3, es decir, no significativo. Bonferroni es conservador porque los heptámeros se solapan, pero el control de 0,0002 no sobrevive a esa corrección sin un control de máximo estadístico.
2. **Los controles son de un motivo fijo.** No he simulado el estadístico "heptámero más frecuente", así que no puedo dar un p-valor corregido exacto. Con los datos disponibles, la corrección sugiere que el hallazgo no se distingue del azar.
3. **Secuencia pobre en complejidad.** Es muy rica en T y G, lo que favorece los TTG repetidos. Los controles de composición y Markov de orden 1 capturan parte de ese sesgo, pero el segundo usa parámetros de la propia secuencia.
4. **Tamaño pequeño.** Con 60 nt, cinco copias de un motivo de 7 nt dejan poca información sobre la periodicidad. La regularidad de los espaciados (10, 10, 11, 10) se apoya en pocos datos.

Lo que sí es cierto: hay una asociación fuerte para CTTGTTG frente a un motivo fijo, y el EXPLORER describió bien lo que vio. Pero la búsqueda entre heptámeros, con 60 nt y una composición sesgada, hace que el patrón no resista la corrección por multiplicidad. Podría reconsiderarse con un control de máximo sobre todos los heptámeros o con una secuencia más larga.

DESCARTADO

**Estado final:** DESCARTADO

## seq_007
**Explorer:** **No hay nada que justifique investigarla.** El rasgo más repetido es GTATTAG, en dos copias (posiciones 9 y 29, separadas por 19 nt), sin formar tándem. El homopolímero GGGGG (posiciones 42-46) es común en ADN. Dos copias de un heptámero en 50 nt son esperables por azar, y no he ejecutado controles de barajado, así que no hay evidencia estadística que lo respalde. Propongo anotarla como **DESCARTADO: heptámero GTATTAG en dos copias sin tándem y homopolímero GGGGG, consistentes con azar.**

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G, T.
- **count_motif (GTATTAG):** 2 copias, en las posiciones 8 y 28 (0-based), o sea 9 y 29 en base 1, como dijo el EXPLORER. La separación es de 20 nt entre inicios, con 19 nt de por medio.
- **count_motif (GGGGG):** 1 sola aparición (posición 41, 0-based), así que ni siquiera hay repetición del homopolímero.
- **shuffle_null, composición (5000 barajados):** ninguna secuencia nula iguala o supera las 2 copias (media 0.009). p = 0.0002.
- **shuffle_null, Markov orden 1 (5000 simulaciones):** 2 nulas igualan o superan lo observado (media 0.034). p = 0.0006. La propia herramienta advierte que los parámetros se estiman de la misma secuencia, así que este control es menos independiente.

**Por qué el hallazgo no sobrevive**

1. **El EXPLORER se equivoca en un punto.** Dice que no hay evidencia estadística, pero el control sí da p ≈ 0.0002 para ese motivo concreto. Eso no lo convierte en un patrón real, porque el problema está en cómo se llegó a él.
2. **Selección posterior (look-elsewhere).** GTATTAG no se eligió antes de mirar la secuencia; se eligió porque fue el 7-mero más repetido. El p-valor del shuffle prueba un motivo fijado de antemano, no "el mejor de todos los 7-meros posibles". Un cálculo aproximado con uniformidad: en 50 nt hay unos 900 pares de ventanas de 7 nt no solapadas, cada uno coincide con probabilidad 4⁻⁷ ≈ 6×10⁻⁵, lo que da unas 0.04 coincidencias esperadas. Es decir, la probabilidad de que aparezca **algún** 7-mero repetido por puro azar es del orden de 4%. Eso es poco, pero es exactamente lo que ocurre con una secuencia corta y no es suficiente para afirmar un patrón.
3. **Tamaño de la secuencia.** Con 50 nt, dos copias de un heptámero no tienen poder para distinguir señal de ruido de forma robusta. No hay tándem, ni contexto funcional, ni conservación ni otra secuencia con la que compararlo.
4. **El EXPLORER tampoco tiene razón del todo en el argumento.** "Dos copias son esperables por azar" es inexacto (son poco frecuentes, unos 4% por secuencia), y "GGGGG es común" no está justificado; es un único homopolímero de 5 nt.

**Veredicto**

El único resultado con algo de peso es una coincidencia de 7-mero que cae en el ~4% de lo que produce el azar para cualquier heptámero elegido a posteriori, sin tándem, sin repetición del homopolímero y sin soporte funcional. Un patrón que solo es "significativo" si se ignora que se seleccionó entre muchos candidatos no resiste la falsificación. Lo anoto como DESCARTADO, pero con la corrección de que el motivo no es ruido en el sentido de la prueba de barajado y que la razón es la selección post hoc y el tamaño de la muestra.

DESCARTADO

**Estado final:** DESCARTADO

## seq_026
**Explorer:** **No hay nada que valga la pena investigar en seq_026.** Es una secuencia de 50 nt sin repeticiones en tándem ni motivos repetidos de forma llamativa.

Los rasgos visibles son coincidencias comunes: el homopolímero GGGG (posiciones 36-39), el CCCC (14-17), los palíndromos GATC (8-11), CTAG (26-29) y AATT (44-47), y un único GTG (6-8). Esto es una inspección manual, sin controles de barajado ni de Markov, pero ninguno de estos motivos aparece más de una vez ni tiene relación espacial con otro, así que no hay candidato que justifique esos controles. Propongo anotarla como **DESCARTADO: homopolímeros cortos y palíndromos esperables, sin repetición ni estructura inusual.**

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif:** GGGG aparece 1 vez (posición 36 en base 1), CCCC 1 vez (posición 14), GTG 1 vez (posición 6) y GAGA 1 vez (posición 29). Confirmo las posiciones del EXPLORER, aunque la herramienta indexa desde 0.
- **shuffle_null, composición (5000 barajados):** para GGGG, 579 de 5000 secuencias nulas igualan o superan lo observado. p = 0.116. El máximo en el nulo fue 5 y la media 0.145.
- **shuffle_null, markov1 (5000 simulaciones):** para CCCC, 1164 de 5000 igualan o superan lo observado. p = 0.233. La herramienta advierte que los parámetros se estiman de la misma secuencia, así que el control es algo circular.

**Falsificación**

- Ningún motivo aparece más de una vez. Un homopolímero de 4 nt en 50 nt y un par de palíndromos de 4 nt son lo esperable por azar.
- Los controles no dan señal. Los p-valores están muy lejos de 0.05, y el nulo de composición produce GGGG tanto o más a menudo que la secuencia real en más de una de cada diez simulaciones.
- Mi única objeción menor al EXPLORER es de redacción: "palíndromo" se usa para GATC, CTAG y AATT, que son palindrómicos en sentido de reverso complementario, lo cual es correcto. No cambia la conclusión.
- No encuentro un patrón que el azar no explique. El hallazgo del EXPLORER es un descarte válido, y lo respaldan ahora los controles que él no hizo.

**Veredicto:** la secuencia no tiene un patrón que resista la falsificación. Lo que se ve son coincidencias esperables de motivos cortos.

DESCARTADO

**Estado final:** DESCARTADO

## seq_025
**Explorer:** **No hay nada que valga la pena investigar en seq_025.** La secuencia de 50 nt no tiene repeticiones en tándem ni una estructura inusual. Lo más repetido es el tetrámero CGCG en dos copias (posiciones 22-25 y 44-47), separadas por 21 nt, y son motivos cortos que aparecen por azar en una secuencia rica en C/G. Los demás rasgos (GATC en 10-13, CCGG en 26-29, GTAAG en 33-37) aparecen una sola vez. No ejecuté controles de barajado ni de Markov, así que esta conclusión se basa en la inspección manual; propongo anotarla como **DESCARTADO: motivos cortos repetidos dos veces o menos, sin tándem ni estructura inusual**.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida, solo contiene A, C, G, T.
- **count_motif** para CGCG: 2 apariciones, en las posiciones 0-based 21 y 43 (posiciones 22-25 y 44-47 en notación 1-based). Coincide con lo que reportó el EXPLORER.
- **shuffle_null, composición** (5000 barajados): observado = 2, media nula = 0.245, p = 0.029.
- **shuffle_null, Markov de orden 1** (5000 simulaciones): observado = 2, media nula = 0.807, p = 0.206.

**Cómo intenté falsificarlo**

1. El barajado por composición sí da p ≈ 0.03, pero es el control más débil aquí. Destruye la estructura de dinucleótidos, y en una secuencia rica en C/G eso subestima cuánto aparecen los motivos CG por azar. El control de Markov de orden 1 conserva esa estructura y es el más apropiado.
2. Con Markov de orden 1 el p-valor sube a 0.21: dos copias de CGCG son lo que se espera con frecuencia en una secuencia así. La advertencia del propio control indica que los parámetros se estiman de la misma secuencia, lo que hace el nulo algo permisivo para el azar, no para el patrón; aun así, no hay señal.
3. Hay un problema de comparaciones múltiples: en una secuencia de 50 nt se puede buscar cualquiera de los 256 tetrámeros, y es esperable que alguno aparezca dos veces sin significado. Elegir CGCG porque es el más repetido infla la significación aparente.
4. Una secuencia de 50 nt tiene muy poco poder estadístico. Las distancias entre copias (21 nt) y los demás motivos (GATC, CCGG, GTAAG, que aparecen una sola vez) no aportan una estructura que distinga el patrón del ruido.

**Veredicto sobre el hallazgo del EXPLORER**

Su descripción es correcta: CGCG se repite dos veces y el resto de motivos aparece una vez. Su conclusión también es correcta, aunque no la sostenía ningún control. Con el nulo apropiado (Markov de orden 1) la repetición no se distingue del azar (p = 0.21). El único resultado nominalmente significativo (p = 0.03) depende de un nulo menos adecuado y no sobrevive a la comparación múltiple.

**DESCARTADO**

**Estado final:** DESCARTADO

## seq_031
**Explorer:** **No veo nada que valga la pena investigar en seq_031.** La secuencia tiene 50 nt y no contiene repeticiones en tándem ni motivos repetidos de forma llamativa. Los rasgos visibles son coincidencias cortas y esperables: un homopolímero TTTT (posiciones ~44-47), un CGCG aislado (~8-11) y motivos como GTCG, GGCG o TGTG que aparecen una sola vez.

No he ejecutado controles de barajado ni de Markov, así que la conclusión se basa en la inspección manual. Propongo anotarla como **DESCARTADO: homopolímero TTTT y motivos cortos únicos, sin repetición ni estructura inusual**.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif:**
  - TTTT aparece 1 vez, en la posición 43 según la herramienta.
  - CGCG aparece 1 vez, en la posición 7.
  - GCG aparece 2 veces, en las posiciones 8 y 18.
- **shuffle_null, TTTT, barajado de composición (5000 secuencias):** observado = 1, media nula = 0,097, p = 0,082. Un homopolímero de 4 nt aparece por azar en aproximadamente el 8 % de las secuencias barajadas con la misma composición.
- **shuffle_null, CGCG, Markov de orden 1 (5000 secuencias):** observado = 1, media nula = 0,519, p = 0,38. Con este modelo, el CGCG es un evento corriente. La herramienta advierte que los parámetros se estiman de la misma secuencia, lo que hace el control algo circular.

**Falsificación**

- El homopolímero TTTT no se distingue del azar. Su p-valor no es significativo y una sola ocurrencia no justifica ningún patrón.
- El CGCG tampoco se distingue del azar. Con el modelo de Markov, el valor esperado ya es cercano a 0,5.
- Los motivos GTCG, GGCG y TGTG que mencionó el EXPLORER no los contrasté con controles. Como aparecen una vez cada uno, no cambian la conclusión: un motivo de 4 nt que aparece una vez en 50 nt no tiene nada de llamativo.
- Las descripciones del EXPLORER son en general correctas. No hay repeticiones en tándem ni motivos repetidos de forma llamativa. Que su descripción sea precisa no lo convierte en un hallazgo.
- La diferencia entre "~44-47" del EXPLORER y la posición 43 de la herramienta es un tema de indexación y no afecta el resultado.

**Conclusión:** no hay ningún patrón que resista la falsificación. El hallazgo del EXPLORER se confirma como ruido y coincidencia. Su propuesta de anotarlo como descartado es correcta, aunque convendría añadir que el TTTT y el CGCG se evaluaron con controles y no solo por inspección.

DESCARTADO

**Estado final:** DESCARTADO

## seq_029
**Explorer:** **No veo nada que merezca investigarse en seq_029.** El rasgo más notable es el hexámero **TATGTC**, que aparece dos veces (posiciones 11-16 y 31-36), separado por 20 nt y sin formar tándem. También se repite el tetrámero TATG (11-14 y 31-34), pero es solo una coincidencia de dos copias en 50 nt. No he ejecutado controles de barajado ni de Markov, así que mi conclusión se basa en la inspección. Como con seq_034 y seq_006, con miles de hexámeros posibles esta recurrencia es esperable por azar, y lo anotaría como **DESCARTADO: hexámero TATGTC repetido dos veces sin tándem, consistente con azar**.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif (TATGTC):** 2 apariciones, en las posiciones 10 y 30 con índice 0, es decir 11-16 y 31-36 en base 1. Coincide con lo que reportó el EXPLORER.
- **count_motif (TATG):** también 2 apariciones, en las mismas posiciones de inicio.
- **shuffle_null, composición (5000 barajados):** el motivo aparece al menos tantas veces como lo observado en 0 de 5000 secuencias nulas (p = 0.0002, media nula 0.014).
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** 1 de 5000 iguala o supera lo observado (p = 0.0004, media nula 0.015). La herramienta advierte que los parámetros se estiman de la misma secuencia donde se busca el motivo.

**Por qué el hallazgo no sobrevive**

1. **Los p-valores son para un motivo elegido a posteriori.** TATGTC se seleccionó tras mirar la secuencia, y hay 4⁶ = 4096 hexámeros posibles. El control de barajado evalúa un motivo fijo, no el máximo entre miles de candidatos, así que no corrige por esa selección.
2. **Corrigiendo por el número de candidatos, la recurrencia es esperable.** Hay unos 990 pares de posiciones en 50 nt. Bajo azar uniforme, la expectativa de coincidencias de hexámero completo es ≈ 990/4096 ≈ 0.24. Con la composición de la secuencia, la media nula sumada sobre todos los hexámeros es del mismo orden. La probabilidad de que *algún* hexámero aparezca ≥2 veces ronda 0.2–0.4, así que observar uno no es sorprendente.
3. **El patrón es mínimo.** Son dos copias separadas por 20 nt, sin tándem, sin simetría evidente y sin contexto funcional. TATG solo es el solapamiento de la misma recurrencia.
4. **El control de Markov tiene un problema metodológico.** Estimar los parámetros de la misma secuencia donde se busca el motivo introduce circularidad, y el resultado (p = 0.0004) no añade información independiente.

El EXPLORER describió bien lo que vio, pero una recurrencia de dos copias de un hexámero en 50 nt, elegida entre 4096 candidatos, no distingue la secuencia del azar.

**Veredicto:** el patrón es coincidencia de selección a posteriori. Lo anotaría como DESCARTADO, con la salvedad de que una búsqueda sistemática de todos los hexámeros con corrección por comparaciones múltiples sería el único control que podría reabrirlo.

DESCARTADO

**Estado final:** DESCARTADO

## seq_032
**Explorer:** **No hay nada que merezca investigarse en seq_032.** Lo más repetido son dos copias de motivos cortos: TGAAA (posiciones 6-10 y 36-40), GCTGA (4-8 y 41-45) y ACGT (16-19 y 31-34). Ninguno forma tándem y las copias están separadas por unos 26 nt o más. Con 1024 pentámeros posibles en 50 nt, es esperable que aparezca alguna pareja de copias por azar. No ejecuté controles de barajado ni de Markov, así que esta conclusión se basa en el conteo manual, no en un test estadístico.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia (50 nt) contiene solo A, C, G y T. No hay errores de alfabeto.
- **count_motif:** confirmé las posiciones que citó el EXPLORER (el conteo de la herramienta es 0-based, así que coincide con sus 1-based):
  - TGAAA: 2 copias (6 y 36)
  - GCTGA: 2 copias (4 y 41)
  - ACGT: 2 copias (16 y 31)
- **shuffle_null sobre TGAAA, barajado por composición (n=5000):** observado = 2, media nula = 0.06, p = 0.0016. Solo 7 de 5000 secuencias barajadas igualan o superan esas 2 copias.
- **shuffle_null sobre TGAAA, Markov de orden 1 (n=5000):** p = 0.026, con una advertencia de la herramienta: los parámetros se estiman de la misma secuencia donde se busca el motivo.

**Por qué intento falsificar el hallazgo**

1. **Selección a posteriori.** TGAAA se eligió porque era el pentámero más repetido de la secuencia. El p-valor de 0.0016 es para ese motivo concreto, no para "el mejor de todos los pentámeros posibles". Con 1024 pentámeros y unos 1000 pares de posiciones, es esperable que aparezca alguna pareja de copias por azar. Con una corrección por comparaciones múltiples, el 0.0016 deja de ser convincente.
2. **El test de Markov es débil.** Con p = 0.026 y parámetros estimados de la misma secuencia, no es un control independiente y no resiste por sí solo.
3. **Sin estructura.** Las copias no están en tándem, están separadas por ~25 nt y no hay ningún contexto funcional ni motivo conocido que les dé peso.
4. **Matiz sobre el EXPLORER.** Su argumento de "es esperable por azar" es razonable como intuición, pero no está demostrado con su conteo manual. El barajado por composición sí muestra que dos copias de TGAAA son poco frecuentes en secuencias de la misma composición. Eso no basta para hablar de patrón real, porque el motivo se eligió después de mirar los datos.

**Veredicto**

El patrón es una repetición corta y no tándem de un pentámero, elegida tras inspeccionar la secuencia. Su significancia nominal no sobrevive a la corrección por el número de motivos posibles ni a un control de Markov independiente. Es coincidencia o ruido de baja significancia.

DESCARTADO

**Estado final:** DESCARTADO

## seq_008
**Explorer:** **Sí, vale la pena investigarla, pero no es un hallazgo confirmado.** Veo el heptámero **AATGCGT** exactamente 6 veces (posiciones 1-based 6, 18, 29, 40, 52 y 64), con espaciados de 11-12 nt. Forma una repetición en tándem degenerada: los espaciadores entre copias varían (TCGCT, CTAT, TGAT, CTACT, GACGT) pero la unidad AATGCGT se conserva sin cambios. Como en seq_019 y seq_010, el motivo se eligió tras mirar la secuencia, así que hay que correr controles de barajado y Markov de orden 1 y corregir por la búsqueda entre heptámeros antes de considerarlo señal.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif:** AATGCGT aparece 6 veces. El tool devuelve posiciones 0-based (5, 17, 28, 39, 51, 63), que equivalen a las 1-based 6, 18, 29, 40, 52, 64 que dio el EXPLORER. La descripción es correcta.
- **shuffle_null, composición (n=5000):** la media nula es 0.004 y el máximo nulo es 1. Ningún barajado igualó o superó 6 (p = 0.0002, que es el límite de resolución de la simulación).
- **shuffle_null, Markov de orden 1 (n=5000):** la media nula es 0.099 y el máximo nulo es 3. Tampoco hubo ningún caso ≥6 (p = 0.0002). El tool advierte que los parámetros se estiman de la misma secuencia, así que el nulo es algo optimista.

**Intentos de falsificación**

1. **Selección post hoc.** El motivo se eligió tras mirar la secuencia. Hay unos 16 384 heptámeros posibles. Los nulos de simulación no corrigen eso. Con el nulo de composición, λ ≈ 0.004 da una P(≥6) de Poisson del orden de 10⁻¹⁷; multiplicando por 16 384 sigue muy por debajo de 0.05. Esta corrección es una estimación mía, no una salida del tool. Con el nulo de Markov, λ ≈ 0.1 da del orden de 10⁻⁹, y tras la corrección sigue siendo ~10⁻⁵. El motivo sobrevive a la corrección por búsqueda aproximada.
2. **Muestra pequeña.** La secuencia tiene 78 nt. Seis copias en tan poca longitud pueden ser más llamativas de lo que son en términos de frecuencia, pero los nulos ya tienen en cuenta la longitud.
3. **Varias secuencias revisadas.** El EXPLORER también miró seq_019 y seq_010 con criterios similares. Si se hace una búsqueda sobre muchas secuencias, el umbral debería ser más estricto. No tengo esos datos aquí, así que no lo puedo cuantificar.
4. **Significado biológico.** Que el patrón sea estadísticamente inusual no demuestra que sea funcional. Una repetición degenerada con espaciadores variables podría tener otra explicación, como sesgo de composición local o un elemento repetido conocido. No lo he comprobado.

**Conclusión**

El patrón resiste ambos controles por azar y sobrevive a una corrección aproximada por la búsqueda entre heptámeros. Lo que sigue sin estar resuelto es la selección post hoc entre secuencias y la interpretación biológica. Como hallazgo estadístico sobre esta secuencia, se sostiene.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_017
**Explorer:** **No veo nada que merezca investigarse en seq_017.** La secuencia (50 nt, solo A/C/G/T) no tiene repeticiones en tándem ni motivos repetidos de forma llamativa. Su rasgo más visible es el homopolímero GGGGG (posiciones 26-30), y el resto son coincidencias cortas como GTC (dos copias, 13-15 y 20-22), GTAC (8-11) o CTAG (44-47).

No ejecuté controles de barajado ni de Markov, así que esta conclusión se basa en la inspección manual. Propongo anotarla como **DESCARTADO: homopolímero GGGGG y motivos cortos esperables, sin repetición ni estructura inusual.**

**Critic:** **Qué calculé:**
- **check_alphabet:** la secuencia es válida, solo contiene A, C, G, T.
- **count_motif GGGGG:** aparece 1 vez, en la posición 25 (base 0), es decir, 26-30 en base 1. Coincide con lo que dijo el EXPLORER.
- **count_motif GTC:** aparece 3 veces (posiciones 12, 19 y 41 en base 0, o sea 13-15, 20-22 y 42-44). El EXPLORER solo citó dos; omitió la copia 42-44.
- **shuffle_null GGGGG, composición (5000 barajados):** p = 0.098. Hay 491 secuencias nulas que igualan o superan lo observado.
- **shuffle_null GGGGG, Markov de orden 1 (5000 simulaciones):** p = 0.15. La herramienta advierte que los parámetros se estiman de la misma secuencia, lo que no cambia la conclusión porque el resultado ya es no significativo.

**Falsificación:**
- El homopolímero GGGGG no es raro en una secuencia de 50 nt con esta composición. Ninguno de los dos controles lo separa del azar (p ≈ 0.10-0.15).
- GTC con tres copias en 50 nt es lo esperable para un trinucleótido (frecuencia esperada ≈ 0.75 por posición de inicio, ya que hay 48 posiciones y 1/64 de probabilidad). No lo probé con shuffle, pero tres apariciones de un trímero tan corto no es evidencia de estructura.
- No hay repeticiones en tándem ni estructura que sugiera un patrón biológico.
- Pequeño error del EXPLORER: el conteo de GTC está incompleto (faltó 42-44). Esto no cambia la conclusión.

El hallazgo propuesto (descartar el homopolímero y los motivos cortos) se sostiene. Lo que el EXPLORER describió como ruido sí es ruido, aunque su inventario de GTC estaba incompleto.

DESCARTADO

**Estado final:** DESCARTADO

## seq_005
**Explorer:** **No hay nada que merezca investigarse en seq_005.** Revisando a mano la secuencia de 50 nt, no encuentro repetición en tándem ni estructura inusual. Lo único recurrente es el pentámero **AACTG** (posiciones 16-20 y 44-48, separadas por 28 nt), y **CAAA** (14-17 y 34-37), coincidencias cortas que no forman arreglo. Con 46 posiciones posibles, un pentámero repetido dos veces es lo esperable al azar. Esta conclusión se basa en inspección manual, sin controles de barajado ni de Markov, así que propongo anotarla como **DESCARTADO: motivos cortos recurrentes sin tándem ni estructura inusual**.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif:** AACTG aparece 2 veces (posiciones 0-based 15 y 43). CAAA aparece 2 veces (13 y 33). Coincide con lo que describió el EXPLORER.
- **shuffle_null sobre AACTG, barajado por composición (5000 secuencias):** 9 secuencias igualan o superan las 2 observadas (p = 0.002). Bajo el azar, dos copias son poco frecuentes, así que la intuición del EXPLORER de que "es lo esperable" no se sostiene en este control.
- **shuffle_null sobre AACTG, Markov de orden 1 (5000):** p = 0.015. La herramienta advierte que los parámetros se estimaron de la misma secuencia, lo que hace este control menos independiente.
- **shuffle_null sobre CAAA, Markov de orden 1 (5000):** p = 0.108. No hay evidencia de enriquecimiento para CAAA.

**Por qué AACTG no sobrevive como hallazgo**

1. **Corrección por comparaciones múltiples.** Hay 4^5 = 1024 pentámeros posibles. El EXPLORER eligió AACTG después de mirar cuál se repetía. Con p = 0.002 y 1024 pentámeros, esperaríamos unos 2 pentámeros con ese nivel de recurrencia por azar. Tras la corrección de Bonferroni, p × 1024 ≈ 2 > 1, así que no es significativo. Con el control de Markov la corrección lo hace todavía más débil.
2. **Magnitud.** Son dos copias separadas por 28 nt, sin tándem, sin arreglo ni función conocida. Un evento de este tamaño en 50 nt no distingue una señal de la variabilidad normal de una secuencia corta.
3. **Sensibilidad al modelo nulo.** El resultado depende de qué nulo uses (composición p = 0.002, Markov p = 0.015 pero con parámetros contaminados). No es robusto.
4. **CAAA** no muestra nada con el control de Markov (p = 0.108).

Conclusión: el EXPLORER describió bien lo que vio, y en parte su razonamiento sobre el azar era impreciso (dos copias son algo raras en el nulo de composición). Aun así, la decisión de descartar se sostiene, porque tras corregir por las 1024 posibilidades el patrón no supera el azar. Lo anotaría como un motivo corto sin evidencia tras corrección por multiplicidad, no como una estructura real.

DESCARTADO

**Estado final:** DESCARTADO

## seq_037
**Explorer:** No veo un hallazgo claro en seq_037 (50 nt, solo A/C/G/T). El único patrón repetido es el heptámero **TAGAAGC**, en dos copias (posiciones 11-17 y 31-37), separadas por unos 19 nt y sin formar tándem. Bajo azar uniforme, la probabilidad de que algún heptámero aparezca dos veces en 50 nt es de alrededor del 6 %, así que es algo menos común que las recurrencias de hexámeros del cuaderno, pero no es extraordinario. No he ejecutado controles de barajado ni de Markov, y elegir el motivo después de mirar la secuencia obliga a corregir por multiplicidad. Lo anotaría como DESCARTADO, por coincidencia de baja significancia, salvo que un control posterior muestre algo distinto.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif:** TAGAAGC aparece 2 veces, en las posiciones 11 y 31 (1-based). Lo comprobé a mano y coincide con el EXPLORER.
- **shuffle_null, composición (5000 barajados):** ninguna secuencia nula alcanzó 2 apariciones (media 0,005; máximo 1). p = 0,0002.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** tampoco ninguna alcanzó 2 (media 0,013; máximo 1). p = 0,0002. La herramienta advierte que los parámetros se estiman de la misma secuencia, lo cual es esperable en este control pero no lo hace más fuerte.

**Por qué el hallazgo sigue cayendo**

El p = 0,0002 es engañoso. Los controles evalúan un motivo fijado de antemano, pero TAGAAGC se eligió después de mirar la secuencia entre todos los heptámeros posibles.

- Hay 4^7 = 16 384 heptámeros posibles y 44 ventanas. Hay 946 pares de ventanas, y la probabilidad de que dos coincidan es 1/16 384 por par. El número esperado de heptámeros repetidos es unos 0,058, así que la probabilidad de que *algún* heptámero se repita es de alrededor del 6 %, como estimó el EXPLORER.
- Corrigiendo por esa búsqueda entre todos los motivos, el resultado no es significativo. El control sobre un motivo elegido a posteriori no sirve para esto.
- Las dos copias están separadas por 19 nt, sin tándem ni contexto biológico conocido que sugiera función.

Los controles descartan que la composición o un Markov de orden 1 produzcan dos copias de este motivo concreto. Pero el hallazgo que se propone es "hay un heptámero repetido en 50 nt", y eso es lo que el azar produce con frecuencia moderada.

**Veredicto:** el EXPLORER describió bien lo que vio y su conclusión es correcta. El patrón no sobrevive a la corrección por multiplicidad.

DESCARTADO

**Estado final:** DESCARTADO

## seq_009
**Explorer:** **No hay nada que investigar en seq_009.** La secuencia de 50 nt solo tiene motivos cortos con pocas copias: CCG en tres posiciones (7, 24 y 33), GTC en dos (5 y 9), CTAA en dos (11 y 28) y CCC en dos (32 y 38). Ningún motivo forma un tándem ni se acerca a las 5-6 copias de los casos que pasaron a SOBREVIVE o que se revisaron en el cuaderno. Sin controles de barajado ni de Markov no tengo p-valores, pero con conteos tan bajos en 50 nt se esperan por azar. Propongo anotarla como **DESCARTADO: motivos cortos con dos o tres copias, sin tándem ni estructura inusual**.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia contiene solo A, C, G y T.
- **count_motif:** CCG aparece 3 veces (posiciones 6, 23, 32 en índice 0; equivalen a 7, 24, 33 en base 1, como dice el EXPLORER). GTC aparece 2 veces, CTAA 2 veces y CCC 2 veces. Los conteos y posiciones del EXPLORER son correctos.
- **shuffle_null, composición (5000 barajados):** CCG aparece igual o más veces en el 11.2 % de las secuencias nulas (p = 0.11). La media nula es 1.3 y el máximo nulo es 6.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** p = 0.19. La media nula es 1.5. La herramienta advierte que los parámetros se estiman de la misma secuencia, lo que hace este control menos independiente; aun así, no cambia la conclusión.

**Falsificación**

- El EXPLORER dijo que no tenía controles. Ya los tengo, y ninguno rechaza el azar. Un motivo de 3 copias en 50 nt es lo que se espera de una secuencia de este tipo.
- No hay tándem ni agrupamiento claro de CCG: las posiciones están separadas por 17 y 9 nt.
- Los otros motivos (GTC, CTAA, CCC) tienen solo 2 copias cada uno y no ofrecen ninguna señal que yo pueda separar del ruido. No los sometí a shuffle_null, pero con conteos tan bajos no veo base para tratarlos como hallazgo.
- Comparar con "5-6 copias" de otros casos no es una prueba estadística. Lo que cuenta es que el conteo máximo observado (3) está dentro de lo que producen los barajados.

**Veredicto:** el hallazgo no sobrevive. La descripción del EXPLORER es correcta, y la conclusión de que es ruido también queda respaldada por los controles que ahora hice.

DESCARTADO

**Estado final:** DESCARTADO

