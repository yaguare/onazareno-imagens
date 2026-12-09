# Mapas de Enlaces iluminados

Un mapa por sitio: `<sitio>.json` con `{"version", "tope", "entradas": [[forma, slug], ...]}`.
Se carga en el sitio con la ability `enlaces-iluminados/cargar-mapa` usando la URL raw **con hash de commit**.

## horoscopoalfa.com
- Fuente editable: `fuentes/mapa-enlaces-iluminados-horoscopoalfa.xlsx` (hoja Mapa: una fila por post, existente o futuro).
- Regenerar la hoja: `python3 generar_mapa.py` (lee `existentes.json` para la columna Estado).
- Exportar: `python3 exportar_json.py fuentes/mapa-enlaces-iluminados-horoscopoalfa.xlsx horoscopoalfa.json <version>`.
- `marcar.py`: prototipo en Python de las reglas de marcado de la 1.3.0 (la limpieza de la 1.3.1 está solo en el plugin).
- Regla de oro: el slug de una fila es un compromiso; el post, cuando se escriba, lleva exactamente ese slug.

## venusreports.com
- Fuente editable: `fuentes/mapa-enlaces-iluminados-venusreports.xlsx` (en inglés; slugs propios del sitio).
- Regenerar la hoja: `python3 generar_mapa_venusreports.py` (lee `existentes-venusreports.json`).
- Exportar: `python3 exportar_json.py fuentes/mapa-enlaces-iluminados-venusreports.xlsx venusreports.json <version> venusreports.com`.
- Fila de bloqueo: "Venus Reports" apunta a `ei-bloqueo-venus-reports`, un slug que nunca se publica, para que la marca no enlace al planeta Venus.
- Angel Numbers y Twin Flames (13/11/2026): pilar `angel-numbers`, 40 números `{n}-angel-number` (con su hora espejo cuando existe, ej. "4:44"), 6 páginas de twin flame y 4 herramientas futuras (`angel-number-calculator`, `twin-flame-calculator`, `mirror-hours`, `twin-flame-reading`). Slugs comprometidos.
- Ascendentes (13/11/2026): pilares `{sign}-rising` ("Aries rising", "ascendant in Aries"…) y 144 combinaciones `{sun}-sun-{rising}-rising` ("Aries Sun Aries Rising", "Aries Sun with Aries rising"…). "ascendant" a secas sigue yendo a `rising-sign` (futura calculadora).

## orbelis.com.br
- Fuente editable: `fuentes/mapa-enlaces-iluminados-orbelis.xlsx` (portugués de Brasil; slugs reales del sitio con sus excepciones).
- Regenerar la hoja: `python3 generar_mapa_orbelis.py` (lee `existentes-orbelis.json`, inventario del 07/11/2026: 776 posts).
- Exportar: `python3 exportar_json.py fuentes/mapa-enlaces-iluminados-orbelis.xlsx orbelis.json <version> orbelis.com.br`.
- Regla propia: toda fecha completa ("5 de março") se enlaza a su post "nascidos em", también en los horóscopos.
- Excepciones respetadas: 21 slugs de Libra con "nascidos-en", `compatibilidade-capricornio-e-gemini`, `cancer-e-touro`, `signo-virgem`; el 1 de julho va al post 19571 (el `-1o-` queda fuera del mapa).

## horoscopobrasileiro.com.br
- Fuente editable: `fuentes/mapa-enlaces-iluminados-horoscopobrasileiro.xlsx` (portugués de Brasil).
- Regenerar la hoja: `python3 generar_mapa_horoscopobrasileiro.py` (sin inventario; slugs por patrón con sus excepciones).
- Exportar: `python3 exportar_json.py fuentes/mapa-enlaces-iluminados-horoscopobrasileiro.xlsx horoscopobrasileiro.json <version> horoscopobrasileiro.com.br`.
- Destinos: pilares de signo (`signo-{signo}`), planetas (`sol`, `lua`, `venus`...), "nascidos em" (con excepciones de agosto y dezembro), horóscopos 2027 y 2028. Futuros: `lua-nova`, `lua-cheia`, `nascidos-em-3/4-de-setembro`.

## danimanja.com.br
- Fuente editable: `fuentes/mapa-enlaces-iluminados-danimanja.xlsx` (portugués de Brasil; slugs reales del inventario).
- Regenerar la hoja: `python3 generar_mapa_danimanja.py` (lee `existentes-danimanja.json`, inventario del 13/11/2026: 1.454 posts de horóscopo, nascidos em, ángeles, chino y signos).
- Exportar: `python3 exportar_json.py fuentes/mapa-enlaces-iluminados-danimanja.xlsx danimanja.json <version> danimanja.com.br` y después subir `tope` a **55** en el JSON (los anuales por signo llegan a ~50 marcas: 13 títulos pendientes, fechas, signos y planetas).
- Familias (decisión de Daniel, 13/11/2026): planetas (`mercurio`…`plutao`, `planetas-astrologicos-o-sol`, `planetas-astrologicos-a-lua`, pilar `os-planetas-astrologicos`), horóscopos 2026-2028 por título, fechas -> "nascidos em" (post sin "(I)"), ángeles (`anjo-{nome}`), signos -> `signo-{signo}`, "O signo X e o Amor" y Horóscopo Chinês 2027 (solo por título).
- Futuros (compromiso de slug): `horoscopo-{signo}-{mes}-2028` y `horoscopo-do-amor-{signo}-2028`.
- Horas iguais (14/11/2026, mapa `2026-11-14.1`): 24 horas `HH-HH-significado` (formas "11:11", "11h11" y "1:01"…"9:09"), 9 números `NNN-significado` ("444" y "4:44"; "1:11"…"5:55"), `numeros-dos-anjos`, `horas-invertidas-significado` (también "horas espelhadas"), `horas-exatas-significado`, `horas-iguais-no-amor`. Sin formas de 4 cifras (se confunden con años). La superpilar `horas-iguais` es una página y el marcado solo resuelve posts: no va en el mapa.

## aramiastral.com
- Fuente editable: `fuentes/mapa-enlaces-iluminados-aramiastral.xlsx` (castellano neutro).
- Regenerar la hoja: `python3 generar_mapa_aramiastral.py` (sin inventario).
- Exportar: `python3 exportar_json.py fuentes/mapa-enlaces-iluminados-aramiastral.xlsx aramiastral.json <version> aramiastral.com`.
- Decisión de Daniel (16/11/2026): solo entidades astrológicas. Ángeles, horas espejo y números quedan afuera.
- Fechas (16/11/2026): toda fecha completa ("20 de abril") va a `nacidos-el-{d}-de-{mes}` (366, futuros). Después de exportar, subir `tope` a **130** en el JSON (los anuales por signo 2028 llegan a ~90 marcas: 12 mensuales, fechas del calendario, casas y signos; con 90 se cortaba el "Veja também").
- Familias: signos `signo-{signo}`, planetas (`el-sol-en-astrologia`, `la-luna-en-astrologia`, `planeta-{planeta}`, pilar `planetas-en-astrologia`), retrógrados `{planeta}-retrogrado`, `luna-nueva`, `luna-llena`, `eclipses`, horóscopo del amor 2027 (pilar `horoscopo-amor-2027` y `horoscopo-amor-{signo}-2027`, categoría Amor 2027). Todo futuro salvo el amor 2027.
- Ascendentes (20/11/2026, mapa `2026-11-20.1`, futuros): pilar general `que-es-el-ascendente` ("el ascendente", "signo ascendente", "tu ascendente"; sin "ascendente" suelto; se publica con los planetas), 12 pilares `{signo}-y-sus-ascendentes` y 144 combinaciones `{sol}-ascendente-{asc}` ("Aries ascendente Tauro", "Aries con ascendente en Tauro", "Sol en Aries y ascendente en Tauro"…), en la categoría del signo solar. El `tope` del JSON cargado es 55 (el exportador pone 30: corregirlo a mano).
- Calculadora de ascendente (21/11/2026, mapa `2026-11-21.1`, futura): slug `calculadora-de-ascendente` ("calculadora de ascendente", "calcular tu ascendente", "calcula tu ascendente", "calcular mi ascendente"…; formas más largas que "tu ascendente").

## horoscopo777.com.br
- Fuente editable: `fuentes/mapa-enlaces-iluminados-horoscopo777.xlsx` (portugués de Brasil; slugs reales del inventario).
- Regenerar la hoja: `python3 generar_mapa_horoscopo777.py` (lee `existentes-horoscopo777.json`, inventario del 19/11/2026: 974 posts publicados).
- Exportar: `python3 exportar_json.py fuentes/mapa-enlaces-iluminados-horoscopo777.xlsx horoscopo777.json <version> horoscopo777.com.br` y después subir `tope` a **130** en el JSON (los anuales por signo 2028 llegan a ~90 marcas: 12 mensuales, fechas del calendario, casas y signos; con 90 se cortaba el "Veja também").
- Familias: signos `signo-{signo}`, fechas -> "nascidos em" (slugs reales, con `nascidos-en` de Libra, `1o-de-julho` y el 6 de janeiro en `signo-capricornio-…`), casas `casa-{n}-astrologia` y `casas-astrologicas`, pilar de planetas, signos do zodíaco, data de nascimento, series por signo (amor, personalidade, homem, mulher, comunicação, como tratar, horóscopo de hoje), compatibilidades y ascendentes existentes, horóscopos 2027 y 2028 por título.
- Futuros (compromiso de slug): `horoscopo-{signo}-{mes}-2028` y `horoscopo-do-amor-{signo}-2028`.

## jesuslodijo.org
- Fuente editable: `fuentes/generar_mapa_jesuslodijo.py` (castellano neutro; sin hoja: la lista `FILAS` es la fuente).
- Generar: `python3 generar_mapa_jesuslodijo.py <version>` (escribe `jesuslodijo.json`).
- Regla de Daniel (26/11/2026): el slug es SIEMPRE el título completo pasado a slug; por eso cada fila es un título y el slug sale de él. El título de un post futuro queda fijado al entrar en el mapa.
- Cada 30 posts se proponen los títulos de los 30 siguientes, Daniel los aprueba y se agregan a `FILAS`.
- Mapa `2026-11-26.1`: 6 posts existentes (IDs 26, 27, 39-42) + 30 futuros aprobados el 26/11/2026 (historias, bosquejos, para el culto, palabras de Jesús).

## jugamos.us
- Fuente editable: `fuentes/generar_mapa_jugamos.py` (castellano neutro; sin hoja: la lista `FILAS` es la fuente, con slug explícito).
- Exportar: `python3 fuentes/generar_mapa_jugamos.py <version>` -> `jugamos.json` (tope 30).
- Solo la sección "Preguntas de la Biblia" (categoría 14), aprobada por Daniel el 02/12/2026: los 12 posts existentes (IDs 79-84 y 104-109) y 6 futuros con slug comprometido (`preguntas-biblicas-de-navidad`, `-del-libro-de-genesis`, `-sobre-la-familia`, `-del-apocalipsis`, `-del-nuevo-testamento`, `-del-libro-de-hechos`). Exámenes de manejo, afuera por ahora.
- El plugin no marca dentro de `<script>`: las preguntas del motor jugamos-quiz (JSON) nunca se marcan, solo la intro y el párrafo de fuente.

## puzzlebanana.com/us
- Fuente editable: `fuentes/generar_mapa_puzzlebanana_us.py` (inglés de EE. UU.; la lista `FILAS` es la fuente, con slug explícito; un slug por quiz o test).
- Exportar: `python3 fuentes/generar_mapa_puzzlebanana_us.py <version>` -> `puzzlebanana-us.json` (tope 30).
- Aprobado por Daniel el 09/12/2026 (mapa + grillas en un hub). Las preguntas (`div.bq-item`), los tests (`div.bt-item`, `div.bt-result`) y el juego de mapa (`div.pbm`) llevan `ei-nao`: solo se marcan la intro y los párrafos de "How the quiz works" / "How the scoring works".
- Al sumar una tanda: agregar sus filas a `FILAS`, versión nueva, push, `cargar-mapa` con el hash y `marcar-posts` sobre la tanda.
