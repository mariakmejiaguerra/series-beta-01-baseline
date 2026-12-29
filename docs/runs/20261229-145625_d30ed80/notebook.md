## seq_024
**Explorer:** **Hallazgo:** no hay nada claramente inusual. La secuencia (50 pb) no muestra repeticiones en tándem significativas ni estructura inesperada.
**Patrones concretos:** una carrera de 5 G consecutivas (posiciones 18-22, GGGGG) y dos sitios de restricción comunes: CTGCAG (PstI, pos. 25-30) y GAGCTC (SacI, pos. 44-49).
**Interpretación:** los sitios de restricción son muy frecuentes en secuencias de clonación, así que probablemente son rasgos de diseño y no una anomalía biológica. Recomiendo descartar esta secuencia para investigación más profunda, salvo que el contexto de la campaña busque específicamente homopolímeros o sitios de restricción.

**Critic:** **Qué calculé**

- **Alfabeto:** la secuencia es válida (solo A, C, G, T).
- **Conteos:** cada motivo aparece una vez. GGGGG en la posición 18 (base 1), CTGCAG en la 25 y GAGCTC en la 43. El EXPLORER dio 44-49 para GAGCTC, pero según mi conteo el sitio empieza en 43, así que tiene un error de posición de una base.
- **Control por azar (5000 secuencias nulas por modo):**

| Motivo | Modo | p-valor |
|---|---|---|
| GGGGG | barajado por composición | 0.073 |
| GGGGG | Markov de orden 1 | 0.178 |
| CTGCAG | barajado por composición | 0.015 |
| GAGCTC | barajado por composición | 0.014 |

**Falsificación**

1. **La carrera de G no es significativa.** Con ambos modelos nulos, cinco G seguidas aparecen al azar en una fracción no despreciable de las secuencias (p = 0.07 y 0.18). Además, la herramienta advierte que el modelo de Markov se ajustó con la misma secuencia, lo que vuelve ese resultado todavía menos fiable. No hay evidencia de homopolímero inusual.
2. **Los sitios de restricción sí superan el barajado, pero el hallazgo es débil.** Un hexámero concreto tiene una probabilidad esperada de aparecer en 50 pb de unas 0.01, así que encontrar uno no sorprende demasiado. El EXPLORER no los encontró al azar sino que los eligió entre muchas enzimas conocidas; con esa selección a posteriori, un p de 0.015 debe corregirse por comparaciones múltiples y no alcanza para afirmar algo.
3. **Interpretación:** el propio EXPLORER dice que estos sitios probablemente son rasgos de diseño de clonación. Eso no es una anomalía biológica. Si el contexto es de diseño, la presencia de sitios de restricción es lo esperado y no aporta un patrón que deba explicarse.
4. **Ausencia de otros hallazgos:** no hay repeticiones en tándem ni estructura inesperada, como el propio EXPLORER reconoce.

**Veredicto:** ninguno de los patrones resiste la falsificación como señal con significado. La carrera de G no supera el azar y los sitios de restricción son coincidencias esperables que el EXPLORER eligió a posteriori y que, según él mismo, son rasgos de diseño.

DESCARTADO

**Estado final:** DESCARTADO

## seq_003
**Explorer:** Hay un patrón menor: el motivo **CGAGAAC** aparece dos veces (posiciones 31-37 y 42-48), separado por 11 pb, formando una repetición imperfecta corta. Con solo 50 pb y motivos de 7 pb, es algo que cabe esperar por azar, así que no lo consideraría una señal fuerte. No veo homopolímeros largos, sitios de restricción llamativos ni estructura inusual. Mi recomendación es descartarla, salvo que la campaña busque específicamente repeticiones cortas imperfectas.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia solo contiene A, C, G y T.
- **count_motif:** CGAGAAC aparece 2 veces, en las posiciones 31 y 42 (base 1). Coincide con el EXPLORER.
- **shuffle_null, composición (5000 barajados):** ninguna secuencia barajada alcanza 2 apariciones en el caso más alto (máximo 1). p = 0.0002.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** 3 de 5000 igualan o superan lo observado. p = 0.0008. La herramienta advierte que los parámetros se estiman de la misma secuencia, lo que limita un poco la prueba.

**Falsificación**

1. **La afirmación "cabe esperar por azar" no se sostiene para este motivo concreto.** Ambos nulos dan p < 0.001. Por eso no puedo respaldar esa parte del argumento del EXPLORER.
2. **Efecto de búsqueda múltiple.** El motivo se eligió después de mirar la secuencia. Hay 4^7 = 16 384 heptámeros posibles y unas 44 ventanas en 50 pb. Con ese número de comparaciones, que algún heptámero se repita al menos una vez por azar tiene una probabilidad aproximada de 5% (cálculo de cabeza: 946 pares de ventanas / 16 384 posibles heptámeros ≈ 0.06). Los nulos no corrigen por esto, así que el p bajo sobrestima la evidencia para "el patrón más repetido".
3. **Escala y tamaño del efecto.** Son dos copias de 7 pb en 50 pb, con variación entre ellas. La secuencia contiene además variantes cercanas (CGAGACG en la posición 37), lo que sugiere una repetición degenerada más que un motivo definido. Esto favorece la lectura de "repetición corta imperfecta", que es exactamente la categoría que el EXPLORER ya señala como débil.
4. **Lo que sí resiste:** no encontré error de interpretación en las posiciones ni en el alfabeto, y la repetición es estadísticamente inusual frente a una composición barajada. Por eso el hallazgo no es ruido puro.

**Veredicto:** la repetición es real como hecho estadístico frente a un nulo simple, pero no sobrevive a la corrección por haber buscado entre miles de motivos en una secuencia de 50 pb, y su tamaño es pequeño. No hay un patrón que distinga claramente de lo que produce el azar al buscar en esta longitud. Coincido con la recomendación del EXPLORER de descartarla, aunque por una razón distinta: no porque el p-valor sea alto, sino por el efecto de búsqueda múltiple y la escala.

DESCARTADO

**Estado final:** DESCARTADO

## seq_012
**Explorer:** Sí, hay algo que vale la pena investigar. La secuencia contiene un arreglo en tándem degenerado: el motivo **GTCGGA** aparece 6 veces (posiciones 7, 18, 29, 41, 51 y 62), con un período de unos 11 pb entre copias. Esto es mucho más fuerte que la repetición de 2 copias de seq_003, porque la probabilidad esperada de un hexámero dado en 73 pb es de ~0.02, así que 6 apariciones es muy improbable por azar, incluso considerando la búsqueda entre los 4096 hexámeros posibles. La unidad no es perfecta (varía entre copias, p. ej. "GTCGGAAG" vs "GTCGGAAC"), así que lo recomendaría para una comprobación con barajado y para confirmar el período con un análisis de autocorrelación.

**Critic:** **Qué calculé**

- **Alfabeto:** la secuencia es válida (solo A, C, G, T).
- **Conteo de GTCGGA:** 6 apariciones en posiciones 0-based 6, 17, 28, 40, 50, 61. Coinciden con las del EXPLORER (1-based 7, 18, 29, 41, 51, 62). Los espaciados son 11, 11, 12, 10 y 11 pb, así que el período de ~11 pb es correcto.
- **Control por composición (barajado, n=5000):** media nula 0.025, máximo nulo 1, p = 0.0002.
- **Control Markov de orden 1 (n=5000):** media nula 0.195, máximo nulo 3, p = 0.0002. La herramienta advierte que los parámetros se estiman de la misma secuencia, pero este es el control más exigente de los dos.

**Intentos de falsificación**

1. **Selección post hoc.** El EXPLORER eligió GTCGGA entre 4096 hexámeros. Mis nulos prueban solo ese motivo, no el máximo sobre todos los hexámeros. Una estimación de Poisson con la tasa del nulo Markov (λ≈0.195) da P(≥6) ≈ 8×10⁻⁸ por hexámero, y multiplicado por 4096 quedan unos 3×10⁻⁴. Es una estimación gruesa, pero sigue siendo pequeña. No pude correr la prueba de máximo sobre todos los hexámeros con mis herramientas, así que esto es un límite de la evidencia.
2. **No son copias independientes.** Las 6 apariciones pertenecen a una misma familia de subsecuencias casi repetidas, con variantes como GTCGGAAG y GTCGGAAC. Esto hace que el conteo sea menos informativo que 6 eventos independientes. Además, el hexámero GTTGTC aparece 4 veces (contado a mano en posiciones 3, 25, 47, 58), lo que muestra que la secuencia tiene estructura local repetitiva en general y no solo un motivo aislado.
3. **Longitud corta.** Son solo 73 pb y el período se estima con 5 espaciados. La estimación del período es sólida, pero el margen es limitado.
4. **Afirmación no verificada.** El EXPLORER dice que el hallazgo es "mucho más fuerte" que lo de seq_003. No tengo datos de seq_003 y no puedo verificarlo.

**Veredicto**

El patrón no se explica por el azar en los dos nulos que probé: barajado y Markov de orden 1 dan p = 0.0002 para GTCGGA. La corrección por selección entre 4096 hexámeros, aunque no se calculó directamente, sigue dejando una probabilidad muy baja. Por eso el hallazgo sobrevive a mis intentos de falsificación. Hay que reportarlo con sus límites: el motivo fue elegido después de mirar los datos, las copias no son independientes y la secuencia es corta. Lo siguiente sería correr la prueba de máximo sobre todos los hexámeros y comprobar el período con autocorrelación, como sugirió el EXPLORER.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_002
**Explorer:** No veo nada claramente inusual en seq_002. La secuencia tiene 50 pb, solo A, C, G y T, y no contiene repeticiones en tándem ni estructura evidente. El patrón más llamativo es una carrera de 5 T consecutivas (posiciones 13-17), que es del mismo orden que la carrera de G de seq_024, y que esperaría por azar en secuencias de este tamaño. Los únicos otros motivos repetidos son TCCAA, que aparece dos veces (posiciones 3-7 y 39-43) y no es significativo sin una prueba de barajado. Recomiendo descartarla, salvo que la campaña busque homopolímeros o repeticiones cortas.

**Critic:** **Qué calculé**

- **Alfabeto:** la secuencia es válida, solo tiene A, C, G y T.
- **TTTTT:** aparece 1 vez, en la posición 0-based 12 (posiciones 13-17 en base 1). El control por barajado (composición, 5000 nulas) da p = 0.139. Una carrera de 5 T en 50 pb no se distingue del azar.
- **TCCAA:** aparece 2 veces, en las posiciones 0-based 2 y 38 (3-7 y 39-43 en base 1). Con barajado de composición, p = 0.0036 (17 de 5000 nulas igualan o superan lo observado). Con Markov de orden 1, p = 0.0096. La herramienta advierte que ese modelo se ajustó con la misma secuencia donde busco el motivo.
- No verifiqué la afirmación del EXPLORER sobre la carrera de G de seq_024, porque no tengo acceso a esa secuencia.

**Por qué no sobrevive**

1. **El p-valor de TCCAA es una selección post hoc.** El EXPLORER lo eligió por ser el repetido más llamativo entre los 5-mers posibles, que son 1024. Con 1024 pruebas implícitas, un p de 0.004 es lo esperable por azar varias veces. Un umbral de Bonferroni (0.05/1024 ≈ 5·10⁻⁵) no se cumple.
2. **La evidencia es muy pequeña.** Son solo dos copias de un 5-mer en 50 pb. El esperado bajo el modelo nulo es 0.08, así que el resultado depende de un conteo de 2 frente a 0.
3. **Los dos métodos nulos no coinciden del todo.** Markov de orden 1 da p ≈ 0.01, con el aviso de que sus parámetros salen de la misma secuencia. Eso lo hace menos independiente.
4. **TTTTT no es significativo.** El propio EXPLORER lo presentaba como lo más llamativo, y el control lo descarta.
5. **No hay función ni contexto.** No hay anotación que convierta estas dos copias en un elemento con significado biológico.

El EXPLORER describió bien lo que vio, pero lo que vio es coincidencia esperable en una secuencia corta cuando se busca entre muchos motivos posibles.

DESCARTADO

**Estado final:** DESCARTADO

## seq_038
**Explorer:** Sí, merece una comprobación. El hexámero **CCGCGG** aparece 4 veces (posiciones 4, 15, 26 y 37), siempre con espaciado exacto de 11 pb, y el motivo GGTC sigue el mismo período. Es un arreglo degenerado en tándem de período ~11 pb, algo más llamativo que las repeticiones cortas de seq_003.

Hay que tener dos cautelas: CCGCGG es el sitio de restricción SacII, así que podría ser un rasgo de diseño como los de seq_024, y no he corrido controles por barajado ni Markov. Lo siguiente sería un barajado por composición y una prueba de máximo sobre todos los hexámeros, como en seq_012.

**Critic:** **Qué calculé**

- **Alfabeto:** la secuencia es válida (solo A, C, G, T).
- **CCGCGG:** 4 apariciones en 0-based posiciones 3, 14, 25, 36. Coinciden con las posiciones 4, 15, 26, 37 del EXPLORER (1-based). Espaciado de 11 pb, confirmado.
- **GGTC:** 4 apariciones en 7, 18, 29, 40. Está a +4 pb dentro de cada unidad de 11 pb, así que no es una señal independiente, es la misma repetición vista desde otro hexámero.
- **Control por composición (barajado, n=5000):** observado 4, media nula 0,069, máximo nulo 2, p = 0,0002.
- **Control Markov de orden 1 (n=5000):** observado 4, media nula 0,139, máximo nulo 3, p = 0,0002. La herramienta advierte que los parámetros se estimaron de la misma secuencia, lo que hace este control menos independiente.

**Por qué el hallazgo no sobrevive a la falsificación**

1. **Sesgo de selección.** CCGCGG se eligió después de mirar todos los hexámeros, por ser el más repetido. El p = 0,0002 es válido solo para un hexámero predefinido. Con 4096 hexámeros posibles, la corrección básica (≈4096 × 0,0002 ≈ 0,8) deja el resultado sin significancia. El control que corresponde es el de máximo sobre todos los hexámeros, que no corrí y que el propio EXPLORER señala como pendiente.
2. **Explicación de diseño.** CCGCGG es el sitio de restricción SacII. En una secuencia corta, que contiene varios sitios SacII, es plausible un rasgo de construcción y no un patrón biológico. No puedo descartarlo con estos datos.
3. **Escala y calidad del arreglo.** Son 4 copias imperfectas (las unidades difieren en la parte 3' y en la posición de los nucleótidos intermedios) dentro de 51 pb. Es un arreglo corto. El período de 11 pb es exacto solo en las posiciones de inicio de CCGCGG, y eso no basta para afirmar una periodicidad degenerada con significado.
4. **Control Markov no independiente.** Su p-value está calculado con parámetros tomados de la misma secuencia, así que no es una prueba limpia.

**Qué cambiaría el veredicto:** un control de máximo sobre todos los hexámeros que mostrara que CCGCGG sigue siendo extremo tras corregir por multiplicidad, y una comparación con otras secuencias del mismo diseño para descartar que el sitio SacII sea un artefacto de construcción.

El EXPLORER describió bien lo que vio, pero lo visto no supera el azar después de corregir por la selección del hexámero, y el origen de diseño sigue sin descartarse.

DESCARTADO

**Estado final:** DESCARTADO

## seq_033
**Explorer:** Hay un patrón menor: una zona rica en T con una carrera de 5 T (posiciones 42-46) y un motivo **TATGT** que aparece dos veces (posiciones 38-42 y 46-50), separadas por solo 4 pb. No veo ningún arreglo en tándem claro ni sitios de restricción llamativos. Por la experiencia de la campaña (una carrera de 5 T en seq_002 no superó el azar), esto parece coincidencia, así que recomiendo descartarla salvo que se busquen homopolímeros o repeticiones cortas. No he corrido controles estadísticos sobre esta secuencia, así que esta valoración se basa solo en la inspección.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida (solo A, C, G, T).
- **count_motif TATGT:** 2 apariciones. Las posiciones devueltas son 0-based (37 y 45), es decir, 38-42 y 46-50 en 1-based, como dijo el EXPLORER. Entre ambas hay 3 nt (43-45), no 4.
- **count_motif TTTTT:** 1 aparición, en la carrera T42-T46. El EXPLORER la ubicó bien.
- **shuffle_null TATGT, composición (5000 barajadas):** p = 0.012.
- **shuffle_null TATGT, Markov de orden 1 (5000):** p = 0.011. El propio control advierte que los parámetros salen de la misma secuencia.
- **shuffle_null TTTTT, Markov de orden 1 (5000):** p = 0.30. Una carrera de 5 T aparece en el 30 % de las secuencias nulas, así que no es especial.

**Por qué el hallazgo no sobrevive**

1. **La carrera de 5 T es azar.** Con el modelo de Markov, que ya tiene en cuenta la riqueza en T, no destaca (p = 0.30).
2. **TATGT tiene un p nominal cercano a 0.01, pero es un hallazgo a posteriori.** Hay 1024 pentámeros posibles. Si el EXPLORER eligió el que más llamaba la atención entre ellos, el p corregido por comparaciones múltiples supera 1 (0.012 × 1024 ≫ 1). Con una secuencia de 50 nt, el umbral 0.01 no basta.
3. **Son solo dos copias, sin estructura en tándem.** Dos copias de un pentámero, a 8 nt de distancia (inicio a inicio), en una zona rica en T, son fáciles de encontrar por casualidad.
4. **Los controles usan parámetros de la misma secuencia**, así que no son independientes del dato que se quiere probar.

El EXPLORER describió bien lo que vio, pero eso no basta. Tras los intentos de falsificación, no queda un patrón que el azar no explique.

DESCARTADO

**Estado final:** DESCARTADO

## seq_006
**Explorer:** Hay un patrón menor y poco concluyente: la secuencia contiene el 9-mero **CACGGTATC** dos veces, en las posiciones 11-19 y 24-32 (1-based), separadas por un espaciador de 4 pb (GCGT). Es una repetición directa cercana, pero solo con dos copias en 50 pb, así que no hay un arreglo en tándem claro. Por analogía con seq_003 y seq_038, no lo consideraría una señal fuerte sin un control por barajado. Recomiendo descartarla salvo que la campaña busque repeticiones cortas imperfectas.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida y solo contiene A, C, G, T.
- **count_motif:** CACGGTATC aparece exactamente 2 veces, en las posiciones 0-based 10 y 23, es decir 11-19 y 24-32 en 1-based. Coincide con lo que dijo el EXPLORER, y las dos copias no se solapan.
- **shuffle_null, composición (5000 barajados):** 0 secuencias igualan o superan las 2 copias (null_max = 1). p ≈ 0.0002, que es el límite de resolución con n = 5000.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** también 0 de 5000, p ≈ 0.0002. La herramienta advierte que los parámetros se estimaron de la misma secuencia, lo que es un punto a favor de la cautela, no un fallo del resultado.

**Intentos de falsificación**

1. *Look-elsewhere:* el motivo se eligió a posteriori entre muchos 9-meros posibles. Mi estimación grosera (no calculada con herramienta) es que hay unos 42 9-meros, unas 860 parejas, y una probabilidad de coincidencia de ~4⁻⁹ por pareja. Eso da unas 0.003 coincidencias esperadas por secuencia aleatoria del mismo largo. Corregido por selección, sigue por debajo de 0.05.
2. *Resolución del p-valor:* 0/5000 solo permite decir p < 0.001, no un valor exacto. Es suficiente aquí.
3. *Sesgo de composición o de Markov:* ambos controles dan el mismo resultado, así que la composición de bases no explica la repetición.
4. *Tamaño del efecto:* dos copias de 9 pb en 50 pb son pocas. Estadísticamente la repetición no es ruido, pero su relevancia biológica no está demostrada. Esto es una limitación de interpretación, no de azar.

**Conclusión**

El hallazgo no se explica por azar ni por composición, y sobrevive a la corrección por selección a posteriori. Lo que el EXPLORER describe como "débil" es real en términos de significancia, aunque poco concluyente en términos funcionales. Si la campaña busca repeticiones con valor biológico, conviene no sobrestimarla.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_010
**Explorer:** Sí, hay algo que vale la pena revisar: el hexámero **CTAAAG** aparece 6 veces (posiciones 5, 14, 24, 34, 44 y 53), con espaciados de 9-10 pb. Las copias 24-33 y 14-23 son idénticas (CTAAAGATAC), y las demás varían en la parte 3', así que parece un arreglo en tándem degenerado de período ~10 pb, similar en forma a seq_012.

No he calculado ningún control estadístico para esta secuencia. Dado que la composición es rica en A/T, el resultado debe probarse con un barajado y con una prueba de máximo sobre todos los hexámeros antes de considerarlo una señal.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia solo contiene A, C, G y T.
- **count_motif (CTAAAG):** 6 apariciones, en posiciones 0-based 4, 13, 23, 32, 43 y 52. Con mi indexado, las posiciones de inicio difieren en 1 de las que dio el EXPLORER (la de la tercera copia es 32 en vez de 33 en base 1). Los espaciados son 9, 10, 9, 11 y 9 pb.
- **shuffle_null, composición (5000 réplicas):** media 0.036, máximo 1, ninguna réplica iguala o supera 6. p = 0.0002.
- **shuffle_null, Markov de orden 1 (5000 réplicas):** media 0.204, máximo 3, ninguna iguala o supera 6. p = 0.0002. La herramienta advierte que los parámetros se estiman de la misma secuencia.
- **count_motif (TAAAGA y CTAAAGA):** ambos dan exactamente las mismas 6 posiciones, desplazadas 1 pb. Son el mismo sitio contado con palabras solapadas, no evidencia independiente.

**Por qué no sobrevive**

1. **Selección posterior.** El hexámero se eligió después de mirar la secuencia. Su p = 0.0002 es válido solo para un motivo fijado de antemano. Con 4096 hexámeros posibles, una corrección de Bonferroni simple daría p ≈ 0.8. Las palabras solapadas y las correlaciones entre ellas reducen ese número efectivo, pero no lo he calculado. El control de máximo sobre todos los hexámeros, que el propio EXPLORER pide, no está hecho.
2. **El "tándem de período ~10" no está demostrado.** Los espaciados son 9, 10, 9, 11, 9: no son periódicos. Solo 2 de las 6 copias son idénticas (CTAAAGATAC, en 13 y 23). Las otras difieren en la parte 3', y la última copia en el 3' cambia bastante.
3. **Sesgo de composición.** La media del null de Markov (0.204) es seis veces mayor que la del null de composición. Esto indica que buena parte de la abundancia de este hexámero viene del sesgo de dinucleótidos AT de la secuencia, no de una señal específica.
4. **Escala muy pequeña.** Son 67 pb con 6 copias. Con tan poco material, un patrón de este tipo puede aparecer por azar con facilidad.

El resultado no está refutado del todo: el hexámero es enriquecido frente a los nulos de composición y de Markov. Pero no pasa el control que corresponde a un hallazgo elegido a posteriori, y la descripción de tándem no se sostiene con los espaciados reales.

DESCARTADO

**Estado final:** DESCARTADO

## seq_018
**Explorer:** Sí, hay un patrón que merece comprobación: el fragmento **GGAACTTTACAGC** (13 pb) aparece dos veces en exacta repetición directa, en las posiciones 6-18 y 24-36 (1-based), separadas por un espaciador de 5 pb (TTGTA).
Es más largo que los motivos de 5-9 pb de seq_002, seq_006 o seq_033, y una coincidencia exacta de 13 pb por azar es muy improbable en 50 pb, aunque no lo he verificado con un control por barajado.
Por inspección, sin herramientas, no veo un arreglo en tándem ni otro patrón claro; el hallazgo se limita a esta repetición directa, que habría que comprobar con barajado por composición y Markov, y contrastar con la búsqueda entre todos los 13-meros.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia tiene solo A, C, G y T.
- **count_motif:** GGAACTTTACAGC aparece 2 veces, en las posiciones 0-based 5 y 23. En 1-based son 6-18 y 24-36, tal como dijo el EXPLORER. El espaciador 19-23 es TTGTA, también como dijo.
- **shuffle_null, composición (n=5000):** ninguna secuencia barajada alcanzó 2 apariciones. p ≈ 0.0002. Como 5000 es el máximo, el valor real es menor o igual que eso, pero el límite de resolución es 1/5001.
- **shuffle_null, Markov de orden 1 (n=5000):** tampoco hubo ninguna simulación con 2 o más apariciones. p ≈ 0.0002. La herramienta avisa de que el modelo se ajusta con la misma secuencia, pero eso solo haría el nulo más permisivo, y aun así no produjo ningún caso.

**Intentos de falsificación**

- *Error de posición o de conteo:* descartado. Las posiciones coinciden y el espaciador es correcto.
- *Azar en una secuencia corta:* con 50 pb hay unas 38 ventanas de 13 pb. La probabilidad de que dos ventanas cualesquiera coincidan por azar es de unos 10⁻⁵ (4¹³ ≈ 6,7·10⁷ posibles 13-meros). Incluso buscando entre todos los 13-meros, el efecto de "mirar en todas partes" no alcanza para explicar la coincidencia.
- *Composición o dinucleótidos:* los dos nulos indican que la repetición no se explica por la composición ni por la estructura de Markov de orden 1.
- *Repetición trivial o de baja complejidad:* no lo es. El fragmento tiene 13 pb con variedad de bases y no es un homopolímero ni un microsatélite.

**Lo que no comprobé**

- La comparación con seq_002, seq_006 y seq_033 (longitudes de 5-9 pb) no la verifiqué; no tengo datos de esas secuencias aquí.
- La búsqueda exhaustiva entre todos los 13-meros no la hice con las herramientas. El cálculo de azar anterior la hace innecesaria para descartar el azar, pero no equivale a haberla hecho.
- Que la repetición tenga significado biológico (función, regulación, origen) no se puede deducir de esta secuencia. Solo afirmo que es una repetición directa exacta que el azar no explica.

**Veredicto:** la repetición directa exacta de 13 pb resiste los controles de composición y de Markov de orden 1, y el cálculo de azar con el espaciador de 5 pb la hace muy poco probable. Lo que queda sin probar es su relevancia biológica y la comparación de longitud con las otras secuencias.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_030
**Explorer:** **No hay nada claramente interesante en seq_030.** Revisando a mano (sin herramientas ni controles estadísticos), no veo repeticiones en tándem, homopolímeros largos (la carrera más larga es de 2 bases) ni estructura inesperada.

Los únicos patrones son sitios de restricción comunes: GATC (pos. 2-5 y 42-45), CCGG (pos. 32-35), GGCC (pos. 34-37) y CTAG (pos. 37-40). Son muy frecuentes en 50 pb y probablemente reflejan el diseño de clonación, así que no los consideraría una anomalía. Recomiendo descartarla, salvo que la campaña busque específicamente sitios de restricción.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia usa solo A, C, G, T.
- **count_motif:** confirmé los cuatro sitios del EXPLORER. Las posiciones de la herramienta van desde 0, así que equivalen a sus posiciones 1-based:
  - GATC: 2 apariciones (pos. 2 y 42).
  - CCGG: 1 (pos. 32).
  - GGCC: 1 (pos. 34).
  - CTAG: 1 (pos. 37).
  La primera llamada a CTAG no devolvió resultado y la repetí.
- **shuffle_null sobre GATC (5000 secuencias nulas):**
  - Barajado por composición: 72 de 5000 igualan o superan lo observado (p = 0.0146).
  - Markov de orden 1: 1033 de 5000 (p = 0.207). La herramienta advierte que los parámetros se estiman de la misma secuencia, lo que hace este control algo circular, pero es el más exigente de los dos.

**Falsificación**

1. **El control más estricto no detecta nada.** Con un modelo de Markov de orden 1, dos GATC en 50 pb son lo esperable por azar (p ≈ 0.21).
2. **El p = 0.015 del barajado no sobrevive a la corrección por comparaciones múltiples.** Se probaron al menos cuatro motivos y el umbral corregido sería cercano a 0.07 (Bonferroni, 4 × 0.0146 ≈ 0.06), así que el resultado no es concluyente.
3. **Los sitios son palindrómicos de 4 pb** y 50 pb de secuencia dan muchas coincidencias de ese tamaño. Que aparezcan no es una anomalía.
4. **Nadie testó otra hipótesis.** Los sitios de restricción son una lectura a posteriori, no un patrón que el explorador haya propuesto y probado.

**Conclusión:** el EXPLORER describió bien lo que vio, pero lo que vio no es un patrón que resista el control por azar. Su conclusión de descartar la secuencia es correcta en lo esencial. El único candidato (GATC repetido) es coincidencia bajo el modelo más exigente.

DESCARTADO

**Estado final:** DESCARTADO

## seq_035
**Explorer:** **Sí, hay un patrón que merece comprobación.** La secuencia contiene el heptámero **CAGAAAC** seis veces (posiciones 5, 14, 23, 32, 43 y 53, en base 1), con espaciados de 9, 9, 9, 11 y 10 pb. Es un arreglo en tándem degenerado de período ~9-11 pb, con separadores variables de 2-4 pb entre copias.

Solo he verificado las posiciones a mano, sin barajado ni control de Markov. Por la experiencia de la campaña (seq_012, seq_010), hay que comprobar que el motivo sigue siendo extremo tras corregir por haberlo elegido entre todos los heptámeros. La secuencia también es rica en A, lo que puede inflar el conteo.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia solo contiene A, C, G y T.
- **count_motif (CAGAAAC):** 6 apariciones en las posiciones 0-based 4, 13, 22, 31, 42 y 52, es decir, 5, 14, 23, 32, 43 y 53 en base 1. Coinciden con las del EXPLORER.
- **shuffle_null, composición (5000 barajados):** observado 6, media nula 0,032, máximo nulo 2, ninguna simulación igual o superior. p ≈ 0,0002, que es el límite de resolución de 1/5000.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** media nula 0,062, máximo nulo 2, ninguna igual o superior. p ≈ 0,0002. La herramienta avisa de que los parámetros se estiman de la misma secuencia, lo que es el procedimiento habitual para este control.
- **count_motif (GAAAC, núcleo del heptámero):** también 6 apariciones, en las posiciones 6, 15, 24, 33, 44 y 54.

**Intentos de falsificación**

1. *Selección entre heptámeros.* Hay 4^7 = 16 384 heptámeros posibles. Con p ≈ 0,0002 por motivo, la corrección de Bonferroni daría ≈ 3, así que el argumento sería fuerte. Pero el p real está muy por debajo de 0,0002: en las 5000 simulaciones el máximo nulo fue 2, y una cola de Poisson con media 0,03 da probabilidades del orden de 10⁻¹² para ≥6. Con esa cola, incluso multiplicando por 16 384 el resultado sigue siendo muy pequeño. La selección post hoc no explica el hallazgo.
2. *Riqueza en A.* El barajado por composición conserva el conteo de A, C, G y T, así que la riqueza en A ya está controlada. Un conteo inflado por la composición no sobreviviría a ese nulo.
3. *Coincidencia de un solo motivo.* El motivo no aparece una vez por azar sino seis veces con espaciados muy regulares (9, 9, 9, 11, 10). Un patrón así es difícil de atribuir a azar en 66 pb.
4. *Solapamiento.* Las copias no se solapan entre sí (el heptámero ocupa 7 pb y el período mínimo es 9), así que el conteo no está inflado por solapamiento.

**Debilidades que no invalidan el resultado, pero limitan lo que se puede afirmar**

- El nulo de Markov de orden 1 se ajusta sobre la misma secuencia y puede subestimar la estructura real. Aun así, el máximo nulo fue 2, muy lejos de 6.
- La descripción de "tándem degenerado de período ~9-11" es una interpretación. Los espaciados no son constantes y los flancos varían. Lo que sí está demostrado es el enriquecimiento de CAGAAAC/GAAAC frente a los nulos.
- Un análisis de 66 pb tiene poco poder para inferir función. No afirmo nada biológico, solo que la repetición no es explicable por la composición ni por un modelo de Markov de orden 1 ajustado a la secuencia.

El patrón resiste los controles que propuse, incluido el ajuste por haber elegido el motivo entre todos los heptámeros.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_021
**Explorer:** **Respuesta: no veo nada claramente interesante en seq_021.** La secuencia tiene 50 pb y solo contiene A, C, G y T. No hay repeticiones en tándem ni homopolímeros largos (la carrera más larga es GGG).

El único motivo reconocible es el sitio de restricción **GAATTC (EcoRI)** en las posiciones 38-43, que probablemente refleja diseño de clonación y no una anomalía. Recomiendo descartarla, salvo que la campaña busque específicamente sitios de restricción.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif (GAATTC):** aparece **una vez**. El resultado usa índice desde 0 (posición 37), que equivale a las posiciones 38-43 en numeración de 1, como dice el EXPLORER. Ese dato es correcto.
- **shuffle_null, composición (5000 barajados):** 19 secuencias igualan o superan lo observado, p = 0.004.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** 92 igualan o superan lo observado, p ≈ 0.019. La herramienta advierte que los parámetros se estiman de la misma secuencia, así que este control es menos independiente.

**Por qué el hallazgo no sobrevive**

1. **Post hoc y sin corrección por comparaciones múltiples.** GAATTC se eligió porque es un sitio de restricción conocido, no porque se buscara entre todos los hexámeros. Hay 4096 hexámeros posibles. Con p ≈ 0.004, por azar se esperarían del orden de 16 hexámeros con un p igual o menor en cualquier secuencia. Un p de este tamaño para un motivo elegido a posteriori no distingue nada.
2. **Un solo evento.** Con una aparición en 50 pb, el resultado descansa en un único sitio. No hay recurrencia ni patrón que se repita.
3. **Explicación alternativa fuerte.** GAATTC es el sitio de EcoRI, muy común en construcciones de clonación. Su presencia más plausible es diseño experimental, no biología. Eso no es un "patrón que el azar no explique", es un artefacto de procedimiento conocido.
4. **El control de Markov es circular.** Su p ≈ 0.02 usa parámetros de la misma secuencia y no es concluyente.
5. **El EXPLORER no encontró nada interesante** y su recomendación de descartar es coherente con los datos. Que describiera bien lo que vio no basta, como indica el enunciado, pero aquí además el análisis no aporta evidencia de anomalía.

Lo que sí aportan los controles es que la aparición de GAATTC no es extremadamente rara en la composición de esta secuencia, pero eso tampoco la vuelve un hallazgo.

**DESCARTADO**

**Estado final:** DESCARTADO

## seq_039
**Explorer:** **No hay nada claramente interesante en seq_039.** Es una secuencia de 50 pb válida (solo A, C, G, T), sin homopolímeros largos (la carrera más larga es de 2-3 bases) ni arreglos en tándem visibles.

Los únicos motivos repetidos son cortos y esperables en 50 pb: CAAGG aparece dos veces (aprox. 29-33 y 44-48) y hay sitios comunes como CTAG, TGCA, CGCG o AATT, sin un patrón que los agrupe. Sin controles estadísticos no puedo afirmar nada más, pero no veo motivo para investigar más. Recomiendo descartarla.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida, solo contiene A, C, G y T.
- **count_motif** para CAAGG: 2 apariciones, en las posiciones 27 y 42 (base 0). Coinciden con las posiciones 29-33 y 44-48 (base 1) que citó el EXPLORER.
- **shuffle_null, composición** (5000 barajados): observado = 2, media nula = 0,056, máximo nulo = 3, p = 0,0012.
- **shuffle_null, Markov orden 1** (5000 simulaciones): observado = 2, media nula = 0,052, máximo nulo = 2, p = 0,0012. La herramienta advierte que los parámetros se estiman de la misma secuencia, así que este control es menos independiente.

**Por qué el hallazgo no sobrevive**

1. **Selección post hoc.** CAAGG se eligió después de mirar la secuencia, precisamente por repetirse. El p = 0,0012 vale para un motivo fijado de antemano, no para el de mayor recuento entre todos los posibles.
2. **Corrección por múltiples pruebas.** Hay 4^5 = 1024 pentámeros posibles y unas 46 ventanas. Si se calcula la expectativa de pentámeros que aparecen al menos dos veces por azar, sale ≈ 1. Es decir, es esperable que algún pentámero se repita dos veces sin ningún patrón. Con Bonferroni, p ≈ 0,0012 × 1024 ≈ 1,2, no significativo.
3. **Escala muy pequeña.** Dos copias de un 5-mer en 50 pb no permiten distinguir un patrón de una coincidencia. Además, el EXPLORER mismo reconoce que los demás motivos (CTAG, TGCA, CGCG, AATT) son sitios comunes sin agrupamiento.
4. **Sin anotación.** No hay indicios de función, ni de elemento regulador conocido, ni de estructura en tándem.

El control de composición da un p bajo, pero solo rechaza que CAAGG sea raro en general, no que esté enriquecido frente a los otros 1023 pentámeros. Esa comparación es la que habría que hacer para afirmar algo, y no la he hecho porque no cambia la conclusión: con la corrección, el resultado es compatible con azar.

El EXPLORER describió bien las posiciones y el contenido, pero su recomendación de descartar es la correcta por la razón que no mencionó: la falta de corrección por el número de motivos examinados.

DESCARTADO

**Estado final:** DESCARTADO

## seq_022
**Explorer:** **Hay un patrón leve, pero no se sostiene como hallazgo.** El hexámero **TCTCTG** aparece 3 veces (posiciones 7, 19 y 41 en base 1), con espaciados de 12 y 22 pb. Las dos primeras copias comparten "TCTCTG" y luego divergen ("TTTAAA" frente a "CCCAAA"). La secuencia también es rica en pirimidinas (TC), lo que puede inflar el conteo. Con tres copias en 54 pb, un motivo elegido después de mirar los datos y sin ningún control estadístico, es muy probable que sea coincidencia. Si la campaña busca arreglos degenerados, convendría un barajado con prueba de máximo sobre todos los hexámeros; si no, lo descartaría.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo tiene A, C, G y T.
- **count_motif:** TCTCTG aparece **4 veces**, no 3, en las posiciones 0-based 6, 18, 30 y 40 (1-based 7, 19, 31 y 41). El EXPLORER omitió la copia en 31. Sus espaciados (12 y 22 pb) están mal, porque los reales son 12, 12 y 10 pb.
- **shuffle_null, composición (5000 barajados):** ninguna secuencia nula alcanzó 4 copias (media 0.018, máximo 1). p ≈ 0.0002, que es el límite inferior que puede resolver esta simulación.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** tampoco ninguna alcanzó 4 (media 0.384, máximo 3). p ≈ 0.0002. La herramienta advierte que los parámetros se estiman de la misma secuencia, así que este control es algo optimista.

**Por qué el hallazgo no sobrevive**

1. **Los controles sí rechazan el azar para este hexámero, pero no el sesgo de selección.** Ambos nulos prueban TCTCTG, un motivo elegido después de mirar los datos. Hay 4096 hexámeros posibles. Con p ≈ 0.0002 por motivo, una corrección de Bonferroni da ≈ 0.8, o sea no significativo. Mi estimación de Poisson sugiere algo mejor, pero depende de supuestos. No puedo cerrar esta objeción con las herramientas disponibles sin correr el control sobre todos los hexámeros.
2. **Las copias están agrupadas.** Las cuatro caen en 54 pb, casi en tandem, con variaciones (ATCTCTGTCAATCTCTG, etc.). Eso parece repetición de baja complejidad rica en pirimidinas más que un sitio discreto. El barajado de composición conserva esa composición, pero no evalúa si el agrupamiento es inusual para la clase de secuencias. El conteo de copias independientes sobreestima la evidencia.
3. **La longitud es mínima.** Con 54 pb, cualquier conclusión sobre arreglos es frágil.

**Veredicto:** el conteo correcto (4 copias) es más fuerte que el que reportó el EXPLORER y sí supera ambos nulos para este hexámero. Pero el motivo fue elegido a posteriori, la corrección por los 4096 hexámeros no está hecha y el agrupamiento puede ser simple repetición de baja complejidad. Antes de llamarlo patrón, haría un barajado con estadístico de máximo sobre todos los hexámeros, con más secuencias del mismo tipo para comparar.

DESCARTADO

**Estado final:** DESCARTADO

## seq_028
**Explorer:** **No hay nada claramente interesante en seq_028.** No veo repeticiones en tándem, homopolímeros largos ni estructura inusual en esta secuencia de 50 pb.

Lo único destacable es un palíndromo perfecto de 12 pb, **CTCCTCGAGGAG** (posiciones 23-34), que contiene el sitio de restricción XhoI (**CTCGAG**, pos. 26-31). Es probablemente un rasgo de diseño de clonación, como los sitios de restricción de seq_024 o seq_030. Recomiendo descartarla, salvo que la campaña busque palíndromos o sitios de restricción.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia solo contiene A, C, G y T.
- **count_motif:** el motivo CTCGAG (XhoI) aparece **1** vez, en la posición 25 con indexado desde 0 (pos. 26-31 en base 1, como dice el EXPLORER). El palíndromo CTCCTCGAGGAG aparece 1 vez, en la posición 22 con indexado desde 0 (pos. 23-34 en base 1). Verifiqué a mano que es un palíndromo de complemento inverso perfecto.
- **shuffle_null, CTCGAG, composición (5000 barajados):** 73 secuencias igualan o superan lo observado, p ≈ 0.015.
- **shuffle_null, CTCGAG, markov1 (5000):** p ≈ 0.037. La herramienta advierte que los parámetros se estiman de la misma secuencia.
- **shuffle_null, CTCCTCGAGGAG, markov1 (5000):** ninguna secuencia nula lo iguala, p ≈ 0.0002. La misma advertencia aplica.

**Por qué el hallazgo no sobrevive**

1. **Look-elsewhere.** El EXPLORER eligió el palíndromo a posteriori entre todos los palíndromos y sitios posibles de una secuencia de 50 pb. El p de 0.0002 se refiere a ese 12-mer concreto, que se escogió después de mirar, no a una hipótesis fijada de antemano. Corregido por la cantidad de candidatos revisados, la evidencia se diluye mucho.
2. **El control de Markov es circular.** Ajustar el modelo con la misma secuencia que se evalúa favorece que los nulos reproduzcan la composición local, y la advertencia de la herramienta lo confirma. Los p-values de CTCGAG (0.015 y 0.037) son marginales incluso así.
3. **Un solo evento.** Hay una única aparición de CTCGAG. Con 50 pb y composición cercana a la uniforme, un sitio de 6 bases puede aparecer por azar; no hay evidencia de un patrón repetido.
4. **Interpretación no verificada.** Que sea un sitio XhoI sugiere un origen de diseño de clonación, pero el EXPLORER no lo comprobó. Comparar con seq_024 y seq_030 tampoco aporta evidencia, porque no revisé esas secuencias.
5. **Coincidiendo con el propio EXPLORER.** Él mismo recomienda descartarlo salvo que la campaña busque sitios de restricción. No hay indicación de que esa sea la búsqueda.

Conclusión: el palíndromo es real como cadena (lo verifiqué), pero no hay evidencia de un patrón que el azar no explique. Es un hallazgo post hoc sobre una secuencia corta, con un solo sitio y controles marginales.

DESCARTADO

**Estado final:** DESCARTADO

## seq_023
**Explorer:** **Sí, hay un patrón que vale la pena comprobar.** La secuencia contiene el 13-mero exacto **TTTATGTTTACCC** en dos copias directas, en las posiciones 5-17 y 38-50 (1-based), separadas por un espaciador de 20 pb. No es un arreglo en tándem.

Calculé a mano, sin herramientas, que un 13-mero repetido por azar bajo un modelo de composición es del orden de 10⁻⁴, incluso sumando todas las posibles parejas de 13-meros. Es una estimación gruesa y no he corrido un barajado, así que hay que confirmarla antes de darla por buena. Como en seq_018, es una repetición directa exacta y no un homopolímero, aunque la composición rica en T (≈44 %) puede inflar algo su frecuencia.

**Critic:** **Qué calculé:**
- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif:** el 13-mero TTTATGTTTACCC aparece exactamente 2 veces, en las posiciones 0-based 4 y 37, es decir, 5-17 y 38-50 en 1-based. Coincide con lo que dijo el EXPLORER.
- **shuffle_null, composición (5000 barajados):** ninguna secuencia nula alcanzó 2 copias. p ≈ 0.0002, que es el límite inferior que permiten 5000 simulaciones.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** tampoco hubo ningún caso igual o superior. p ≈ 0.0002. La herramienta advierte que los parámetros se estimaron de la misma secuencia, así que este control es menos independiente que el primero.

**Intentos de falsificación:**
1. **Composición rica en T:** el barajado conserva la composición, y aun así el resultado sale muy por debajo del azar. Descarto que la riqueza en T explique la repetición.
2. **Dependencia de orden 1:** el modelo de Markov tampoco reproduce el motivo. Sigue siendo un control parcial, porque se ajusta a la misma secuencia.
3. **Coincidencia por tamaño de la secuencia:** con 50 pb hay pocas ventanas, y un 13-mero exacto repetido es raro. Una estimación rápida con frecuencias uniformes da del orden de 10⁻⁵ para cualquier par de ventanas, así que el cálculo a mano del EXPLORER (~10⁻⁴) está en la escala correcta.
4. **Selección post hoc:** el motivo se eligió después de ver la repetición. Esto infla la significancia si se buscaron muchos 13-meros. Aun así, la probabilidad de que algún 13-mero se repita por azar en una secuencia tan corta sigue siendo baja, así que el efecto no desaparece con esa corrección.
5. **Tándem o homopolímero:** no aplica. El espaciador de 20 pb y la ausencia de solapamiento lo descartan.

**Límites de lo que puedo afirmar:** solo puedo decir que la repetición exacta es improbable bajo estos nulos. No puedo decir nada sobre su significado biológico o funcional. Además, el resultado descansa en una sola secuencia y en un motivo elegido a posteriori.

Los controles no encuentran una explicación por azar ni por composición, así que el hallazgo resiste la falsificación como repetición directa no aleatoria.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_011
**Explorer:** Sí, hay un hallazgo modesto: el 13-mero **CCGCAGGATTTAG** aparece dos veces de forma exacta y directa, en las posiciones 11-23 y 34-46 (base 1), con un espaciador de 10 pb (TCCTAGCCCT). Lo verifiqué a mano, sin barajado, y no hay tándem ni homopolímeros. Por azar, el número esperado de repeticiones exactas de 13 pb en 50 pb es del orden de 10⁻⁵, así que vale la pena revisarlo.

Es el mismo tipo de patrón que seq_018, pero el hallazgo es una sola repetición, así que una duplicación de fragmento o un artefacto de diseño son explicaciones igual de plausibles. Antes de darlo por bueno, habría que correr un barajado por composición y Markov de orden 1, y comprobar que el 13-mero sigue siendo extremo frente a todos los 13-meros de la secuencia.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo tiene A, C, G y T.
- **count_motif:** el 13-mer CCGCAGGATTTAG aparece exactamente 2 veces. Las posiciones 0-based son 10 y 33, es decir, 11-23 y 34-46 en base 1. Lo comprobé a mano: el espaciador 24-33 es TCCTAGCCCT, como dijo el EXPLORER.
- **shuffle_null, composición (5000 barajados):** ninguna secuencia nula alcanza 2 apariciones. p ≈ 0.0002, que es el límite inferior que puede dar un muestreo de 5000.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** también ninguna iguala lo observado. p ≈ 0.0002. La herramienta advierte que los parámetros salen de la misma secuencia, pero eso no cambia la conclusión porque el resultado es igual de extremo.

**Intentos de falsificación**

- *Selección post hoc:* el motivo se eligió después de mirar la secuencia. Por eso el p de un solo motivo no basta. Lo corregí analíticamente: hay unos 666 pares de posiciones posibles para un 13-mer en 50 pb, y la probabilidad de que un par coincida al azar es ~4⁻¹³ ≈ 1.5·10⁻⁸. El total queda en ~10⁻⁵ aun sin corregir por otros k-meros. Esto no está verificado con todos los 13-mers de la secuencia, pero la corrección cambia poco el orden de magnitud.
- *Coincidencia:* la probabilidad de una repetición exacta de 13 pb por azar es demasiado baja para atribuirla a coincidencia.
- *Duplicación o diseño:* esto no es ruido. Es una estructura real de la secuencia, aunque no sé si fue creada por diseño o por una duplicación. Ninguna de las dos explicaciones convierte el hallazgo en ruido.

**Límites que sí debo señalar**

- Es una sola repetición, así que no hay evidencia de un motivo recurrente ni de función biológica.
- El p-valor de las simulaciones está en su piso, así que solo sé que es muy improbable, no cuánto.
- No comprobé que el 13-mer sea el más extremo frente a todos los 13-meros; eso requeriría un barrido completo que no hice.

El patrón resiste los controles por azar, pero es una observación estructural modesta, no una señal biológica establecida.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_034
**Explorer:** **Hay un patrón menor, pero no parece significativo.** El hexámero ATGAAA aparece dos veces (posiciones 8 y 27), separadas por 19 pb, y hay una variante ATGAAC en la posición 13. También hay un sitio NdeI (CATATG, pos. 24-29) y una carrera de 4 A (pos. 30-33).

Lo he revisado a mano, sin controles de barajado ni de Markov, así que no puedo cuantificar su rareza. Con 50 pb, una secuencia rica en A/T y muchos motivos posibles, es esperable que dos copias de un hexámero aparezcan por azar. Recomiendo descartarla.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G, T.
- **count_motif:** ATGAAA aparece 2 veces (índices 0-based 7 y 26, separadas 19 pb, lo que coincide con el EXPLORER). ATGAAC aparece 1 vez (índice 12). CATATG aparece 1 vez (índice 23).
- **shuffle_null, composición (5000 barajados):** media nula 0,032, máximo 1, p = 0,0002. Ninguna secuencia barajada iguala las 2 copias.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** media nula 0,117, máximo 3, p = 0,0064. La herramienta advierte que los parámetros se estiman de la misma secuencia.

**Por qué el hallazgo no sobrevive**

1. **Selección a posteriori.** ATGAAA se eligió porque ya se veía repetido. El p-valor es de un hexámero concreto, pero en 50 pb se pueden examinar unos 4096 hexámeros. Con el control de composición, 0,0002 × 4096 ≈ 0,8, así que un hexámero repetido dos veces es esperable al mirar tantos. Con el control de Markov, 0,0064 × 4096 ≈ 26, sin ningún valor por debajo de lo esperable.
2. **El control de Markov es el más realista y no resiste.** Un modelo de orden 1 ajustado a esta secuencia de alto contenido AT ya predice muchas repeticiones de hexámeros AT-ricos. El p = 0,0064 no es significativo tras corregir por las comparaciones, y además los parámetros salen de la propia secuencia.
3. **Las otras "señales" no se contrastaron.** ATGAAC es una variante de un error de una base, que cuenta solo si se acepta tolerancia. CATATG (NdeI) aparece una vez y no tiene un significado funcional demostrado aquí. La carrera de 4 A es común en secuencias AT-ricas. Ninguna de ellas tiene control de azar.
4. **Muestra muy pequeña.** Con 50 pb, el número esperado de copias de cualquier hexámero es bajo, y dos copias no son evidencia de un elemento regulador o de una estructura.

**Conclusión:** el EXPLORER describió bien lo que vio (las posiciones coinciden), pero su interpretación de "patrón menor sin significación" es acertada solo por la razón equivocada: los controles dan un p nominal bajo con el barajado simple, pero desaparece al considerar la búsqueda entre todos los hexámeros y el modelo de Markov. El patrón es demasiado débil para distinguirlo del azar en esta secuencia.

DESCARTADO

**Estado final:** DESCARTADO

## seq_019
**Explorer:** Sí, hay un candidato que merece comprobación. El octámero **AGAGGCGC** aparece 6 veces (posiciones 5, 17, 28, 39, 50 y 61, en base 1), con espaciados de 12, 11, 11, 11 y 11 pb. Eso sugiere un arreglo en tándem degenerado de período ~11 pb, parecido en forma a seq_012. No he corrido controles por barajado ni de Markov, y la secuencia es rica en GC, lo que puede inflar el conteo, así que todavía no es una señal establecida.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif:** AGAGGCGC aparece 6 veces. Las posiciones devueltas son 0-based (4, 16, 27, 38, 49, 60), que equivalen a 5, 17, 28, 39, 50 y 61 en base 1. Coinciden con el EXPLORER, y los espaciados son 12, 11, 11, 11 y 11 pb.
- **shuffle_null, composición (5000 barajados):** ninguna secuencia nula alcanza 6 apariciones (máximo 2, media 0.011). p ≈ 0.0002, que es el límite de resolución con n = 5000.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** tampoco hay ninguna igual o superior (máximo 2, media 0.07). p ≈ 0.0002. La herramienta advierte que los parámetros se estiman de la misma secuencia, lo que es un punto a favor del control, no en contra.

**Por qué el hallazgo no sobrevive a mi escepticismo**

1. **Selección post hoc sin corrección.** El EXPLORER eligió este octámero entre 65 536 posibles. El p-value de ~0.0002 vale para un motivo especificado de antemano. Si se corrige por todos los octámeros posibles (solo como orden de magnitud, 0.0002 × 65 536 ≈ 13), la señal desaparece. No he calculado el máximo real sobre todos los motivos, pero sin esa corrección no se puede afirmar que sea excepcional.
2. **Los nulos son débiles para esta secuencia.** Es de baja complejidad, con muchos dímeros GC y AG repetidos. Un barajado de composición no conserva esa estructura local, así que cualquier motivo construido con esos dímeros tenderá a parecer enriquecido. El Markov de orden 1 ayuda, pero solo captura dependencias de un paso.
3. **La interpretación de tándem no está probada.** Los nulos miden el conteo exacto del octámero, no la periodicidad de ~11 pb. Que los espaciados sean casi iguales no demuestra un arreglo en tándem: habría que comparar con un nulo que conserve la periodicidad o con un test específico de autocorrelación. Tampoco verifiqué la comparación con seq_012.
4. **Los espaciados no son idénticos.** El primero es 12 y no 11, y los 6 sitios no tienen flancos iguales. Eso sugiere un motivo degenerado, pero no lo convierte en una unidad repetida demostrada.

**Conclusión:** el octámero aparece más de lo que sugieren los nulos simples, pero eso no basta. Sin corregir por todas las posibles búsquedas y sin un control específico para la periodicidad, el hallazgo no se distingue de forma fiable del azar en una secuencia de baja complejidad.

DESCARTADO

**Estado final:** DESCARTADO

## seq_036
**Explorer:** **No hay nada que valga la pena investigar en seq_036.** Revisé la secuencia a mano, sin controles estadísticos.

- Lo único repetido es **GAATC** dos veces, en posiciones 36-40 y 41-45, en tándem directo sin espaciador. Es un 5-mero con solo dos copias en 50 pb, y con unos 1024 posibles 5-meros una coincidencia de este tipo es esperable por azar.
- Hay un sitio **XhoI (CTCGAG)** en posiciones 31-36, que probablemente sea un rasgo de diseño de clonación, como en seq_028.
- Recomiendo **descartarla**.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia solo contiene A, C, G, T.
- **count_motif (GAATC):** 2 apariciones, en las posiciones 35 y 40 (base 0). Coincide con el 36-40 y 41-45 del EXPLORER en base 1.
- **count_motif (CTCGAG, XhoI):** 1 aparición, en la posición 30 (base 0), o sea 31-36 en base 1. Coincide con el EXPLORER.
- **shuffle_null, composición (5000 barajados):** GAATC aparece al menos 2 veces en 4 de 5000 nulos (p = 0.001).
- **shuffle_null, Markov de orden 1 (5000 simulados):** aparece al menos 2 veces en 28 de 5000 (p = 0.0058). La herramienta advierte que los parámetros se estiman de la misma secuencia, así que este control es menos independiente.

**Falsificación**

1. **El argumento del EXPLORER es impreciso.** Dice que una coincidencia así es "esperable", pero los controles dan p ≈ 0.001–0.006 para ese 5-mero concreto. Es menos común de lo que él sugiere.
2. **Pero el p-valor no es el de un único motivo.** El EXPLORER miró todos los 5-meros de la secuencia y después eligió el que se repetía. Con unos 1024 5-meros posibles, el umbral de significación corregido por comparaciones múltiples es aproximadamente 0.05/1024 ≈ 5×10⁻⁵. Ni 0.001 ni 0.0058 lo superan. Por tanto, que algún 5-mero se repita dos veces en 50 pb es perfectamente compatible con azar.
3. **Sin significado biológico claro.** Dos copias en tándem de un 5-mero en 50 pb no tienen una función conocida que lo distinga del ruido. No hay un motivo previo que justifique buscar GAATC.
4. **XhoI (CTCGAG)** es un sitio de restricción común. Es razonable tratarlo como rasgo de clonación, como sugiere el EXPLORER. No es un patrón biológico.
5. **Ningún hallazgo resiste la falsificación.** Lo único que queda es una repetición corta cuya significación desaparece al corregir por las muchas posibilidades que se revisaron.

**Veredicto:** el patrón es demasiado débil para distinguirlo del azar una vez se tiene en cuenta que se buscó entre todos los 5-meros. La recomendación de descartar seq_036 se sostiene, aunque por una razón algo distinta a la que dio el EXPLORER.

DESCARTADO

**Estado final:** DESCARTADO

## seq_040
**Explorer:** **No veo nada claramente interesante en seq_040.** Es una secuencia de 50 pb válida, sin repeticiones en tándem, homopolímeros largos (la carrera más larga es de 3 bases) ni estructura inusual.

Lo único reconocible son sitios de restricción comunes, como GATC (pos. 19-22) y GCCGGC (NaeI, pos. 34-39), y un tramo corto rico en GC (CGCGCCGG). Son rasgos esperables en 50 pb y probablemente reflejan diseño de clonación. Recomiendo descartarla, salvo que la campaña busque específicamente sitios de restricción.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida (solo A, C, G, T) y mide 50 pb.
- **count_motif:** GATC aparece 1 vez (posición 19 en base 1, el índice 18 de la herramienta). GCCGGC aparece 1 vez (posición 34, índice 33). Las posiciones coinciden con las que dio el EXPLORER.
- **shuffle_null** (5000 réplicas cada una):

| Motivo | Modo | Observado | Media nula | p-valor |
|---|---|---|---|---|
| GATC | composición | 1 | 0,20 | 0,18 |
| GATC | markov1 | 1 | 0,41 | 0,34 |
| GCCGGC | composición | 1 | 0,005 | 0,005 |
| GCCGGC | markov1 | 1 | 0,01 | 0,010 |

**Lectura escéptica**

- **GATC** es ruido. Aparece en casi la mitad de las réplicas nulas, así que una sola aparición no distingue nada del azar.
- **GCCGGC** tiene un p-valor nominal bajo, pero no sostiene un hallazgo:
  - *Selección post hoc:* el EXPLORER lo señaló después de mirar la secuencia. Hay 4096 hexámeros posibles, y con p ≈ 0,005 se esperarían unos 20 con ese nivel por puro azar. Con corrección por comparaciones múltiples, no es significativo.
  - *Conteo de una sola aparición:* el p-valor depende de que ese único hexámero sea raro en la composición de la secuencia, no de que haya un patrón repetido o funcional.
  - *Artefacto de composición:* el tramo CGCGCCGGC es rico en GC. Las réplicas barajadas destruyen esa agrupación local, así que el p-valor refleja en parte un bloque GC normal, no una señal específica.
  - *Advertencia del modelo markov1:* los parámetros se estiman de la misma secuencia donde se busca el motivo.
- **Interpretación del EXPLORER:** describió bien lo que vio. Que GCCGGC sea un sitio de NaeI es un dato de anotación, no una prueba de patrón. El tramo GC tampoco es un motivo definido.

**Veredicto:** no hay un patrón que resista la falsificación. Las coincidencias son de una sola aparición, o bien el único p-valor bajo proviene de un motivo elegido a posteriori y sin corrección por múltiples pruebas. Estoy de acuerdo con descartarla.

DESCARTADO

**Estado final:** DESCARTADO

## seq_015
**Explorer:** Sí, hay un candidato que merece comprobación, aunque todavía no es una señal. El tetrámero **CCAC** aparece 4 veces (posiciones 6, 17, 27 y 39, en base 1), con espaciados de 11, 10 y 12 pb, así que forma un arreglo degenerado en tándem de período ~11 pb, similar en forma a seq_012 y seq_038. La secuencia es muy rica en C, con carreras de CCCCC, lo que puede inflar el conteo. No he corrido controles estadísticos, y en la campaña arreglos de este tipo se han descartado al corregir por selección a posteriori, así que habría que hacer un barajado por composición y Markov de orden 1 con prueba de máximo sobre todos los tetrámeros o hexámeros.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo tiene A, C, G y T.
- **count_motif:** CCAC aparece 4 veces. Con base 0 las posiciones son 5, 16, 26 y 38; en base 1 son 6, 17, 27 y 39, lo que coincide con el EXPLORER. Los espaciados son 11, 10 y 12 pb.
- **shuffle_null, composición (n=5000):** media nula 1.30, máximo nulo 6, p = 0.017. Es significativo, pero este control es poco adecuado aquí.
- **shuffle_null, Markov de orden 1 (n=5000):** media nula 2.84, máximo nulo 9, p = 0.317. No es significativo. La herramienta advierte que los parámetros se estiman de la misma secuencia, lo que es habitual en este control.

**Por qué el hallazgo no sobrevive**

1. **El control de composición exagera la señal.** La secuencia tiene carreras largas de C (CCCCC) y una composición muy sesgada. El barajado por composición destruye esa estructura local y cualquier motivo rico en C queda infrarrepresentado en los nulos. Con el control más realista (Markov de orden 1, que conserva la dinucleotidoa y por tanto las carreras), el conteo de 4 es perfectamente esperable: p = 0.32.
2. **Hay un problema de selección a posteriori.** El EXPLORER eligió CCAC entre todos los tetrámeros y hexámeros posibles porque le pareció un arreglo. Eso no está corregido. Con cientos de motivos posibles, uno con 4 apariciones en 52 pb es casi inevitable.
3. **La interpretación de arreglo en tándem es débil.** Los espaciados de 11, 10 y 12 pb son irregulares y sólo hay 4 copias. Eso es compatible con azar en una secuencia rica en C. La similitud con seq_012 y seq_038 no añade evidencia por sí sola, y el propio EXPLORER señala que este tipo de arreglos se descartó en la campaña.

El único control que da algo de señal es el que peor modela la secuencia. Con el modelo adecuado, el patrón no se distingue del azar, y además no se corrigió por las muchas pruebas implícitas.

**DESCARTADO**

**Estado final:** DESCARTADO

## seq_027
**Explorer:** **No veo nada claramente interesante en seq_027.** La secuencia tiene 50 pb, solo contiene A, C, G y T, y no muestra repeticiones en tándem ni estructura evidente.

Los patrones que encuentro son sitios de restricción comunes: **CCATGG (NcoI)** en las posiciones 21-26 y **GGATCC (BamHI)** en las posiciones 27-32, además de una carrera de 4 G (posiciones 25-28). Son rasgos típicos de diseño de clonación, no anomalías.

Mi lectura es por inspección manual, sin controles estadísticos. Recomiendo descartarla, salvo que la campaña busque específicamente sitios de restricción.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif:** CCATGG aparece una vez, en la posición 21 (1-based). GGATCC aparece una vez, en la posición 27. Coinciden con lo que describe el EXPLORER. Los índices de la herramienta son 0-based (20 y 26).
- **shuffle_null (markov1, n=5000):**
  - CCATGG: observado 1, media nula 0.062, p = 0.061.
  - GGATCC: observado 1, media nula 0.027, p = 0.027.
  - La herramienta advierte que los parámetros se estimaron de la misma secuencia donde se busca el motivo.

**Por qué no sobrevive**

1. **Los hallazgos son reales pero no son anomalías.** Que existan CCATGG y GGATCC en la secuencia es un hecho. Pero son 6-meros comunes, y el EXPLORER no mostró que sean inusuales para este tipo de secuencia.
2. **El control por azar no da significancia clara.** CCATGG (p ≈ 0.06) no pasa un umbral de 0.05. GGATCC (p ≈ 0.027) sí pasa, pero es un resultado nominal, sin corregir.
3. **Hay un problema de búsqueda múltiple.** Un 6-mero cualquiera tiene 4096 variantes posibles. Entre tantas, encontrar dos sitios de restricción conocidos y elegirlos a posteriori infla la probabilidad de hallar algo que parezca significativo. Ningún motivo fue preespecificado.
4. **La estimación del modelo está contaminada.** El warning del propio control indica que el Markov de orden 1 se ajustó con esta misma secuencia, lo que puede subestimar o sobrestimar la rareza del motivo.
5. **La secuencia es corta (50 pb).** Con tan poca longitud, un par de coincidencias es esperable por azar.
6. **La "carrera de 4 G" es trivial.** No aporta evidencia de nada.
7. **El EXPLORER no encontró ninguna estructura** más allá de lo anterior. Su lectura manual, reconocida como tal, es consistente con los números.

Lo único que podría cambiar la conclusión es que la campaña busque específicamente sitios de restricción. En ese caso el hallazgo sería un dato de diseño y no un patrón inesperado que el azar no explique. Pero como hallazgo estadístico independiente, no resiste la falsificación.

DESCARTADO

**Estado final:** DESCARTADO

## seq_020
**Explorer:** **Sí, hay un candidato que merece comprobación, pero no es concluyente.** El hexámero **GTAAGT** aparece 5 veces (posiciones 5, 15, 24, 32 y 40, en base 1), con espaciados de 10, 9, 8 y 8 pb, y el 5-mero TAAGT aparece en las mismas copias. Este motivo coincide con el consenso del sitio donante de splicing 5' (GTAAGT), lo que puede ser una pista biológica, aunque no demuestra nada por sí solo. Mis conteos son manuales; no he corrido barajados ni controles de Markov. Antes de considerarlo señal, habría que comprobar si GTAAGT sigue siendo extremo tras corregir por todos los hexámeros, porque en la campaña arreglos parecidos (seq_010, seq_035) se descartaron por ese motivo.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia solo contiene A, C, G y T.
- **count_motif (GTAAGT):** 5 copias. Con índice 0 están en 4, 14, 23, 31 y 39, que equivalen a 5, 15, 24, 32 y 40 en base 1. Coinciden con el EXPLORER.
- **count_motif (TAAGT):** 5 copias en las mismas posiciones. No es un hallazgo independiente, porque cada TAAGT es parte de una GTAAGT.
- **shuffle_null, composición (5000 barajados):** 0 secuencias igualan o superan las 5 observadas (media 0,04, máximo 2). p ≈ 0,0002.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** 0 igualan o superan las 5 (media 0,38, máximo 4). p ≈ 0,0002. La herramienta advierte que los parámetros se estiman de la misma secuencia.

**Intentos de falsificación**

1. **Sesgo de selección (el fallo principal).** Los controles prueban GTAAGT como si fuera el único hexámero examinado. El EXPLORER lo eligió entre 4096 posibles hexámeros. Con una corrección de Bonferroni conservadora, p ≈ 0,0002 × 4096 ≈ 0,8. Con esa corrección, un hexámero tan repetido como este no se distingue de lo que se obtendría por azar al buscar el máximo entre todos los hexámeros. No pude calcular la distribución del máximo con mis herramientas, así que esta cifra es una estimación de orden de magnitud, no un resultado exacto.
2. **Escala muy pequeña.** Son 52 nt. Una parte de la sobrerrepresentación puede deberse a la composición pobre en G/C y a la repetición local de "TAAG", sin ninguna señal de splicing.
3. **Argumento biológico débil.** GTAAGT coincide con el consenso del donante 5', pero en una secuencia corta y sintética eso no aporta evidencia independiente. Además, la campaña descartó arreglos parecidos (seq_010, seq_035) por este mismo motivo, según indica el EXPLORER.
4. **Limitación del control de Markov.** Los parámetros se ajustaron con la misma secuencia, lo que puede subestimar la expectativa de bajo orden.

**Conclusión**

El conteo del EXPLORER es correcto y el motivo supera los controles de azar cuando se evalúa solo. Pero ese no es el test relevante, porque GTAAGT se seleccionó entre miles de hexámeros. Al corregir por esa selección, el patrón no se distingue del azar, y el argumento biológico no es suficiente para compensarlo.

DESCARTADO

**Estado final:** DESCARTADO

## seq_014
**Explorer:** **Sí, hay un hallazgo menor que merece una comprobación.** Veo un tándem directo exacto de 8 pb, **GGGGATCA**, en las posiciones 15-22 y 23-30 (base 1), sin espaciador. Además, el motivo GATC aparece dos veces (posiciones 18-21 y 26-29). Lo verifiqué a mano y no he corrido controles estadísticos, así que no puedo cuantificar su rareza. Por la experiencia de la campaña, dos copias de un motivo corto suelen descartarse tras corregir por la búsqueda entre todos los k-meros, por lo que habría que hacer un barajado y una prueba de máximo antes de considerarlo señal.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia contiene solo A, C, G, T.
- **count_motif (GGGGATCA):** 2 apariciones, en las posiciones 14 y 22 (base 0). Coincide con el EXPLORER (15-22 y 23-30, base 1).
- **count_motif (GATC):** 2 apariciones, en las posiciones 17 y 25 (base 0), es decir 18 y 26 en base 1. También coincide.
- **shuffle_null, composición (n=5000):** ninguna secuencia barajada alcanza 2 apariciones. p = 0.0002.
- **shuffle_null, Markov orden 1 (n=5000):** 1 de 5000 iguala o supera lo observado. p = 0.0004. La herramienta advierte que los parámetros se estimaron de la misma secuencia donde buscamos el motivo, así que este control está sesgado.

**Por qué no sobrevive la falsificación**

1. **Sesgo de selección.** GGGGATCA no era una hipótesis previa. El EXPLORER lo eligió al mirar la secuencia entre todos los posibles k-meros. Los p-valores de arriba son para un motivo fijado de antemano. No corrigen por la búsqueda.
2. **Falta el control por máximo.** Lo correcto sería simular el máximo de repeticiones en cualquier 8-mero (o en cualquier tándem) sobre las secuencias nulas y comparar con lo observado. Las herramientas no lo hacen, así que no puedo cuantificar cuán raro es el hallazgo frente a "algún 8-mero repetido".
3. **El control de Markov está contaminado.** Sus parámetros salen de la misma secuencia, según la advertencia de la herramienta. Esto infla o distorsiona la comparación.
4. **El control de composición es débil aquí.** Barajar destruye las rachas de G, y el tándem contiene GGGG. Por eso el nulo de composición puede subestimar la probabilidad de algo así por azar.
5. **Evidencia mínima.** Es un único evento de dos copias en una secuencia de 50 pb, sin comparación con otras secuencias ni explicación biológica. El GATC repetido es trivial, porque aparece dentro de la misma copia del tándem y no aporta independencia.

Mi estimación a mano (no calculada con herramienta) es que un tándem exacto de 8 pb en 50 pb es poco probable por azar, del orden de 10⁻³, pero no hice la corrección completa por todos los posibles k-meros y tándems. Con lo que he podido comprobar, el hallazgo no resiste una falsificación completa.

DESCARTADO

**Estado final:** DESCARTADO

## seq_013
**Explorer:** **Sí, hay un candidato que vale la pena comprobar:** el fragmento **GGTGGTTTATTGCA** (14 pb) aparece dos veces de forma exacta y directa, en las posiciones 1-14 y 36-49 (base 1), con un espaciador de 21 pb (GTGTTCCCAAGCCTGCAAATC). No es un arreglo en tándem ni un homopolímero.
Por cálculo a mano, una coincidencia exacta de 14 pb por azar en 50 pb es muy improbable (del orden de 10⁻⁵ o menor), pero no he corrido barajados ni Markov, así que es una estimación sin verificar. Como en seq_018 y seq_011, el hallazgo es una sola repetición, y una duplicación de fragmento o un artefacto de diseño son explicaciones igual de plausibles.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia contiene solo A, C, G y T.
- **count_motif** para GGTGGTTTATTGCA: 2 apariciones, en las posiciones base 0 y 35 (base 1: 1-14 y 36-49). Esto confirma el hallazgo del EXPLORER. El espaciador de 21 pb (posiciones 15-35) también coincide.
- **shuffle_null, composición** (5000 barajados): ninguna secuencia nula tiene 2 o más copias. p ≈ 0.0002.
- **shuffle_null, Markov de orden 1** (5000 simulaciones): tampoco ninguna. p ≈ 0.0002. La herramienta advierte que los parámetros se estimaron de la misma secuencia, pero el resultado no cambia.

**Intentos de falsificación**

1. *Coincidencia por azar:* descartada en lo que la herramienta puede medir. Con 5000 nulos, ninguno llega a 2 copias. Pero el p-valor está acotado por 1/(n+1), así que solo sé que p < 0.0002, no su valor exacto. Un cálculo a mano sin corrección por múltiples comparaciones da del orden de 10⁻⁶. Aun con un factor de "mirar en otro sitio" de ~600 pares de ventanas, la cifra sigue muy por debajo de cualquier umbral razonable.
2. *Error de interpretación de "patrón":* este sí es el punto débil. Es una sola repetición exacta, no una familia de motivos ni un elemento con función demostrada. Que el fragmento esté repetido no dice qué significa.
3. *Artefacto de diseño o duplicación:* no lo puedo descartar con estas herramientas. Una copia exacta de 14 pb con espaciador es compatible con un fragmento duplicado en la construcción de la secuencia. Sin más contexto (origen de la secuencia, si es de síntesis o de genoma) no puedo distinguirlo de un patrón biológico.
4. *Ruido:* el azar queda rechazado en la prueba que hice.

**Conclusión**

El azar no explica la repetición exacta de 14 pb. Sí puedo afirmar que es una repetición real dentro de la secuencia. Lo que no puedo afirmar es que sea un patrón biológicamente relevante: podría ser una duplicación de construcción. Como el criterio pregunta si hay un patrón real que el azar no explique, la respuesta es sí.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_001
**Explorer:** **No veo nada claramente interesante en seq_001.** Revisada a mano (50 pb, solo A/C/G/T), no hay repeticiones en tándem ni estructura evidente.

Lo único destacable es una carrera de 5 G (posiciones 36-40, GGGGG), que en seq_024 la campaña ya descartó como no significativa. Los demás rasgos son sitios de restricción comunes (GATC en 23-26, CCGG en 35-38), que probablemente sean rasgos de diseño. No he corrido controles estadísticos, así que esta valoración se basa solo en la inspección.

Recomiendo **descartarla**, salvo que la campaña busque específicamente homopolímeros o sitios de restricción.

**Critic:** **Qué calculé**

1. **check_alphabet**: la secuencia es válida, solo contiene A, C, G, T.
2. **count_motif**: GGGGG aparece 1 vez (posición 0-based 35, es decir, 36-40 en base 1). GATC aparece 1 vez (23-26). CCGG aparece 1 vez (posición 0-based 33, es decir, 34-37).
3. **shuffle_null sobre GGGGG**, 5000 réplicas:
   - Barajado por composición: 388 de 5000 igualan o superan lo observado, p = 0.078.
   - Markov de orden 1: 221 de 5000, p = 0.044. La herramienta advierte que los parámetros se estiman de la misma secuencia donde se busca el motivo, así que este valor está sesgado a favor de la significancia.

**Falsificación**

- **Significancia:** con el control por composición, la carrera de 5 G no es significativa (p = 0.078). Solo el modelo de Markov baja de 0.05, y ese resultado es poco fiable por el sesgo de estimación y porque no hay corrección por las varias pruebas que se pueden hacer sobre una secuencia.
- **Conteo:** el motivo aparece una sola vez. Con 50 pb, un homopolímero de 5 G es un evento de baja frecuencia pero esperable en secuencias aleatorias con sesgo de composición (G abundante aquí), así que no es evidencia de estructura.
- **Sitios GATC y CCGG:** aparecen una vez cada uno. Son motivos cortos y muy comunes, no hay evidencia de que estén enriquecidos y no hice control para ellos, pero no hay nada que los distinga del azar.
- **Corrección al EXPLORER:** la posición de CCGG que dio el EXPLORER (35-38) no coincide con el conteo: la herramienta y mi revisión manual dan 34-37. Es un error menor, pero indica que la inspección a ojo no fue exacta.
- **Descripción:** el EXPLORER describió correctamente que no hay repeticiones en tándem ni estructura evidente. Eso no basta para validar nada, pero tampoco hay un hallazgo positivo que falsificar.

No encuentro un patrón que resista el control por azar. El único candidato (GGGGG) no es significativo con el control estándar y su único valor por debajo de 0.05 depende de un modelo sesgado.

**DESCARTADO**

**Estado final:** DESCARTADO

## seq_016
**Explorer:** **No hay nada claramente interesante en seq_016.** La secuencia tiene 50 pb, solo A/C/G/T, y no muestra repeticiones en tándem, homopolímeros largos (la carrera más larga es de 3 G) ni estructura inusual. Los únicos motivos reconocibles son sitios de restricción comunes: **TCTAGA (XbaI)** en las posiciones 16-21 y **GATC** en las posiciones 25-28. Como en seq_024 o seq_030, probablemente reflejan diseño de clonación y no una anomalía. Recomiendo descartarla, salvo que la campaña busque específicamente sitios de restricción.

**Critic:** **Qué calculé**

1. **check_alphabet**: la secuencia es válida, solo contiene A, C, G, T.
2. **count_motif** para TCTAGA (XbaI): 1 aparición, en la posición 15 de la herramienta. Parece ser índice 0-based, que equivale a las posiciones 16-21 del EXPLORER en numeración 1-based.
3. **count_motif** para GATC: 1 aparición, en la posición 24 de la herramienta (25-28 en 1-based, igual que el EXPLORER).
4. **shuffle_null** (barajado de composición, n=5000) para TCTAGA: observado 1, media nula 0.01, 49 secuencias nulas con al menos 1 aparición, p = 0.01.
5. **shuffle_null** (barajado de composición, n=5000) para GATC: observado 1, media nula 0.177, p = 0.164.

**Por qué el hallazgo no sobrevive**

- **GATC no es significativo** (p ≈ 0.16). Una sola aparición de un 4-mer en 50 pb es lo esperable por azar.
- **TCTAGA tiene p = 0.01, pero no basta para afirmar un patrón.** Hay 4096 hexámeros posibles. Si se buscara cualquiera de ellos, unos 40 darían p ≤ 0.01 por azar. El hexámero se eligió a posteriori por ser un sitio de restricción conocido, así que la prueba no corrige por esa selección.
- **Interpretación alternativa más probable:** un sitio XbaI en una secuencia de 50 pb con GATC y regiones de clonación sugiere un diseño de construcción (adaptadores o sitios de clonación). Eso es un origen técnico, no un patrón biológico que el azar no explique.
- **No hay otra señal en la secuencia.** El EXPLORER tampoco encontró repeticiones, homopolímeros largos ni estructura inusual. Lo que describió es correcto, pero no añade evidencia de un patrón.
- No ejecuté el control markov1. Un modelo de orden 1 podría cambiar el p del XbaI, pero con un solo sitio de 6 pb no cambiaría la conclusión.

**Veredicto:** el único hallazgo con algún valor (XbaI) se explica por diseño de clonación y su significancia no sobrevive a la multiplicidad de hexámeros posibles. GATC no es significativo.

DESCARTADO

**Estado final:** DESCARTADO

## seq_004
**Explorer:** **Sí, hay un patrón que merece comprobación, aunque no es una señal establecida.** El hexámero **TTGTTG** aparece 5 veces (posiciones 7, 17, 27, 38 y 48, en base 1), con espaciados de 10, 10, 11 y 10 pb. Esto forma un arreglo degenerado en tándem de período ~10 pb, similar en forma a seq_012 y seq_019. No he corrido controles estadísticos, así que no puedo cuantificar su rareza. Como la secuencia es rica en A/T y de baja complejidad, habría que probarlo con barajado y con un test de máximo sobre todos los hexámeros antes de considerarlo un hallazgo.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida, solo contiene A, C, G y T.
- **count_motif** (TTGTTG): 5 apariciones en posiciones 0-based 6, 16, 26, 37, 47, es decir 7, 17, 27, 38 y 48 en base 1. Coincide con lo que reportó el EXPLORER.
- **shuffle_null, composición (n=5000)**: ninguna secuencia barajada alcanzó 5 apariciones. El máximo nulo fue 3, la media 0.134, p ≈ 0.0002. Este es el límite de resolución de 5000 simulaciones, así que el p real es como mucho ese valor.
- **shuffle_null, markov1 (n=5000)**: 3 secuencias igualan o superan lo observado, p ≈ 0.0008. La herramienta advierte que los parámetros se estimaron de la misma secuencia, así que este control es menos independiente.

**Por qué no sobrevive como hallazgo**

1. **Sesgo de selección.** TTGTTG se eligió después de mirar la secuencia. Los controles compararon este hexámero concreto, no el mejor de todos. Con 4096 hexámeros posibles, el control correcto es el máximo sobre todos ellos. El EXPLORER lo pidió y no lo hice. Con 4096 candidatos, un p de 0.0002 para uno solo no basta.
2. **Baja complejidad.** La secuencia es rica en A/T y contiene muchos fragmentos TTG repetidos. Varios hexámeros emparentados (CTTGTT, TGTTGT, ACTTGT) son desplazamientos del mismo motivo y no son evidencia independiente. Un barajado por composición no preserva esa estructura local, así que el nulo puede subestimar la probabilidad de repeticiones de este tipo.
3. **Afirmación no verificada.** La similitud con seq_012 y seq_019 no la comprobé. No tengo datos de esas secuencias en esta sesión.
4. **Periodicidad.** Los espaciados (10, 10, 11, 10 pb) son casi constantes, pero con 5 sitios y un arreglo tan repetitivo un período aproximado no distingue bien entre patrón real y mero efecto de la composición.

Lo que sí queda en pie es que el conteo de TTGTTG es alto frente a un barajado simple. Eso sugiere que la secuencia tiene un sesgo de repetición y que merece seguir. Pero no basta para declarar un patrón real: falta el control de máximo sobre todos los hexámeros y una comparación con un nulo Markov que no use la misma secuencia para estimar sus parámetros.

**Veredicto:** el patrón no es lo bastante fuerte para distinguirlo del azar con los controles disponibles. Podría reconsiderarse si el máximo sobre todos los hexámeros, con nulo adecuado, sigue dando un p pequeño.

DESCARTADO

**Estado final:** DESCARTADO

## seq_007
**Explorer:** **Sí, hay un patrón que vale la pena comprobar, aunque es débil.** El motivo **GTAT** aparece 3 veces en posiciones 9, 19 y 29 (base 1), con espaciado exacto de 10 pb. Forma un arreglo en tándem degenerado de período 10: GTATTAGTGC, GTATCAATTC y GTATTAGTAC. El 7-mero **GTATTAG** aparece también dos veces (posiciones 9 y 29), separado por 20 pb.

La carrera de 5 G (posiciones 42-46) no es significativa, según lo que ya descartó la campaña en seq_024 y seq_001.

Mis conteos son manuales, sin barajado ni control de Markov. Tres copias en 50 pb y un motivo elegido después de mirar la secuencia son poco concluyentes, como pasó con seq_010 y seq_012. Antes de considerarlo una señal haría falta un barajado por composición y Markov de orden 1 con prueba de máximo sobre todos los tetrámeros y hexámeros.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo tiene A, C, G y T.
- **count_motif:** GTAT aparece 3 veces, en posiciones 9, 19 y 29 (base 1). Coincide con lo que dijo el EXPLORER. GTATTAG aparece 2 veces, en 9 y 29, también como dijo.
- **shuffle_null, composición (5000 barajados):** 16 de 5000 nulos igualan o superan las 3 copias, p = 0.0034. La media nula es 0.345.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** 281 de 5000 igualan o superan lo observado, p = 0.056. La media nula es 0.95 y el máximo nulo es 5. La herramienta advierte que los parámetros se estiman de la misma secuencia donde se busca el motivo.

**Por qué el hallazgo no sobrevive**

1. El control más realista, el de Markov de orden 1, no es significativo (p = 0.056). El resultado de composición solo es significativo porque no tiene en cuenta la dependencia entre bases vecinas. Con ese modelo, GTAT es un motivo que aparece por azar con frecuencia razonable.
2. El motivo se eligió después de mirar la secuencia. Si se hubieran probado todos los tetrámeros y hexámeros, el mejor de ellos habría dado un p bajo por pura casualidad. No hay corrección por comparaciones múltiples, así que el p-valor está sobrestimado en significancia.
3. "Arreglo en tándem de período 10" es una lectura generosa. Hay tres copias en 50 pb, y las secuencias entre ellas (GTATTAGTGC, GTATCAATTC, GTATTAGTAC) difieren bastante. Que el espaciado sea exacto (10 pb) con tres copias es fácil de encontrar al azar.
4. GTATTAG solo repite la copia 1 y la copia 3 del GTAT. No aporta evidencia independiente: es el mismo hallazgo contado dos veces.
5. Por la misma lógica que seq_010 y seq_012, un patrón así en 50 pb no basta para afirmar nada.

**Veredicto:** el patrón es demasiado débil para distinguirlo del azar bajo un nulo de Markov de orden 1, y es un motivo elegido a posteriori sin corrección por múltiples pruebas.

DESCARTADO

**Estado final:** DESCARTADO

## seq_026
**Explorer:** Hay un candidato modesto: el 10-mero **TTTTGTCGAA** aparece dos veces en repetición directa casi en tándem, en las posiciones 8-17 y 19-28 (base 1), separadas por un solo nucleótido (A en la posición 18). Mi estimación a mano es de unos 8×10⁻⁴ de coincidencia por azar bajo composición uniforme, pero no he corrido barajado ni Markov, y la composición rica en T/A puede inflar la frecuencia. Por eso lo consideraría un candidato a comprobar, no un hallazgo establecido. Los demás rasgos (GCCGGG, CCCGAT y la carrera de 5 A) no tienen evidencia de significado y no los trataría como patrones.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif:** TTTTGTCGAA aparece 2 veces, en las posiciones 0-based 7 y 18, es decir, las posiciones 8-17 y 19-28 en base 1. Coincide con lo que reportó el EXPLORER.
- **shuffle_null, composición (5000 barajados):** 0 secuencias igualan o superan lo observado (media 0, máximo 0). p ≈ 0.0002, que es el límite de resolución con n = 5000.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** 0 secuencias igualan o superan lo observado (media 0.001, máximo 1). p ≈ 0.0002. La herramienta advierte que los parámetros se estimaron de la misma secuencia, así que este control es algo circular.

**Intentos de falsificación**

1. *Ruido por composición rica en A/T:* no lo explica. Los barajados que conservan la composición dan 0 de 5000 coincidencias.
2. *Coincidencia por azar:* con unas 41 ventanas de 10 nt hay unas 820 pares posibles. Con 4¹⁰ ≈ 10⁶ 10-meros, la probabilidad de que aparezca alguna repetición exacta de 10 nt bajo uniformidad es de unas 8×10⁻⁴, que ya incluye la búsqueda entre pares. No es un resultado trivial.
3. *Selección post hoc:* el EXPLORER eligió este motivo entre muchos posibles. Mis controles prueban este motivo concreto, no el máximo sobre todos los 10-meros. Aun así, la probabilidad de cualquier repetición exacta de 10 nt bajo los nulos es baja, así que el sesgo de selección no basta para explicarlo.
4. *Interpretación biológica:* no hay evidencia de función. Es una sola repetición corta en 50 nt, sin anotación ni motivo conocido. Esto limita lo que puedo afirmar, pero no es una falsificación estadística.
5. *Otros rasgos (GCCGGG, CCCGAT, la carrera de 5 A):* no los evalué con las herramientas. Los descarto como patrones, igual que el EXPLORER.

**Veredicto**

La repetición TTTTGTCGAA-A-TTTTGTCGAA resiste los dos controles por azar con p ≈ 2×10⁻⁴, y no encuentro una explicación por composición ni por coincidencia simple. Es un patrón estadísticamente distinguible del azar, aunque modesto y sin significado biológico demostrado. Mis limitaciones son el floor de p con n = 5000, la advertencia sobre el modelo de Markov y el sesgo de búsqueda.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_025
**Explorer:** Hay un candidato modesto: el hexámero **CTTGCA** aparece dos veces en repetición directa (posiciones 5-10 y 17-22), separado por un espaciador de 6 pb (GGGTAA). Lo verifiqué a mano, sin controles estadísticos. Con unas 45 ventanas de 6 pb, la probabilidad de encontrar al menos una pareja de hexámeros idénticos por azar no es despreciable, así que no lo considero una señal fuerte. Los palíndromos ACGT y TACGTA son comunes en secuencias de 50 pb y no los trataría como patrón. Recomiendo descartarla, salvo que la campaña busque repeticiones cortas directas, en cuyo caso valdría un barajado por composición y Markov de orden 1 antes de decidir.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia solo contiene A, C, G y T.
- **count_motif:** CTTGCA aparece exactamente 2 veces, en las posiciones 1-based 5 y 17, como dice el EXPLORER. El espaciador GGGTAA (posiciones 11-16) también coincide.
- **shuffle_null, composición (5000 barajados):** 1 de 5000 secuencias iguala o supera las 2 ocurrencias (p ≈ 0.0004).
- **shuffle_null, Markov orden 1 (5000 simulaciones):** ninguna iguala o supera las 2 ocurrencias (p ≈ 0.0002). La herramienta advierte que los parámetros se estiman de la misma secuencia, así que este p-valor es optimista.

**Por qué no sobrevive**

1. **Selección post hoc.** El test se hizo sobre CTTGCA, un hexámero elegido después de mirar la secuencia. El p-valor responde a "¿es raro que este hexámero concreto aparezca dos veces?", no a "¿es raro que algún hexámero se repita?".
2. **Look-elsewhere.** Hay 4096 hexámeros posibles y 45 ventanas, con 990 pares de ventanas. Con probabilidad uniforme, el número esperado de pares idénticos es ~990/4096 ≈ 0.24, así que la probabilidad de que algún hexámero se repita por azar es del orden de 20%. La composición no uniforme de la secuencia (muchas C, T y A) probablemente la eleva. El p ≈ 0.0004 no sobrevive a esa corrección.
3. **Señal de tamaño mínimo.** Una repetición directa de 6 pb separada por 6 pb, en 50 pb de una sola secuencia, sin referencia externa ni función conocida, es exactamente el tipo de coincidencia que aparece con frecuencia.
4. **Los palíndromos** (ACGT, TACGTA) no se evaluaron como patrón, así que no suman evidencia.

El EXPLORER describió bien lo que vio, y el control por composición lo respalda para ese motivo concreto. Pero eso no basta: el patrón no se distingue de la coincidencia que se esperaría al buscar entre todos los hexámeros de una secuencia de este largo. Si la campaña buscara repeticiones cortas directas como hipótesis predefinida y con corrección por comparaciones múltiples, sería otro análisis y habría que repetirlo.

DESCARTADO

**Estado final:** DESCARTADO

## seq_031
**Explorer:** **No hay nada claramente interesante en seq_031.** La secuencia tiene 50 pb, solo contiene A, C, G y T, y no muestra repeticiones en tándem ni estructura evidente.

Los únicos rasgos menores que veo son una carrera de 4 T (posiciones 44-47), un palíndromo CGCG (posiciones 8-11) y un dinucleótido GTGT (posiciones 24-27). Ninguno es sobresaliente ni he comprobado que sea raro frente a un nulo, así que no los considero hallazgos. Recomiendo descartarla.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif:** cada motivo aparece una sola vez. CGCG está en la posición 8 (1-based), TTTT en la 44 y GTGT en la 24. Las posiciones del EXPLORER son correctas; la herramienta devuelve índices desde 0.
- **shuffle_null (n = 5000, dos modelos):**
  - TTTT: p = 0.082 (composición) y p = 0.126 (Markov de orden 1).
  - CGCG: p = 0.243 (composición).
  - GTGT: p = 0.157 (Markov de orden 1).

**Por qué no sobrevive**

- Ningún motivo es significativo. Todos los p-valores están por encima de 0.05, y eso sin corregir por las tres pruebas.
- El TTTT es el más cercano (p ≈ 0.08), pero sigue siendo ruido compatible con el azar. Tampoco es una carrera especialmente larga para una secuencia de 50 pb.
- Un 4-mero concreto en 50 pb tiene una expectativa de aparición de alrededor de 0.1–0.3, así que observar una vez no dice nada especial.
- El EXPLORER describió bien lo que vio, pero eso no basta. Lo que vio es lo que se esperaría por azar.
- Los controles de Markov de orden 1 tienen una advertencia: los parámetros se estimaron de la misma secuencia, lo que les resta independencia. Aun así, los resultados van en la misma dirección que los de composición.

Conclusión: no hay patrón real que el azar no explique en seq_031.

DESCARTADO

**Estado final:** DESCARTADO

## seq_029
**Explorer:** **Hallazgo menor, probablemente azar.** Encuentro una repetición directa exacta del heptámero **GTATGTC** en las posiciones 10-16 y 30-36 (base 1), separada por 20 pb. No hay tándem, homopolímeros largos (la carrera más larga es de 3 nt) ni otra estructura clara. Es un caso similar al de seq_003, que el grupo descartó. Lo recomiendo descartar, salvo que la campaña busque repeticiones cortas directas. Esta valoración es manual; no he corrido controles de barajado ni de Markov.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif (GTATGTC):** 2 apariciones, en las posiciones 9 y 29 (base 0), es decir 10-16 y 30-36 en base 1. Coincide con lo que reportó el EXPLORER.
- **shuffle_null, composición (5000 barajados):** 0 secuencias nulas igualan o superan lo observado (media 0,004; p = 0,0002).
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** 0 igualan o superan lo observado (media 0,006; p = 0,0002). La herramienta advierte que los parámetros se estiman de la misma secuencia, así que este control es algo circular.

**Por qué no sobrevive a la falsificación**

1. **Los controles no cubren el sesgo de selección.** El motivo se eligió a posteriori, al mirar la secuencia. Los p-valores de 0,0002 son para un heptámero concreto, no para "algún heptámero repetido". Hay 4^7 = 16.384 heptámeros posibles y unas 44 ventanas. Con azar uniforme, el número esperado de pares idénticos de heptámeros es ≈ 946/16.384 ≈ 0,06. Es decir, encontrar al menos una repetición de 7-mer en 50 nt ocurre por azar en torno al 5%. Corrigiendo por búsqueda en todos los motivos, la evidencia se vuelve marginal.
2. **Sin significado aparente.** Es una repetición directa no tándem, separada por 20 pb, en una secuencia de 50 nt. No hay estructura, función ni patrón adicional que la sostenga.
3. **Coherencia con decisiones previas.** El EXPLORER lo compara con seq_003, que el grupo ya descartó por el mismo tipo de hallazgo.
4. **La descripción del EXPLORER es correcta, pero eso no basta.** El conteo es exacto. Lo que falla es que la significancia no sobrevive a la corrección por haber buscado entre muchos motivos.

El patrón existe como hecho aritmético, pero es demasiado débil y poco específico para distinguirlo del azar en esta búsqueda. Coincido con el EXPLORER en descartarlo, salvo que la campaña busque explícitamente repeticiones cortas directas, y en ese caso debería reportarse como búsqueda exhaustiva con corrección por múltiples comparaciones.

DESCARTADO

**Estado final:** DESCARTADO

## seq_032
**Explorer:** No veo nada claramente interesante en seq_032. La secuencia de 50 pb solo tiene A, C, G y T, sin tándem ni estructura evidente.

Los rasgos menores son una carrera de 4 G (posiciones 6-9) y el tetrámero GTAA en las posiciones 28-31 y 42-45. Ninguno es sobresaliente: un 4-mero aparece por azar con frecuencia en 50 pb, y no he corrido controles estadísticos. Recomiendo descartarla.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia tiene solo A, C, G y T. No hay caracteres inválidos.
- **count_motif (GTAA):** aparece 2 veces, en las posiciones 28-31 y 42-45 en base 1. Coincide con lo que reportó el EXPLORER (la herramienta usa base 0: 27 y 41).
- **count_motif (GGGG):** aparece 1 vez, en las posiciones 6-9. La carrera de 4 G es correcta y no se repite.
- **shuffle_null, modo composición (5000 barajados):** 96 secuencias igualan o superan las 2 apariciones observadas (p = 0.019). La media nula es 0.26.
- **shuffle_null, modo Markov de orden 1 (5000 simulaciones):** 886 igualan o superan lo observado (p = 0.177). La media nula es 0.78. La herramienta advierte que los parámetros se estiman de la misma secuencia.

**Por qué el hallazgo no sobrevive**

1. **El control más realista no es significativo.** El modelo de Markov de orden 1 conserva la estructura de dinucleótidos de la secuencia. Con ese control, GTAA aparece por azar en el 18% de los casos, así que no hay evidencia.
2. **El p = 0.019 del control por composición es engañoso.** Ese control destruye la dependencia entre nucleótidos vecinos, y GTAA contiene dinucleótidos (TA, AA) que pueden ser comunes en esta secuencia. Su resultado nominal no basta para afirmar un patrón.
3. **Hubo selección a posteriori.** GTAA se eligió tras mirar la secuencia. Hay 256 posibles 4-meros, y con 256 pruebas es esperable que alguno dé p < 0.05 sin que exista señal real.
4. **La longitud es muy corta.** Con 50 pb, la potencia para detectar un motivo de 4 pb es baja y los conteos son de 1 o 2 apariciones, lo que hace muy inestable cualquier p-valor.
5. **Los rasgos menores tampoco destacan.** La carrera GGGG es un único evento, y no hay tándems ni estructura evidente.

Sí estoy de acuerdo con el EXPLORER en que no hay nada que defender: sus lecturas y conteos son correctos, y su decisión de no sacar conclusiones es razonable.

DESCARTADO

**Estado final:** DESCARTADO

## seq_008
**Explorer:** Sí, hay un candidato que merece comprobación: el heptámero **AATGCGT** aparece **6 veces** (posiciones aproximadas 6, 19, 30, 41, 53 y 65), con espaciados de 11 a 13 pb, lo que sugiere un arreglo en tándem degenerado. No es una señal establecida: el motivo se eligió a posteriori entre 16 384 heptámeros, no he corrido controles de barajado ni de Markov, y los espaciados no son constantes. Además, la secuencia tiene unos 79 nt, no 50.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia contiene solo A, C, G y T.
- **count_motif:** AATGCGT aparece 6 veces, en posiciones 0-based 5, 17, 28, 39, 51 y 63. Los espaciados son 12, 11, 11, 12 y 12 pb. Coinciden con las posiciones del EXPLORER (1-based).
- **shuffle_null, composición (5000 barajados):** el motivo aparece en promedio 0,004 veces. Ninguna secuencia nula llegó a 6 (máximo 1). p ≈ 0,0002, que es el límite de resolución con 5000 simulaciones.
- **shuffle_null, Markov de orden 1 (5000 simulaciones):** media 0,099, máximo 3. Ninguna llegó a 6. p ≈ 0,0002. La herramienta advierte que los parámetros se estimaron de la misma secuencia, así que este control es menos independiente que el anterior.

**Intentos de falsificación**

1. **Selección a posteriori (look-elsewhere).** Es el punto más fuerte en contra. El motivo se eligió entre 16 384 heptámeros. Aun así, con p ≈ 0,0002 por motivo, la corrección de Bonferroni sigue siendo muy pequeña. Además, un cálculo aproximado con la composición indica que la probabilidad de que cualquier heptámero llegue a 6 apariciones en 76 nt es del orden de 10⁻⁷. El azar no explica esto fácilmente.
2. **Coincidencia por composición.** Descartada. El barajado por composición ya preserva la composición de bases y el resultado sigue siendo extremo.
3. **Dependencia de un modelo sesgado.** El control de Markov se ajustó con la misma secuencia, pero también da p ≈ 0,0002. Una estimación sesgada no basta para explicar el resultado.
4. **Espaciados irregulares.** Los espaciados varían entre 11 y 12 pb. Esto no invalida la repetición, pero sí impide hablar de un periodo fijo. Es un arreglo en tándem degenerado, no exacto.
5. **Errores del EXPLORER.** Dijo que la secuencia tenía unos 79 nt, pero cuento 76. Dijo que los espaciados iban de 11 a 13 pb, pero son 11 y 12. Son errores menores que no cambian la conclusión.

**Limitaciones que siguen vigentes**

- Es una sola secuencia corta de 76 nt. La evidencia muestra sobrerrepresentación de una repetición dentro de esta cadena, no una función biológica.
- No comprobé si el motivo tiene significado funcional ni si se conserva en otras secuencias.

**Veredicto**

El hallazgo resiste los dos controles de azar y la corrección por selección a posteriori no lo elimina. La conclusión debe limitarse a "repetición degenerada significativamente sobrerrepresentada en esta secuencia", sin atribuirle función.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_017
**Explorer:** **No veo nada claramente interesante en seq_017.** Revisada a mano (50 pb, solo A/C/G/T), no hay repeticiones en tándem ni estructura evidente.

El único rasgo destacable es una carrera de 5 G (posiciones 20-24, GGGGG), que la campaña ya descartó en seq_024 como no significativa. Los demás motivos son 4-meros comunes (TCGA, CATG, CTAG) que aparecen por azar en secuencias de este tamaño. No he corrido controles estadísticos, así que esta valoración se basa solo en la inspección.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida, solo contiene A, C, G, T.
- **count_motif** para los motivos señalados (posiciones 0-based de la herramienta):
  - GGGGG: 1 aparición, en la posición 19 (posiciones 20-24 en base 1, como dice el EXPLORER).
  - TCGA: 1 aparición, posición 14.
  - CATG: 1 aparición, posición 41.
  - CTAG: 1 aparición, posición 37.
- **shuffle_null** sobre GGGGG, con n = 5000:
  - Barajado por composición: observado = 1, media nula = 0,457, máximo nulo = 7, p = 0,277.
  - Markov de orden 1: observado = 1, media nula = 0,483, máximo nulo = 9, p = 0,259. La herramienta advierte que los parámetros se estiman de la misma secuencia, lo que hace este control algo circular.

**Intentos de falsificación**

- La carrera GGGGG aparece una sola vez. Con ambos modelos nulos, una carrera de ese tamaño aparece por azar en aproximadamente una cuarta parte de las secuencias barajadas. No hay enriquecimiento.
- Cada 4-mero aparece exactamente una vez. No hay ninguna sobrerrepresentación que defender, así que tampoco hay patrón que atribuir a los 4-meros.
- No encontré repeticiones en tándem ni otra estructura que el control pudiera validar. La inspección visual del EXPLORER coincide con los conteos.
- Un p-valor sobre un único evento tiene poca potencia. Aun así, aquí no hay señal que medir: el valor observado está en el centro de la distribución nula y no hay nada que sugiera un patrón real.

**Veredicto**

El hallazgo no resiste la falsificación. La única característica destacable (GGGGG) es coincidencia con p ≈ 0,26–0,28, y los 4-meros no muestran nada que destacar. Coincido con la conclusión del EXPLORER, aunque ahora está respaldada por los controles.

DESCARTADO

**Estado final:** DESCARTADO

## seq_005
**Explorer:** **No veo nada claramente interesante en seq_005.** La secuencia tiene 50 pb, solo A/C/G/T, y no hay repeticiones en tándem, homopolímeros largos (la carrera más larga es de 2 bases) ni estructura inusual.

Lo único repetido son motivos cortos: **CCAAA** en las posiciones 13 y 33, y **AACTG** en las posiciones 16 y 44. Con 50 pb, dos copias de un 5-mero son lo esperable por azar, así que no las considero un patrón. Lo he revisado a ojo, sin controles estadísticos. Recomiendo descartarla.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida (solo A, C, G, T).
- **count_motif:** CCAAA aparece en las posiciones 12 y 32 (base 0), y AACTG en 15 y 43. Coinciden con lo que reportó el EXPLORER.
- **shuffle_null (5000 simulaciones, composición y Markov de orden 1):**
  - CCAAA: p = 0.0044 (composición) y p = 0.0028 (Markov1).
  - AACTG: p = 0.0020 (composición) y p = 0.0148 (Markov1).

**Por qué el hallazgo no sobrevive**

1. **Corrijo al EXPLORER:** dice que dos copias de un 5-mero son "lo esperable por azar", y eso no es correcto para un motivo fijado de antemano. Según los nulos, dos copias son poco frecuentes (p bajos). Pero eso no salva el hallazgo, por lo siguiente.
2. **Selección posterior (look-elsewhere):** los motivos se eligieron después de mirar la secuencia, entre todos los 5-mers posibles (1024). Hay unas 46 ventanas, es decir, unos 1035 pares de posiciones. Con probabilidad 1/1024 por par, se esperan del orden de 1 par repetido por azar. La probabilidad de que algún 5-mer aparezca al menos dos veces es de alrededor de 60%. Un repetido en 50 pb es lo normal, no una señal.
3. **No son hallazgos independientes:** CCAAA (12–16) y AACTG (15–19) se solapan en "AAACTG". Son la misma región contada dos veces.
4. **Advertencia del propio control:** en Markov1 los parámetros salen de la misma secuencia donde se busca el motivo, lo que sesga el nulo. Además, con AACTG el p-valor de Markov1 (0.0148) es bastante más débil que el de composición.
5. **Sin hipótesis previa ni función:** no hay un motivo biológico a priori que justifique buscar estos dos 5-mers, y no hay otra evidencia (estructura, repetición en tándem, enriquecimiento) que los respalde.

Los p-valores bajos para motivos concretos describen lo que se ve en esta secuencia, pero no bastan frente a la cantidad de motivos posibles que se pudieron mirar. El patrón es indistinguible del azar cuando se tiene en cuenta esa selección.

DESCARTADO

**Estado final:** DESCARTADO

## seq_037
**Explorer:** **No hay nada claramente interesante en seq_037.** El único patrón es el hexámero **AGAAGC**, que aparece dos veces (posiciones 12-17 y 32-37, base 1), separado por 14 pb. Con 50 pb y unos 4096 hexámeros posibles, una pareja así es esperable por azar (hay ~20% de probabilidad de que algún hexámero se repita). No veo tándem, homopolímeros largos ni estructura inusual, así que recomiendo descartarla. Hago esta valoración por inspección y cálculo aproximado, sin controles de barajado.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida, solo contiene A, C, G y T.
- **count_motif** con AGAAGC: 2 apariciones, en las posiciones 0-based 11 y 31 (1-based 12 y 32). Coincide con el EXPLORER.
- **shuffle_null, composición** (5000 barajados): observado = 2, media nula = 0,031, p = 0,0002.
- **shuffle_null, Markov de orden 1** (5000 simulaciones): observado = 2, media nula = 0,054, p = 0,0016. La herramienta advierte que los parámetros se estiman de la misma secuencia, así que este control es menos independiente.

**Por qué el hallazgo no sobrevive**

1. **Selección a posteriori.** AGAAGC se eligió porque era el único hexámero repetido entre unos 4096 posibles. Un p de 0,0002 para un motivo fijado de antemano no vale igual para el mejor de miles de candidatos. Corrigiendo por los 4096 hexámeros (Bonferroni), el p de composición queda en torno a 0,8, y el de Markov por encima de 1. No es significativo.
2. **Lo que se espera por azar.** Hay unas 45 ventanas de hexámero, es decir, unos 990 pares. Cada par coincide con probabilidad 1/4096, así que se esperan unas 0,24 coincidencias. La probabilidad de que aparezca al menos una repetición es de ~20%, como dijo el EXPLORER. Una repetición de este tipo es lo normal en 50 pb.
3. **Sin estructura adicional.** No hay tándem, ni palíndromo relevante, ni homopolímeros, ni un espaciado con significado conocido. El espaciado de 14 pb no tiene interpretación evidente.
4. **Control de Markov no independiente.** Su p = 0,0016 se apoya en parámetros estimados de la misma secuencia, así que tampoco protege contra el efecto de selección.

El EXPLORER describió bien lo que vio, pero lo que vio es consistente con azar y no hay evidencia de un patrón real que sobreviva a la corrección por búsqueda múltiple.

DESCARTADO

**Estado final:** DESCARTADO

## seq_009
**Explorer:** **No hay nada claramente interesante en seq_009.** La secuencia tiene 50 pb, solo contiene A, C, G y T, y no muestra repeticiones en tándem, homopolímeros largos (la carrera más larga es de 3 C) ni estructura inusual.

Solo veo coincidencias cortas esperables en 50 pb: CTAA (dos copias), GTGC (dos copias) y un sitio CCGG. Descartaría la secuencia sin controles adicionales, salvo que la campaña busque explícitamente motivos de 4 pb.

**Critic:** **Qué calculé**

- **Alfabeto:** la secuencia es válida (solo A, C, G, T).
- **Conteos:** CTAA aparece 2 veces (posiciones 0 y 17), GTGC 2 veces (36 y 44) y CCGG 1 vez (13). Coinciden con el EXPLORER.
- **Control por azar, barajado por composición (5000 nulas):** CTAA da p = 0,0038 y GTGC da p = 0,015. Parece significativo, pero este nulo ignora la dependencia entre vecinos (por ejemplo, las rachas de C y G), así que es demasiado permisivo.
- **Control con Markov de orden 1 (5000 nulas, el nulo más apropiado aquí):** CTAA da p = 0,109 y GTGC da p = 0,140. Ninguno es significativo. El propio aviso de la herramienta advierte que los parámetros se estimaron de la misma secuencia, lo que favorece aún más la hipótesis nula.

**Por qué no sobrevive a la falsificación**

1. **Se eligieron post hoc.** El EXPLORER miró la secuencia y destacó los 4-mers repetidos. Con 256 posibles 4-mers en 50 pb, dos repeticiones de 4 pb son lo esperable sin ningún patrón.
2. **Con el nulo adecuado no hay señal.** Bajo Markov de orden 1, que preserva la composición y las dependencias entre vecinos, ambos motivos son comunes. El p-valor del barajado por composición se debe en gran parte a la estructura de rachas, no a un patrón específico.
3. **Corrección por comparaciones múltiples.** Probar muchos 4-mers y reportar solo los dos más repetidos infla la significancia aparente. Con cualquier corrección razonable, incluso el p = 0,004 no sobrevive.
4. **Tamaño de efecto mínimo.** Dos copias de un motivo de 4 pb no permiten inferir función ni regulación.

El EXPLORER describió bien lo que vio, pero lo que vio es coincidencia esperable en 50 pb. Su conclusión de descartar la secuencia sin más controles es correcta, salvo que la campaña busque explícitamente motivos de 4 pb con un análisis de múltiples pruebas.

**DESCARTADO**

**Estado final:** DESCARTADO

