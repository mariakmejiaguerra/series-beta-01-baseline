## seq_001
**Explorer:** Sí, hay algo modesto pero real que vale una segunda mirada (secuencia de 50 pb, composición equilibrada).

- **Repetición directa:** `CGTAGCTAGCATCG` aparece dos veces (pos. 21-34 y 37-50), separada por un espaciador de 2 pb (`AT`). Un 14-mer repetido es muy improbable por azar, así que es una repetición genuina, aunque corta.
- **Palíndromos:** hay sitios palindrómicos de 6 pb, con `GCTAGC` (NheI) dos veces, una en cada copia de la repetición. También aparecen `CGTACG`, `GCATGC`, `ATGCAT` y `ATCGAT`. Su densidad es algo alta, pero en 50 pb no la considero concluyente.

Sugerencia: comprobar si este patrón (repetición con espaciador corto y palíndromos) se repite en otras secuencias de la campaña. Puede ser un artefacto de diseño sintético, porque es muy regular, y no hay evidencia biológica con solo esta secuencia.

**Critic:** **Qué calculé**
- `check_alphabet`: la secuencia es válida y solo tiene A, C, G y T.
- `count_motif` con `CGTAGCTAGCATCG` (14-mer): aparece 2 veces, en las posiciones 21 y 37 (1-based; la herramienta da 0-based: 20 y 36). Esto confirma la repetición.
- `count_motif` con `GCTAGC`: aparece 2 veces, en las posiciones 25 y 41. Una cae en cada copia, así que no es un hallazgo independiente. Es parte de la misma repetición.
- `count_motif` con `ATCG`: aparece en las posiciones 19, 31, 35 y 47. Esto me llevó a revisar los límites de la repetición.

**Intentos de falsificación**
- **Azar:** hay unos 37 pares de posiciones posibles para un 14-mer en 50 pb. La probabilidad de que algún par coincida exactamente es de unos 685/4¹⁴, es decir, ≈2,5×10⁻⁶. El azar no lo explica.
- **Error de interpretación del EXPLORER:** el "espaciador AT" no es tal. Las posiciones de `ATCG` (19 y 35) y la lectura directa de la secuencia muestran que la repetición real es `ATCGTAGCTAGCATCG`, de 16 pb. Aparece en 19-34 y en 35-50, en tándem y sin espaciador. La repetición es más larga y más limpia de lo que dijo el EXPLORER. Se extiende hasta la posición 18 (C frente a G), donde se rompe.
- **Palíndromos:** no aportan evidencia. Los sitios de 6 pb (`GCTAGC`, `CGTACG`, `GCATGC`, `ATGCAT`, `ATCGAT`) son comunes en secuencias cortas. Además, `GCTAGC` solo se repite porque la repetición está duplicada. Descarto este punto como evidencia.
- **Limitaciones:** es una sola secuencia de 50 pb. La regularidad sugiere un posible diseño sintético, y no hay evidencia de función biológica. Eso afecta a la interpretación, pero no a que la repetición exista.

**Conclusión:** la repetición en tándem exacta de 16 pb es real y el azar no la explica. Lo único que se sostiene es esa repetición, no los palíndromos.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_002
**Explorer:** Sí, hay un patrón claro: el 7-mer `GATTACA` aparece 5 veces, en las posiciones 6, 16, 26, 36 y 47 (1-based, contado a mano; conviene confirmarlo con `count_motif`).

- **Estructura:** las copias están separadas por espaciadores cortos y distintos, `GTC`, `TTC`, `CGA` y `TGCA`. Las cuatro primeras tienen un periodo de 10 pb exactas y la última se desplaza a 11. La secuencia termina justo con la quinta copia.
- **Azar:** en 53 pb, esperar 5 copias de un 7-mer es del orden de 0,003 copias por azar, así que la repetición es real. Ya había comprobado que la repetición no se extiende más allá del 7-mer, porque cada copia va precedida de G pero lo que sigue varía.
- **Cautela:** el motivo es `GATTACA`, una palabra reconocible, y la regularidad es muy alta, así que parece un diseño sintético y no hay evidencia de función biológica. Tampoco comparte motivo con seq_001, cuya repetición era `ATCGTAGCTAGCATCG`, por lo que no veo un patrón común entre ambas.

**Critic:** Resultado: SOBREVIVE. El patrón resiste la falsificación.

**Qué calculé**
- `check_alphabet`: la secuencia es válida y solo tiene A, C, G y T. No hay caracteres raros que inflen el resultado.
- `count_motif` con `GATTACA`: devuelve 5 apariciones, en las posiciones 5, 15, 25, 35 y 46. La herramienta indexa desde 0, así que en base 1 son 6, 16, 26, 36 y 47. Esto coincide con lo que dijo el EXPLORER, y no hay discrepancia de conteo. La última copia termina en la base 53, el final de la secuencia.

**Intentos de falsificación**
- **Azar:** la probabilidad de un 7-mer concreto en una posición dada es 4⁻⁷ ≈ 6,1×10⁻⁵. Con unas 47 posiciones posibles, lo esperado son unas 0,003 copias. Observar 5 copias, con espaciado casi regular de 10 pb, no se explica por azar. Los cálculos del EXPLORER son correctos.
- **Motivo elegido a posteriori:** el riesgo es que el motivo se escogiera después de ver los datos. Aquí no pesa mucho, porque 5 copias exactas de 7 pb con periodicidad de 10 pb son demasiado regulares para una coincidencia.
- **Solapamiento o artefacto de conteo:** las posiciones están separadas por 10 pb o más, y el motivo mide 7 pb. Las copias no se solapan y no hay conteo doble.

**Limitaciones**
- Solo hay evidencia de una repetición, no de función biológica. El EXPLORER ya lo señaló.
- La regularidad apunta a una secuencia sintética o de diseño.
- Eso no afecta a la pregunta de si el patrón es real. Lo es.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_003
**Explorer:** Sí, hay algo que vale la pena investigar (secuencia de 51 pb, solo A/C/G/T, conté a mano y conviene confirmar con `count_motif`).

- **Tándem de ATCG:** `ATCGATCGATCG` (3×`ATCG`, pos. 28-39) es una repetición en tándem exacta de 12 pb y muy improbable por azar. Tiene la misma unidad `ATCG` que la repetición de seq_001.
- **Repetición dispersa:** el 10-mer `GCTAGCTAGG` aparece en las pos. 10-19 y 42-51, con 22 pb entre copias. La segunda copia termina justo en el extremo 3'. Además, `CTAGCTAG` es un tándem de `CTAG`.
- **Vínculo con seq_001:** la zona `ATCGTAGCTAGC` (pos. 36-47) es idé

**Critic:** **Qué calculé**
- `check_alphabet`: la secuencia es válida y solo tiene A, C, G y T.
- `count_motif` para `ATCG`: 3 apariciones, en las posiciones 27, 31 y 35 (base 0). Están espaciadas cada 4 pb, así que forman un tándem continuo. `ATCGATCGATCG` aparece una vez, en la posición 27 (base 0), que es la 28–39 en base 1. Esto confirma lo que dijo el EXPLORER.
- `count_motif` para `GCTAGCTAGG`: 2 apariciones, en las posiciones 9 y 41 (base 0), que son la 10–19 y la 42–51 en base 1. También se confirma la repetición dispersa.
- `count_motif` para `CTAG`: 4 apariciones, en las posiciones 10, 14, 42 y 46. Hay dos tándems de `CTAG` (`CTAGCTAG`), uno en cada copia del 10-mer.

**Intentos de falsificación**
- **Tándem de `ATCG`:** calculé el azar a mano, sin herramienta. En una secuencia aleatoria, la probabilidad de que una posición empiece un 12-mer con periodo 4 es de unos 4⁻⁸ ≈ 1,5·10⁻⁵. Con unas 40 posiciones posibles, el valor esperado es de unos 6·10⁻⁴. Es improbable por azar, aunque no imposible.
- **10-mer repetido:** calculé también esta probabilidad a mano. La probabilidad de que dos posiciones compartan un 10-mer exacto es de unos 4⁻¹⁰ ≈ 10⁻⁶. Con unos 800 pares de posiciones posibles, el valor esperado es de unos 10⁻³. También es improbable por azar.
- **Posible sesgo:** `CTAGCTAG` y `ATCGATCG` son motivos de baja complejidad. Eso hace que las repeticiones sean algo más probables que en una secuencia aleatoria uniforme. Además, el EXPLORER eligió los motivos después de mirar los datos, y la secuencia es corta. Por eso las probabilidades anteriores son optimistas.
- **Vínculo con seq_001:** el texto del hallazgo está cortado. No pude verificar esa afirmación y no la tuve en cuenta.

**Conclusión:** las dos estructuras (el tándem exacto de 12 pb y la repetición exacta de 10 pb) están confirmadas. Cada una tiene una probabilidad por azar del orden de 10⁻³ o menor, y ese valor sigue siendo bajo aunque lo corrija por el sesgo de baja complejidad. Que aparezcan las dos juntas refuerza el patrón. No pude confirmar que sea funcional, solo que no se explica bien por azar.

SOBREVIVE

**Estado final:** SOBREVIVE

## seq_004
**Explorer:** Hay algo modesto, que no llega a ser una repetición fuerte (49 pb, solo A/C/G/T; posiciones en base 1, contadas a mano y sin verificar con `count_motif`).

- **Motivo repetido:** `GCCGTA` aparece 3 veces, en las posiciones 3, 14 y 32. Las dos primeras copias se extienden a `GCCGTAG` (3-9 y 14-20), y la tercera diverge en la base 7 (`GCCGTAT`). Por azar se esperarían ~0,01 copias de un 6-mer concreto, pero el motivo se eligió a posteriori y las copias no están a un espaciado regular (11 y 18 pb), así que es evidencia moderada.
- **Sitios palindrómicos:** `GGATCC` (BamHI, 20-25) y `GCTAGC` (NheI, 28-33) están separados por solo 2 pb. También aparecen `CATG` y `TCGA`. En 49 pb no lo considero concluyente, aun

**Critic:** 

**Estado final:** DESCARTADO

## seq_005
**Explorer:** **No veo nada que merezca investigarse más (50 pb, solo A/C/G/T, contado a mano y sin verificar con herramientas).**

- **Lo único llamativo:** `GGATCC` (BamHI, pos. 5-10) y `GCTAGG` al inicio, que recuerdan al par BamHI/NheI de seq_004, ya descartada. Aquí no hay NheI completo (`GCTAGG` ≠ `GCTAGC`). Un solo palíndromo de 6 pb es lo esperable por azar en 50 pb (~0,7 esperados).
- **Repeticiones:** solo hay 5-meros sueltos, como `TAGCA` en 12-16 y 37-41, o `ATGC` en 25-28 y 42-45. Con ese tamaño se esperan por azar en una secuencia de esta longitud, y no hay tándems ni espaciado regular.
- **Conclusión:** la composición es irregular, sin baja complejidad y sin repeticiones largas. No hay un hallazgo real, así que no propongo ninguno.

**Critic:** **Qué calculé**
- `check_alphabet`: la secuencia es válida y solo tiene A, C, G y T.
- `count_motif` con `GGATCC`: aparece 1 vez, en la posición 4 (índice base 0), es decir, 5-10 en base 1. Coincide con el EXPLORER. Es un único sitio BamHI.
- `count_motif` con `GCTAGC` (NheI): 0 apariciones. Entonces no existe el par BamHI/NheI.
- `count_motif` con `TAGCA`: 2 apariciones, en las posiciones 11 y 36 (base 0). Las posiciones que dio el EXPLORER (12-16 y 37-41) coinciden en base 1.
- `count_motif` con `ATGC`: 2 apariciones, en las posiciones 24 y 41 (base 0). El EXPLORER dio 25-28 y 42-45, que coinciden en base 1.

**Evaluación escéptica**
- Un sitio de 6 pb aislado es esperable por azar. La probabilidad por posición es 1/4096 en un palíndromo específico, con 45 posiciones posibles. Eso da una probabilidad de aproximadamente 1%. El motivo `GGATCC` en sí es específico, pero un único sitio no es una pauta repetida. Con tantos sitios de restricción posibles, encontrar alguno por azar es común.
- Los motivos repetidos son cortos (4-5 pb), aparecen solo 2 veces y están muy separados. No forman tándems ni tienen espaciado regular. El número de apariciones es el que se espera por azar en 50 pb.
- No hay evidencia de baja complejidad ni de repeticiones largas.
- El EXPLORER no propuso ningún hallazgo, y mis comprobaciones confirman que no hay nada que lo sustituya.

DESCARTADO

**Estado final:** DESCARTADO

