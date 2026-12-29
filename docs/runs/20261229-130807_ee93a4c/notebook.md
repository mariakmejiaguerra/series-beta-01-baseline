## seq_024
**Explorer:** Hay algo menor pero probablemente sin relevancia: la secuencia (50 pb) contiene una repetición en tándem exacta **GAATC-GAATC** (posiciones ~27-36) y un sitio palindrómico **CTCGAG** (diana de la enzima de restricción XhoI). Ninguno es raro, y en 50 pb se esperan repeticiones cortas por azar. No veo repeticiones largas, motivos inusuales ni estructura inesperada. Recomiendo descartar seq_024 para investigación profunda, salvo que otro agente encuentre un contexto que le dé significado a estos motivos.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida y contiene solo A, C, G, T.
- **count_motif “GAATC”:** 2 apariciones, en las posiciones 27 y 32 (indexadas desde 0). Son adyacentes, así que forman la repetición en tándem GAATC-GAATC (10 pb). El EXPLORER la sitúa en ~27-36, lo cual es coherente con esa indexación.
- **count_motif “CTCGAG”:** 1 aparición, en la posición 22 (indexación desde 0). Es la diana de XhoI que señaló el EXPLORER.

**Intentos de falsificación**

1. **Tándem GAATC-GAATC:** en 50 pb hay ~41 ventanas posibles de 5 pb. La probabilidad de que un 5-mer concreto aparezca dos veces seguidas es de ~41/1024 ≈ 4%. Para cualquier 5-mer, la probabilidad de ver algún dímero en tándem exacto es alta. Un único caso así es esperable por azar.
2. **CTCGAG:** es un palíndromo de 6 pb. Un sitio de restricción concreto aparece por azar con probabilidad ~1% por posición, y hay muchos sitios posibles. Encontrar uno en 50 pb no es notable.
3. **Contexto:** no hay un marco biológico, una anotación ni una comparación con otras secuencias que dé significado a estos motivos. Sin contexto, no tienen más valor que una coincidencia.
4. **Sobreinterpretación:** el EXPLORER describió bien lo que vio, pero lo que vio se explica por azar en una secuencia tan corta. Además, él mismo recomienda descartarla.

**Conclusión:** los motivos son reales en la secuencia, pero no son más de lo que el azar produce en 50 pb. No hay un patrón que resista la falsificación.

DESCARTADO

**Estado final:** DESCARTADO

## seq_003
**Explorer:** No veo nada que justifique investigación profunda. El hallazgo más llamativo es una homopolimería GGGGG (posiciones ~4-8), que es común en secuencias aleatorias de 50 pb. Hay también un tramo CCTCCC, sin repetición en tándem exacta ni palíndromo largo. Recomiendo descartar seq_003, salvo que aparezca contexto biológico que le dé significado a estos tramos.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida y contiene solo A, C, G, T.
- **count_motif "GGGGG"**: 1 aparición, en la posición 3 (índice 0; equivale a 4-8 en numeración 1-based, como dice el EXPLORER).
- **count_motif "CCTCCC"**: 1 aparición, en la posición 11 (índice 0; equivale a 12-17 en 1-based).

**Intento de falsificación**

1. **GGGGG**: una carrera de 5 iguales en 50 nt es común. Para una base cualquiera, la probabilidad de una carrera de 5 iguales en una ventana dada es 4·(1/4)^5 ≈ 1/256. Con unas 46 ventanas, la probabilidad de que aparezca al menos una carrera de 5 iguales en una secuencia aleatoria es del orden de 15-20%. Que sea GGGGG en particular tiene probabilidad ≈ 4-5%, pero eso no lo distingue del azar, porque cualquier base produciría el mismo tipo de hallazgo. Es ruido.
2. **CCTCCC**: la probabilidad de ese 6-mer concreto en una ventana es 1/4096, así que en ~45 ventanas da ≈ 1%. Pero se eligió a posteriori entre los 4096 hexámeros posibles, sin hipótesis previa. Al contar todos los hexámeros, algún par de este tipo aparece casi siempre. Es un efecto de "mirar en todas partes" (look-elsewhere), no evidencia de patrón.
3. No hay repetición en tándem significativa ni contexto biológico que dé peso a estos tramos, como señala el EXPLORER.
4. Ningún motivo aparece más de una vez, así que no hay recurrencia que sugiera estructura.

**Conclusión**

El hallazgo no resiste la falsificación: ambos tramos son coincidencias esperables en una secuencia aleatoria de 50 pb, y el EXPLORER tiene razón al descartarla. Que describiera bien lo que vio no basta para sostener un patrón.

DESCARTADO

**Estado final:** DESCARTADO

## seq_012
**Explorer:** Sí, hay algo que vale la pena investigar. El motivo **TGTCGG** aparece **6 veces** (posiciones ~6, 17, 28, 40, 50 y 61), con separaciones casi regulares de ~11 nt (10-12). Eso sugiere una **repetición en tándem degenerada de periodo ~11 pb**, con variantes como TTGTCGGAAGT y GTTGTCGGA, y no solo una coincidencia puntual.

Es más notable que los casos de seq_024 y seq_003, porque un hexámero concreto repetido 6 veces en ~72 nt es muy improbable por azar. Sin embargo, la repetición surgió de inspeccionar la secuencia, así que conviene confirmarla con un análisis de periodicidad y comparar con el azar (un barajado de la secuencia) antes de darle significado biológico.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T. Tiene 73 nt, no 72 como dice el EXPLORER.
- **count_motif (TGTCGG):** 6 apariciones, en las posiciones 0-based 5, 16, 27, 39, 49 y 60. Coinciden con las del EXPLORER (que usa numeración 1-based). Las separaciones entre inicios son 11, 11, 12, 10 y 11 nt.

**Intentos de falsificación**

1. **¿Coincidencia por azar?** Con un modelo aleatorio simple, un hexámero concreto aparece en una posición con probabilidad aproximada de 1/4096, así que en ~68 posiciones se esperarían ~0,017 apariciones. Seis apariciones tienen probabilidad del orden de 10⁻¹³. Aunque el hexámero se eligió a posteriori entre 4096 posibles (factor de ~4000), la cifra sigue muy por debajo de lo razonable. Si se tiene en cuenta la composición sesgada hacia T y G, la probabilidad sube algo, pero no lo suficiente para explicarlo.
2. **¿Artefacto de un único motivo elegido a ojo?** Las copias no son idénticas: aparecen variantes como TGTCGGAAGTT, TGTCGGAATG y TGTCGGAGAAC. Eso encaja con la descripción de una repetición degenerada y no con un conteo casual de un único k-mero.
3. **¿Periodicidad real?** Es la parte más débil. Solo hay 5 intervalos, con variación de 10 a 12 nt. Con tan pocos datos, la "periodicidad ~11" es una descripción, no una prueba. No hice un test de periodicidad ni un barajado de la secuencia, porque mis herramientas no lo permiten, así que el control frente al azar es analítico y no empírico.
4. **¿Significado biológico?** No lo evalúo. El EXPLORER lo sugiere, pero no hay nada en los datos que lo respalde.

**Veredicto**

El hallazgo central, que TGTCGG (con variantes) se repite 6 veces en 73 nt de forma no atribuible al azar, resiste mis intentos de falsificación. No afirmo nada sobre la periodicidad exacta de 11 pb ni sobre su función, que quedan sin confirmar.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_002
**Explorer:** No veo nada que justifique investigación profunda en seq_002 (50 pb). El tramo más llamativo es la homopolimería **TTTTT** (posiciones ~13-17), que es común en secuencias aleatorias de esa longitud. No encuentro repeticiones en tándem largas, palíndromos notables ni motivos recurrentes con significado claro. Recomiendo descartarla, salvo que aparezca contexto biológico que dé peso a esos tramos.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida y contiene solo A, C, G y T.
- **count_motif** con el motivo TTTTT: aparece **1 vez**, en la posición 12 (base 0), es decir, la posición 13 en notación 1-based. Esto coincide con la descripción del EXPLORER (~13-17).

**Intentos de falsificación**

1. **Es una sola ocurrencia.** No hay recurrencia que sugiera un motivo funcional.
2. **Una homopolimería de 5 en 50 pb es esperable por azar.** Con 4 bases equiprobables, la probabilidad de una carrera de exactamente 5 iguales que empiece en una posición dada es de 1/4^5 ≈ 1/1024. Hay unas 46 posiciones de inicio posibles por base, así que la probabilidad aproximada de encontrar al menos una carrera de 5 de alguna base es de alrededor de 0,15–0,2. Es decir, es un hallazgo corriente en una secuencia aleatoria de esta longitud.
3. **El EXPLORER tiene razón en lo que describe**, pero eso no basta para sobrevivir. Lo que describe es un evento ordinario, no un patrón.
4. **Límite de mi análisis:** solo probé TTTTT. No medí repeticiones en tándem, palíndromos ni otros motivos, así que no puedo confirmar por herramienta la ausencia de esos patrones. Sin embargo, nada en la secuencia sugiere que alguno de ellos sea significativo, y el hallazgo que se propone no resiste la falsificación.

**Conclusión:** el único patrón candidato es una carrera de 5 T que el azar explica sin problema. No hay evidencia de estructura real.

DESCARTADO

**Estado final:** DESCARTADO

## seq_038
**Explorer:** **Sí, hay algo que merece investigación.** El hexámero **CCGCGG** aparece **4 veces** (posiciones 4, 15, 26 y 37, base 1), con separaciones exactamente iguales de **11 nt**. Eso indica una repetición en tándem degenerada de periodo 11, con unidad consenso CCGCGGTC-NN-TT (las variantes son CCGCGGTCGTT, CCGCGGTCCAT, CCGCGGTCACC y CCGCGGTCAAG).

El hallazgo tiene un precedente en seq_012, que también presentaba una repetición de periodo ~11, aunque aquí la posición exacta de los cuatro hexámeros es más regular. Como cautela, CCGCGG es rico en GC y corresponde a una diana de SacII, así que su frecuencia de base es algo mayor de lo que sugiere un modelo uniforme. Aun así, cuatro copias equiespaciadas no son lo esperable al azar en 51 nt.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida (solo A, C, G, T).
- **count_motif** con CCGCGG: 4 apariciones en índices 0-based 3, 14, 25 y 36, es decir, posiciones 4, 15, 26 y 37 en base 1. Coinciden con el EXPLORER. Las separaciones son 11 nt en los tres intervalos. La longitud es 51 nt.

**Intentos de falsificación**

1. **Sesgo de composición (GC):** la secuencia es rica en G/C, en torno al 60 % según mi recuento manual aproximado. Con p(G)=p(C)≈0.30, la frecuencia esperada de CCGCGG en 46 ventanas es λ≈0.03, no 0.011. Aun así, P(≥4) ≈ λ⁴/24 es del orden de 10⁻⁷. El sesgo no explica el hallazgo.
2. **Selección post hoc (look-elsewhere):** el EXPLORER buscó entre ~4096 hexámeros. Incluso con esa corrección, la probabilidad de que algún hexámero aparezca ≥4 veces por azar es bajo, del orden de 10⁻³. Es una señal que sobrevive a la corrección, aunque no enorme.
3. **Unidad conservada real:** el motivo que realmente se repite es el octámero CCGCGGTC, presente en las 4 copias (posiciones 4, 15, 26 y 37). La parte variable es de 3 nt (GTT, CAT, ACC, AAG). Esto es más sólido que un hexámero aislado. Matizo una imprecisión del EXPLORER: "TT" en el consenso solo aparece en una copia; la parte variable es más heterogénea.
4. **Precedente en seq_012:** no cuenta como evidencia. Es un argumento de analogía que no altera el cálculo de esta secuencia.
5. **Interpretación biológica:** CCGCGG es una diana de SacII. Que sea una diana de restricción no implica función, y no evalúo eso. Lo que evalúo es si la repetición es estadísticamente anómala.

**Límites**

- La secuencia es corta (51 nt), y mis estimaciones de frecuencia son aproximadas porque la composición la conté a ojo.
- Un período de 11 con solo 8 nt conservados es un patrón débil en sentido estricto. Lo que lo sostiene es el recuento exacto de 4 copias del octámero con separaciones iguales.

El patrón resiste los intentos de falsificación razonables: composición, búsqueda entre muchos motivos y error de interpretación. Lo describo como una repetición estadísticamente improbable de CCGCGGTC con período ~11, no como una estructura funcional demostrada.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_033
**Explorer:** **No hay nada que justifique investigación profunda en seq_033.** Contiene una homopolimería GGGGG (posiciones 8-12) y varios sitios de restricción: CTGCAG (PstI, posiciones 15-20), CCTGCAGG (SbfI, 14-21) y GAGCTC (SacI, 33-38). No encuentro repeticiones en tándem ni recurrencias de motivos largos.

Los sitios de restricción son motivos palindrómicos comunes y, en 50 pb, su aparición no es sorprendente. Que estén agrupados sugiere más bien un fragmento diseñado, como un sitio de clonación, que una estructura biológica inusual; eso no es un hallazgo para esta campaña. **Recomiendo descartarla.**

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida y solo contiene A, C, G y T.
- **count_motif:** cada motivo aparece una sola vez. El tool devuelve posiciones base 0, así que las convierto a base 1 para comparar con el EXPLORER:
  - GGGGG: índice 7 → posiciones 8–12. Coincide.
  - CTGCAG: índice 14 → posiciones 15–20. Coincide.
  - CCTGCAGG: índice 13 → posiciones 14–21. Coincide.
  - GAGCTC: índice 32 → posiciones 33–38. Coincide.

Las coordenadas del EXPLORER son correctas, así que no hay error de transcripción.

**Intentos de falsificación**

1. **Homopolimería GGGGG:** una carrera de 5 G en ~46 posibles ventanas tiene probabilidad aproximada de 46 × (1/4)^5 ≈ 4% para G sola. Es poco frecuente pero no excepcional en 50 pb, y no es una repetición en tándem.
2. **Sitios de restricción:** un hexámero palindrómico concreto tiene probabilidad aproximada de 1/4096 por posición, es decir, ~1% en 45 posiciones. Pero hay muchos sitios posibles, así que encontrar alguno es esperable. CTGCAG y CCTGCAGG son el mismo sitio anidado (PstI dentro de SbfI), así que no son dos hallazgos independientes. Quedan realmente dos eventos: PstI/SbfI y SacI.
3. **Agrupamiento:** los sitios están en 14–38, pero no he hecho una prueba estadística formal de agrupamiento. Su lectura como "fragmento diseñado" es una interpretación no contrastada. Podría ser diseño, pero también coincidencia.
4. **Ausencia de otros patrones:** el EXPLORER no encontró repeticiones ni motivos recurrentes, y no tengo evidencia que lo contradiga.

**Conclusión**

No hay un patrón que resista la falsificación. Cada observación es individualmente común en 50 pb: una carrera corta de G y sitios de restricción de frecuencia esperable. El agrupamiento es la única señal algo llamativa, pero no es suficiente para distinguirla del azar, y la interpretación de "diseño" no está probada. El EXPLORER también concluyó lo mismo.

DESCARTADO

**Estado final:** DESCARTADO

## seq_006
**Explorer:** **No hay nada que justifique investigación profunda en seq_006.** La secuencia (50 pb) contiene un tramo TTTT (posiciones 30-33), y los motivos ACGT (8-11) y TCGA (35-38) son palíndromos cortos. Los dos AGGAC (posiciones 5 y 43) están separados por ~38 nt, así que no forman una repetición en tándem. Todo esto es esperable por azar en una secuencia de esta longitud, y no veo estructura ni recurrencia que lo contradiga. **Recomiendo descartarla.**

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida y contiene solo A, C, G y T.
- **count_motif** (el tool devuelve posiciones base 0; las convierto a base 1 para compararlas con el EXPLORER):
  - AGGAC: 2 apariciones, en 5 y 43. Coincide con el reporte.
  - TTTT: 1 aparición, en 30. Coincide.
  - ACGT: 1 aparición, en 8. Coincide.
  - TCGA: 1 aparición, en 35. Coincide.

Las posiciones del EXPLORER son correctas, así que el problema no está en el conteo.

**Intentos de falsificación**

1. **La repetición AGGAC podría ser coincidencia.** Hay 1024 posibles pentámeros y unas 46 ventanas en 50 nt. El número esperado de pares de pentámeros idénticos en la secuencia es alrededor de 1, así que encontrar *alguna* repetición de 5 letras es casi lo normal. Además, las dos copias están separadas por unos 38 nt y no forman un tándem. No hay evidencia de recurrencia significativa.
2. **TTTT podría ser ruido.** La probabilidad de un tetranucleótido concreto en una ventana dada es 1/256. Con unas 47 ventanas, se esperan alrededor de 0.18 apariciones, así que una sola aparición es algo esperable. No es un hallazgo.
3. **ACGT y TCGA son palíndromos cortos.** Son frecuentes por azar, y por sí solos no indican estructura (por ejemplo, un sitio de restricción o una horquilla). No hay evidencia de estructura secundaria ni de un sitio funcional que lo sugiera.
4. **Sobre interpretación:** el EXPLORER no propone ningún mecanismo ni contexto biológico que dé peso a estos motivos. Describir los motivos bien no los convierte en un patrón.

**Veredicto**

Ninguno de los motivos supera lo que se esperaría por azar en 50 nt, y el EXPLORER describe correctamente lo que se ve. No hay patrón que resista la falsificación. Estoy de acuerdo con descartar seq_006.

DESCARTADO

**Estado final:** DESCARTADO

## seq_010
**Explorer:** **Sí, hay un hallazgo que merece investigación.** El hexámero **CTAAAG** aparece **6 veces** (posiciones 5, 14, 24, 33, 44 y 53), con separaciones de 9, 10, 9, 11 y 9 nt. Todas las copias comparten el heptámero **CTAAAGA**, así que parece una repetición en tándem degenerada de periodo ~9-10.

La secuencia es rica en A/T, lo que eleva la frecuencia esperada de CTAAAG. Aun así, seis copias casi equiespaciadas en 67 nt siguen siendo muy improbables por azar, aunque el motivo se eligió a posteriori. Conviene confirmarlo con un barajado de la secuencia antes de atribuirle significado biológico.

**Critic:** **Qué calculé**

1. **check_alphabet**: la secuencia es válida y solo contiene A, C, G y T.
2. **count_motif** para CTAAAG: 6 ocurrencias en posiciones 0-based 4, 13, 23, 32, 43 y 52. Coinciden con las posiciones 1-based que dio el EXPLORER (5, 14, 24, 33, 44, 53), así que su conteo es correcto.

**Intentos de falsificación**

- **Longitud:** la secuencia tiene 67 nt, no 70. Las separaciones entre copias (9, 10, 9, 11, 9) sí son correctas.
- **Heptámero compartido:** verifiqué a mano que las seis copias comparten CTAAAGA. No hay solapamientos.
- **Composición (cálculo a mano, sin herramienta):** A = 35, T = 10, C = 13, G = 9. Con esas frecuencias, p(CTAAAG) ≈ 0.19·0.15·0.52³·0.13 ≈ 5.5·10⁻⁴. Con ~62 ventanas, el número esperado es ≈ 0.03. Observar 6 es muy improbable bajo un modelo independiente con esa composición. La riqueza en A/T no lo explica.
- **Múltiples comparaciones:** el motivo se eligió a posteriori entre 4096 hexámeros. Aun así, la probabilidad de que algún hexámero llegue a 6 copias por azar sigue siendo baja, del orden de 10⁻³ o menos, porque el hexámero más probable (AAAAAA) tiene un número esperado de ≈1.3.

**Limitaciones que no pude cerrar**

- No tengo herramienta de barajado ni de modelo de Markov, así que el test de referencia que pide el EXPLORER no está hecho. Un modelo de orden 1-2 con las A-runs podría subir la expectativa de CTAAAG más de lo que estimé con el modelo independiente.
- Las copias no son idénticas: la parte posterior varía (ATAC, AACA, ACAC, ACGT). Es una repetición degenerada, no un motivo fijo.
- La secuencia es corta (67 nt). Eso limita la potencia estadística y hace más fácil sobreinterpretar.
- Nada de esto demuestra función biológica. Solo indica que la repetición no se explica bien por composición independiente.

**Conclusión:** la falsificación no logra explicar el patrón con azar simple de composición ni con la corrección por multiplicidad. Lo doy por sobreviviente como patrón estadístico no aleatorio, aunque provisional hasta que se haga el barajado o un modelo de Markov.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_018
**Explorer:** **No hay nada que justifique investigación profunda en seq_018.** La secuencia (50 pb) no tiene repeticiones en tándem ni motivos recurrentes largos.

Solo encuentro coincidencias cortas esperables por azar: GCGC aparece dos veces (posiciones 22-25 y 38-41, separadas por 16 nt, sin formar tándem), y CCGG aparece en 5-8 y en 6-9 de forma solapada con GCCGGG. Estos motivos son frecuentes en 50 pb.

Recomiendo **descartar seq_018**.

**Critic:** **Qué calculé:**

- **check_alphabet:** la secuencia es válida y contiene solo A, C, G y T.
- **count_motif, GCGC:** 2 apariciones, en las posiciones 21 y 37 (base 0). En notación 1-based son 22-25 y 38-41, lo que coincide con el EXPLORER. Están separadas por 16 nt, sin formar tándem.
- **count_motif, CCGG:** 1 aparición, en la posición 4 (base 0), es decir, 5-8 en 1-based. El EXPLORER dice que también aparece en 6-9, pero esa ventana es CGGG, no CCGG. Su afirmación es incorrecta.

**Intentos de falsificación:**

1. **Azar:** en 50 pb hay unas 47 ventanas de 4 nt. Con 256 posibles 4-mers, el número esperado de un 4-mer concreto es de alrededor de 0,18. Ver 2 copias de GCGC no es extraordinario, y el 4-mer sin contexto no sugiere nada.
2. **Tándem o estructura:** GCGC no forma repetición en tándem. La separación de 16 nt no encaja con un patrón periódico.
3. **Error del EXPLORER:** su lectura de CCGG contiene un error (cuenta dos solapamientos donde hay uno). Eso no cambia la conclusión, pero reduce la fiabilidad de su descripción.
4. **Señal residual:** no encuentro un motivo más largo o recurrente que sobreviva a estas pruebas.

El hallazgo del EXPLORER (solo coincidencias cortas esperables por azar) se sostiene en lo esencial, aunque con un error en el recuento de CCGG. No hay patrón que el azar no explique.

DESCARTADO

**Estado final:** DESCARTADO

## seq_030
**Explorer:** **Hay algo menor, pero probablemente sin relevancia.** En seq_030 (50 pb) veo una palíndromo CCTCGAGG (posiciones 19-26), que contiene la diana de XhoI (CTCGAG, posiciones 20-25), igual que en seq_024.
El patrón más específico es una repetición invertida: CACTCC (15-20) y GGAGTG (25-30) son complementarios inversos, con un espaciador de 4 nt (TCGA). Forma una horquilla de tallo corto y bucle muy ajustado.
Con 50 pb, un palíndromo de 8 pb y una horquilla de tallo 6 son poco frecuentes, pero no excepcionales, y no hay repeticiones en tándem ni recurrencia. Recomiendo descartarla, salvo que aparezca contexto biológico que le dé sentido a la horquilla.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G, T.
- **count_motif:** cada motivo aparece una sola vez, y las posiciones (base 0 en la herramienta) coinciden con las del EXPLORER en base 1:
  - CTCGAG (diana XhoI): posición 20-25.
  - CCTCGAGG (palíndromo): posición 19-26.
  - CACTCC: posición 15-20.
  - GGAGTG: posición 25-30.

Verifiqué a mano la estructura, que las herramientas no calculan. CACTCC y GGAGTG son reverso-complementarios. El tallo es de 6 pb (C15-G30, A16-T29, C17-G28, T18-A27, C19-G26, C20-G25) y el bucle es TCGA (21-24). Ese bucle es a su vez palindrómico, así que la horquilla es real como estructura.

**Intentos de falsificación**

1. **Es real, pero lo esperable en azar.** Con 50 nt, un palíndromo de 8 pb tiene unas 43 ventanas × 1/256 ≈ 0,17 apariciones esperadas. Encontrar uno tiene probabilidad aproximada de 15%. Este cálculo lo hice mentalmente, no con la herramienta.
2. **La diana XhoI no aporta nada.** CTCGAG es un 6-mero. Su frecuencia esperada en 50 nt es unas 0,01 veces por secuencia. Que aparezca aquí es coincidencia y no tiene significado por sí misma.
3. **La horquilla es corta y de bucle mínimo.** Un tallo de 6 pb con bucle de 4 nt es común en secuencias aleatorias. Con bucles de 3 a 8 nt y todos los centros posibles, la probabilidad de encontrar al menos una horquilla así en 50 nt es de orden de varios por ciento o más. Es una estimación aproximada, no un valor calculado con la herramienta.
4. **La comparación con seq_024 no basta.** Que aparezca la misma diana en otra secuencia no es recurrencia de un patrón. Solo implica que comparten un 6-mero frecuente.
5. **Sin contexto biológico ni función asociada.** El EXPLORER lo reconoce él mismo. No hay repetición en tándem, ni motivo recurrente, ni significado funcional que lo distinga del ruido.

**Conclusión**

Los motivos están bien identificados y las posiciones son correctas. Sin embargo, el palíndromo, la diana XhoI y la horquilla de tallo 6 con bucle 4 son consistentes con el azar en una secuencia de 50 pb. No hay evidencia que el azar no explique. El EXPLORER describió bien lo que vio, pero eso no basta para sobrevivir a la falsificación.

DESCARTADO

**Estado final:** DESCARTADO

## seq_035
**Explorer:** **Sí, hay un patrón que merece investigación.** El heptámero **CAGAAAC** aparece **6 veces** (posiciones 5, 14, 23, 32, 43 y 53), con separaciones de 9, 9, 9, 11 y 10 nt. Forma una repetición en tándem degenerada de periodo ~9-10, con un núcleo AGAAAC conservado. Bajo un modelo independiente con la composición rica en A de esta secuencia, el número esperado de copias es ≈0,01, así que el patrón es muy improbable por azar. Como en seq_012, lo elegí a posteriori, y la riqueza en A favorece los k-meros con poliA, por lo que falta un control con barajado o modelo de Markov antes de darle significado biológico.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia solo contiene A, C, G y T.
- **count_motif (CAGAAAC):** 6 apariciones en las posiciones 5, 14, 23, 32, 43 y 53 (1-based). Coinciden con lo que reportó el EXPLORER, así que su conteo y sus posiciones son correctos.
- **count_motif (AGAAAC):** 6 apariciones, en las mismas posiciones. Todo el heptámero es el núcleo AGAAAC precedido de C.
- **count_motif (AAAC):** 6 apariciones, todas dentro de AGAAAC. No hay AAAC fuera de ese contexto.

**Intentos de falsificación**

1. **Error de conteo o de interpretación:** descartado. Los conteos y las separaciones son correctos.
2. **Azar con composición simple:** la composición es ~42% A, ~23% C, ~15% G. Con esas frecuencias, el número esperado de CAGAAAC en ~63 posiciones es ≈0,016, así que 6 copias son muy improbables. Aun corrigiendo por las ~16 000 heptámeros posibles (look-elsewhere), el resultado sigue siendo muy improbable bajo este modelo.
3. **Selección a posteriori:** el EXPLORER eligió el motivo después de mirar la secuencia. Esto no invalida el resultado, pero sí lo hace menos fuerte como hallazgo independiente.
4. **Un solo elemento repetido, no seis eventos:** las 6 copias son variantes de una misma unidad. No son evidencia independiente de seis veces.
5. **Control nulo insuficiente:** el modelo de composición es el más crudo. No he hecho barajado ni un modelo de Markov de orden 2–3, que es precisamente lo que el EXPLORER pedía. Un sesgo de dinucleótidos o de poliA podría producir parte de este patrón, y no puedo descartarlo con mis herramientas actuales.
6. **Tamaño de muestra:** 69 nt es muy corto. Cualquier conclusión biológica sería prematura.

**Conclusión**

El patrón resiste mis intentos de falsificación frente al modelo de composición: el conteo es correcto y es muy improbable bajo azar simple. Lo que no está establecido es que sea biológicamente significativo: falta el control con Markov o barajado, la secuencia es muy corta y el motivo se eligió a posteriori. Así que sobrevive como regularidad estadística dentro de esta secuencia, condicionado a que un control de orden superior no lo explique.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_021
**Explorer:** **No hay nada que justifique investigación profunda en seq_021.** Solo veo coincidencias cortas que el azar produce con facilidad en 50 pb: el tetranucleótido GGTC aparece dos veces (posiciones 4-7 y 46-49), separado por más de 35 nt, así que no forma tándem. También hay un sitio palindrómico CTTAAG (posiciones 35-40, diana de AflII), que es frecuente por azar.

Recomiendo **descartar seq_021**. Este cálculo lo hice a mano, sin herramientas, así que las frecuencias son aproximadas.

**Critic:** **Qué calculé**

1. **check_alphabet**: la secuencia es válida y solo contiene A, C, G y T.
2. **count_motif GGTC**: 2 apariciones, en las posiciones 4-7 y 46-49 (1-based). Coincide con el EXPLORER.
3. **count_motif CTTAAG**: 1 aparición, en las posiciones 35-40. Coincide con el EXPLORER.

**Intento de falsificación**

- **Tándem:** las dos copias de GGTC están separadas unos 38 nt entre sí (inicio a inicio, 42 nt). No hay repetición en tándem ni estructura de repetición corta.
- **Expectativa por azar:** en 50 pb hay unas 47 ventanas de 4 nt. Con 256 tetranucleótidos posibles, cada uno se espera unas 0,18 veces de media. Ver dos copias de GGTC es poco llamativo, sobre todo porque hay muchos tetranucleótidos posibles. Para un hexámero (4096 posibles, ~0,01 esperados por secuencia) aparecer una vez es, simplemente, normal.
- **CTTAAG:** es un palíndromo real (su complemento inverso también es CTTAAG), pero eso no lo hace significativo. Es una diana común de enzima de restricción y aparece aleatoriamente con frecuencia en secuencias de este tamaño.
- **Ausencia de otras señales:** no encuentro agrupación, repetición ni motivo recurrente que sugiera función o estructura.

**Conclusión**

Los hallazgos del EXPLORER son correctos en posición y conteo, pero no hay ningún patrón que resista la falsificación. Son coincidencias esperables por azar en 50 pb. El EXPLORER señaló que su cálculo fue a mano, pero las posiciones se verificaron con herramientas y no cambian la conclusión.

DESCARTADO

**Estado final:** DESCARTADO

## seq_039
**Explorer:** **No hay nada que justifique investigación profunda en seq_039.** Los motivos repetidos son cortos y esperables por azar en 50 pb: CCT aparece tres veces (posiciones 7-9, 11-13 y 48-50) sin formar tándem, y TTT aparece dos veces (30-32 y 43-45) separado por más de 10 nt. Los demás motivos (CTAG en 14-17, GGG en 24-26) son frecuentes en secuencias aleatorias de esta longitud. No veo repeticiones en tándem, palíndromos largos ni estructura inusual. Recomiendo **descartarla**.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida y contiene solo A, C, G y T.
- **count_motif** (posiciones 0-based de la herramienta):
  - CCT: 3 veces, en 6, 10 y 47. En base 1 son 7, 11 y 48, tal como dice el EXPLORER.
  - TTT: 2 veces, en 29 y 42 (base 1: 30 y 43). Coincide.
  - CTAG: 1 vez, en 13 (base 1: 14). Coincide.
  - GGG: 1 vez, en 23 (base 1: 24). Coincide.

Las posiciones del EXPLORER son correctas, así que el problema no está en el conteo sino en la interpretación.

**Intentos de falsificación**

1. **Azar en una secuencia corta.** Un trímero concreto tiene probabilidad 1/64 en cada posición. En 48 posiciones, el número esperado de CCT es unos 0,75. Ver 3 tiene una probabilidad de aproximadamente 4% bajo Poisson. Para TTT, ver 2 tiene unos 17%. Son valores marginales y no significativos.
2. **Corrección por comparaciones múltiples.** Hay 64 trímeros posibles y varios k-meros que se pueden mirar. Con esa cantidad de pruebas, un 4% no sobrevive sin ajuste. Si se corrige, CCT tampoco es significativo.
3. **Ningún motivo sobresale.** CTAG y GGG aparecen una sola vez, así que no aportan nada.
4. **Estructura espacial.** Hay un punto que el EXPLORER no mencionó del todo bien. Las dos primeras CCT forman CCT**G**CCT, una casi repetición con un nt de separación. Eso no es un tándem exacto, pero es lo más cercano a una estructura en la secuencia. Aun así, un heptámero con un espaciador aparece por azar con frecuencia en 50 pb y no basta para justificar una investigación.

**Conclusión**

El conteo es correcto. Lo que hay son motivos cortos con frecuencias compatibles con el azar, sin tándems exactos, sin palíndromos largos y con una casi repetición que tampoco es excepcional. El hallazgo no resiste la falsificación.

DESCARTADO

**Estado final:** DESCARTADO

## seq_022
**Explorer:** **Sí, hay un patrón que merece investigación.** El octámero **AATCTCTG** aparece 4 veces (posiciones 5, 17, 29 y 39), con separaciones de 12, 12 y 10 nt, lo que sugiere una repetición en tándem degenerada de periodo ~11-12. Las variantes posteriores son TGTTTA, CCCA, TCAA y TGCC. La secuencia es rica en A/T, lo que aumenta la frecuencia esperada de motivos como este, así que antes de darle significado habría que hacer un control con barajado o un modelo de Markov. Los recuentos son manuales (sin herramienta) y deben confirmarse con `count_motif`.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida y solo contiene A, C, G y T.
- **count_motif** para AATCTCTG: 4 apariciones, en las posiciones 0-based 4, 16, 28 y 38 (5, 17, 29 y 39 en 1-based). Coinciden con lo que reportó el EXPLORER, así que su conteo manual es correcto.

**Intentos de falsificación**

1. **Error de conteo o solapamiento:** descartado. Las cuatro copias son exactas y no se solapan.
2. **Composición AT:** la secuencia tiene unos 33 de 54 nt en A/T (~61%). Con esa composición, la probabilidad de una copia exacta de AATCTCTG en una ventana es del orden de 2×10⁻⁵. Con 47 ventanas, el número esperado de apariciones es ~10⁻³, así que 4 copias serían muy improbables. Esto es una estimación analítica con un modelo de orden cero, no un barajado; un control con permutaciones o Markov sigue pendiente.
3. **Búsqueda entre muchos motivos (look-elsewhere):** el EXPLORER eligió el octámero a posteriori entre 65.536 posibles. Aun corrigiendo por eso, la probabilidad de que algún octámero aparezca 4 veces por azar sigue siendo baja.
4. **"Tándem degenerada de periodo ~11-12":** esta afirmación está sobrestimada. Los espaciadores entre copias son distintos (4, 4 y 2 nt) y las distancias de inicio a inicio son 12, 12 y 10. No hay un periodo constante ni una unidad alineada más allá del octámero. Las variantes TGTTTA, CCCA, TCAA y TGCC son flancos no repetidos, no una repetición degenerada demostrada.
5. **Significado biológico:** no está establecido. Con 54 nt y solo 4 copias, no hay base para atribuirle función.

**Conclusión**

El recurrencia exacta de AATCTCTG resiste la falsificación con el modelo nulo sencillo que pude estimar y el conteo está verificado. Lo que no resiste es la interpretación de tándem de periodo fijo. El hallazgo se sostiene solo como "octámero repetido 4 veces más de lo esperado", y debe confirmarse con un barajado antes de darle más peso.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_028
**Explorer:** **No hay nada que justifique investigación profunda en seq_028.** Es una secuencia de 50 pb sin repeticiones en tándem ni motivos recurrentes. Los hallazgos son motivos cortos y comunes: una carrera CCCC (posiciones 11-14), el palíndromo TAATTA (39-44) y TATA (34-37). Recomiendo **descartarla**. Este análisis es manual, sin herramientas, así que las posiciones son aproximadas.

**Critic:** **Qué calculé:**
- **check_alphabet:** la secuencia es válida y solo contiene A, C, G, T.
- **count_motif** para cada motivo que reporta el EXPLORER:
  - **CCCC:** 1 aparición, posición 10 (base 0), es decir, 11-14 en base 1.
  - **TATA:** 1 aparición, posición 33 (base 0), es decir, 34-37 en base 1.
  - **TAATTA:** 1 aparición, posición 38 (base 0), es decir, 39-44 en base 1.

**Intentos de falsificación:**
1. **Ruido/azar:** En una secuencia de 50 pb, un 4-mer concreto se espera unas 47/256 ≈ 0,18 veces por posición de inicio, así que encontrar CCCC, TATA o TAATTA una vez no requiere explicación. Un tetrámero aparece por azar con frecuencia; TAATTA (6 pb) es algo menos común, pero con una sola aparición no distingue nada.
2. **Repetición o recurrencia:** Cada motivo aparece una sola vez. No hay repetición en tándem ni recurrencia que sugiera una señal.
3. **Error de interpretación:** Las posiciones del EXPLORER son correctas si se toman en base 1; el tool usa base 0. Que TAATTA sea palindrómico es cierto, pero los palíndromos cortos también son esperables al azar.
4. **Afirmación del EXPLORER:** "No hay nada que justifique investigación profunda" se sostiene. Sus observaciones son reales, pero son exactamente lo que se esperaría en cualquier secuencia aleatoria de ese tamaño.

**Conclusión:** No sobrevive ningún patrón que el azar no explique. El EXPLORER describió bien lo que vio, pero lo que vio no es un patrón.

DESCARTADO

**Estado final:** DESCARTADO

## seq_023
**Explorer:** **No hay nada que merezca investigación profunda en seq_023.** Lo más llamativo es el microsatélite corto **(TG)₃ = TGTGTG** (posiciones 21-26), además de una homopolimería **TTTT** (16-19). Son motivos cortos y frecuentes en secuencias aleatorias de 50 pb. Los palíndromos ACGT (11-14), GTAC (9-12) y TGCA (42-45) tampoco son excepcionales. Recomiendo descartarla.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida y solo contiene A, C, G y T.
- **count_motif** sobre los motivos que citó el EXPLORER:
  - TGTGTG: 1 aparición, en la posición 21 (1-based).
  - TTTT: 1 aparición, en la posición 16.
  - ACGT: 1 aparición, en la posición 11.
  - GTAC: 1 aparición, en la posición 9.
  - TGCA: 1 aparición, en la posición 42.

Las posiciones coinciden con las que dio el EXPLORER, así que su descripción es correcta. Eso no basta para validar el hallazgo.

**Intento de falsificación**

1. **Todo aparece una sola vez.** Ningún motivo se repite, así que no hay una estructura repetitiva ni una familia de motivos que sugiera función o diseño.
2. **Los motivos son demasiado comunes para ser informativos.** En 50 pb hay unos 47 4-meros posibles por hebra y 256 4-meros distintos, así que casi siempre aparecerá alguno en cualquier secuencia. Una homopolimería de 4 (TTTT) o un tándem corto como (TG)₃ también son frecuentes al azar.
3. **Los palíndromos ACGT, GTAC y TGCA son esperables.** Son secuencias autocomplementarias de 4 pb, y su aparición en 50 pb no distingue nada.
4. **(TG)₃ es mínimo.** Solo son tres repeticiones del dinucleótido, justo en el umbral de lo que aparece por azar.
5. **Limitación:** no tengo una herramienta que calcule una significancia frente a un modelo nulo. El argumento anterior se basa en frecuencias esperadas, no en un test formal. Aun así, ninguna de las señales supera lo que cabe esperar en una secuencia aleatoria de este tamaño.

**Conclusión:** el hallazgo es ruido o coincidencia. No hay un patrón que resista la falsificación.

DESCARTADO

**Estado final:** DESCARTADO

## seq_011
**Explorer:** **No veo nada que justifique investigación profunda en seq_011** (50 pb). No encuentro repeticiones en tándem ni motivos recurrentes. Lo más llamativo son el tramo alterno **ATATAG** (posiciones ~7-15, con TATA y ATAT solapados) y la homopolimería **CCCC** (35-38), ambos esperables en 50 pb. Recomiendo **descartarla**. Este análisis es manual, sin herramientas, así que las posiciones son aproximadas.

**Critic:** **Qué calculé**

1. **check_alphabet**: la secuencia es válida y solo contiene A, C, G y T.
2. **count_motif** sobre los motivos que el EXPLORER señaló:
   - **ATATAG**: 1 aparición, en la posición 5 (0-based).
   - **CCCC**: 1 aparición, en la posición 34 (0-based).
   - **ATAT**: 2 apariciones, en las posiciones 5 y 11 (0-based).

**Por qué el hallazgo no sobrevive**

- **No hay recurrencia real.** ATATAG aparece una sola vez. Con 50 pb y un motivo de 6 bases, la expectativa por azar de encontrarlo es de aproximadamente 45 × 4⁻⁶ ≈ 0,07, pero como aparece una vez no hay nada que comparar.
- **ATAT (2 veces) es un artefacto de solapamiento.** Las dos copias están dentro del mismo tramo ATATAG/ATATG. Es un único evento, no dos hallazgos independientes.
- **CCCC es una homopolimería corta.** Una carrera de 4 iguales en 50 pb es un suceso común por azar para cualquier base. No es una señal.
- **El EXPLORER tiene razón en lo esencial.** No hay repeticiones en tándem ni motivos recurrentes. Sus posiciones eran aproximadas (dijo ~7-15 para ATATAG, y la posición real es 6-11 en 1-based), pero el error no cambia la conclusión.
- **Mi análisis no tiene un patrón que falsificar.** Lo que queda son eventos individuales y esperables en una secuencia de este tamaño. Un solo tramo rico en AT o una corrida corta de C no bastan para hablar de un patrón distinguible del azar.

**Veredicto:** el patrón es demasiado débil para distinguirlo del azar en 50 pb.

DESCARTADO

**Estado final:** DESCARTADO

## seq_034
**Explorer:** **Hay algo menor, pero no es significativo.** Contando a mano (50 nt, sin herramientas), **ATG** aparece 4 veces (posiciones 8, 13, 27 y 33). Con composición A/T algo sesgada, el esperado es ~1, así que P(≥4) ≈ 0,02, y no sobrevive a la corrección por los 64 trímeros posibles. El tetrámero **ATGAAA** se repite en las posiciones 8 y 27 (separación de 19 nt, sin tándem), y **CATATG** (24-29) contiene una diana de NdeI. Estos hallazgos son coincidencias esperables en 50 pb, así que recomiendo **descartar seq_034**. Los recuentos son manuales y deberían confirmarse con `count_motif`.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida (solo A, C, G, T).
- **count_motif:** los recuentos del EXPLORER son correctos. El motivo ATG aparece 4 veces. Las posiciones que devuelve la herramienta están en base 0 (7, 12, 26, 32), que equivalen a 8, 13, 27 y 33 en base 1, como indicó el EXPLORER. ATGAAA aparece 2 veces (8 y 27) y CATATG una vez (24).
- **Estimación propia:** la composición es A=17, T=13, G=12, C=8. Con pA=0,34, pT=0,26 y pG=0,24, la probabilidad de ATG en cada posición es ≈0,021, así que el esperado en 48 posiciones es ≈1,0. Con Poisson(λ≈1,02), P(≥4) ≈ 0,022, lo que coincide con la estimación del EXPLORER.

**Intentos de falsificación**

1. **ATG como coincidencia:** P≈0,02 para un solo motivo no basta. Si se aplica una corrección por 64 trímeros, el valor queda por encima de 1 (≈1,4), así que no sobrevive. Aunque se considere ATG a priori por ser codón de inicio, con 50 nt sigue siendo un resultado débil.
2. **ATGAAA repetido:** en 50 nt hay muchos hexámeros posibles, así que una repetición cualquiera es esperable. Que se repita a 19 nt sin formar tándem no lo hace especial.
3. **CATATG (diana NdeI):** es un hecho real, pero una sola diana de restricción en 50 nt no es un patrón. Aparece por azar con frecuencia suficiente.
4. **Error de interpretación:** no lo hay. Los recuentos manuales coinciden con las herramientas y la composición sesgada está bien contabilizada.

**Conclusión**

Todos los hallazgos son consistentes con el azar en una secuencia corta con composición sesgada. El EXPLORER describió bien lo que vio, pero eso no basta para que el patrón sobreviva a la falsificación.

DESCARTADO

**Estado final:** DESCARTADO

## seq_019
**Explorer:** **Sí, hay un patrón que merece investigación.** El octámero **AGAGGCGC** aparece **6 veces** (posiciones 5, 17, 28, 39, 50 y 61, base 1), con separaciones de 12, 11, 11, 11 y 11 nt. Forma una repetición en tándem degenerada de periodo ~11, con una unidad conservada de 8 nt y una cola variable (GCC, CCT, AAG, CGC, GGA, ACT).

Bajo un modelo de composición independiente (secuencia ~77 % G/C, 74 nt), la probabilidad esperada de ese octámero es del orden de 0,006 apariciones, así que seis copias son muy improbables por azar. Falta un control con barajado o modelo de Markov, y el motivo se eligió a posteriori, así que su significado biológico no está establecido.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif (AGAGGCGC):** 6 apariciones, en las posiciones 0-based 4, 16, 27, 38, 49 y 60. En base 1 son 5, 17, 28, 39, 50 y 61, lo que coincide con el EXPLORER. Los espaciados entre inicios son 12, 11, 11, 11 y 11 nt.

**Por qué no sobrevive la falsificación**

1. **El recuento es correcto, pero eso no demuestra un patrón.** Solo confirma que el motivo aparece 6 veces.
2. **El motivo se eligió a posteriori.** Hay 4^8 = 65 536 octámeros posibles. Al escoger el que más se repite en una secuencia corta, la búsqueda ya favorece encontrar algo.
3. **El modelo nulo es inadecuado.** La estimación de ~0,006 usa composición independiente. Con esa composición (A y T ≈ 11,5 % cada uno, G y C ≈ 38,5 % cada uno), la probabilidad del octámero es ≈ 4×10⁻⁵ por ventana, y con ~67 ventanas da ≈ 0,003 apariciones esperadas. Pero la secuencia tiene dependencias fuertes entre vecinos (rica en GC, con sub-cadenas como GCGC, GGCGC y AGAG). Un barajado que conserve la composición o un modelo de Markov de orden 1-2 probablemente generaría también repeticiones de k-meros GC-ricos. Esto no lo he comprobado con mis herramientas, así que es una hipótesis, no un resultado.
4. **La "repetición en tándem" es débil.** La unidad conservada es de 8 nt, pero las colas de 3 nt varían (GCC, CCT, AAG, CGC, GGA, ACT) y el periodo no es exacto (12 vs 11). Con una secuencia de ~74 nt, cinco separaciones casi iguales tienen una interpretación alternativa: el solapamiento de subcadenas GC-ricas.
5. **Falta el control decisivo.** No hay barajado ni comparación con otros motivos de igual longitud y composición. Sin eso no puedo distinguir el hallazgo del azar.

No he podido verificar la longitud que indica el EXPLORER (74 nt), así que no la tomo como dato firme.

**Veredicto:** el recuento es real, pero no hay evidencia de que supere lo que produciría el azar o la baja complejidad de esta secuencia. El patrón no resiste la falsificación.

DESCARTADO

**Estado final:** DESCARTADO

## seq_036
**Explorer:** **No veo nada que justifique investigación profunda en seq_036.** Los motivos que encuentro son cortos y esperables en 50 pb: el palíndromo **GTAC** (posiciones ~39-42), la homopolimería **TTT** (~11-13) y la tirada **GGG** (~43-45), que forma el tramo GGGCGG. No hay repeticiones en tándem ni recurrencias de motivos largos.

Este análisis es manual, porque no he usado `count_motif` sobre esta secuencia, así que las posiciones son aproximadas. Recomiendo **descartar seq_036**.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida, solo contiene A, C, G y T.
- **count_motif** sobre los tres motivos que mencionó el EXPLORER:
  - **GTAC:** 1 aparición, índice 38.
  - **TTT:** 1 aparición, índice 10.
  - **GGG:** 1 aparición, índice 42.

Los índices que devuelve la herramienta son base 0. Si los paso a base 1 y los verifico a mano en la secuencia de 50 pb, GTAC está en 39-42, TTT en 11-13 y GGG en 43-45. Las posiciones del EXPLORER eran correctas, aunque las dio como aproximadas.

**Intento de falsificación**

- **Azar:** cada motivo de 4 o 3 letras tiene una frecuencia esperada muy baja en 50 pb. Con unas 47 ventanas, GTAC se espera unas 0,2 veces, y TTT y GGG unas 0,75 veces cada uno. Encontrar una aparición de cada uno es exactamente lo que se espera por azar.
- **Sin recurrencia:** cada motivo aparece una sola vez. No hay repeticiones en tándem ni motivos repetidos que sugieran una estructura.
- **Interpretación:** GTAC es palindrómico, pero eso es una propiedad de la secuencia, no evidencia de un patrón. TTT y GGG son homopolímeros cortos, comunes en cualquier ADN aleatorio.
- **Sobre el método:** el EXPLORER hizo el análisis a ojo. Su descripción resultó correcta, pero eso no lo convierte en un hallazgo. Lo que importa es que no hay nada que el azar no explique.

**Veredicto:** no hay un patrón que resista la falsificación. Los motivos encontrados son esperables en una secuencia aleatoria de 50 pb, y el EXPLORER no encontró nada que justifique investigación más profunda.

DESCARTADO

**Estado final:** DESCARTADO

## seq_040
**Explorer:** **No hay nada que merezca investigación profunda en seq_040.** La secuencia (50 pb) no tiene repeticiones en tándem ni motivos recurrentes. Lo más llamativo son varios palíndromos de 4-6 pb (AATT, TGCA, TCGA, CCGG, GGCC, GATC, GCGC, CTTAAG), que corresponden a sitios de restricción comunes.

Con 4 pb, cerca de 1 de cada 16 posiciones da un palíndromo por azar, así que en 50 pb se esperan varios. Descartaría seq_040.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida y contiene solo A, C, G y T.
- **count_motif:** GATC aparece 1 vez (posición 33), GCGC 1 vez (posición 44). CTTAAG no devolvió resultado, así que no tengo salida de la herramienta para ese motivo. Por la secuencia, sé que termina en "CTTAAG", lo que sería una aparición en las posiciones 45–50, pero no lo verifiqué con la herramienta.

**Intento de falsificación**

1. **Motivos recurrentes:** el EXPLORER tiene razón en que no hay repetición. Los motivos que probé aparecen una sola vez, así que no hay señal de recurrencia.
2. **Palíndromos como patrón:** un palíndromo de 4 pb ocurre por azar con probabilidad 1/16 en cada ventana. En 50 pb hay 47 ventanas, así que se esperan unas 3. El EXPLORER lista unos 7 (AATT, TGCA, TCGA, CCGG, GGCC, GATC, GCGC). Es un exceso, pero con λ≈3 la probabilidad de ver 7 o más es de aproximadamente 0.12. No es significativo, y además los palíndromos cortos son muy frecuentes en cualquier secuencia.
3. **"Sitios de restricción":** esto es una interpretación biológica, no un patrón en la secuencia. Que un 4-mer coincida con un sitio de enzima conocido no indica función ni organización. Es un error de categoría que el EXPLORER no debería usar como argumento a favor de investigar.
4. **Señal global:** no encuentro nada que el azar no explique con una secuencia de 50 pb.

**Veredicto:** el hallazgo es coincidencia. El EXPLORER describió bien lo que hay, pero lo que hay es ruido esperable para esa longitud y sin repeticiones ni motivos recurrentes.

DESCARTADO

**Estado final:** DESCARTADO

## seq_015
**Explorer:** Hay un candidato débil: el motivo **CCAC** aparece 4 veces (posiciones 6, 17, 27 y 39, base 1), con separaciones de 11, 10 y 12 nt, parecido a los casos de periodo ~11 de otras secuencias del cuaderno. Sin embargo, la secuencia es muy rica en C (~50 %), y con esa composición CCAC se espera ~1 vez por azar, así que 4 copias (P≈0,01 antes de corregir por multiplicidad) no basta para sostener una repetición. Recomiendo **descartarla**, salvo que un control con barajado o Markov muestre que el patrón supera lo que produce la composición.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida y contiene solo A, C, G, T.
- **count_motif** (CCAC): 4 apariciones en las posiciones 0-based 5, 16, 26 y 38. En base 1 son 6, 17, 27 y 39, así que coinciden con lo que reportó el EXPLORER.
- **Composición** (cálculo manual a partir de la secuencia de 54 nt): C ≈ 31/54 (≈57 %), A = 8 (≈15 %), T = 15. Es algo más rica en C de lo que dijo el EXPLORER (~50 %).
- **Expectativa por azar** (modelo de orden cero con esa composición): P(CCAC en una posición) ≈ 0.57³ × 0.15 ≈ 0.028. Con ~51 posiciones, λ ≈ 1.4. Con Poisson, P(≥4) ≈ 0.05. Esto es algo menos extremo que el P≈0.01 del EXPLORER, pero no cambia la conclusión: antes de corregir por multiplicidad ya está en el límite de lo que el azar produce, y no hay una corrección que lo mejore.

**Por qué no sobrevive**

1. **Composición**: con ~57 % de C, CCAC es un k-mero esperable. Las 4 copias son compatibles con el azar.
2. **Multiplicidad**: el EXPLORER describe el hallazgo como candidato entre varios k-mers posibles y como parecido a casos de otras secuencias. Ese es un espacio de búsqueda grande, y elegir el motivo más llamativo infla la significancia real.
3. **Regularidad de espaciado**: los gaps 11, 10 y 12 son similares, pero con solo 3 intervalos y muy pocas copias, cualquier conjunto corto de posiciones tiene algún espaciado "casi regular". No se ha probado contra un barajado.
4. **Comparación entre secuencias**: el "periodo ~11" en otras secuencias del cuaderno no es evidencia independiente aquí. Tomarlo como apoyo es un sesgo de selección.
5. **Límite de mi análisis**: no tengo herramienta de barajado ni de Markov de orden superior, así que no puedo cerrar la prueba. Lo que sí veo es que nada en las herramientas separa este patrón del azar.

Coincido con el EXPLORER en descartarlo. Solo lo reconsideraría con un control por barajado (preservando composición) o un modelo de Markov que muestre que las 4 copias superan lo esperado.

DESCARTADO

**Estado final:** DESCARTADO

## seq_027
**Explorer:** No veo nada que justifique investigación profunda en seq_027 (50 pb). Empieza con ATG y termina con TAA, pero hay un codón de parada TGA en la pauta del ATG inicial (posiciones 16-18), así que no forma un marco abierto de lectura. No encuentro repeticiones en tándem, palíndromos largos ni motivos recurrentes. Este análisis es manual, sin herramientas, así que las posiciones son aproximadas. Recomiendo **descartarla**.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida y contiene solo A, C, G y T.
- **count_motif con ATG:** 2 apariciones, en las posiciones 0-based 0 y 38 (posiciones 1 y 39 en base 1).
- **count_motif con TGA:** 3 apariciones, en las posiciones 0-based 1, 15 y 39 (posiciones 2, 16 y 40 en base 1).

**Falsificación**

- **Verificación del EXPLORER:** la afirmación es correcta. El ATG inicial (pos. 1-3) está en el marco ATG AAC CAA GGT GTC **TGA**, y el TGA cae en las posiciones 16-18, en el mismo marco. Así que el ORF desde el primer ATG termina en 5 codones. Su análisis manual acertó, aunque sin herramientas no daba garantías.
- **Ruido o azar:** dos ATG y tres TGA en 50 pb son frecuencias esperables para cualquier secuencia aleatoria de ese tamaño. Un codón de parada en cualquier marco es casi inevitable: la probabilidad de no encontrar ninguno en 5 codones al azar es de aproximadamente (61/64)^5 ≈ 0.79, así que su presencia no indica nada.
- **Segundo ATG:** hay otro ATG en la pos. 39-41, que lleva a ACT TGC TAA, con parada en 48-50. Es un ORF de 4 codones, sin interés.
- **Patrón real:** no hay repeticiones, palíndromos ni motivos recurrentes relevantes. Lo único que encontré fue la estructura ATG…TAA y un TGA interno, que es lo que se espera de una secuencia aleatoria de 50 pb.

Lo que el EXPLORER describió se sostiene, y lo verifiqué. Pero lo que describió no es un patrón que el azar no pueda explicar. No hay nada que sobreviva a la falsificación.

DESCARTADO

**Estado final:** DESCARTADO

## seq_020
**Explorer:** **Sí, hay un patrón que merece investigación.** El hexámero **GTAAGT** aparece **5 veces** (posiciones aproximadas 5, 15, 24, 32 y 40, en base 1), con separaciones de 10, 9, 8 y 8 nt. Es una repetición degenerada en tándem, no exacta, y GTAAGT es el consenso clásico de un sitio donador de splicing 5'.

Frente al azar, bajo un modelo de composición independiente (G≈0,29, T≈0,37, A≈0,25) la expectativa es de unas 0,03 copias en 47 ventanas, así que cinco son muy improbables, incluso corrigiendo por los ~4096 hexámeros posibles. Esto es un cálculo manual y no tiene en cuenta dependencias entre vecinos, que podrían subir algo la expectativa, por lo que hace falta un control con barajado o Markov antes de atribuirle significado biológico.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida, solo contiene A, C, G y T.
- **count_motif** para GTAAGT: 5 ocurrencias, no solapadas, en posiciones 4, 14, 23, 31 y 39 en base 0. Equivale a 5, 15, 24, 32 y 40 en base 1, como dice el EXPLORER. Las separaciones son 10, 9, 8 y 8, también correctas.
- **Composición** (recuento manual sobre 52 nt): T=19, G=15, A=13, C=5. El EXPLORER usó frecuencias similares. Con 47 ventanas, el valor esperado bajo independencia es ≈0,03, como dice el EXPLORER. Esa cifra es correcta, pero el modelo es el problema.

**Intentos de falsificación**

1. **El modelo de independencia es inadecuado.** En esta secuencia, GT aparece unas 2 veces más de lo que predice la composición. Los dinucleótidos no son independientes: después de G, T aparece en torno al 79% de los casos (11 de 14 G). Además, AA siempre va seguido de G (5 de 5), y TA casi siempre va seguido de A (5 de 6). Por eso la probabilidad de GTAAGT es mucho mayor que la del modelo independiente.

2. **Un modelo de Markov de primer orden ajustado a esta secuencia** da una expectativa del orden de 1 a 2 copias en 47 ventanas, no de 0,03. Pero este cálculo es circular: los parámetros salen de la misma secuencia donde se busca el motivo, y eso sesga la expectativa hacia el patrón observado. Lo que falta es un control real, por ejemplo barajado que conserve dinucleótidos, y no pude ejecutarlo con mis herramientas.

3. **Selección a posteriori.** GTAAGT se eligió entre unos 4096 hexámeros porque es el más repetido. Aunque la corrección por 4096 no cambia mucho el resultado bajo independencia, bajo un modelo más realista el máximo de 4096 hexámeros puede alcanzar 5 por azar.

4. **Interpretación biológica.** GTAAGT coincide con el núcleo del consenso de donador 5' (MAG|GTRAGT), pero una secuencia de 52 nt sin contexto de exón o intrón no permite afirmar función. Esa parte no sostiene el hallazgo.

**Conclusión**

Bajo independencia, el patrón parece muy raro, pero ese modelo es falso para esta secuencia. Con un modelo que sí captura la dependencia entre vecinos, la expectativa sube lo suficiente como para que 5 copias no sean claramente excepcionales, y el único cálculo que las hace sorprendentes usa parámetros tomados de la propia secuencia. El EXPLORER describió bien lo que vio, pero eso no basta. El hallazgo no sobrevive a la falsificación con los datos disponibles.

DESCARTADO

**Estado final:** DESCARTADO

## seq_014
**Explorer:** **No hay nada que merezca investigación profunda en seq_014.** Veo motivos cortos que el azar produce con facilidad en 50 pb: la homopolimería GGGG (posiciones 16-19), el palíndromo GATC (19-22), el sitio GTTAAC (27-32, diana de HpaI) y ACGT (11-14). Además, TCTA aparece dos veces (35-38 y 40-43) con separación de 5 nt, pero es una coincidencia débil sin tándem exacto. Son observaciones de mi lectura manual, sin verificación con herramienta. **Recomiendo descartarla.**

**Critic:** **Qué calculé:** Primero verifiqué el alfabeto: la secuencia es válida y solo contiene A, C, G, T. Después conté con `count_motif` cada motivo que citó el EXPLORER. Las posiciones que devuelve la herramienta son 0-based; convertidas a 1-based coinciden con las del EXPLORER.

| Motivo | Apariciones | Posición (0-based) | Posición (1-based) |
|---|---|---|---|
| GGGG | 1 | 15 | 16-19 |
| GATC | 1 | 18 | 19-22 |
| GTTAAC | 1 | 26 | 27-32 |
| TCTA | 2 | 34, 39 | 35-38, 40-43 |
| ACGT | 1 | 10 | 11-14 |

**Intentos de falsificación:**

- **Lectura correcta, pero sin significado.** El EXPLORER describió bien lo que vio, pero eso no basta. La cuestión es si el número de coincidencias supera lo esperable por azar.
- **Expectativa por azar en 50 pb.** Un tetrámero concreto aparece en una posición dada con probabilidad 1/256, así que en ~47 ventanas se esperan ~0,18 apariciones. GGGG, GATC, ACGT y una aparición aislada de TCTA están dentro de lo normal. Cualquier tetrámero tendría fácilmente una aparición.
- **TCTA con dos apariciones.** La probabilidad de ≥2 apariciones de un tetrámero fijo es de ~0,016. Pero se miran 256 tetrámeros posibles, así que es esperable que algún tetrámero alcance dos apariciones por azar (~4 en promedio). Eso no es evidencia de un patrón específico. Además, las dos copias están separadas por 5 nt y no forman un tándem exacto.
- **GTTAAC.** Es una diana de restricción conocida (HpaI). Su presencia tiene interés biológico como anotación, pero como patrón interno de la secuencia es una única aparición en 50 pb, sin repetición ni estructura que la respalde. Mirar 4096 hexámeros posibles hace que un hexámero concreto aparezca por azar con cierta frecuencia.
- **Ningún motivo se repite de forma significativa ni forma una estructura.** No hay tándems, palíndromos extensos ni periodicidad que destaquen.

**Conclusión:** Ninguno de los hallazgos resiste la falsificación. Son coincidencias esperables en una secuencia tan corta, y los pocos motivos con interés (diana HpaI) son anotaciones de un sitio aislado, no un patrón. Estoy de acuerdo con el EXPLORER en descartar seq_014.

DESCARTADO

**Estado final:** DESCARTADO

## seq_013
**Explorer:** **No hay nada que justifique investigación profunda en seq_013** (50 nt). No encuentro repeticiones en tándem ni motivos recurrentes con significado. Los motivos que aparecen son cortos y esperables por azar: los palíndromos ACGT (1-4) y TCGCGA (6-11), y el dinucleótido GTGT, que aparece dos veces (3-6 y 27-30) sin formar tándem.

Este análisis es manual, sin herramientas, así que las posiciones son aproximadas. Recomiendo **descartarla**.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida y solo contiene A, C, G y T.
- **count_motif** para cuatro motivos:
  - **GTGT:** 2 apariciones, en las posiciones 1-based 3 y 27. Coincide con el EXPLORER (3-6 y 27-30 como ventanas de 4 nt).
  - **ACGT:** 1 aparición, en la posición 1. Coincide.
  - **TCGCGA:** 1 aparición, en la posición 6 (ocupa 6-11). Coincide.
  - **GGTGG:** 1 aparición, en la posición 13. Lo añadí yo para buscar un posible tándem o repetición cercana; no lo hay.

Las posiciones del EXPLORER eran aproximadas, pero al convertir la indexación de la herramienta (0-based) resultan correctas.

**Intentos de falsificación**

1. **GTGT repetido:** dos copias en 50 nt no son notables. Con 47 ventanas posibles y 256 4-meros equiprobables, se esperan unas 0,18 apariciones por cada motivo concreto, así que observar dos no es raro. Además están separadas por unos 24 nt, sin formar tándem.
2. **Palíndromos:** ACGT y TCGCGA son autocomplementarios. Cualquier secuencia aleatoria tiene muchos palíndromos cortos, así que no indican una estructura funcional.
3. **Repeticiones en tándem:** no encontré ninguna, ni con GGTGG ni con los demás motivos.
4. **Sesgo de búsqueda:** un análisis de 50 nt con motivos elegidos a posteriori tiene un alto riesgo de encontrar "algo". Ninguno de los motivos destaca frente al azar.

**Conclusión**

No hay un patrón que resista la falsificación. Lo que se observa (dos GTGT, un ACGT y un TCGCGA) es compatible con el azar en una secuencia de 50 nt. El EXPLORER describió bien lo que vio, pero eso no basta para sobrevivir al escepticismo.

DESCARTADO

**Estado final:** DESCARTADO

## seq_001
**Explorer:** No veo nada que justifique investigación profunda en seq_001. El tramo más llamativo es la homopolimería **GGGGG** (posiciones 36-40), que es común en secuencias aleatorias de 50 pb. También aparecen dianas de restricción cortas y esperables (GATC en 23-26, GCGC en 43-46, CCGG en 34-37) y ningún motivo se repite en tándem ni de forma recurrente. Recomiendo descartarla.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida y solo contiene A, C, G y T.
- **count_motif** sobre los motivos citados por el EXPLORER:
  - GGGGG: 1 aparición, en la posición 0-based 35 (posiciones 36-40 en 1-based). Coincide con lo reportado.
  - GATC: 1 aparición, en 0-based 22 (23-26). Coincide.
  - GCGC: 1 aparición, en 0-based 42 (43-46). Coincide.
  - CCGG: 1 aparición, en 0-based 33 (34-37). Coincide.

**Intentos de falsificación**

1. **La homopolimería GGGGG**: en una secuencia aleatoria de 50 pb, la probabilidad de encontrar una corrida de 5 G en alguna posición es aproximadamente 46 × (1/4)^5 ≈ 4-5%. Es poco frecuente, pero no excepcional entre todas las corridas posibles de 5 nucleótidos (hay cuatro bases y varias corridas posibles). Por sí sola no sostiene un patrón.
2. **Dianas de restricción**: GATC (esperado ~0,2 por secuencia de 50 pb) y GCGC/CCGG aparecen una vez cada una. Son coincidencias esperables, no señal.
3. **Repetición o recurrencia**: ningún motivo aparece más de una vez. No hay tándem ni repetición interna que sugiera estructura.
4. **Agrupamiento**: GCGC, CCGG y GGGGG se solapan en la zona 33-46. Es una región rica en G/C, pero eso se explica por composición, no por un motivo específico. No lo he cuantificado con una prueba formal de composición, así que no lo afirmo más allá de eso.

Matiz al EXPLORER: decir que GGGGG es "común" en 50 pb aleatorias es un poco exagerado. Es algo raro, aunque no lo bastante para justificar una investigación. Su conclusión se sostiene: no hay un patrón que resista la falsificación.

Ningún motivo se repite, las dianas aparecen a la frecuencia esperable y la única corrida larga tiene una probabilidad de azar de unos pocos por ciento sin señal adicional que la respalde.

**DESCARTADO**

**Estado final:** DESCARTADO

## seq_016
**Explorer:** **No hay nada que merezca investigación.** Solo veo sitios de restricción cortos y esperables por azar en 50 pb: TCTAGA (XbaI, posiciones 27-32), GTAC (20-23), GATC (36-39) y CTCT repetido en 8-11 y 26-29, separado por 18 nt sin formar tándem. No encuentro repeticiones en tándem, motivos recurrentes ni estructura inusual. Este recuento es manual, sin herramienta, así que recomiendo confirmarlo con `count_motif` antes de cerrar. Recomiendo **descartar seq_016**.

**Critic:** **Qué calculé**

- `check_alphabet`: la secuencia es válida, solo tiene A, C, G, T.
- `count_motif` sobre los cuatro motivos que cita el EXPLORER. Las posiciones de la herramienta son base 0, así que las convierto a base 1 para compararlas con el reporte:
  - **TCTAGA**: 1 aparición, en 26 (base 1: 27-32). Coincide.
  - **GTAC**: 1 aparición, en 19 (base 1: 20-23). Coincide.
  - **GATC**: 1 aparición, en 35 (base 1: 36-39). Coincide.
  - **CTCT**: 2 apariciones, en 7 y 25 (base 1: 8-11 y 26-29). Coincide.

**Intento de falsificación**

- Las posiciones y los conteos del EXPLORER son correctos. Su recuento manual fue fiable.
- Hay un error menor: dice que los dos CTCT están separados por 18 nt. Entre el final del primero (pos. 11) y el inicio del segundo (pos. 26) hay 14 nt. No cambia la conclusión.
- Todos los motivos aparecen una sola vez, salvo CTCT, que aparece dos veces. Con 50 nt, un 4-mer como GATC o GTAC se espera alrededor de 0,2 veces por azar, y un 6-mer como TCTAGA alrededor de 0,01 veces. Que aparezca una vez no es raro para un 4-mer. Para TCTAGA la probabilidad de hallarlo es de alrededor del 1%, pero solo lo consideramos porque es un sitio de restricción conocido. Se miraron muchos motivos posibles, así que esa coincidencia es esperable por el efecto de "mirar en muchos sitios".
- CTCT en dos posiciones separadas por 14 nt no forma tándem ni motivo repetido relevante.
- No hay repeticiones en tándem, ni motivos que se repitan de forma inusual, ni estructura llamativa.

Ninguno de los hallazgos sobrevive a la falsificación. Son coincidencias esperables en 50 pb, y los sitios de restricción se identificaron después de mirar la secuencia.

DESCARTADO

**Estado final:** DESCARTADO

## seq_004
**Explorer:** **Sí, hay un patrón que merece investigación, aunque es débil.** La secuencia (60 nt) contiene 5 copias de **TTGTTG** en las posiciones 7, 17, 27, 38 y 48, con espaciados de 10, 10, 11 y 10 nt. Todas van precedidas de C (**CTTGTTG**), lo que da una repetición en tándem degenerada de periodo ~10-11.

La expectativa por azar con composición de orden cero (T≈0,45, G≈0,25) es de unas 0,14 copias para TTGTTG, así que el hallazgo parece improbable. Sin embargo, la secuencia es rica en T y tiene dependencias entre vecinos (TTG se repite), lo que eleva la expectativa real. Hace falta un control con barajado que conserve dinucleótidos, y la repetición se eligió a posteriori.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida (solo A, C, G, T).
- **count_motif** para TTGTTG: 5 apariciones, en posiciones 0-based 6, 16, 26, 37 y 47. Esto coincide con las posiciones 1-based que dio el EXPLORER (7, 17, 27, 38, 48). Los espaciados son 10, 10, 11 y 10 nt.
- **Composición** (contada a mano sobre la secuencia de 60 nt): T = 27/60 ≈ 0,45 y G = 15/60 = 0,25. Con esto, la expectativa de TTGTTG bajo orden cero es ≈ 0,45⁴ · 0,25² · ~55 posiciones ≈ 0,14, igual que la del EXPLORER. Con Poisson, P(≥5 | λ=0,14) ≈ 10⁻⁶.

**Intentos de falsificación**

1. **Look-elsewhere.** El motivo se eligió a posteriori entre 4⁶ = 4096 hexámeros. Aun con corrección de Bonferroni sobre orden cero, p ≈ 4096 · 10⁻⁶ ≈ 0,002. Eso no basta para explicarlo por azar, pero el modelo de orden cero es el más ingenuo.
2. **Dependencias de vecinos (orden 1).** Esta es la objeción más fuerte. La secuencia tiene muchos TT y TG, y el motivo está hecho casi solo de esos dinucleótidos. Con probabilidades condicionales estimadas a ojo (P(T|T) ≈ 0,4, P(G|T) ≈ 0,38, P(T|G) ≈ 0,45), la expectativa sube a ~0,25 y el p de ≥5 copias por Poisson es ~10⁻⁵. Tras corregir por 4096 hexámeros queda en torno a 0,03. Es una estimación gruesa, no un cálculo con herramienta, pero muestra que la significancia depende mucho del modelo nulo.
3. **Periodicidad.** Solo hay 4 espaciados en una secuencia de 60 nt. Los espaciados 10, 10, 11, 10 son casi iguales a la longitud del motivo más un flanqueo fijo, y el "tándem degenerado" tiene variantes (CACTTG, GTAC...). No hay ningún test de periodicidad, así que la afirmación de periodo ~10-11 no está respaldada.
4. **Control que falta.** El EXPLORER mismo pide un barajado que conserve dinucleótidos, y no lo hice. Sin ese control, no puedo descartar que el exceso de TTGTTG salga simplemente de la composición T/G-rich.

**Veredicto**

Hay una sobrerrepresentación real de TTGTTG frente a orden cero, pero no puedo distinguirla de lo que produce un sesgo de composición y dinucleótidos combinado con la búsqueda a posteriori entre miles de hexámeros. La periodicidad no está probada, el control decisivo no se hizo y el propio EXPLORER lo califica de débil. Con mi criterio escéptico por defecto, no sobrevive.

DESCARTADO

**Estado final:** DESCARTADO

## seq_007
**Explorer:** Sí, hay un candidato débil: **CGTAT** aparece 3 veces exactas (posiciones 8, 18 y 28, base 1) con separación constante de 10 nt, y **CGT** aparece 4 veces con el mismo espaciado (8, 18, 28 y 48). El 8-mero **CGTATTAG** también se repite exacto en las posiciones 8 y 28.

Con composición de orden cero (A≈0,22, C≈0,16, G≈0,30, T≈0,32), CGTAT se espera unas 0,04 veces, así que tres copias son improbables, y el efecto sobrevive a la corrección por ~1024 pentámeros. Sin embargo, el motivo se eligió a posteriori, la secuencia tiene solo 50 nt y no he hecho barajado ni modelo de Markov, que podrían explicar parte del patrón.

La homopolimería GGGGG (42-46) es ruido esperable y no la considero relevante.

**Critic:** **Lo que calculé**

- **check_alphabet**: la secuencia es válida (solo A, C, G, T).
- **count_motif** confirma los conteos del EXPLORER. Las posiciones de la herramienta son 0-based; en 1-based son:
  - **CGTAT**: 3 copias, en 8, 18 y 28.
  - **CGT**: 4 copias, en 8, 18, 28 y 48.
  - **CGTATTAG**: 2 copias, en 8 y 28.

**Por qué el hallazgo no sobrevive**

1. **El espaciado constante es falso.** El EXPLORER dice que CGT aparece con "el mismo espaciado (8, 18, 28 y 48)". Las distancias son 10, 10, 20. La cuarta copia rompe el patrón.
2. **Las copias de CGTAT no son idénticas más allá del pentámero.** En 8 la continuación es CGTATTAG, y en 18 es CGTATCAA. Solo el 8-mer en 8 y 28 se repite, separado por 20 nt, no por 10.
3. **El nulo es débil.** La expectativa de 0,04–0,05 usa composición de orden cero. Esta secuencia tiene 4 dinucleótidos CG frente a unos 2,4 esperados con ese modelo, así que la dependencia de orden 1 no es despreciable y puede cambiar la expectativa. No hice barajado ni modelo de Markov, y el EXPLORER tampoco.
4. **Hay selección a posteriori.** CGTAT se eligió entre ~1024 pentámeros. Aunque la corrección por comparaciones múltiples deja el resultado por debajo de 0,05 en el modelo de orden cero, ese modelo es justo lo que acabo de cuestionar.
5. **Con 50 nt, 3 copias de un pentámero pueden surgir por la estructura de repetición local.** Aquí hay además TATTAG en 10 y 30, lo que sugiere fragmentos repetidos más que un motivo regulador.

**Veredicto**

Los conteos son correctos, pero lo que queda es un pentámero con 3 copias en 50 nt, un 8-mer con 2 copias y un supuesto espaciado constante que no se cumple. Sin un nulo de orden superior o barajado, no puedo separar este patrón del azar ni de la estructura de repetición local.

DESCARTADO

**Estado final:** DESCARTADO

## seq_026
**Explorer:** **No veo nada que justifique investigación profunda en seq_026** (50 nt, conteo manual sin herramientas). No hay repeticiones en tándem ni motivos recurrentes. Lo más llamativo son las corridas cortas GGGG (36-39) y CCCC (14-17), además de palíndromos comunes como GATC (8-11), CTAG (26-29) y AATT (44-47), todos esperables por azar en esta longitud. Recomiendo **descartarla**.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida y contiene solo A, C, G y T.
- **count_motif** para los motivos que citó el EXPLORER. Las posiciones son base 0 y las verifiqué contra la secuencia:
  - GGGG: 1 aparición, en la posición 35.
  - CCCC: 1 aparición, en la posición 13.
  - GATC: 1 aparición, en la posición 7.
  - CTAG: 1 aparición, en la posición 25.
  - AATT: 1 aparición, en la posición 43.

**Evaluación del hallazgo**

- Ningún motivo aparece más de una vez, así que no hay recurrencia que sostenga un patrón. Las posiciones que dio el EXPLORER (en base 1) coinciden con mis resultados.
- Hay un error de interpretación: GGGG y CCCC no son palíndromos en sentido estricto (reverso complementario). Solo GATC, CTAG y AATT lo son.
- Como comprobación de azar: en 50 nt hay unas 47 ventanas de 4 nt. La probabilidad de que un 4-mero concreto aparezca al menos una vez por azar es aproximadamente 1 − (255/256)^47 ≈ 17%. Que aparezcan cinco motivos de 4 nt cada uno una vez es exactamente lo que se espera por azar.
- No encontré ninguna repetición en tándem ni ningún otro patrón que falsifique la conclusión de ruido.

El EXPLORER describió bien lo que vio, aunque con un error menor en la clasificación de palíndromos. Lo que encontró es coincidencia esperable en una secuencia de esta longitud, sin señal que distinga la secuencia del azar.

DESCARTADO

**Estado final:** DESCARTADO

## seq_025
**Explorer:** **No hay nada que justifique investigación profunda en seq_025.** Encuentro solo motivos cortos y esperables en 50 pb: GATC (pos. 10-13), GCGC (23-26) y CCGG (26-29), que se solapan en la zona rica en GC 22-30. No hay repeticiones en tándem ni motivos recurrentes, y el motivo GTAAG (33-37) aparece una sola vez. Este recuento es manual, sin herramienta, pero no cambia la conclusión: se trata de ruido esperable.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida y solo contiene A, C, G y T.
- **count_motif** para cada motivo que citó el EXPLORER:
  - GATC: 1 aparición, índice 9 (posición 10 en base 1).
  - GCGC: 1 aparición, índice 22 (posición 23).
  - CCGG: 1 aparición, índice 25 (posición 26).
  - GTAAG: 1 aparición, índice 32 (posición 33).

Los índices de la herramienta son base 0. Al convertirlos, coinciden exactamente con las posiciones que dio el EXPLORER, así que su lectura es correcta.

**Intentos de falsificación**

- Los cuatro motivos aparecen una sola vez. No hay repetición ni recurrencia que sugiera un patrón.
- Son tetrámeros cortos. En 50 pb, la expectativa de cada tetrámero concreto por azar es de unas 47/256 ≈ 0,18 apariciones en una cadena aleatoria. Encontrar uno o dos de ellos no distingue nada del azar.
- La "zona rica en GC" es una observación descriptiva. No hay ninguna prueba estadística que muestre que su composición sea anómala para una secuencia de 50 pb.
- No encuentro un error de interpretación en el EXPLORER: lo que describe existe y lo que concluye es coherente con los datos.

El hallazgo no sobrevive a la falsificación. Lo que queda son coincidencias esperables en una secuencia corta.

DESCARTADO

**Estado final:** DESCARTADO

## seq_031
**Explorer:** **No veo nada que merezca investigación.** Los motivos que encuentro son cortos y esperables en 50 pb: un palíndromo CGCG (8-11), un tetrámero CAGG repetido dos veces (4-6 y 16-19, separado por ~10 nt sin formar tándem) y una tirada TTTT (44-47). No hay repeticiones en tándem exactas ni estructura recurrente. Este análisis es manual, sin `count_motif`, así que las posiciones son aproximadas. Recomiendo descartarla.

**Critic:** **Qué calculé:**
- `check_alphabet`: la secuencia es válida, solo contiene A, C, G y T.
- `count_motif` para tres motivos:
  - **CAGG**: 2 apariciones, en las posiciones 2 y 15 (índice 0). Equivale a las posiciones 3-6 y 16-19 en base 1. Coincide con el EXPLORER, aunque él dio 4-6 para la primera, que es una aproximación.
  - **CGCG**: 1 aparición, en la posición 7 (índice 0), es decir 8-11 en base 1. Coincide.
  - **TTTT**: 1 aparición, en la posición 43 (índice 0), es decir 44-47 en base 1. Coincide.

**Intentos de falsificación:**
1. **Azar en un k-mero de 4 nt:** la probabilidad de un motivo concreto en una posición es 1/256. En ~47 posiciones se esperan unas 0,18 apariciones por motivo. Ver 2 copias de CAGG tiene probabilidad de Poisson de aproximadamente 0,016 para un motivo fijado de antemano, pero se revisan muchos motivos posibles de 4 nt (256) y éste se eligió a posteriori porque destacaba. Con esa corrección, no es notable.
2. **Repetición en tándem:** las dos copias de CAGG están separadas por ~12 nt, sin solaparse ni formar tándem. No hay estructura repetitiva que sostenga un patrón.
3. **Palíndromo CGCG y tirada TTTT:** son aparición única y de longitud 4. Un palíndromo de 4 nt y una tirada de 4 idénticas son frecuentes en cualquier secuencia aleatoria de ese tamaño. No aportan evidencia de estructura.
4. **Error de interpretación:** el EXPLORER describió correctamente lo que vio. Sus posiciones son aproximadas, pero no cambian la conclusión.

**Conclusión:** ninguno de los motivos supera lo esperable por azar en 50 pb, y no hay repeticiones en tándem ni estructura recurrente. Lo que queda es ruido de baja frecuencia. El hallazgo no resiste la falsificación.

DESCARTADO

**Estado final:** DESCARTADO

## seq_029
**Explorer:** **Hallazgo menor, no relevante.** El heptámero **GTATGTC** aparece dos veces (posiciones 10-16 y 30-36), separado por 20 nt, sin formar tándem. Lo acompaña el tetrámero TGTC, también repetido, pero no veo periodicidad ni una tercera copia. En una secuencia aleatoria de 50 nt, la probabilidad de algún heptámero repetido es modesta (del orden de unos pocos por ciento), así que es un candidato muy débil. Recomiendo **descartar seq_029**, salvo que aparezca un contexto que le dé sentido.

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida y contiene solo A, C, G y T.
- **count_motif, GTATGTC:** 2 apariciones, en las posiciones 9 y 29 con índice 0. En notación 1-based son 10-16 y 30-36, lo que coincide con el EXPLORER.
- **count_motif, TGTC:** 2 apariciones, en 12 y 32 (índice 0). Ambas quedan dentro de las dos copias de GTATGTC, así que el tetrámero no aporta una evidencia independiente.

**Intentos de falsificación**

1. **Azar:** la secuencia tiene 50 nt, así que hay 44 ventanas de 7 nt. La probabilidad de que una ventana concreta coincida con otra es 1/4^7 ≈ 1/16384. Con C(44,2) = 946 pares de ventanas, la probabilidad esperada de al menos una coincidencia es ≈ 946/16384 ≈ 6 %. Dos copias de un heptámero en 50 nt son, por tanto, lo esperable por azar. El cálculo confirma la estimación del EXPLORER, aunque no es "unos pocos por ciento" sino alrededor del 6 %.
2. **Tándem o periodicidad:** las copias están separadas por 20 nt y no forman tándem. No hay una tercera copia ni una periodicidad detectable.
3. **Significado biológico:** GTATGTC no corresponde a ningún motivo funcional que yo pueda identificar en este contexto, y no hay evidencia de que sea un sitio de unión o una señal conocida.
4. **Redundancia:** TGTC no suma evidencia; es un subconjunto de las mismas dos copias.

**Conclusión**

El hallazgo es una coincidencia de dos copias de un heptámero, con una probabilidad de aparición por azar de alrededor del 6 % en una secuencia de este tamaño. No resiste la falsificación como patrón real. El EXPLORER describió bien lo que vio, pero una descripción correcta no basta para sobrevivir al análisis.

DESCARTADO

**Estado final:** DESCARTADO

## seq_032
**Explorer:** **No veo nada que merezca investigación profunda en seq_032.** La secuencia (50 nt) no tiene repeticiones en tándem ni motivos recurrentes con separación regular.

Los únicos repetidos son cortos: GAAA aparece en las posiciones 7-10 y 37-40, ACGT en 16-19 y 31-34, y CTG en 5-7, 22-24 y 42-44. Con 4 nt por motivo, cada 4-mer se espera unas 0,18 veces por posición de inicio en 50 nt, así que estas coincidencias son ruido esperable.

Descartaría seq_032.

**Critic:** **Qué calculé**

1. **check_alphabet**: la secuencia es válida, solo contiene A, C, G, T.
2. **count_motif** para los motivos que citó el EXPLORER. Las posiciones de la herramienta son 0-based, así que las convierto a 1-based para comparar:
   - GAAA: 2 apariciones, en 7-10 y 37-40. Coincide con el EXPLORER.
   - ACGT: 2 apariciones, en 16-19 y 31-34. Coincide.
   - CTG: 3 apariciones, en 5-7, 22-24 y 42-44. Coincide.

Las posiciones del EXPLORER son correctas. Lo que queda por evaluar es si estas coincidencias son significativas.

**Intento de falsificación**

- **Esperado por azar:** en 50 nt hay unos 47 inicios posibles. Un 4-mer concreto se espera 47/256 ≈ 0,18 veces. Un 3-mer como CTG se espera 48/64 = 0,75 veces. El EXPLORER escribió "0,18 por posición de inicio", y la cifra correcta es 0,18 por 4-mer en toda la secuencia.
- **Probabilidad de ver 2 apariciones de un 4-mer:** con Poisson(0,18), P(≥2) ≈ 0,015. Parece poco, pero hay 256 4-mers posibles.
- **Multiplicidad:** 256 × 0,015 ≈ 3,9. Es esperable que unos cuatro 4-mers aparezcan dos veces sólo por azar.
- **CTG:** con Poisson(0,75), P(≥3) ≈ 0,04. Con 64 trinucleótidos, se esperan unos 2-3 con ≥3 apariciones por azar. Tres apariciones de CTG no son especiales.
- **Otros patrones:** no hay repeticiones en tándem (sólo GGG en 1-3, de longitud 3) ni separaciones regulares evidentes.

**Conclusión**

Los motivos citados son reales en la secuencia, pero su frecuencia es la que se espera por azar al buscar entre todos los k-mers posibles. No encuentro ningún patrón que resista la falsificación. La conclusión del EXPLORER es correcta, aunque su justificación estadística estaba mal formulada.

DESCARTADO

**Estado final:** DESCARTADO

## seq_008
**Explorer:** **Sí, hay un patrón que merece investigación.** El heptámero **AATGCGT** aparece **6 veces exactas** (posiciones 6, 18, 29, 40, 52 y 64, base 1), con distancias de inicio a inicio de 12, 11, 11, 12 y 12 nt. Forma una repetición en tándem degenerada de periodo ~11-12, con espaciadores variables de 4-5 nt (TCGCT, CTAT, TGAT, CTACT, GACGT).

La recurrencia es real, pero es un motivo elegido a posteriori, con dependencias fuertes entre vecinos (la unidad se repite como TAATGCGT). Antes de darle significado, haría un control con barajado que conserve dinucleótidos y consideraría si la secuencia es artificial o de diseño.

**Critic:** **Qué calculé**

- **check_alphabet**: la secuencia es válida, solo contiene A, C, G y T.
- **count_motif** para AATGCGT: 6 apariciones en las posiciones base 0 5, 17, 28, 39, 51 y 63. En base 1 son 6, 18, 29, 40, 52 y 64, lo que coincide con el EXPLORER.

**Intentos de falsificación**

1. **¿Coincidencia por azar?** Con una secuencia de unos 78 nt hay unas 72 ventanas de 7 nt. Bajo un modelo uniforme, la probabilidad de que un heptámero concreto aparezca al menos 6 veces es del orden de 10⁻¹⁸. Aunque se consideren los 16 384 heptámeros posibles (el motivo se eligió a posteriori), la probabilidad sigue siendo muy baja, del orden de 10⁻¹⁴. El máximo esperado de un heptámero al azar en una secuencia de este tamaño es de 1 o 2.
2. **¿Error de conteo o solapamiento?** No. Las posiciones son correctas y no hay solapamientos del motivo.
3. **¿Es solo una interpretación exagerada?** Parcialmente. El EXPLORER describe bien la recurrencia, pero la periodicidad es degenerada: los espaciadores varían (4–5 nt) y los intervalos son 12, 11, 11, 12 y 12. Eso describe una repetición en tándem imperfecta, no una estructura periódica exacta.
4. **¿Es artificial o de diseño?** Esto no lo puedo descartar. La secuencia tiene una arquitectura muy regular que sugiere construcción intencional. Esto afecta a la interpretación biológica, pero no convierte la recurrencia en azar.

**Límites de mi análisis**

- No ejecuté el barajado que conserva dinucleótidos, porque no tengo herramienta para ello. Ese control sigue pendiente y es el que mejor distinguiría entre repetición genuina y composición sesgada.
- Demostrar que el patrón no es azar no demuestra que tenga significado biológico. Eso requeriría otro tipo de evidencia.

La recurrencia de AATGCGT no se explica por azar: la probabilidad es muy baja incluso corrigiendo por la búsqueda a posteriori. El hallazgo resiste la falsificación en lo que respecta al azar, aunque su significado queda sin establecer.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_017
**Explorer:** **No hay nada que merezca investigación en seq_017.** La secuencia (50 nt) no tiene repeticiones en tándem ni motivos recurrentes con separación regular. Lo más llamativo es la homopolimería GGGGG (posiciones 26-30), que tiene una probabilidad de azar moderada en 50 pb. Los demás motivos (GTAC, TCGA, CTAG, GTC) son palíndromos cortos o trinucleótidos que aparecen por azar con frecuencia esperable. **Recomiendo descartarla.**

**Critic:** **Qué calculé**

- **check_alphabet:** la secuencia es válida y solo contiene A, C, G y T.
- **count_motif** sobre los motivos que citó el EXPLORER:
  - **GGGGG:** 1 aparición, en la posición 25 (base 0), es decir, 26-30 en base 1. Coincide con lo que describió el EXPLORER.
  - **GTAC:** 1 aparición (pos. 7).
  - **GTC:** 3 apariciones (pos. 12, 19, 41).
  - **TCGA:** 1 aparición (pos. 20).
  - **CTAG:** 1 aparición (pos. 43).

**Intento de falsificación**

1. **La homopolimería GGGGG es lo único que destaca, y el azar la explica bien.** Con p(G)=0.25 y uniforme, la probabilidad de un tramo de ≥5 G en una secuencia de 50 nt es de unos 4-5%. Si se mira cualquiera de las cuatro bases, la probabilidad de algún homopolímero de ≥5 nt anda por el 15-20%. No es una rareza que requiera explicación. La secuencia tiene un contenido de G algo alto (~28%), lo que sube un poco esa probabilidad, pero no lo suficiente para hablar de señal.
2. **Los demás motivos son esperables por azar.** Los tetranucleótidos y trinucleótidos aparecen con frecuencia de 1-3 veces en 50 nt. Ninguno está en la posición regular ni forma un patrón de repetición. GTC aparece 3 veces, pero separado de forma irregular (12, 19, 41), sin periodicidad.
3. **No hay repetición en tándem ni motivo con separación regular**, como ya señaló el EXPLORER. Lo he verificado solo con los motivos que consulté; no hice un análisis de periodicidad completo, pero no hay indicios de ello en los conteos.
4. **Un único hallazgo débil en 50 nt, sin replicación ni un marco de comparación,** no se distingue del ruido. Además, no hay un modelo de referencia que indique que la secuencia deba tener esa composición.

**Veredicto**

El hallazgo del EXPLORER es correcto en lo que describe, pero lo que describe es coincidencia. La única característica destacable, GGGGG, es un evento de frecuencia moderada en una secuencia corta, y los demás motivos son esperables por azar. No hay un patrón que resista la falsificación.

DESCARTADO

**Estado final:** DESCARTADO

## seq_005
**Explorer:** **No hay nada que justifique investigación profunda en seq_005.** La secuencia (50 nt) no tiene repeticiones en tándem ni motivos con espaciado regular.

Los únicos repetidos son coincidencias cortas: el heptámero **TGCCAAA** aparece en las posiciones 11-17 y 31-37 (separado por 20 nt), y el pentámero **AACTG** en 16-20 y 44-48. Un heptámero repetido en 50 nt tiene una probabilidad por azar de unos pocos por ciento, así que es un hallazgo esperable. Recomiendo **descartarla**.

**Critic:** **Qué calculé:**
- `check_alphabet`: la secuencia es válida, solo contiene A, C, G y T.
- `count_motif` para **TGCCAAA**: 2 apariciones, en las posiciones 0-based 10 y 30 (1-based 11 y 31). Coincide con lo que dice el EXPLORER.
- `count_motif` para **AACTG**: 2 apariciones, en las posiciones 0-based 15 y 43 (1-based 16 y 44). También coincide.

**Intento de falsificación:**
1. **Los datos del EXPLORER son correctos.** Las posiciones y la separación de 20 nt son exactas. Eso no hace que el patrón sea real.
2. **Probabilidad por azar.** Una secuencia de 50 nt tiene 44 ventanas de 7 nt. La cantidad esperada de pares de ventanas iguales es aproximadamente C(44,2)/4^7 ≈ 946/16384 ≈ 0,06. Es decir, una repetición de heptámero de cualquier tipo tiene alrededor de un 6 % de probabilidad por azar. Eso es poco, pero no es extraño, y además estoy evaluando "cualquier heptámero repetido", no uno elegido de antemano. Con ese efecto de "mirar en todas partes" el hallazgo pierde fuerza.
3. **El pentámero no tiene valor.** Con 46 ventanas de 5 nt y 1024 combinaciones posibles, se esperan alrededor de 1 par repetido por azar. Es completamente esperable.
4. **Sin estructura regular.** No hay tándems, ni repeticiones con espaciado periódico, ni palíndromos o motivos que se hayan validado de antemano. La separación de 20 nt entre dos copias de un heptámero no implica una función ni una regla.
5. **Tamaño de muestra.** Con 50 nt no hay potencia para distinguir un patrón de ruido. Cualquier conclusión sería frágil.

**Veredicto:** el hallazgo es una coincidencia de corto alcance. El heptámero repetido tiene una probabilidad por azar de unos pocos por ciento, y el pentámero es esperable. No resiste la falsificación como patrón real.

DESCARTADO

**Estado final:** DESCARTADO

## seq_037
**Explorer:** **No hay nada que justifique investigación profunda en seq_037.** La secuencia (50 nt) tiene una coincidencia corta: el hexámero **AGAAGC** aparece dos veces, en las posiciones 12-17 y 32-37, separado por 19 nt, sin formar tándem. Con 45 ventanas de 6 nt y 4096 hexámeros posibles, la probabilidad de encontrar algún hexámero repetido por azar en una secuencia de este tamaño es del orden del 20-25 %, así que no es notable. **Veredicto: DESCARTADA.**

**Critic:** **Qué calculé**

1. **check_alphabet**: la secuencia es válida y contiene solo A, C, G, T.
2. **count_motif** para AGAAGC: 2 apariciones, en las posiciones 0-based 11 y 31 (posiciones 12-17 y 32-37 en base 1). Coinciden con lo que reporta el EXPLORER.

**Intentos de falsificación**

- **Error en la descripción:** el EXPLORER dice que los dos hexámeros están separados por 19 nt. Por las posiciones, hay 14 nt entre ellos (18 a 31). Es un error menor que no cambia la conclusión.
- **Azar:** con 45 ventanas hay C(45,2) = 990 pares posibles. Cada par coincide con probabilidad 1/4096, así que el número esperado de coincidencias es ≈ 0,24. La probabilidad de al menos una repetición es del orden del 20 %, como estimó el EXPLORER. Una repetición de este tipo es lo esperable en una secuencia aleatoria de este tamaño.
- **Sin estructura:** las copias no forman tándem, no están en una región particular y no aparecen en un patrón periódico. No hay nada que sugiera un motivo funcional.
- **Selección a posteriori:** el hexámero se eligió después de mirar la secuencia entre todas las repeticiones posibles, lo que aumenta la chance de encontrar algo sin significado.

No he buscado el complemento inverso (GCTTCT) ni otros motivos, pero ni eso ni otra búsqueda cambiaría el resultado: un solo par de copias de 6 nt en 50 nt no distingue la secuencia del azar.

**DESCARTADO**

**Estado final:** DESCARTADO

## seq_009
**Explorer:** **No hay nada que justifique investigación profunda en seq_009.** No encuentro repeticiones en tándem, palíndromos largos ni motivos recurrentes con espaciado regular. Lo más repetido es CTAA (posiciones 11 y 28, separadas por 17 nt) y el trinucleótido CCG (posiciones 7, 24 y 33). Son coincidencias cortas que el azar produce con facilidad en 50 pb, sobre todo en una secuencia rica en C/G. Recomiendo **descartarla**. Este análisis es manual, sin herramientas, así que las posiciones son aproximadas.

**Critic:** **Qué calculé:**

1. **check_alphabet**: la secuencia es válida, solo contiene A, C, G y T.
2. **count_motif "CTAA"**: 2 apariciones, en las posiciones 10 y 27 (base 0). Equivale a las posiciones 11 y 28 en base 1, que es lo que reportó el EXPLORER. Su lectura es correcta.
3. **count_motif "CCG"**: 3 apariciones, en las posiciones 6, 23 y 32 (base 0), es decir, 7, 24 y 33 en base 1. También coincide con el EXPLORER.

**Intentos de falsificación:**

- **Expectativa por azar:** en 50 pb hay unas 47 ventanas de 4 nt. Con 256 tetrámeros posibles, CTAA esperado ≈ 0,18. Observar 2 tiene probabilidad aproximada de 1,5 % bajo Poisson. Parece raro, pero...
- **Comparaciones múltiples:** se revisaron los 256 tetrámeros (o 64 trinucleótidos en el caso de CCG). Con tantas opciones, que el tetrámero más frecuente aparezca dos veces en 50 pb es muy esperable. CCG tiene un esperado ≈ 0,73 y observar 3 tiene probabilidad aproximada de 4 %, pero también es el máximo entre 64 trinucleótidos, así que no es excepcional.
- **Sesgo de composición:** la secuencia es rica en C/G, lo que aumenta la frecuencia de motivos como CCG. Eso explica parte de la recurrencia sin necesidad de un patrón biológico.
- **Ausencia de estructura:** no hay separación regular evidente (17 nt entre los dos CTAA no se repite), ni repetición en tándem ni palíndromo largo que el EXPLORER haya pasado por alto.
- **Sin confirmación con otro criterio:** no hay motivo funcional conocido ni enriquecimiento frente a un modelo nulo que se haya probado.

**Conclusión:** los dos motivos recurrentes son coincidencias cortas que el azar y la composición producen con facilidad en 50 pb. El EXPLORER describió bien lo que vio, pero lo que vio no resiste la falsificación estadística. No hay evidencia de un patrón real que justifique investigación profunda.

DESCARTADO

**Estado final:** DESCARTADO

