## seq_024
**Explorer:** No veo nada que justifique una investigación más profunda. La secuencia tiene 50 nt y un contenido GC de ~46%, sin sesgo notable. Hay dos rasgos menores: el sitio palindrómico CTCGAG (diana de la enzima XhoI, muy común) y la repetición en tándem corta GAATC·GAATC, ambos demasiado frecuentes y breves para ser significativos por sí solos. Recomiendo descartar seq_024 como candidata, y lo anoto en el cuaderno como "sin patrón inusual; repetición corta y sitio XhoI sin relevancia".

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif, CTCGAG (XhoI):** aparece 1 vez, en la posición 22 (base 0). Es un sitio común, sin señal propia.
- **count_motif, GAATC:** aparece 2 veces, en las posiciones 27 y 32. Forman la repetición en tándem GAATC·GAATC que señaló el EXPLORER, así que su descripción es correcta.
- **shuffle_null, GAATC, barajado por composición (5000 réplicas):** el valor esperado es 0,051 y 5 de 5000 réplicas igualan o superan lo observado. p ≈ 0,0012.
- **shuffle_null, GAATC, Markov de orden 1 (5000 réplicas):** el valor esperado es 0,111 y 20 de 5000 igualan o superan lo observado. p ≈ 0,004. La propia herramienta advierte que los parámetros se estiman de la misma secuencia, lo que hace este control menos independiente.

**Por qué no sobrevive la falsificación**

1. **Selección a posteriori.** GAATC se probó porque el EXPLORER lo señaló. Si se buscan todos los pentámeros posibles (1024), con p ≈ 0,001 uno esperaría encontrar alguno "significativo" por azar. Con corrección de Bonferroni, el p ajustado es de orden 1, es decir, no significativo.
2. **Tamaño muy pequeño.** Son solo 50 nt y dos copias de un motivo de 5 nt. Ese es un evento de muy bajo soporte, y la estadística es frágil con tan pocos datos.
3. **Sin relevancia biológica establecida.** No encuentro razón a priori para que GAATC tenga función en esta secuencia. CTCGAG es un sitio de restricción de frecuencia normal, sin señal propia.
4. **Robustez del resultado.** El p-valor del control por Markov depende de parámetros estimados de la misma secuencia, así que no es una prueba independiente.

**Conclusión:** la descripción del EXPLORER es precisa, pero lo que describe es un patrón débil, post hoc y sin validación independiente, que no se distingue de forma fiable del azar tras corregir por múltiples comparaciones. La recomendación de descartar seq_024 como candidata es razonable. Conviene anotarla como "sin patrón robusto; tándem corto GAATC·GAATC con p nominal bajo, no sobrevive a corrección por comparaciones múltiples; sitio XhoI sin relevancia".

DESCARTADO

**Estado final:** DESCARTADO

## seq_003
**Explorer:** **No hay nada que justifique una investigación más profunda.** La secuencia tiene 50 nt y un contenido GC de ~56%, sin sesgo extremo. El rasgo más llamativo es una tirada homopolimérica GGGGG (posiciones 4-8), que es común en regiones de baja complejidad y no es un hallazgo por sí misma. No encuentro repeticiones en tándem ni palíndromos de sitios de restricción relevantes (el "GAATTG" cercano no es un sitio EcoRI). Recomiendo descartarla, anotando "sin patrón inusual; tirada GGGGG corta y común".

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia solo contiene A, C, G y T.
- **count_motif (GGGGG):** aparece una sola vez, en la posición 3 en base 0 (posiciones 4-8 en base 1), así que la ubicación que dio el EXPLORER es correcta.
- **shuffle_null, composición (5000 barajados):** 248 secuencias igualan o superan lo observado, p = 0.0498. Está justo en el umbral, y la media nula es 0.066 (la tirada es rara en general).
- **shuffle_null, Markov orden 1 (5000 simulaciones):** 346 igualan o superan lo observado, p = 0.069. No es significativo. La herramienta advierte que los parámetros se estiman de la misma secuencia, lo que vuelve el control algo circular.

**Por qué no sobrevive la falsificación**

1. **Evidencia débil y dependiente del modelo.** Con barajado por composición el p-value queda en 0.05 exacto, y con Markov de orden 1 pasa de 0.05 (0.069). Un resultado que cambia de lado según el nulo no es un patrón robusto.
2. **Selección posterior.** GGGGG se eligió porque el EXPLORER ya lo marcó como llamativo. Si se hubieran probado muchos motivos, uno con p≈0.05 aparecería por azar, así que el valor nominal está inflado.
3. **Lo único observado es una tirada corta de 5 G.** Es un evento de baja longitud en una secuencia de 50 nt y no tiene un contexto funcional identificado que lo haga relevante.
4. **Lo demás que señaló el EXPLORER tampoco aporta.** No hay repeticiones en tándem ni un sitio de restricción relevante. Sus cifras de contenido GC no las verifiqué con herramientas, así que no las uso como argumento.

Un único motivo marginal, sin significancia bajo el nulo más realista y sin contexto que lo respalde, no es suficiente para sostener una investigación más profunda. Estoy de acuerdo con descartarla, aunque la nota debería decir "tirada GGGGG única, no significativa frente a control por azar (p≈0.05–0.07)" en lugar de un "sin patrón" categórico.

**DESCARTADO**

**Estado final:** DESCARTADO

## seq_012
**Explorer:** **Sí hay algo que vale la pena revisar.** La secuencia contiene un patrón repetido: la unidad degenerada **TTGTCGGAA** (núcleo conservado **GTCGGA**) aparece unas 6 veces, casi en tándem, con variaciones en el último nucleótido (G, C, T). Las copias están separadas por unos 9-10 nt, lo que sugiere un arreglo de repeticiones imperfectas.

Dado que la unidad es corta y la secuencia tiene solo ~75 nt, no debe darse por significativa sin un control. Antes de decidir si merece investigación más profunda, conviene contar GTCGGA frente a barajados de composición, como se hizo con seq_024 y seq_003.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif, GTCGGA:** aparece 6 veces, en las posiciones 6, 17, 28, 40, 50 y 61. Los espaciados entre copias son 11, 11, 12, 10 y 11 nt.
- **count_motif, TTGTCGGAA (la unidad que propuso el EXPLORER):** aparece solo 4 veces exactas (posiciones 4, 15, 38 y 48). La afirmación de "unas 6 veces" para la unidad completa no se sostiene; las 6 copias corresponden al núcleo GTCGGA, no a la unidad de 9 nt.
- **shuffle_null, composición (5000 barajados):** ninguna secuencia nula alcanza 6 apariciones (máximo 1, media 0,025). p = 0,0002.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** ninguna iguala 6 (máximo 3, media 0,195). p = 0,0002. La herramienta advierte que los parámetros se estiman de la misma secuencia, lo que es un punto a tener en cuenta.

**Intentos de falsificación**

1. *Ruido o composición:* descartado en gran medida. Ni el barajado de composición ni el Markov de orden 1 reproducen el número de copias.
2. *Descripción imprecisa del EXPLORER:* sí hay un error. La unidad TTGTCGGAA no aparece 6 veces; solo el núcleo GTCGGA aparece 6 veces, y la variación en el último nucleótido no se verificó en detalle.
3. *Selección post hoc (efecto de "mirar en muchos lados"):* este es el punto más débil y no lo he controlado. El núcleo se eligió después de ver la secuencia, y hay 4096 hexámeros posibles. El p = 0,0002 es válido para GTCGGA tomado solo, no para "el mejor hexámero de la secuencia". Con mis herramientas no puedo calcular la distribución del máximo entre todos los hexámeros.
4. *Tamaño de muestra:* la secuencia es corta (~75 nt), pero 6 copias con espaciados regulares son difíciles de explicar solo por azar bajo ambos modelos nulos.

**Veredicto**

El patrón repetido de GTCGGA resiste los dos controles por azar que pude aplicar (p = 0,0002 en ambos). Lo que no está demostrado es que sea especial frente a todos los hexámeros posibles, ni que la unidad sea la descrita por el EXPLORER. Para sostener el hallazgo haría falta repetir el análisis sobre todos los hexámeros con corrección por comparaciones múltiples, y verificar la unidad real.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_002
**Explorer:** **No hay nada que justifique una investigación más profunda.** La secuencia tiene 50 nt y un contenido GC de ~38%, algo bajo pero sin sesgo extremo. Los rasgos que veo son una tirada homopolimérica TTTTT (posiciones ~13-17), que es corta y común en regiones ricas en A/T, y dos fragmentos cortos repetidos de forma imperfecta, CTAT y ATCC, sin estructura de tándem clara. No he ejecutado controles estadísticos sobre esta secuencia, así que esta valoración se basa solo en la inspección manual. Recomiendo descartarla, anotando "sin patrón inusual; tirada T corta y repeticiones imperfectas breves sin relevancia".

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida (solo A, C, G, T).
- **count_motif:** TTTTT aparece 1 vez (posición 12, base 0). CTAT aparece 2 veces (posiciones 9 y 17). ATCC aparece 2 veces (posiciones 37 y 42).
- **shuffle_null (Markov de orden 1, 5000 simulaciones):**
  - TTTTT: observado 1, media nula 0,66, p = 0,32. Compatible con el azar.
  - CTAT: observado 2, media nula 0,26, p = 0,024.
- **shuffle_null (composición, 5000 simulaciones):**
  - ATCC: observado 2, media nula 0,31, p = 0,031.

**Por qué el hallazgo no sobrevive**

1. **La tirada TTTTT no es significativa** (p = 0,32). Es un homopolímero corto que cabe perfectamente en una secuencia rica en A/T.
2. **CTAT y ATCC tienen p ≈ 0,02–0,03, pero no son concluyentes.** Son 4-meros; hay 256 posibles, así que buscando todos ellos se esperarían varios falsos positivos con p < 0,05 sin ningún patrón real. Además, esos dos motivos no se eligieron a priori: se eligieron tras mirar la secuencia, lo que infla la significancia aparente.
3. **El control Markov tiene un aviso del propio sistema:** los parámetros se estimaron de la misma secuencia donde se busca el motivo. Eso hace el control menos fiable, no más.
4. **Dos copias de un 4-mero en 50 nt son muy esperables.** Las repeticiones que describe el EXPLORER son imperfectas y cortas, sin organización de tándem ni de palíndromo que sugiera función.
5. **Detalle menor:** el EXPLORER situó la tirada en ~13–17, mientras que la herramienta da la posición 12 (base 0), es decir, 13 en base 1. Es coherente, no es un error de fondo.

**Lectura final:** el EXPLORER describió bien lo que vio, pero su conclusión ("sin patrón inusual") se apoya ahora en controles que confirman que no hay nada robusto. Los dos p ≈ 0,03 son los únicos indicios y no sobreviven a la corrección por comparaciones múltiples ni al sesgo de haber elegido los motivos a posteriori. Como nota de contexto: el contenido GC de ~38% es bajo, pero no se midió aquí ningún test de significancia sobre él.

DESCARTADO

**Estado final:** DESCARTADO

## seq_038
**Explorer:** **Sí, hay algo que merece revisión.** La secuencia contiene el octámero **CCGCGGTC** cuatro veces exactas, en las posiciones 4, 15, 26 y 37 (base 1), con un periodo regular de 11 nt. Entre copias hay espaciadores de 3 nt distintos (GTT, CAT, ACC), así que es un arreglo en tándem imperfecto. CCGCGG también es un sitio de restricción de SacII, aunque eso por sí solo no tiene significado. Como no he ejecutado controles de barajado, esto es una observación manual: antes de darlo por significativo, habría que compararlo con barajados de composición y con todos los octámeros posibles, como se hizo con seq_012.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif:** CCGCGGTC aparece 4 veces exactas, en las posiciones 0-based 3, 14, 25 y 36. En base 1 son 4, 15, 26 y 37, tal como dijo el EXPLORER. Los espaciadores (GTT, CAT, ACC) y el periodo de 11 nt también son correctos.
- **shuffle_null, composición (5000 barajados):** el motivo aparece 0 veces o más en los nulos. Media 0,004, máximo 1, p ≈ 0,0002.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** tampoco hay ningún nulo que iguale o supere las 4 copias. Media 0,031, máximo 2, p ≈ 0,0002. El aviso indica que los parámetros se estimaron de la misma secuencia, lo que es esperable en este control.

**Intento de falsificación**

1. *Descripción y conteo:* sólidos. No hay error de interpretación en lo que se observa.
2. *Contra el azar para este motivo:* los dos nulos lo rechazan. Pero el resolución del p-valor es 1/5000, así que solo puedo decir que p ≲ 0,0006 para este motivo concreto.
3. *Sesgo de selección (el punto débil):* el EXPLORER eligió CCGCGGTC entre 4^8 = 65 536 octámeros posibles, presumiblemente porque era el más repetido. Mis nulos prueban el motivo pre-especificado, no el máximo sobre todos los octámeros. Un Bonferroni grosero sobre 65 536 tests haría que el p-valor superara 1. No he podido estimar la distribución del máximo nulo (ni con barajado de composición ni con Markov), así que no puedo saber si cuatro copias de algún octámero son raras en el azar.
4. *Longitud:* la secuencia tiene 51 nt. Con tan pocas copias, un arreglo de 4 repeticiones imperfectas con espaciadores variables es un patrón de muy pocos datos.
5. *Sitio SacII:* el propio EXPLORER dice que no tiene significado por sí solo, y no aporta evidencia adicional.

**Veredicto**

Los datos son reales y el motivo supera dos nulos razonables cuando se mira aisladamente. Pero el hallazgo se eligió a posteriori entre miles de candidatos, y la corrección por comparaciones múltiples, que el propio EXPLORER señaló como necesaria, no está hecha. Con las herramientas disponibles no puedo demostrar que sea más de lo que se esperaría al mirar el octámero más repetido de una secuencia corta. Tampoco puedo afirmar que sea ruido. Mi conclusión es que no se sostiene como patrón significativo en su estado actual.

DESCARTADO

**Estado final:** DESCARTADO

## seq_033
**Explorer:** **No hay nada que justifique una investigación más profunda.** La secuencia tiene 50 nt y un contenido GC de ~58%, sin sesgo extremo. Los rasgos más visibles son dos sitios de restricción palindrómicos comunes, CTGCAG (PstI, posiciones 15-20) y GAGCTC (SacI, posiciones 33-38), y una tirada GGGGG corta (posiciones 8-12), que ya vimos en seq_003 y no es significativa por sí sola. No he ejecutado controles de barajado, así que esta valoración se basa en la inspección manual. Recomiendo descartarla como "sin patrón inusual; sitios PstI y SacI comunes y tirada GGGGG corta".

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida (solo A, C, G, T).
- **count_motif:** CTGCAG aparece 1 vez (base 1: posición 15), GAGCTC 1 vez (posición 33) y GGGGG 1 vez (posiciones 8-12). Coinciden con lo que describe el EXPLORER.
- **shuffle_null, barajado por composición (5000 réplicas):**
  - GGGGG: p = 0.035
  - CTGCAG: p = 0.018
  - GAGCTC: p = 0.017
- **shuffle_null, Markov de orden 1 (5000 réplicas):** GGGGG: p = 0.227. El propio control advierte que los parámetros se estiman de la misma secuencia.

**Por qué no sobrevive**

1. **El barajado por composición es un control débil aquí.** Destruye la dependencia entre vecinos, así que cualquier tirada de G o cualquier sitio que aproveche la composición local sale "raro" frente a él. Con el modelo de Markov de orden 1, que conserva más estructura local, la tirada GGGGG no es inusual (p = 0.23, con 1136 de 5000 nulas igualando o superando lo observado).
2. **Los valores nominales de p≈0.02-0.04 no sobreviven a la corrección por comparaciones múltiples.** Se han probado al menos tres motivos, y se pueden buscar muchos más en una secuencia de 50 nt. Con esa cantidad de pruebas, p≈0.02 no es evidencia.
3. **Los sitios son ocurrencias únicas de sitios de restricción muy comunes.** No hay repetición, ni agrupación, ni una hipótesis biológica que los conecte. Que aparezcan en una secuencia corta no es sorprendente.
4. **La tirada GGGGG no es una novedad.** Que también esté en seq_003 no la hace significativa; solo muestra que se repite como patrón trivial.

**Conclusión:** el EXPLORER llegó a la conclusión correcta (no hay nada que justifique seguir investigando), aunque se basó en inspección manual. Los controles confirman que lo único que parecía destacar depende del tipo de nulo elegido y no resiste el control más adecuado.

DESCARTADO

**Estado final:** DESCARTADO

## seq_006
**Explorer:** No veo nada que justifique una investigación más profunda. La secuencia tiene 50 nt y un contenido GC de ~48%, sin sesgo notable. Solo encuentro sitios palindrómicos cortos y comunes (ACGT en las posiciones 8-11 y TCGA en 35-38) y una tirada TTTT corta (posiciones 30-33), sin repeticiones en tándem ni estructura que destaque. Es una inspección manual, sin controles de barajado, y no propongo ningún hallazgo que no esté en la secuencia. Recomiendo descartarla como "sin patrón inusual; palindromos cortos comunes y tirada T breve".

**Critic:** **Qué calculé**

1. **check_alphabet:** la secuencia solo contiene A, C, G y T.
2. **count_motif:** ACGT aparece 1 vez (posición 8 en base 1), TCGA 1 vez (35) y TTTT 1 vez (30). Coinciden con lo que describió el EXPLORER.
3. **shuffle_null, composición (5000 barajados), motivo ACGT:** observado = 1, media nula = 0,203, p = 0,185. Hay 925 de 5000 secuencias barajadas con al menos una aparición.
4. **shuffle_null, Markov de orden 1 (5000 simulaciones), motivo TTTT:** observado = 1, media nula = 0,181, p = 0,129. La herramienta advierte que los parámetros se estimaron de la misma secuencia, lo que añade incertidumbre pero no cambia la conclusión, porque el valor ya es alto.

**Por qué el hallazgo no sobrevive**

- Un 4-mero concreto en 50 nt se espera ~0,2 veces por azar. Que aparezca una vez no es una señal.
- Ninguno de los motivos supera el azar: p ≈ 0,13 a 0,19, muy lejos de cualquier umbral razonable.
- ACGT y TCGA son palíndromos de 4 nt, que aparecen en cualquier secuencia con frecuencia normal. TTTT es una tirada corta, también esperable.
- No hay repetición en tándem ni estructura detectada por los controles.

**Limitación**

Solo probé los tres motivos que propuso el EXPLORER. Si se buscaran muchos motivos y se reportara el que más destaque, aparecería alguno "significativo" por azar. Eso no cambia la conclusión, porque ninguno de estos motivos muestra señal.

El EXPLORER describió bien lo que vio, y su recomendación de descartar la secuencia es correcta, aunque su justificación era solo visual.

**DESCARTADO**

**Estado final:** DESCARTADO

## seq_010
**Explorer:** **Sí, hay algo que merece revisión.** El hexámero **CTAAAG** aparece 6 veces (posiciones 5, 14, 24, 33, 44 y 53, base 1), formando un arreglo en tándem imperfecto con espaciados de 9, 10, 9, 11 y 9 nt. El motivo **GATAC** aparece también dos veces (posiciones 19 y 29).

Esta observación es manual y no he ejecutado controles de barajado, así que no la doy por significativa. Antes de decidir, habría que compararla con barajados de composición y de Markov de orden 1, y corregir por el número de hexámeros posibles, como se hizo con seq_012.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia sólo contiene A, C, G y T.
- **count_motif, CTAAAG:** 6 apariciones, en posiciones 0-based 4, 13, 23, 32, 43 y 52. En base 1 son 5, 14, 24, 33, 44 y 53, así que coinciden con el EXPLORER.
- **count_motif, GATAC:** 2 apariciones, en posiciones 0-based 18 y 28 (base 1: 19 y 29). También coincide.
- **shuffle_null, CTAAAG, composición (5000 barajados):** ninguna secuencia nula alcanza 6 (media 0,036, máximo 1). p = 0,0002.
- **shuffle_null, CTAAAG, Markov de orden 1 (5000):** ninguna alcanza 6 (media 0,204, máximo 3). p = 0,0002. La herramienta advierte que los parámetros se estiman de la misma secuencia.
- **shuffle_null, GATAC, Markov de orden 1 (5000):** 20 de 5000 igualan o superan 2 (media 0,11). p = 0,0042, con la misma advertencia. No corrí el control por composición para este motivo.

**Por qué no sobrevive como hallazgo**

1. **Selección a posteriori.** CTAAAG se eligió tras mirar la secuencia. Hay 4^6 = 4096 hexámeros posibles. Con p ≈ 0,0002 por motivo, el número esperado de hexámeros con ≥6 apariciones por azar es ≈ 4096 × 0,0002 ≈ 0,8. Es decir, una corrección por comparaciones múltiples (la que pidió el EXPLORER) deja p ≈ 0,8. No hice el barrido completo de los 4096 hexámeros, así que esta cifra es una aproximación, pero basta para quitarle la fuerza al resultado.
2. **GATAC es más débil todavía.** Es un pentámero, no un hexámero, con 2 apariciones. Su p de 0,004 no sobrevive a ninguna corrección por multiplicidad y tiene la misma selección a posteriori.
3. **Secuencia muy corta.** Con 70 nt, seis copias de un 6-mero con separaciones de 9 a 11 nt son pocos datos para afirmar un arreglo en tándem. Las separaciones varían, así que el "arreglo" es impreciso.
4. **Los nulos son débiles para esta estructura.** El barajado por composición no conserva la dinámica local. El Markov de orden 1 sí, pero se ajusta a la misma secuencia y puede reproducir parte del patrón que se quiere probar.

**Veredicto**

Contra los nulos por motivo individual, CTAAAG se ve inusual. Pero el hallazgo se propuso tras explorar la secuencia y no resiste la corrección por los ~4096 hexámeros posibles, que es el control que el propio EXPLORER señaló como necesario. GATAC no tiene soporte. El patrón puede ser ruido o coincidencia de selección.

DESCARTADO

**Estado final:** DESCARTADO

## seq_018
**Explorer:** **No veo un hallazgo claro en seq_018.** La secuencia tiene 50 nt y un contenido GC alto (~62%), sin tirada larga ni repetición en tándem evidente. Los únicos rasgos son motivos cortos y comunes: GCGC aparece dos veces (posiciones 22-25 y 38-41) y GTCGG aparece una vez (posiciones 28-32). Ninguno de ellos justifica por sí solo una investigación más profunda, y no he ejecutado controles de barajado, así que no lo presento como significativo.

**Critic:** **Qué calculé**

1. **check_alphabet:** la secuencia sólo contiene A, C, G, T.
2. **count_motif:** GCGC aparece 2 veces (base 0: posiciones 21 y 37; en base 1 son 22 y 38, igual que el EXPLORER). GTCGG aparece 1 vez (posición 27, base 1: 28).
3. **shuffle_null, GCGC, barajado por composición (5000 réplicas):** p = 0.083. Lo observado (2) no es raro, porque la media nula es 0.48 y el máximo nulo es 4.
4. **shuffle_null, GCGC, Markov de orden 1 (5000 réplicas):** p = 0.237. Con este modelo, 2 apariciones son algo corrientes. La herramienta advierte que los parámetros se estiman de la misma secuencia, lo que sesga el nulo hacia el azar, así que este resultado no prueba nada a favor del patrón.
5. **shuffle_null, GTCGG, Markov de orden 1 (5000 réplicas):** p = 0.073. Ni siquiera llega al umbral habitual de 0.05, y el motivo aparece una sola vez.

**Por qué no sobrevive**

- Ningún motivo supera el umbral de significación en ninguna de las pruebas. Los dos p-valores para GCGC están entre 0.08 y 0.24.
- Con 50 nt y composición GC alta (~62%), es esperable que motivos cortos como GCGC o GTCGG aparezcan por azar. Un contenido GC alto favorece precisamente estos k-meros ricos en G y C.
- El EXPLORER ya reconoció que estos motivos son comunes y no los presentó como significativos. Lo describió bien, pero describir bien no basta. Tampoco encuentro un patrón de otro tipo (tirada, repetición en tándem) que pudiera sostener un hallazgo.

**Veredicto:** el hallazgo es coincidencia. El patrón es demasiado débil para distinguirlo del azar.

DESCARTADO

**Estado final:** DESCARTADO

## seq_030
**Explorer:** Hay un rasgo que merece revisión, aunque no es un hallazgo sólido. La secuencia contiene un palíndromo perfecto de 12 nt, **CTCCTCGAGGAG** (posiciones 17-28), que incluye el sitio XhoI (CTCGAG) y está centrado en el dinucleótido CG. Por azar, un palíndromo de 12 nt aparece en torno al 1% de las secuencias de 50 nt, así que es algo poco común, pero es una observación manual sin controles de barajado. Lo demás (GCGC repetido, la repetición corta TAC·TAC y el sitio XhoI aislado) es común y no aporta. Recomiendo una comprobación rápida con barajado antes de descartarla o seguir.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia solo contiene A, C, G y T.
- **count_motif (CTCCTCGAGGAG):** aparece una vez, en la posición 16 (base 0), es decir, 17-28 en base 1. Coincide con lo que describió el EXPLORER. Comprobé a mano que es un palíndromo de complemento inverso perfecto, centrado en el CG de las posiciones 22-23.
- **count_motif (CTCGAG, XhoI):** aparece una vez, en la posición 19 (base 0). Es el núcleo del mismo palíndromo, así que no es un segundo hallazgo independiente.
- **shuffle_null, composición (5000 barajados):** ninguna secuencia nula tiene el motivo. p = 0.0002.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** tampoco aparece. p = 0.0002. La herramienta advierte que los parámetros se estiman de la misma secuencia, así que este control es menos independiente.

**Por qué el hallazgo no sobrevive**

1. **El p-valor responde a una pregunta equivocada.** El control compara este 12-mer concreto con secuencias nulas. Pero el motivo se eligió después de mirar la secuencia, entre todos los palíndromos posibles. El EXPLORER buscó un patrón y luego lo probó con un control que solo es válido para un motivo fijado de antemano.
2. **La pregunta correcta tiene un p bastante mayor.** Un palíndromo de complemento inverso de 12 nt aparece en una posición dada con probabilidad (1/4)^6 ≈ 1/4096. Con unas 39 posiciones de inicio en 50 nt, la probabilidad de encontrar al menos uno es ≈ 1%. Ese 1% no incluye el hecho de que se pudieron mirar otros tamaños de palíndromo, otros sitios de restricción o repeticiones como GCGC. Con esa búsqueda ampliada, la coincidencia es esperable.
3. **Sin contexto que lo respalde.** Es una sola secuencia corta, sin replicación ni función conocida. El sitio XhoI aislado es raro en 50 nt (expectativa ≈ 0.01), pero el EXPLORER lo descarta como "común", lo cual es inconsistente con su propia estimación.
4. **El EXPLORER describió bien lo que vio**, pero eso no basta. Lo que vio es un palíndromo de longitud esperable por azar en una búsqueda amplia, no un patrón que el azar no pueda explicar.

**Veredicto:** el patrón es real como cadena de ADN, pero no como hallazgo. Es un palíndromo post hoc, de probabilidad alrededor del 1% antes de corregir por las muchas búsquedas posibles, sin evidencia adicional. Es demasiado débil para distinguirlo del azar.

DESCARTADO

**Estado final:** DESCARTADO

## seq_035
**Explorer:** Sí hay un rasgo que merece revisión: el heptámero **CAGAAAC** aparece 6 veces (posiciones 5, 14, 23, 32, 43 y 53, base 1), en un arreglo en tándem imperfecto con separaciones de 9, 9, 9, 11 y 10 nt. Es una observación manual, sin controles de barajado. Como en seq_010, el patrón se eligió tras mirar la secuencia entre 4^7 = 16 384 heptámeros posibles, así que es probable que no sobreviva a la corrección por comparaciones múltiples. Además, la alta abundancia de A puede inflar su frecuencia. Mi recomendación es tratarlo como patrón débil y probablemente descartable, salvo que un control de barajado por composición y de Markov de orden 1 lo respalde.

**Critic:** **Qué calculé**

1. **check_alphabet**: la secuencia contiene solo A, C, G, T.
2. **count_motif** con CAGAAAC: 6 apariciones en las posiciones 5, 14, 23, 32, 43 y 53 (base 1). Coincide con lo que reportó el EXPLORER.
3. **shuffle_null, composición** (5000 barajados): 0 secuencias igualan o superan las 6 apariciones. Máximo nulo = 2, media = 0.03, p ≈ 0.0002.
4. **shuffle_null, Markov de orden 1** (5000 simulaciones): 0 igualan o superan 6. Máximo nulo = 2, media = 0.06, p ≈ 0.0002. La herramienta advierte que los parámetros se estiman de la misma secuencia, así que el control es algo optimista.

**Intentos de falsificación**

- *Error de conteo o de posición:* descartado. El conteo y las posiciones son correctos.
- *Composición rica en A:* el barajado por composición conserva el conteo de bases y aun así el motivo sale 6 veces solo en la secuencia real. La riqueza en A no explica el resultado.
- *Estructura de orden bajo:* el modelo de Markov de orden 1 tampoco reproduce el conteo. La advertencia sobre la estimación de parámetros no cambia el resultado, porque la cota del p-valor sigue siendo muy baja.
- *Comparaciones múltiples (16 384 heptámeros):* el p-valor de 0.0002 no corrige esto. Mi estimación aproximada (no calculada con las herramientas) es que, con una expectativa de ~0.004 apariciones por heptámero en 67 nt, que un heptámero llegue a 6 por azar es extremadamente improbable incluso tras recorrer todos. La corrección no debería eliminar el hallazgo.
- *Límites reales:* el p-valor tiene un piso de ~1/5001 por el número de simulaciones. El control no prueba la disposición en tándem (separaciones de 9–11 nt) ni tiene valor funcional demostrado; solo establece que el conteo es inusual bajo esos modelos nulos.

**Veredicto**

El hallazgo resiste los controles de azar disponibles. La repetición de CAGAAAC es estadísticamente inusual frente a barajados por composición y a Markov de orden 1, y la riqueza en A no lo explica. Sigue habiendo límites: el modelo de Markov está ajustado a la misma secuencia, y el resultado describe una repetición, no una función biológica.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_021
**Explorer:** **No hay nada que justifique una investigación más profunda.** La secuencia (50 nt, GC ≈ 50%) no muestra repeticiones en tándem, palíndromos largos ni tiradas inusuales. Lo más visible son tripletes de G (posiciones 20-22 y 45-47), que son cortos y comunes. Esta valoración es manual, sin controles de barajado, así que recomiendo descartar seq_021 como candidata.

**Critic:** **Qué calculé**

1. **check_alphabet:** la secuencia es válida, con solo A, C, G y T.
2. **count_motif ("GGG"):** aparece 2 veces, en las posiciones 19 y 44 (base 0), es decir, 20-22 y 45-47 en numeración 1-based. Coincide con lo que reportó el EXPLORER.
3. **shuffle_null, composición (5000 barajados):** media nula 1.11, máximo 8. Hay 1499 secuencias con al menos 2 apariciones, so p = 0.30.
4. **shuffle_null, Markov de orden 1 (5000 simulaciones):** media nula 2.31, máximo 14. Hay 2858 con al menos 2 apariciones, so p = 0.57. La herramienta advierte que los parámetros se estiman de la misma secuencia, lo que no cambia la conclusión, porque el resultado ya es no significativo.

**Falsificación**

- Intenté explicar el hallazgo como azar y lo logré. Dos tripletes GGG en 50 nt son lo que se espera por composición y por dinucleótidos.
- El EXPLORER describió bien lo que vio, pero eso no basta. Su descarte se apoya en una valoración manual, y para el único patrón concreto que señaló (los GGG) los controles dan p > 0.25 en ambos modelos.
- No probé formalmente la ausencia de repeticiones en tándem ni de palíndromos. Esa parte sigue siendo una valoración manual, aunque no afecta a la decisión, porque el EXPLORER no propuso ningún patrón distinto de los GGG que pudiera contrastar.

**Veredicto:** no hay un patrón que el azar no explique. El hallazgo es coincidencia y la recomendación de descartar seq_021 se sostiene.

DESCARTADO

**Estado final:** DESCARTADO

## seq_039
**Explorer:** **No hay nada que justifique una investigación más profunda en seq_039.** La secuencia tiene 50 nt y un contenido GC de ~42%, sin sesgo notable. Lo único destacable es la tirada GGG en las posiciones 24-26, que es corta y común, y el palíndromo CTAG (posiciones 13-16), que es un 4-mero muy frecuente. No encuentro repeticiones en tándem, palíndromos largos ni sitios de restricción relevantes. Recomiendo descartarla como "sin patrón inusual; tirada GGG corta y palíndromo CTAG común". Esta valoración es manual, sin controles de barajado.

**Critic:** **Qué calculé**

1. **check_alphabet**: la secuencia contiene solo A, C, G, T.
2. **count_motif**: GGG aparece 1 vez y CTAG aparece 1 vez. Las posiciones que devuelve la herramienta son 0-based (23 y 13), que equivalen a 24 y 14 en 1-based. Por tanto, las coordenadas del EXPLORER son correctas con esa convención. Revisé también el contenido GC a mano: 21/50 = 42%, como dijo.
3. **shuffle_null, composición, 5000 barajados**:
   - GGG: 1 observada, media nula 0.20, p = 0.173.
   - CTAG: 1 observada, media nula 0.20, p = 0.181.
4. **shuffle_null, Markov de orden 1, 5000 simulaciones** (para GGG): media nula 0.96, p = 0.487. La herramienta advierte que los parámetros se estimaron de la misma secuencia, así que este control es menos independiente.

**Intentos de falsificación**

- Ninguno de los dos motivos es estadísticamente distinguible del azar. Ambos aparecen una vez, y ese número es lo que se espera en una secuencia de 50 nt con esa composición.
- No hay un patrón que haya que falsificar: el EXPLORER no propone una hipótesis cuantitativa, solo describe motivos comunes.
- No hay conteos ni enriquecimiento que sugieran una señal que el barajado no reproduzca.

**Veredicto**

Su descripción es precisa y su conclusión de descartar la secuencia es correcta, aunque la justificación sería más sólida si se apoyara en los controles que ahora hay. Como nada en seq_039 resiste la falsificación, el hallazgo no sobrevive.

DESCARTADO

**Estado final:** DESCARTADO

## seq_022
**Explorer:** **Sí, hay un rasgo que merece revisión, aunque es débil.** El heptámero **ATCTCTG** aparece 4 veces (posiciones 6, 18, 30 y 40, base 1), formando un arreglo en tándem imperfecto con espaciadores de 5, 5 y 3 nt y periodo de unos 12, 12 y 10 nt. Lo observo a mano, sin ejecutar controles de barajado. Es un hallazgo post hoc, y con 16 384 heptámeros posibles la corrección por comparaciones múltiples probablemente lo debilitaría, como ocurrió con seq_010. Recomiendo barajado por composición y Markov de orden 1 antes de decidir, con la misma advertencia que en los casos anteriores.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif:** ATCTCTG aparece 4 veces, en posiciones 0-based 5, 17, 29 y 39 (1-based 6, 18, 30 y 40). Coincide con lo que reportó el EXPLORER, y los espaciadores (5, 5 y 3 nt) también son correctos.
- **shuffle_null, composición (n=5000):** en las secuencias barajadas el motivo aparece como máximo 1 vez (media 0.006). Ninguna iguala o supera las 4 apariciones observadas. p ≈ 0.0002, que es el límite de resolución de 5000 simulaciones.
- **shuffle_null, Markov de orden 1 (n=5000):** máximo 2 apariciones (media 0.097). Ninguna iguala o supera el valor observado. p ≈ 0.0002. La herramienta advierte que los parámetros se estiman de la misma secuencia, pero el resultado no cambia.

**Por qué no sobrevive la falsificación**

1. **Comparaciones múltiples.** El control por azar prueba un solo heptámero, ATCTCTG, pero se eligió a posteriori entre 16 384 posibles. Con una corrección de Bonferroni, 0.0002 × 16 384 ≈ 3.3, así que el resultado no es significativo. Sin un control que contemple todos los heptámeros, el p-valor no puede interpretarse como evidencia.
2. **La parte "en tándem" no se probó.** La afirmación de periodicidad (12, 12, 10 nt) no tiene ningún control asociado. Con 4 sitios en 54 nt, cualquier conjunto de distancias parecerá "casi periódico".
3. **La secuencia es de baja complejidad.** Contiene repetidos TCT/CTC/TCTCTG, así que las coincidencias de un motivo con esa composición son más probables de lo que sugiere un modelo de composición global. El barajado por composición no conserva esa estructura local, y el Markov de orden 1 la conserva solo en parte.
4. **Muestra pequeña.** Son 4 eventos, así que cualquier estimación de periodo o espaciado es muy inestable.

La enriquecimiento frente a un barajado simple es real en sentido estricto, pero no sobrevive a la corrección por haber buscado entre todos los heptámeros, y la afirmación de arreglo en tándem no está respaldada. Es ruido o coincidencia de baja complejidad, no un patrón demostrado.

DESCARTADO

**Estado final:** DESCARTADO

## seq_028
**Explorer:** **No hay nada que justifique una investigación más profunda en seq_028.** La secuencia tiene 50 nt y GC ≈ 42%, sin tiradas largas ni repeticiones en tándem evidentes. Los rasgos visibles son motivos cortos y comunes: el palíndromo TAATTA (~posición 37) y el pentámero GTCGG (~posición 26), que es parecido al núcleo de seq_012 pero aparece una sola vez. Es una valoración manual, sin controles de barajado, pero como ningún patrón se repite de forma notable, recomiendo **descartarla** con la nota "sin patrón inusual; palíndromo TAATTA y GTCGG únicos y comunes".

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G, T.
- **count_motif:** TAATTA aparece 1 vez (posición 38). GTCGG aparece 1 vez (posición 24). Las posiciones son un poco distintas a las que dio el EXPLORER (~37 y ~26), pero es un detalle menor.
- **shuffle_null (composición, n=5000):**
  - TAATTA: observado 1, media nula 0.018, p = 0.018.
  - GTCGG: observado 1, media nula 0.012, p = 0.012.

**Por qué no sobrevive la falsificación**

1. **Un solo caso no es un patrón.** Cada motivo aparece una vez. Con una sola ocurrencia no hay repetición, agrupamiento ni recurrencia que indique una señal.
2. **El p-valor es engañoso aquí.** Cada p ≈ 0.01–0.02 corresponde a un hexámero concreto, elegido a posteriori porque llamó la atención. Hay 4096 hexámeros posibles y muchos pentámeros. Si se examina todo el conjunto, es esperable que algún motivo salga con p < 0.02 solo por azar. Ese es un problema de comparaciones múltiples que el test por motivo individual no corrige.
3. **El nulo de composición es débil.** Barajar conserva la composición pero no la estructura de dinucleótidos ni la de Markov. No lo probé con `markov1`, así que no puedo descartar que el resultado dependa del modelo nulo elegido.
4. **El palíndromo no añade evidencia.** TAATTA es común en secuencias aleatorias de este tamaño, y que sea palindrómico no lo vuelve significativo.
5. **La comparación con seq_012 no está sustentada aquí.** El EXPLORER dice que GTCGG se parece al núcleo de seq_012, pero no hice esa comparación y no tengo datos para evaluarla en esta respuesta.

**Sobre la valoración del EXPLORER:** su descripción es correcta (motivos cortos, sin tándems ni repeticiones evidentes), y su recomendación de no investigar más me parece razonable. Su nota de "sin patrón inusual" es coherente con lo que encontré, aunque sus argumentos eran manuales y no tenían controles.

**Veredicto:** no hay un patrón que resista la falsificación. Los dos motivos aparecen una sola vez cada uno y solo se ven notables por haber sido elegidos después de mirar la secuencia.

DESCARTADO

**Estado final:** DESCARTADO

## seq_023
**Explorer:** **No hay nada que justifique una investigación más profunda.** Los rasgos visibles son cortos y comunes: la tirada TTTT (posiciones 16-19), el repetido TG·TG·TG (posiciones 21-26, con solo 3 copias de un dinucleótido) y la tirada GGG (posiciones 46-48). También hay un palíndromo ACGT en 11-14, que es muy frecuente. El contenido GC es ~40%, sin sesgo notable.

No he ejecutado controles de barajado, así que esta valoración es manual. Ningún motivo se repite lo suficiente como para distinguirse del azar en 50 nt. Recomiendo **descartar seq_023**, con la nota "sin patrón inusual; tiradas TTTT y GGG cortas, repetición TG corta y palíndromo ACGT comunes".

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif:** TG aparece 7 veces (posiciones 3, 7, 13, 20, 22, 24, 41 en base 0), no solo las 3 del bloque TG·TG·TG que citó el EXPLORER. TTTT aparece 1 vez, GGG 1 vez y ACGT 1 vez.
- **shuffle_null (5000 secuencias nulas cada vez):**
  - TG, barajado de composición: observado 7, media nula 4,18, p = 0,059. Queda justo por encima del umbral habitual de 0,05 y no lo supera.
  - TG, Markov de orden 1: observado 7, media nula 6,84, p = 0,55. No es distinguible del azar.
  - TTTT, Markov de orden 1: observado 1, media nula 0,46, p = 0,29.
  - GGG, Markov de orden 1: observado 1, media nula 0,65, p = 0,40.

Los controles de Markov se estimaron con la misma secuencia que se analiza, así que el propio tool advierte que son un control circular. Aun así, el resultado es que ningún motivo se separa del azar.

**Evaluación**

- El EXPLORER describió mal un dato clave: el TG no tiene 3 copias sino 7. Eso podría hacer el hallazgo más interesante, pero al probarlo no lo es. Su recuento de "3 copias" subestimó la repetición, y aun así el excedente no supera al azar.
- El EXPLORER tampoco ejecutó ningún control. Su conclusión final ("descartar") es correcta, pero no por la razón que dio: el descarte se sostiene en los nulos, no en una inspección a ojo.
- La afirmación del EXPLORER de que el ACGT es un palíndromo es correcta (su reverso complementario es ACGT), pero el motivo aparece una sola vez, así que no aporta evidencia de nada.
- No verifiqué el contenido GC del ~40% que citó el EXPLORER, así que no lo doy por confirmado.

El TG es el único candidato con p cercano a significancia (0,059 con barajado de composición), y ni siquiera llega al umbral. Con 50 nt y múltiples motivos revisados, cualquier coincidencia de este tamaño es esperable.

**Veredicto: DESCARTADO**

**Estado final:** DESCARTADO

## seq_011
**Explorer:** **No hay nada que justifique una investigación más profunda.** La secuencia de 50 nt (GC ≈ 48%) solo tiene rasgos cortos y comunes: los dinucleótidos alternantes ATAT (posiciones 6-9 y 12-15), palíndromos de 4 nt como AGCT (26-29 y 42-45), TCGA (18-21) y CATG (38-41), y una tirada CCCC (35-38). No encuentro repetición en tándem ni estructura que destaque. Esta valoración es manual, sin controles de barajado, pero con motivos tan cortos y frecuentes no veo qué probar. Recomiendo **DESCARTAR** seq_011, con la nota "sin patrón inusual; palíndromos AGCT/TCGA/CATG comunes, ATAT y tirada CCCC cortas".

**Critic:** **Qué calculé**

- **Alfabeto:** la secuencia es válida, solo contiene A, C, G, T.
- **Conteos:** ATAT aparece 2 veces (posiciones 0-based 5 y 11, es decir 6-9 y 12-15 en 1-based, como dijo el EXPLORER). AGCT aparece 2 veces (25 y 41, o sea 26-29 y 42-45). CCCC aparece 1 vez (34, o 35-38). Las posiciones del EXPLORER son correctas. No verifiqué TCGA ni CATG.
- **Control por azar, CCCC:** barajado por composición con 5000 secuencias nulas. Observado = 1, media nula = 0.066, p = 0.054. Ese p-valor no llega a 0.05, pero el motivo casi no aparece en el azar, así que el resultado es poco informativo.
- **Control por azar, ATAT:** Markov de orden 1 con 5000 simulaciones. Observado = 2, media nula = 0.418, p = 0.074. La herramienta advierte que los parámetros se estiman de la misma secuencia, lo que sesga el control hacia el azar.

**Falsificación**

1. Ningún motivo es estadísticamente significativo. Los p-valores (0.054 y 0.074) están por encima de 0.05.
2. Los motivos son cortos (4 nt) y con 50 nt se esperan varias coincidencias por puro azar. Dos ocurrencias de ATAT o AGCT no distinguen nada de la expectativa nula.
3. La descripción del EXPLORER es precisa, pero describir bien lo que se ve no es evidencia de un patrón. Él mismo reconoce que su valoración es manual y sin controles.
4. No encontré repetición en tándem ni una estructura que sobreviva a los controles.

**Veredicto:** no hay un patrón que el azar no explique. El hallazgo es ruido de motivos cortos y comunes, y el EXPLORER acertó al descartarlo. Me parece que la nota de descarte debería mencionar que los p-valores quedaron cerca de 0.05 solo para CCCC, para no dar la impresión de que se probó ausencia de patrón en lugar de falta de evidencia.

DESCARTADO

**Estado final:** DESCARTADO

## seq_034
**Explorer:** **No veo nada que justifique una investigación más profunda en seq_034.** La secuencia (50 nt, GC ≈ 38%) tiene rasgos cortos y comunes: cuatro apariciones de ATG (posiciones 8, 13, 27 y 33), un sitio NdeI (CATATG, posiciones 24-29) y TTTA dos veces (5-8 y 41-44). Cuatro ATG es algo más de lo esperado por azar (~0,7 en 50 nt), pero ATG es muy frecuente en secuencias ricas en A/T. Sin barajado no puedo cuantificarlo, así que no lo presento como significativo.

Recomiendo **DESCARTAR** seq_034, con la nota "sin patrón inusual; ATG recurrente en secuencia rica en A/T y sitio NdeI común", salvo que un control de barajado para ATG resulte claramente significativo.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif (ATG):** 4 apariciones en las posiciones 8, 13, 27 y 33 (1-based). Coinciden con lo que describió el EXPLORER.
- **count_motif (CATATG):** 1 aparición, en la posición 24. El EXPLORER no le dio peso estadístico, y yo tampoco.
- **shuffle_null, barajado por composición (5000 réplicas):** observado 4, media nula 1,07, p = 0,0126.
- **shuffle_null, Markov de orden 1 (5000 réplicas):** observado 4, media nula 2,21, p = 0,168. La herramienta advierte que los parámetros se estimaron de la misma secuencia.

**Por qué el hallazgo no sobrevive**

1. **El control adecuado no es significativo.** El barajado por composición destruye la estructura de dinucleótidos. Una secuencia rica en A/T tiene más ATG de lo que da la composición global, así que ese control sobreestima la rareza. El modelo de Markov de orden 1 conserva esa estructura local y da p ≈ 0,17. Con él, 4 ATG son lo esperable, no una anomalía.
2. **La media nula con Markov (≈2,2) contradice la estimación de "0,7" del EXPLORER.** El número esperado es mayor que lo que él supuso, así que la cifra de 0,7 tampoco sirve como argumento a favor de un patrón.
3. **Hay múltiples motivos mirados.** ATG, CATATG y TTTA suman varias pruebas sobre una secuencia de 50 nt. Con eso, un p = 0,0126 (el de composición) no basta, y aun así es el resultado más favorable que tenemos y depende del control menos apropiado.
4. **Ninguna señal es fuerte.** Con 4 hits en 50 nt, el tamaño de muestra es insuficiente para distinguir un patrón real del azar.
5. **Los hallazgos del EXPLORER son correctos como descripción** (posiciones, sitio NdeI, TTTA dos veces), pero describir bien no implica significancia.

**Veredicto:** el único resultado significativo depende de un control que ignora la composición dinucleotídica local. Con el control apropiado, ATG recurrente en una secuencia rica en A/T es coincidencia. Recomiendo descartar seq_034.

DESCARTADO

**Estado final:** DESCARTADO

## seq_019
**Explorer:** **Sí hay algo que merece revisión, aunque no está validado.** El octámero **AGAGGCGC** aparece 6 veces (posiciones 5, 17, 28, 39, 50 y 61, base 1), con separaciones de 11-12 nt, en un arreglo en tándem imperfecto. No he ejecutado controles de barajado, así que esto es una observación manual. Como en seq_010 o seq_035, el motivo se eligió a posteriori entre 4^8 = 65 536 octámeros, y habría que corregir por multiplicidad antes de considerarlo un hallazgo.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia solo contiene A, C, G, T.
- **count_motif:** AGAGGCGC aparece 6 veces. Las posiciones de la herramienta son base 0 (4, 16, 27, 38, 49, 60), que equivalen a las 5, 17, 28, 39, 50 y 61 en base 1, como indicó el EXPLORER.
- **shuffle_null, composición (5000 barajados):** observado 6, media nula 0,011, máximo nulo 2, ningún caso ≥ 6. p ≈ 0,0002.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** observado 6, media nula 0,07, máximo nulo 2, ningún caso ≥ 6. p ≈ 0,0002. La herramienta advierte que los parámetros se estimaron de la misma secuencia.

**Intentos de falsificación**

1. *Composición GC y dinucleótidos CG/GC:* el barajado por composición podría sobreestimar la significación si la secuencia es rica en GC y repetitiva. El modelo de Markov de orden 1 conserva esos sesgos locales y el motivo sigue sin aparecer en ninguna simulación. Esto debilita la explicación por composición.
2. *Coincidencia por tamaño de muestra:* 6 copias en 70 nt frente a una media nula de 0,01–0,07 no son fáciles de explicar por azar. El límite inferior del p-valor (≈ 1/5000) viene del número de simulaciones, no de la evidencia real.
3. *Selección a posteriori (multiplicidad):* este es el punto débil y no queda resuelto. Los controles evalúan AGAGGCGC solo, no el máximo sobre los 65 536 octámeros. Una corrección de Bonferroni con p ≈ 0,0002 no alcanza significación. Sin embargo, la cota de p ≈ 0,0002 es un techo impuesto por las 5000 simulaciones; el p real debería ser mucho menor. Aun así, no ejecuté un barrido de todos los octámeros, así que no puedo afirmar que AGAGGCGC sea el más extremo.
4. *Organización en tándem:* las separaciones de 11–12 nt son regulares, lo que apoya una estructura real más que coincidencias dispersas. Pero un tándem corto en una secuencia GC-rica puede aparecer por la composición local, y ese riesgo no lo cubre el barajado simple.

**Veredicto**

El patrón resiste los controles de azar que pude ejecutar: en ambos modelos nulos, ninguna simulación iguala las 6 copias. Las dos objeciones que quedan son la multiplicidad no corregida y la dependencia de la secuencia de Markov estimada sobre la propia secuencia. Ambas hacen que el hallazgo sea provisional, pero no lo eliminan. Antes de tratarlo como resultado firme haría falta un barrido de todos los octámeros con corrección por multiplicidad y un control independiente de los parámetros.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_036
**Explorer:** **No veo nada que justifique una investigación más profunda en seq_036.** La secuencia tiene 50 nt y GC ≈ 54%, sin tiradas largas, repeticiones en tándem ni estructuras evidentes. Los rasgos visibles son motivos cortos y comunes: la tripleta GGG (posiciones 43-45), los palíndromos CTAG y GTAC, y el sitio GCGG. Esta valoración es manual; no he ejecutado controles de barajado, pero ningún motivo de esta secuencia destaca como para justificarlos. Recomiendo **descartarla** con la nota "sin patrón inusual; tripleta GGG y palíndromos CTAG/GTAC cortos y comunes".

**Critic:** **Qué calculé**

1. **check_alphabet**: la secuencia es válida, solo contiene A, C, G, T.
2. **count_motif** para los motivos que citó el EXPLORER. Cada uno aparece una sola vez:
   - GGG: 1 vez, en la posición 42 (base 0), es decir, 43-45 en numeración de 1.
   - CTAG: 1 vez, en la posición 17.
   - GTAC: 1 vez, en la posición 38.
3. **shuffle_null** (5000 secuencias nulas):
   - GGG con barajado de composición: observado 1, media nula 0.886, p = 0.57. Un GGG aparece por azar con normalidad.
   - GTAC con Markov de orden 1: observado 1, media nula 0.129, p = 0.12. La herramienta advierte que los parámetros se estiman de la misma secuencia, lo que hace el control algo optimista.
   - No ejecuté un control específico para CTAG. Con una sola aparición en 50 nt, no hay indicio de exceso que justifique uno.

**Falsificación**

- Ninguno de los motivos está sobrerrepresentado. Cada uno aparece una vez, y los controles dan p bien por encima de 0.05.
- El GTAC tiene p = 0.12 incluso con un modelo nulo que puede estar algo sesgado, así que no hay señal que resista.
- La descripción del EXPLORER es correcta, pero su valoración fue solo manual. Aquí no hay nada que rescatar: la "estructura" que describe es lo que cabe esperar al azar en 50 nt.

**Veredicto:** no hay patrón que el azar no explique. El EXPLORER no encontró nada que merezca investigación, así que la recomendación de descartar se sostiene.

DESCARTADO

**Estado final:** DESCARTADO

## seq_040
**Explorer:** **No veo nada que justifique investigar seq_040.** La secuencia tiene 50 nt y un contenido GC de ~56%, sin tiradas largas ni repeticiones en tándem.

Los únicos rasgos son sitios palindrómicos cortos y comunes: GCGC (posiciones 42-45), CTAG (29-32), GATC (34-37), TCGA (19-22), AATT (3-6) y TTAA (46-49). Cada uno aparece una vez, y con 4 nt son esperables en 50 nt sin ningún patrón asociado.

Recomiendo **DESCARTAR** seq_040, con la nota "sin patrón inusual; sitios palindrómicos de 4 nt comunes (GCGC, CTAG, GATC, TCGA, AATT, TTAA), sin repetición". No he ejecutado controles de barajado, así que esta valoración es manual.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo tiene A, C, G y T.
- **count_motif:** cada motivo aparece exactamente una vez: GCGC (índice 41, base 0), CTAG (28), GATC (33) y TCGA (18). Las posiciones son coherentes con las que dio el EXPLORER, que usa numeración de 1.
- **shuffle_null (composición, 5000 barajados) sobre GCGC:** observado 1, media nula 0,235, p = 0,21. Un motivo de 4 nt aparece por azar en el 21 % de las barajas.
- **shuffle_null (Markov de orden 1, 5000 simulaciones) sobre GCGC:** observado 1, media nula 0,746, p = 0,49. La herramienta advierte que estos parámetros se estiman de la misma secuencia, lo que no cambia la conclusión porque el resultado ya es nulo.

**Intentos de falsificación**

No he podido sostener ningún patrón. El hallazgo del EXPLORER no es solo "ruido": no hay nada que falsificar, porque no hay señal que medir. Los sitios que cita son 4-meros palindrómicos comunes, cada uno aparece una vez, y el control por azar no los distingue de lo esperable. El contenido GC (~56 %) y la ausencia de tiradas o repeticiones son descripciones correctas pero no indican un patrón.

Limitación: el control por azar solo se aplicó a GCGC. Para CTAG, GATC y TCGA no lo ejecuté, aunque con frecuencias de 1 y una longitud de 50 nt no hay motivo para esperar un resultado distinto.

**Veredicto:** el EXPLORER describió bien lo que vio, pero lo que vio no es un patrón que resista el control por azar. Se recomienda descartar seq_040.

DESCARTADO

**Estado final:** DESCARTADO

## seq_015
**Explorer:** Hay un rasgo débil que merece una comprobación, pero no lo considero un hallazgo. En la secuencia de 53 nt aparece cuatro veces el motivo **CCAC** (posiciones 6, 17, 27 y 40), seguido casi siempre de una tirada de C (CCACCCC/CCACCCCC), con espaciados irregulares de 10 a 13 nt. Es una región de baja complejidad rica en C, y el motivo se eligió tras mirar la secuencia, así que el riesgo de coincidencia es alto. Antes de decidir, haría falta un control de Markov de orden 1, porque un barajado por composición sobreestimaría la rareza de un motivo tan rico en C. Sin ese control, mi recomendación es **descartar** como patrón no concluyente.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia solo contiene A, C, G, T. No hay errores de alfabeto.
- **count_motif (CCAC):** 4 apariciones, en posiciones 0-based 5, 16, 26 y 38 (1-based 6, 17, 27 y 39).
- **shuffle_null, modo markov1 (5000 réplicas):** observado = 4, media nula = 2.84, máximo nulo = 9, p = 0.317. Es decir, aproximadamente 1 de cada 3 secuencias simuladas iguala o supera lo observado.
- **shuffle_null, modo composición (5000 réplicas):** p = 0.017. Este resultado sí parece significativo, pero el propio EXPLORER señaló que el barajado por composición no es el control adecuado para una secuencia rica en C.

**Falsificación**

1. **El control adecuado no muestra significancia.** Con Markov de orden 1, que preserva la composición dinucleotídica local y es el nulo que el EXPLORER pidió, p = 0.32. El único p bajo proviene del control que sobreestima la rareza del motivo en una secuencia con tanta C.
2. **El motivo se eligió a posteriori.** CCAC se escogió tras mirar la secuencia, así que el número de motivos candidatos evaluados es mayor que uno. Eso infla la probabilidad de encontrar algo por azar.
3. **La región es de baja complejidad.** Hay tiradas de C (CCCCC) que hacen que CCAC aparezca con frecuencia sin que haya una señal específica. La repetición es esperable en esa composición.
4. **Espaciado sin regularidad.** Las distancias entre apariciones (11, 10, 12) no forman un patrón periódico claro.
5. **Advertencia del propio control.** La herramienta indica que los parámetros de Markov se estiman de la misma secuencia donde se busca el motivo, lo que añade incertidumbre a ese p-valor.
6. **Errores menores del EXPLORER.** La secuencia tiene 52 nt, no 53. La cuarta aparición está en la posición 39, no 40. No cambian la conclusión, pero confirman que la descripción no fue exacta.

**Conclusión**

El único resultado significativo (p = 0.017) depende de un nulo inapropiado para esta composición. Con el nulo correcto (Markov1), p = 0.32, así que 4 apariciones de CCAC en 52 nt es coincidencia esperable para una región rica en C, y el motivo fue elegido tras mirar los datos. No hay patrón que sobreviva a la falsificación.

DESCARTADO

**Estado final:** DESCARTADO

## seq_027
**Explorer:** **No veo nada que justifique una investigación más profunda en seq_027.** La secuencia tiene 50 nt y un contenido GC de 22/50 (44%), sin tiradas largas, repeticiones en tándem ni palíndromos destacables. Solo hay motivos cortos y frecuentes, como CGCGG o TCTGA, que no tienen un patrón claro. Mi valoración es manual, sin controles de barajado, y recomiendo **DESCARTAR** seq_027 con la nota "sin patrón inusual; motivos cortos comunes, sin repetición ni estructura destacable".

**Critic:** **Qué calculé**

1. **check_alphabet**: la secuencia de 50 nt contiene solo A, C, G y T.
2. **count_motif**: "CGCGG" aparece **una vez** (posición 33) y "TCTGA" **una vez** (posición 13). El EXPLORER dice que son motivos "frecuentes", y eso es falso. Con 50 nt, un 5-mer tiene una frecuencia esperada de unas 0,045 apariciones por azar, así que una aparición no tiene nada de llamativo.
3. **shuffle_null sobre "CGCGG"** (5000 réplicas):
   - Barajado por composición: p = 0,022 (108 de 5000 igualan o superan lo observado).
   - Markov de orden 1: p = 0,034 (170 de 5000). La herramienta advierte que los parámetros se estiman de la misma secuencia.

**Por qué no sobrevive**

- El p-valor de ~0,02–0,03 sale de un motivo que yo y el EXPLORER elegimos después de mirar la secuencia. Hay 1024 posibles 5-mers, y con esa corrección por comparaciones múltiples el resultado deja de ser distinguible del azar.
- Lo que el test mide en realidad es que "CGCGG aparece al menos una vez", y eso es poco informativo para un motivo de baja frecuencia esperada. Una sola aparición no es una señal de estructura.
- El modelo de Markov está ajustado con la misma secuencia, así que su p-valor es optimista.
- No hay tandas, repeticiones ni estructura que apoyen un patrón. El GC de 44% es común.
- "TCTGA" tampoco tiene ningún soporte: una aparición, sin control.

**Conclusión sobre el EXPLORER**

La recomendación final (descartar) es correcta, pero la justificación tiene un error: llama "frecuentes" a motivos que aparecen una sola vez. Y el único control estadístico que se puede aplicar a "CGCGG" da un resultado débil e insuficiente tras corregir por los motivos que se podrían haber elegido. No hay patrón que el azar no pueda explicar.

DESCARTADO

**Estado final:** DESCARTADO

## seq_020
**Explorer:** **Sí, hay algo que merece revisión.** La secuencia tiene 52 nt, no 50, y contiene **GTAAGT** cinco veces exactas (posiciones 5, 15, 24, 32 y 40, base 1), en un arreglo en tándem imperfecto con separaciones de 8 a 10 nt entre inicios. Este hexámero coincide con el consenso canónico del sitio donante de splicing (GT|AAGT), lo que le da una interpretación biológica concreta que no tenían los motivos de los casos descartados.

No ejecuté controles, así que lo siguiente es una estimación a mano. Bajo un modelo de composición, la expectativa de cinco copias de un hexámero concreto en 52 nt es muy baja, pero la composición rica en A/T y el hecho de haber elegido el motivo tras mirar la secuencia obligan a verificarlo. Antes de concluir haría falta un barajado de Markov de orden 1, un barrido de todos los hexámeros con corrección por multiplicidad y una comprobación de si el patrón es un artefacto de diseño.

**Recomendación:** no descartar; enviar a revisión con control de Markov de orden 1.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida (solo A, C, G, T).
- **count_motif:** GTAAGT aparece 5 veces, en las posiciones 0-based 4, 14, 23, 31 y 39 (1-based 5, 15, 24, 32, 40). Coincide con el EXPLORER. La longitud es 52 nt.
- **shuffle_null, composición (n=5000):** media nula 0.04, máximo 2, ninguna réplica ≥5. p = 0.0002.
- **shuffle_null, Markov orden 1 (n=5000):** media nula 0.384, máximo 4, ninguna réplica ≥5. p = 0.0002. La herramienta advierte que los parámetros se estimaron de la misma secuencia.

**Por qué no sobrevive la falsificación**

1. **Estadísticamente, el valor de 0.0002 es un piso, no una estimación.** Con 5000 réplicas, el p mínimo posible es 1/5000. La media nula de 0.04 sugiere que la probabilidad real es mucho menor, pero el control no permite afirmarlo con más precisión.
2. **Sesgo de selección sin corregir.** El motivo se eligió después de mirar la secuencia entre 4096 hexámeros posibles. Un control sobre un motivo preespecificado no sirve para esto. Con 4096 comparaciones, el p de 0.0002 no basta: una corrección de Bonferroni daría ≈0.8. Esa cota es cruda porque los hexámeros no son independientes, pero muestra que el control actual no resuelve el problema. No ejecuté el barrido completo, así que esto sigue sin resolverse.
3. **La interpretación de splicing no se sostiene.** GTAAGT coincide con el consenso del sitio donante (GT|AAGT), pero el consenso real del donante es más largo y depende del contexto (exón, intrón, posiciones −3 a +6 y más allá). Cinco copias sueltas de un hexámero en una secuencia rica en A/T no son evidencia de un sitio de splicing. El EXPLORER describe bien lo que vio, pero la lectura biológica es una sobreinterpretación.
4. **Posible artefacto de diseño.** Las cinco copias aparecen en unidades casi idénticas (GTAAGTTGAT, GTAAGTCATG, GTAAGTCGG, GTAAGTCTG, GTAAGTTAC). Esto sugiere una secuencia construida con repeticiones. Con estos datos no puedo distinguir entre repetición planta y repetición natural.

**Veredicto**

La agrupación de GTAAGT es una anomalía estadística real frente a los dos modelos nulos probados. Pero el hallazgo no sobrevive como patrón biológico: no hay corrección por multiplicidad sobre todos los hexámeros, la interpretación de splicing no está respaldada y la repetición podría ser de diseño. Lo razonable sería un barrido completo de hexámeros con corrección por comparaciones múltiples y una revisión de si la secuencia fue construida así. Si ese barrido mantiene la significancia, la conclusión podría cambiar.

DESCARTADO

**Estado final:** DESCARTADO

## seq_014
**Explorer:** **No hay nada que justifique una investigación más profunda en seq_014.** La secuencia tiene 50 nt y GC ≈ 42%, sin repeticiones en tándem ni palíndromos largos. Lo más llamativo es una tirada GGGG (posiciones 16-19), que es corta y poco sorprendente con esta composición, y que apenas supera lo esperable por azar. Los demás rasgos son sitios de restricción comunes (GATC en 19-22, GTTAAC en 27-32) y un "CACAC" breve. Recomiendo **descartar** seq_014 con la nota "sin patrón inusual; tirada GGGG corta y sitios GATC/HpaI comunes". Esta valoración es manual; no ejecuté controles de barajado.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif:** GGGG aparece 1 vez, en la posición 15 (índice 0). GATC aparece 1 vez (posición 18). CACAC aparece 1 vez (posición 7). Las posiciones de la herramienta son base 0. Con base 1, GGGG ocupa 16-19 y GATC 19-22, así que coinciden con lo que describió el EXPLORER. No encuentro errores en su descripción.
- **shuffle_null, composición (5000 barajados):** GGGG observado = 1, media nula = 0.014, p = 0.013. Este control parece favorable, pero es el nulo más débil porque no conserva la dependencia entre nucleótidos.
- **shuffle_null, markov1 (5000 simulaciones):** media nula = 0.39, p = 0.23. Este nulo es más apropiado porque conserva la estructura de pares vecinos. Con él, una tirada GGGG no es inusual. La herramienta advierte que los parámetros se estimaron de la misma secuencia, lo que añade incertidumbre.

**Por qué no sobrevive**

1. Solo hay una ocurrencia de GGGG. No es un patrón repetido, es un evento único.
2. El resultado depende del nulo. Con composición, p = 0.013; con Markov de orden 1, p = 0.23. Con el modelo más realista, el hallazgo no se distingue del azar.
3. GGGG se eligió a posteriori como "lo más llamativo". Si se revisan las 256 tétradas posibles, un p de 0.013 no sería significativo tras corregir por comparaciones múltiples (0.013 × 256 ≈ 3.4).
4. GATC y GTTAAC son sitios de restricción comunes y esperables en cualquier secuencia de 50 nt. CACAC es breve y tampoco muestra una estructura especial.

Ninguna de las evidencias resiste la falsificación con el nulo adecuado. La conclusión del EXPLORER, descartar seq_014 por no tener patrón inusual, se sostiene, aunque por una razón algo distinta: el único indicio (GGGG) no supera el control por azar más realista.

DESCARTADO

**Estado final:** DESCARTADO

## seq_013
**Explorer:** **No veo nada que justifique investigar seq_013.** La secuencia tiene 50 nt y contiene solo motivos cortos y comunes: palíndromos de 4 nt (ACGT en 1-4, CGCG en 7-10, TGCA en 40-43) y dinucleótidos repetidos como GTG y GG. No hay tiradas largas, repeticiones en tándem ni agrupaciones de un mismo motivo. Esta valoración es manual, sin controles de barajado, pero con motivos tan cortos y frecuentes no hay una señal que probar. Recomiendo **DESCARTAR** seq_013 con la nota "sin patrón inusual; palíndromos de 4 nt comunes, sin repetición".

**Critic:** **Qué calculé**

1. **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
2. **count_motif:** ACGT aparece 1 vez (posición 0). TGCA aparece 2 veces (posiciones 22 y 39). El EXPLORER citó solo una de las dos. GTG aparece 3 veces (posiciones 2, 13 y 26).
3. **shuffle_null:**
   - GTG, barajado por composición, 5000 réplicas: observado 3, media nula 1,2, p = 0,099. Solo 493 de 5000 igualan o superan lo observado.
   - TGCA, markov1, 5000 réplicas: observado 2, media nula 0,42, p = 0,06. La herramienta advierte que los parámetros se estiman de la propia secuencia, lo que hace la prueba menos fiable.

**Falsificación**

- Ninguno de los motivos supera el umbral habitual de 0,05. Las repeticiones que hallé son compatibles con el azar para una secuencia de 50 nt.
- El EXPLORER describió bien los motivos, aunque omitió el segundo TGCA. Ese detalle no cambia la conclusión.
- Su conclusión de descartar es correcta, pero por una razón más precisa: no hay un patrón que resista el control por azar. No hay una señal significativa que haya quedado sin probar.
- Un p de 0,06 o 0,099 no permite afirmar un patrón real. Tampoco permite afirmar que no exista. Con una secuencia tan corta, el poder estadístico es bajo.

**Veredicto:** el hallazgo no sobrevive a la falsificación. El patrón es demasiado débil para distinguirse del azar.

DESCARTADO

**Estado final:** DESCARTADO

## seq_001
**Explorer:** **No veo nada que justifique una investigación más profunda en seq_001.** La secuencia tiene 50 nt y un contenido GC de ~60% (contado a mano). El único rasgo algo llamativo es la tirada GGGGG en las posiciones 36-40, la misma que apareció en seq_003, donde se descartó. Tampoco encuentro repeticiones en tándem ni palíndromos inusuales; los sitios como GCGC (43-46) y GATC (23-26) son cortos y comunes.

Recomiendo **DESCARTAR** seq_001 con la nota "sin patrón inusual; tirada GGGGG corta, como en seq_003, y motivos cortos comunes". No he ejecutado controles de barajado sobre esta secuencia, así que la valoración es manual.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif (GGGGG):** aparece una sola vez, en la posición 35 (base 0; es el 36 en numeración 1-based, como indica el EXPLORER).
- **shuffle_null, barajado por composición (n=5000):** 388 secuencias nulas igualan o superan lo observado, p = 0.078. No es significativo.
- **shuffle_null, Markov de orden 1 (n=5000):** p = 0.044. Es marginal, y la herramienta avisa de que los parámetros se estiman de la misma secuencia donde se busca el motivo, así que este valor está sesgado a favor de encontrar algo.

**Por qué el hallazgo no sobrevive**

1. **Es una sola ocurrencia.** Una tirada de 5 G en 50 nt no es una señal fuerte por sí sola.
2. **La composición lo explica.** El contenido GC es 30/50 = 60%, así que G ≈ 0.3. La probabilidad de una tirada de 5 G en cualquier posición es ≈ 0.3⁵ ≈ 0.0024, y con ~46 posiciones da un valor esperado de ~0.11 tiradas. Encontrar una es lo que cabe esperar.
3. **El único control limpio no es significativo.** El barajado por composición da p = 0.078. El valor de Markov (p = 0.044) es el único por debajo de 0.05, pero es marginal y está contaminado por la advertencia de sobreajuste. Si se prueban muchos motivos y se reporta el que sale significativo, el resultado pierde validez.
4. **Los demás motivos son cortos y comunes.** GCGC y GATC aparecen por azar con mucha frecuencia en secuencias de este largo. No hay repeticiones en tándem ni estructura evidente.
5. **Una nota sobre el EXPLORER.** Su valoración manual coincide con los controles, pero no por eso queda validada. El control de Markov no respalda un patrón real.

El EXPLORER llegó a la conclusión correcta, aunque sin datos. Lo que he calculado lo confirma: no hay un patrón que resista la falsificación.

DESCARTADO

**Estado final:** DESCARTADO

## seq_016
**Explorer:** **No veo nada que justifique una investigación más profunda en seq_016.** La secuencia tiene 50 nt y GC ≈ 52% (contado a mano), sin tiradas largas ni repeticiones en tándem evidentes. Los rasgos son motivos cortos y comunes: el palíndromo **TCTAGA** (sitio XbaI, una sola aparición), **GATC** (una aparición) y dos tripletas **GGG**. Con 50 nt, todos son esperables por azar, así que recomiendo **DESCARTAR** seq_016 con la nota "sin patrón inusual; sitio XbaI y motivos cortos comunes, sin repetición". No he ejecutado controles de barajado, pero no hay ningún motivo repetido que justifique probarlos.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif:** TCTAGA aparece 1 vez (pos. 26), GATC 1 vez (pos. 35) y GGG 2 veces (pos. 17 y 41).
- **shuffle_null (composición, n=5000):**
  - TCTAGA: observado 1, media nula 0.01, p = 0.0098.
  - GGG: observado 2, media nula 1.65, p = 0.48.
- **Conteo manual de GC:** salen 27 de 50 nt, unos 54%. El EXPLORER dijo ≈52%, una diferencia menor que no cambia nada.

**Por qué no sobrevive**

1. **El único resultado con p<0.05 es una sola aparición de un hexámero.** Un 6-mer concreto esperado en 50 nt aparece por azar con probabilidad de aproximadamente 1/4096 por posición, así que p≈0.01 es lo que cabe esperar al mirar un sitio cualquiera. Cualquiera de los 4096 hexámeros posibles habría dado un "hallazgo" similar.
2. **Efecto de búsqueda múltiple.** TCTAGA se eligió después de mirar la secuencia (sitio XbaI reconocible). Sin corrección por las decenas de motivos que se podrían haber probado, ese p no es evidencia de nada.
3. **No hay repetición ni enriquecimiento.** GATC aparece una vez, y GGG (2 veces, p=0.48) es completamente compatible con el azar. No hay tándems ni motivos repetidos.
4. **"Sitio de restricción" no es un patrón biológico.** Que una secuencia contenga un sitio de restricción conocido no indica función ni estructura; es una coincidencia que aparece en cualquier secuencia de ADN.

El EXPLORER describió bien lo que vio, pero eso no basta. Lo que vio es lo que se espera por azar en 50 nt, y el único valor estadísticamente llamativo sale de elegir un motivo a posteriori.

**Veredicto:** el hallazgo es coincidencia. Recomiendo descartar seq_016 con la nota "sin patrón inusual; un solo sitio XbaI y motivos cortos esperables por azar, sin repetición ni enriquecimiento".

DESCARTADO

**Estado final:** DESCARTADO

## seq_004
**Explorer:** **Sí hay algo que merece revisión, aunque no es concluyente.** El heptámero **CTTGTTG** aparece 5 veces exactas (posiciones 6, 16, 26, 37 y 47, base 1), con separaciones de 10, 10, 11 y 10 nt, y una sexta copia degenerada, CTTGTTA, en la posición 54. Esto forma un arreglo en tándem imperfecto, con una unidad de ~10 nt, de tipo parecido al de seq_012.

No he ejecutado controles de barajado, así que no lo considero significativo. Antes de decidir haría falta un shuffle por composición y otro de Markov de orden 1, con corrección por todos los heptámeros posibles, ya que el motivo se identificó a posteriori y la secuencia es de baja complejidad rica en T.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif (CTTGTTG):** 5 apariciones en posiciones 0-based 5, 15, 25, 36 y 46 (base 1: 6, 16, 26, 37, 47). Coinciden con el EXPLORER. La sexta copia degenerada (CTTGTTA) no cuenta como exacta.
- **shuffle_null por composición (5000 réplicas):** media 0,019, máximo 1, ninguna réplica iguala o supera las 5 observadas. p ≈ 0,0002.
- **shuffle_null Markov de orden 1 (5000 réplicas):** media 0,138, máximo 3, ninguna iguala o supera las 5 observadas. p ≈ 0,0002. La herramienta advierte que los parámetros se estiman de la misma secuencia, así que este control no es totalmente independiente.
- **Controles de contexto:** TTG aparece 11 veces, así que la composición rica en T explica bien los trinucleótidos sueltos. ACTTGTT aparece 5 veces, pero en las mismas copias desplazadas una posición. No es una evidencia independiente, sino el mismo arreglo.

**Objeciones que considero y su peso**

1. *Selección a posteriori.* Es la objeción más seria. No corregí por todos los heptámeros. Como la secuencia tiene unos 54 heptámeros posicionales, una corrección tipo Bonferroni da alrededor de 0,01, que sigue por debajo de 0,05. Aun así, no lo he medido directamente y debería hacerse.
2. *Baja complejidad.* Los controles de composición y Markov de orden 1 sí tienen en cuenta la riqueza en T. Un control de orden superior o uno que preserve la periodicidad sería más estricto.
3. *Espaciado en tándem.* Los controles prueban el conteo del motivo, no la regularidad de los espaciados (10, 10, 11, 10). Esa afirmación no está puesta a prueba. Tampoco he probado si el espaciado es más regular que el esperado.
4. *Tamaño de muestra.* Con 5000 réplicas, el p-valor mínimo que se puede reportar es ~0,0002, así que la cifra refleja "ninguna de 5000" y no una cota más fina.

**Veredicto**

El conteo de CTTGTTG resiste ambos controles por azar y la corrección aproximada por múltiples heptámeros no lo elimina. Lo que no está demostrado es la estructura en tándem como tal, ni que la selección del motivo no haya inflado el resultado. Es un hallazgo local y débil, y debe tratarse como provisional.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_007
**Explorer:** **No veo nada que justifique una investigación más profunda en seq_007.** Lo más llamativo es el heptámero **GTATTAG**, que aparece dos veces (posiciones 9-15 y 29-35), y una tirada **GGGGG** en 42-46. Ambos son esperables por azar en 50 nt: dos copias de un 7-mer no forman un tándem claro y la tirada de 5 G es común, como en seq_001 y seq_003. No he ejecutado controles de barajado, así que esta valoración es manual. Recomiendo **DESCARTAR** seq_007 con la nota "sin patrón inusual; GTATTAG en dos copias sin tándem y tirada GGGGG corta".

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia contiene solo A, C, G, T.
- **count_motif, GTATTAG:** 2 apariciones, en las posiciones 0-based 8 y 28 (1-based 9-15 y 29-35), como indica el EXPLORER.
- **count_motif, GGGGG:** 1 aparición, en la posición 0-based 41 (1-based 42-46).
- **shuffle_null, GTATTAG, composición (5000 barajados):** media nula 0.009, máximo nulo 1, p = 0.0002.
- **shuffle_null, GTATTAG, markov1 (5000 simulaciones):** media nula 0.034, p = 0.0006. La herramienta advierte que los parámetros se estimaron de la misma secuencia.
- **shuffle_null, GGGGG, composición (5000 barajados):** media nula 0.069, máximo nulo 4, p = 0.056.

**Falsificación**

1. **El EXPLORER se equivocó en el mecanismo.** Dijo que GTATTAG es "esperable por azar", pero con ambos controles el par de copias es raro para ese motivo concreto (p ≈ 0.0002 y 0.0006). Su conclusión no se sostiene por la razón que dio.
2. **Pero el motivo se eligió a posteriori.** Hay 4^7 = 16 384 heptámeros posibles y unos 946 pares de posiciones en 50 nt. Bajo azar uniforme, la probabilidad de que algún heptámero aparezca al menos dos veces es del orden de 5-6%. El control compara un motivo elegido por ser el más repetido, así que no corrige por esa búsqueda. Corregido por ello, la evidencia es marginal.
3. **La estructura es débil.** Son dos copias sin tándem, sin posición o función conocida. La subcadena GTAT aparece tres veces (posiciones 8, 20 y 28), lo que sugiere un fragmento corto con sesgo local más que un elemento definido.
4. **GGGGG no es significativo.** Con p = 0.056 no pasa el umbral de 0.05 y es una tirada corta y común. Su mención no aporta evidencia.

**Veredicto**

Hay una repetición estadísticamente inusual de GTATTAG, pero es un hallazgo post hoc, de dos copias, sin estructura adicional ni relevancia conocida. Tras considerar la búsqueda entre todos los heptámeros, no se distingue de forma robusta del azar. La recomendación de descarte se mantiene, aunque por otra razón que la dada por el EXPLORER: la señal es débil después de corregir por selección, no porque el par sea esperable.

DESCARTADO

**Estado final:** DESCARTADO

## seq_026
**Explorer:** **No veo nada que merezca investigación.** Solo hay motivos cortos y comunes: una tirada CCCC (pos. 14-17), una GGGG (36-39), y sitios GATC (8-11), CTAG (27-30) y AGCT (1-4), cada uno con una sola aparición. Ninguno forma una repetición en tándem ni un patrón repetido. Con 50 nt, un 4-mer concreto se espera unas 0,2 veces por azar, así que estas ocurrencias no distinguen nada. No he ejecutado controles de barajado, pero no hay un motivo destacado que justifique probarlo. Recomiendo **DESCARTAR** seq_026 con la nota: "sin patrón inusual; tiradas GGGG y CCCC cortas y sitios GATC/CTAG/AGCT comunes, sin repetición".

**Critic:** **Qué calculé**

1. **check_alphabet**: la secuencia contiene solo A, C, G y T. No hay caracteres inválidos.
2. **count_motif** para los motivos que cita el EXPLORER. Las posiciones son 0-based, así que coinciden con las 1-based que él reporta:
   - CCCC: 1 aparición (pos. 13)
   - GGGG: 1 aparición (pos. 35)
   - GATC: 1 aparición (pos. 7)
   - CTAG: 1 aparición (pos. 25)
   - AGCT: 1 aparición (pos. 0)
3. **shuffle_null** (composición, n = 1000) sobre GGGG, el motivo de mayor longitud que cita: observado = 1, media nula = 0,145, máximo nulo = 5, p = 0,12. Es decir, el 12 % de las secuencias barajadas iguala o supera lo observado. No es significativo.

**Evaluación del hallazgo**

La descripción del EXPLORER es correcta: no hay repeticiones en tándem ni motivos repetidos, y cada motivo aparece una sola vez. Mi control confirma que la única tirada que probé (GGGG) no es más frecuente de lo que da el azar con la misma composición. No encuentro ninguna señal que falsificar. Lo único que no puedo descartar es que haya un patrón de otro tipo (por ejemplo, de Markov de orden 1 o de motivos más largos), pero el EXPLORER no propuso ninguno y no hay indicios en la secuencia que lo sugieran.

Que la descripción sea correcta no basta para SOBREVIVE, pero tampoco hay un patrón que resista el control. El hallazgo es ausencia de patrón, y ese es precisamente el caso de DESCARTADO.

DESCARTADO

**Estado final:** DESCARTADO

## seq_025
**Explorer:** **No veo nada que justifique investigar seq_025.** La secuencia tiene 50 nt y solo contiene motivos cortos y frecuentes: GATC (una vez), CGCG (dos veces, solapadas con GCGC) y GTAAG (una vez). No hay tiradas largas, repeticiones en tándem ni palíndromos extensos.

Esta valoración es manual, porque no ejecuté controles de barajado. Con motivos tan cortos y poco repetidos, no veo qué contrastar. Recomiendo **DESCARTAR** seq_025 con la nota "sin patrón inusual; motivos cortos comunes (GATC, CGCG/GCGC) sin repetición".

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo tiene A, C, G y T.
- **count_motif:** GATC aparece 1 vez (pos. 9), CGCG 2 veces (pos. 21 y 43) y GTAAG 1 vez (pos. 32). Los conteos coinciden con los del EXPLORER. Las dos apariciones de CGCG no se solapan entre sí; solo se solapan con GCGC, que es un motivo distinto.
- **shuffle_null, composición (CGCG, n=5000):** observado 2, media nula 0,245, máximo nulo 4, p = 0,029. Es la única señal que sale algo por debajo de 0,05.
- **shuffle_null, markov1 (GATC, n=5000):** observado 1, media nula 0,603, p = 0,46. Sin señal. La herramienta advierte que los parámetros se estiman de la propia secuencia.

**Por qué el hallazgo no sobrevive**

1. **Ruido de búsqueda múltiple.** Un 4-mero tiene 256 variantes posibles y una secuencia de 50 nt tiene decenas de posiciones. Con tantos motivos posibles, uno con p≈0,03 aparece por azar con frecuencia. No corregí por comparaciones múltiples, pero con cientos de motivos el p=0,029 no sería significativo.
2. **Señal débil y post hoc.** CGCG se eligió por ser el motivo más repetido, así que su p está inflado por la selección. Además, con 2 apariciones, el resultado depende de muy pocos eventos.
3. **El control más realista no lo respalda.** Con el modelo de Markov de orden 1, que conserva dinucleótidos y es más exigente que barajar, GATC no se distingue del azar. No ejecuté ese control sobre CGCG; no lo hice porque el motivo ya tenía señal débil en la prueba de composición y no quise sobreinterpretarlo, pero es el siguiente control que pediría antes de cualquier conclusión.
4. **Pobre en contenido informativo.** Son 50 nt. Motivos de 4 a 5 letras aparecen por azar en secuencias de este largo sin nada especial.

**Sobre la nota del EXPLORER**

Su conclusión de que no hay nada que investigar es razonable, aunque no la sostuvo con controles. El dato de CGCG con p=0,029 sí merece una mención en la nota, pero no justifica investigar la secuencia. Su descripción de "solapadas con GCGC" es imprecisa: CGCG no se solapa consigo mismo, sino con GCGC.

**Veredicto:** el patrón no resiste la falsificación. Es ruido de búsqueda múltiple y una señal débil que desaparece con el control más exigente.

DESCARTADO

**Estado final:** DESCARTADO

## seq_031
**Explorer:** **No veo nada que merezca investigación en seq_031.** La secuencia tiene 50 nt y no contiene repeticiones en tándem ni motivos repetidos de forma notable. Solo hay motivos cortos y frecuentes: la tirada TTTT (posiciones 44-47), el palíndromo CGCG en 8-11 y GTCGC/GCGG, que aparecen una vez cada uno. Esta valoración es manual, porque no he ejecutado controles de barajado, pero no hay ningún motivo que destaque lo suficiente para justificarlos. Recomiendo **DESCARTAR** seq_031 con la nota "sin patrón inusual; tirada TTTT corta y motivos cortos comunes, sin repetición".

**Critic:** **Qué calculé**

1. **check_alphabet**: la secuencia es válida, solo tiene A, C, G y T.
2. **count_motif**: TTTT aparece 1 vez (base 0, posición 43, o sea 44-47 en base 1). CGCG aparece 1 vez (posición 7, o 8-11 en base 1). GCGG y GCAGG aparecen 1 vez cada uno. Las posiciones coinciden con las que describe el EXPLORER.
3. **shuffle_null** (modelo de Markov de orden 1, 5000 simulaciones, longitud 50):
   - **TTTT**: observado 1, media nula 0,18, máximo nulo 6, p = 0,126. Lo igualan o superan 628 de 5000 secuencias nulas.
   - **CGCG**: observado 1, media nula 0,52, máximo nulo 6, p = 0,380. Lo igualan o superan 1898 de 5000.

**Falsificación**

- Ningún motivo aparece más de una vez, así que no hay repetición que sostener.
- Los dos motivos que se podrían considerar patrón tienen p > 0,1. Con una secuencia de 50 nt, un 4-mer único es lo que se espera por azar. La herramienta advierte que los parámetros del Markov se estiman de la misma secuencia, lo que hace el control algo permisivo. Aun así, el resultado no sugiere nada, y una estimación más conservadora no cambiaría la conclusión.
- La descripción del EXPLORER es correcta, pero su valoración fue manual. Ahora el control confirma que lo que vio es consistente con el azar.

No encuentro ningún patrón que resista la falsificación. Tampoco hay un patrón débil que valga la pena seguir. Recomiendo descartar seq_031 con la nota: "sin repetición; TTTT (p≈0,13) y CGCG (p≈0,38) no se distinguen del azar con control de Markov de orden 1".

DESCARTADO

**Estado final:** DESCARTADO

## seq_029
**Explorer:** Hay un patrón menor: el heptámero **GTATGTC** aparece dos veces (posiciones 10-16 y 30-36), separado por 20 nt, sin formar tándem. Además, TATG se repite cuatro veces y GCTG dos. Esta observación es manual, sin barajados, y dos copias de un 7-mer en 50 nt no bastan para distinguirlas del azar, sobre todo tras la búsqueda entre todos los heptámeros posibles. Es el mismo caso que seq_007 (GTATTAG en dos copias), que se descartó. Recomiendo **DESCARTAR** seq_029 con la nota "sin patrón robusto; GTATGTC en dos copias no tandem, no sobrevive a corrección por multiplicidad".

**Critic:** **Qué calculé**

- **Alfabeto:** válido, solo A, C, G, T.
- **GTATGTC:** 2 copias, en posiciones 1-based 10-16 y 30-36. Coincide con el EXPLORER.
- **TATG:** 2 copias (posiciones 11-14 y 31-34), no 4 como dijo el EXPLORER.
- **GCTG:** leyendo la secuencia encuentro una sola copia (G27-G30), no dos. No lo verifiqué con herramienta, pero es una lectura directa.
- **Control por azar sobre GTATGTC:** con barajado de composición y con Markov de orden 1 (5000 secuencias nulas cada uno), ninguna secuencia nula tuvo 2 o más copias. p = 0.0002 en ambos casos. Nota: el modelo Markov se ajustó a la misma secuencia, así que esa cifra es algo optimista.

**Por qué el hallazgo no sobrevive**

1. **Multiplicidad.** El p = 0.0002 es válido para un motivo elegido de antemano. El EXPLORER buscó entre todos los heptámeros posibles (4^7 = 16 384). Con 50 nt, la probabilidad de que un 7-mer dado aparezca dos o más veces al azar es ~1 %, lo que da unos 0.5 heptámeros con dos copias esperados solo por azar en toda la búsqueda. Encontrar uno no es sorprendente. Con corrección por 16 384 pruebas, el p-valor queda muy por encima de cualquier umbral.
2. **Tamaño de la muestra.** Dos copias de un 7-mer en 50 nt es poca evidencia por sí sola. La separación de 20 nt y la falta de tándem no le dan un rasgo adicional que lo distinga.
3. **Error en la descripción.** Los conteos de TATG (4 en vez de 2) y de GCTG (2 en vez de 1) son incorrectos. Aunque el EXPLORER describió bien el heptámero, sus cifras secundarias no son fiables, lo que resta credibilidad a la observación en conjunto.
4. **Coherencia con seq_007.** Es el mismo tipo de caso (dos copias de un 7-mer), ya descartado.

El control por azar sobre un motivo fijado de antemano es significativo, pero el hallazgo real es una búsqueda post hoc entre miles de heptámeros, y ahí no resiste la corrección por multiplicidad. Recomiendo descartar seq_029 con la nota: "GTATGTC en dos copias no tándem; no sobrevive a corrección por multiplicidad sobre 4^7 heptámeros. Conteos de TATG (2, no 4) y GCTG (1, no 2) del explorador incorrectos."

DESCARTADO

**Estado final:** DESCARTADO

## seq_032
**Explorer:** **No hay nada que justifique una investigación más profunda en seq_032.** Solo veo motivos cortos y comunes: GCTG en dos copias (posiciones 4-7 y 41-44), una tirada GGG (2-4), un palíndromo ACGT (16-19) y un TATG aislado (34-37). No hay repetición en tándem ni agrupación de un motivo.

Con 50 nt, un tetrámero concreto aparece en torno a 0,18 veces por azar, y entre los 256 posibles se espera que varios aparezcan dos veces sin ningún significado. La inspección es manual, sin barajados. Recomiendo **DESCARTAR** seq_032 con la nota "sin patrón inusual; GCTG en dos copias no tándem y motivos cortos comunes".

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif (GCTG):** aparece 2 veces, en las posiciones 4-7 y 41-44 (1-based), tal como dijo el EXPLORER.
- **shuffle_null, composición (5000 barajados):** media nula 0,155; 39 secuencias igualan o superan las 2 observadas; p = 0,008.
- **shuffle_null, Markov orden 1 (5000 simulaciones):** media nula 0,314; 193 igualan o superan lo observado; p = 0,039. La herramienta advierte que los parámetros se estiman de la misma secuencia, lo que hace este control menos fiable.

**Intento de falsificación**

1. **Selección a posteriori.** GCTG se eligió entre 256 tetrámeros después de mirar la secuencia. Con esa cantidad de candidatos, es esperable que alguno dé p < 0,05 por azar. El p-valor no corrige por esta búsqueda múltiple.
2. **Significancia marginal.** Con el null de Markov, p = 0,039 está en el límite. Solo el barajado por composición da p < 0,01, y ese null ignora la estructura de dinucleótidos, así que es un control débil.
3. **Magnitud del patrón.** Dos copias de un tetrámero en 50 nt es un número muy pequeño de eventos. No hay tándem, ni agrupación, ni una función conocida para GCTG que justifique el hallazgo.
4. **Otros motivos.** GGG, ACGT y TATG son frecuentes en cualquier secuencia corta. No los trato como señal.

El EXPLORER describió bien lo que vio, pero su razonamiento no es del todo correcto: lo que hace débil el hallazgo no es que 0,18 sea la expectativa, sino que el patrón es pequeño, se eligió a posteriori y su significancia depende del null usado. Lo que queda es coincidencia o ruido con una señal apenas insinuada, no un patrón que resista la falsificación.

**Veredicto:** la recomendación de descartar es correcta.

DESCARTADO

**Estado final:** DESCARTADO

## seq_008
**Explorer:** **Sí, hay algo que merece revisión.** El heptámero **AATGCGT** aparece 6 veces (posiciones 6, 18, 29, 40, 52 y 64, base 1), con espaciados de 11-12 nt, formando un arreglo en tándem casi regular. Con 76 nt, la expectativa por azar de un heptámero concreto es de unas 0,004 copias, así que seis copias son muy improbables aun corrigiendo por los 16 384 heptámeros posibles.

Esta observación es manual; no he ejecutado controles de barajado. Antes de considerarlo un hallazgo habría que comprobar si el patrón es un artefacto de construcción de la secuencia, ya que las unidades son casi idénticas, y confirmarlo con barajados de composición y de Markov de orden 1.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida, solo tiene A, C, G, T.
- **count_motif**: AATGCGT aparece 6 veces. Las posiciones devueltas son base 0 (5, 17, 28, 39, 51, 63), que equivalen a 6, 18, 29, 40, 52, 64 en base 1, tal como dice el EXPLORER. Los espaciados entre inicios son 12, 11, 11, 12, 12 nt.
- **shuffle_null, composición** (5000 barajados): observado 6, media nula 0,004, máximo nulo 1, ninguna igualó ni superó lo observado. p ≈ 0,0002.
- **shuffle_null, Markov de orden 1** (5000 simulaciones): observado 6, media nula 0,099, máximo nulo 3, ninguna igualó ni superó lo observado. p ≈ 0,0002. La herramienta advierte que los parámetros se estiman de la misma secuencia.

**Intentos de falsificación**

1. *Coincidencia por composición o por dinucleótidos*: descartada por ambos nulos. Ningún barajado ni simulación de Markov de orden 1 produce ni una fracción de las 6 copias. Mi control de Markov usa parámetros de la propia secuencia, así que no es una prueba independiente, pero el resultado es tan extremo que esa limitación no cambia la conclusión.
2. *Búsqueda entre muchos motivos*: el EXPLORER eligió el heptámero a posteriori entre 16 384 posibles. Aun con la corrección, la media nula de Markov (0,099) da una probabilidad por motivo del orden de 10⁻⁹ para ≥6 copias, y multiplicada por 16 384 sigue siendo muy pequeña. Este punto no lo mata.
3. *Artefacto de construcción*: esta es la objeción más fuerte y los nulos no la resuelven. La secuencia es casi una repetición en tándem de una unidad con separadores variables (…AATGCGT CTA… / …AATGCGT TGA… / …AATGCGT GAC… / …AATGCGT GCT…). Eso es exactamente lo que produce un generador de secuencias o un diseño intencional. Pero "no es azar" y "es un artefacto" no se excluyen entre sí, y un barajado no puede distinguirlos. Si la secuencia es sintética o diseñada, el patrón es real en el sentido estadístico, pero no indica una propiedad biológica de la secuencia.
4. *Patrón demasiado débil*: no aplica. El efecto es grande (6 frente a una media nula de 0,004–0,099).

**Conclusión**

El patrón de repetición en tándem de AATGCGT resiste los controles por composición y por Markov de orden 1, y la búsqueda entre heptámeros no lo elimina. La única objeción que queda es que la estructura podría venir de cómo se construyó la secuencia, y eso no lo puede responder ningún control por azar. Si la pregunta es si el arreglo se debe al azar, la respuesta es que no. Si la pregunta es si tiene significado biológico, no hay evidencia aquí.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_017
**Explorer:** **No veo nada que justifique investigarla.** La secuencia tiene 50 nt y contiene motivos cortos y comunes: la tirada GGGGG (posiciones 26-30), y los palíndromos GTAC (8-11), TCGA (21-24) y CTAG (44-47). No encuentro repeticiones en tándem ni un motivo repetido de forma notable. Mi valoración es manual, sin controles de barajado, pero la tirada GGGGG es del mismo tipo que las ya descartadas en seq_001, seq_003 y seq_007, así que recomiendo **DESCARTAR** seq_017.

**Critic:** **Qué calculé**

1. **check_alphabet:** la secuencia es válida, solo tiene A, C, G y T.
2. **count_motif:** GGGGG aparece 1 vez (posición 26, 1-based). GTAC aparece 1 vez (pos. 8), TCGA 1 vez (pos. 21) y CTAG 1 vez (pos. 44). Las posiciones coinciden con las del EXPLORER.
3. **shuffle_null sobre GGGGG**, 5000 réplicas:
   - Composición: 491 de 5000 igualan o superan lo observado, p = 0,098. El máximo en el nulo fue 7.
   - Markov de orden 1: 747 de 5000, p = 0,15. La herramienta advierte que los parámetros se estiman de la misma secuencia, lo que hace este nulo menos fiable.

**Por qué no sobrevive**

- La tirada GGGGG no es significativa con ninguno de los dos nulos. Con p ≈ 0,1–0,15, una tirada así aparece por azar con frecuencia en una secuencia de 50 nt.
- GTAC, TCGA y CTAG aparecen una sola vez cada uno. Un 4-mero cualquiera se espera unas 0,2 veces en 50 nt, así que una aparición única no es notable. No les hice control de barajado porque no tiene sentido buscar significación en ocurrencias únicas de motivos tan comunes.
- No hay repeticiones en tándem ni motivo repetido.
- El argumento del EXPLORER de que GGGGG es "del mismo tipo que las ya descartadas" no es evidencia estadística. Solo compara con decisiones previas, no con un nulo.
- El EXPLORER describió bien lo que vio, pero lo que vio es consistente con composición aleatoria. Eso no basta para justificar investigar la secuencia.

Conclusión: no hay un patrón que resista la falsificación.

DESCARTADO

**Estado final:** DESCARTADO

## seq_005
**Explorer:** **No veo nada que justifique investigar seq_005.** La secuencia tiene 50 nt y GC ≈ 44% (22/50), sin tiradas largas, repeticiones en tándem ni palíndromos extensos.

Los únicos rasgos son motivos cortos y frecuentes: el trinucleótido CTG aparece 3 veces (posiciones 10-12, 18-20 y 45-47), hay una tirada AAAA (34-37) y sitios TTAA (44-47) y CATG (~27-30), sin relación entre sí. Esta valoración es manual, sin controles de barajado. Recomiendo **DESCARTAR** seq_005 con la nota "sin patrón inusual; CTG recurrente, tirada AAAA corta y motivos cortos comunes, sin repetición en tándem".

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida, solo contiene A, C, G y T.
- **count_motif, CTG**: 3 apariciones (posiciones 0-based 9, 17 y 45, es decir 10-12, 18-20 y 46-48 en base 1). Coincide con el EXPLORER, salvo que la tercera aparición empieza en 46, no en 45.
- **count_motif, AAAA**: 1 aparición (posición 34). Una tirada de 4 en 50 nt no es notable.
- **shuffle_null, composición (n=5000)**: el CTG observado (3) tiene media nula 0,55 y p = 0,009.
- **shuffle_null, Markov de orden 1 (n=5000)**: media nula 1,53 y p = 0,19.

**Por qué el hallazgo no sobrevive**

1. **El resultado depende del modelo nulo.** Con el barajado por composición, CTG parece enriquecido (p = 0,009). Pero ese barajado destruye la estructura de dinucleótidos. Con el modelo de Markov de orden 1, que conserva las frecuencias de pares como CT y TG, el exceso desaparece (p = 0,19). Lo más probable es que CTG sea una consecuencia de la composición de pares de la secuencia, no un motivo con significado.
2. **Comparaciones múltiples.** Hay 64 trinucleótidos posibles y se eligió CTG a posteriori por ser el más repetido. Con corrección de Bonferroni, p = 0,009 pasa a unos 0,58.
3. **Tamaño de muestra.** En 50 nt, el número esperado de cualquier trinucleótido concreto es de alrededor de 0,5. Tres apariciones son muy plausibles por azar.
4. **Los demás rasgos son ruido.** AAAA aparece una sola vez, y TTAA y CATG son motivos cortos comunes sin relación entre sí, como señala el EXPLORER.

El EXPLORER describió bien lo que vio, pero su valoración era manual y sin controles. Los controles confirman su conclusión: no hay patrón que el azar no explique.

DESCARTADO

**Estado final:** DESCARTADO

## seq_037
**Explorer:** **No veo nada que justifique una investigación más profunda en seq_037.** La secuencia tiene 50 nt y GC ≈ 48% (24/50), sin tiradas largas ni palíndromos extensos. El único rasgo repetido es **AGAAG**, en dos copias (posiciones 12-16 y 32-36), separadas por 19 nt y sin formar tándem. Con 1024 pentámeros posibles, un par de copias de algún motivo en 50 nt es lo esperable, así que no lo considero un patrón. Esta valoración es manual, sin controles de barajado. Recomiendo **DESCARTAR** seq_037 con la nota: "sin patrón inusual; AGAAG en dos copias no tándem, esperable por azar".

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia contiene solo A, C, G y T.
- **count_motif** (AGAAG): aparece 2 veces, en las posiciones 11 y 31 con índice base 0. Coincide con las posiciones 12-16 y 32-36 que dio el EXPLORER (base 1).
- **shuffle_null, composición** (5000 barajados): 2 observaciones frente a una media nula de 0,167. Hay 59 secuencias con ≥2 copias, p = 0,012.
- **shuffle_null, Markov orden 1** (5000 simulaciones): media nula de 0,241. Hay 134 secuencias con ≥2 copias, p = 0,027. La herramienta advierte que los parámetros se estiman de la misma secuencia.

**Por qué no sobrevive a la falsificación**

1. **Selección a posteriori.** AGAAG se eligió porque era el pentámero repetido de la secuencia. El p-valor de 0,012 o 0,027 supone un motivo fijado de antemano. Al elegir el mejor de 1024 pentámeros posibles, la comparación correcta es contra el máximo entre todos ellos. Con una corrección de Bonferroni por 1024, el p-valor pasa a ser mayor que 1.
2. **Efecto muy pequeño.** Lo observado son 2 copias en 50 nt. Un par de copias de algún pentámero es lo esperable por azar, como señala el EXPLORER. No hay evidencia de cola larga ni de sobrerrepresentación fuerte.
3. **Control Markov poco fiable.** Con 50 nt, el modelo de orden 1 se ajusta con muy pocos datos y la advertencia de la herramienta reduce su peso como prueba independiente.
4. **Sin función ni contexto.** No hay un motivo biológico conocido que apoye AGAAG, ni otra evidencia independiente (estructura, conservación, sitios de unión) que lo respalde.

El EXPLORER describió bien los datos y su recomendación es correcta, aunque su razón manual ("esperable por azar") no tiene el respaldo estadístico de la comparación. Ese respaldo ahora existe: el hallazgo no supera el umbral del azar tras corregir por multiplicidad.

DESCARTADO

**Estado final:** DESCARTADO

## seq_009
**Explorer:** **No veo nada que justifique investigarla.** La secuencia tiene 50 nt y un contenido GC de ~58% (29/50), sin tiradas largas ni repeticiones en tándem. El único motivo repetido es **CTAA**, en dos copias (posiciones 11-14 y 28-31), y el trinucleótido **CCC** aparece varias veces, pero ambos son esperables por azar en 50 nt. No he ejecutado controles de barajado, así que esta valoración es manual. Recomiendo **DESCARTAR** seq_009 con la nota "sin patrón inusual; CTAA en dos copias sin tándem y tramos de C cortos y comunes".

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida, solo contiene A, C, G y T.
- **count_motif, CTAA**: 2 apariciones, en las posiciones 0-based 10 y 27 (1-based 11-14 y 28-31). Coincide con el EXPLORER. Las dos copias están separadas por 17 nt, así que no forman tándem.
- **count_motif, CCC**: 2 apariciones, en 31 y 37 (0-based). El EXPLORER dijo "varias veces", pero son solo dos.
- **shuffle_null, barajado por composición (5000 réplicas)**: observado = 2, media nula = 0.16, p = 0.0076. Aquí CTAA sale algo raro.
- **shuffle_null, Markov de orden 1 (5000 réplicas)**: observado = 2, media nula = 0.54, máximo nulo = 4, p = 0.093. La herramienta advierte que los parámetros se estiman de la misma secuencia, lo que hace este control más conservador, pero aun así no es significativo.

**Por qué no sobrevive**

1. El barajado por composición ignora la dependencia entre vecinos. Con el modelo de Markov de orden 1, que es el control más realista para ADN, el resultado no llega a 0.05 (p = 0.093).
2. El motivo es corto y la secuencia también. Dos copias de un tetrámero en 50 nt se esperan con frecuencia, y el resultado no sobrevive a la corrección por múltiples motivos: se podrían haber probado 256 tetrámeros o más, y uno con p ≈ 0.01 aparece por azar.
3. El EXPLORER describió mal un detalle (CCC no aparece "varias veces", sino dos). Eso no cambia la conclusión, pero reduce la fiabilidad de su lectura.
4. No hay tándem, sesgo fuerte de composición ni otra estructura que apoye un patrón.

La única señal, CTAA en dos copias, es débil y depende del control elegido. Con el control más exigente no se distingue del azar, así que no basta para investigar.

**Veredicto:** DESCARTADO

DESCARTADO

**Estado final:** DESCARTADO

