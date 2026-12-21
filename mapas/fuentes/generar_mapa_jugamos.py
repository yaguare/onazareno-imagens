"""Mapa de Enlaces iluminados de jugamos.us (castellano neutro, audiencia hispana de EE. UU.).

Una fila por post, existente o futuro: (slug, [formas]). El slug es un compromiso:
el post futuro lleva exactamente ese slug. Aprobado por Daniel el 02/12/2026.
Sección "Preguntas de la Biblia" (categoría 14) y, desde la versión 2026-12-03.1,
la serie "Cultura general" (subcategorías 15 ciencia, 16 geografía, 17 historia),
en un bloque separado; desde 2026-12-03.2, la segunda tanda de geografía. Desde 2026-12-21.1,
las sopas de letras (categoría 20) y los slugs nuevos de los tests de ciencia renombrados.
Los exámenes de manejo quedan afuera por ahora.

Ojo: el plugin no marca dentro de <script>, así que las preguntas del motor
jugamos-quiz (JSON) nunca se marcan; solo la intro y el párrafo de fuente.

Uso: python3 generar_mapa_jugamos.py <version>  -> escribe ../jugamos.json
"""
import json, sys, os

FILAS = [
    # existentes (IDs 79-84, primera tanda)
    ("preguntas-de-la-biblia-con-respuestas", ["preguntas de la Biblia con respuestas", "100 preguntas de la Biblia"]),
    ("preguntas-biblicas-para-adultos", ["preguntas bíblicas para adultos"]),
    ("preguntas-biblicas-para-jovenes", ["preguntas bíblicas para jóvenes"]),
    ("preguntas-biblicas-dificiles", ["preguntas bíblicas difíciles"]),
    ("preguntas-biblicas-para-mujeres", ["mujeres de la Biblia", "preguntas bíblicas para mujeres"]),
    ("preguntas-capciosas-de-la-biblia", ["preguntas capciosas de la Biblia"]),
    # existentes (IDs 104-109, temáticos)
    ("preguntas-de-personajes-biblicos", ["personajes bíblicos", "personajes de la Biblia"]),
    ("preguntas-biblicas-del-antiguo-testamento", ["Antiguo Testamento"]),
    ("preguntas-biblicas-sobre-jesus", ["vida de Jesús", "Jesús"]),
    ("preguntas-biblicas-del-libro-de-exodo", ["libro de Éxodo", "Éxodo", "Moisés"]),
    ("preguntas-biblicas-del-libro-de-mateo", ["evangelio de Mateo", "libro de Mateo"]),
    ("preguntas-biblicas-del-libro-de-numeros", ["libro de Números"]),
    # futuros (slug comprometido)
    ("preguntas-biblicas-de-navidad", ["nacimiento de Jesús", "Navidad"]),
    ("preguntas-biblicas-del-libro-de-genesis", ["libro de Génesis", "Génesis", "arca de Noé"]),
    ("preguntas-biblicas-sobre-la-familia", ["familia en la Biblia", "matrimonio en la Biblia"]),
    ("preguntas-biblicas-del-apocalipsis", ["Apocalipsis"]),
    ("preguntas-biblicas-del-nuevo-testamento", ["Nuevo Testamento"]),
    ("preguntas-biblicas-del-libro-de-hechos", ["Hechos de los Apóstoles", "libro de los Hechos"]),

    # ---- Cultura general, primera tanda (agendada desde el 13/12/2026) ----
    ("preguntas-de-biologia-sobre-el-cuerpo-humano", ["cuerpo humano"]),
    ("preguntas-de-astronomia-sobre-el-sistema-solar", ["sistema solar"]),
    ("preguntas-de-biologia-sobre-los-animales", ["preguntas de animales", "reino animal"]),
    ("paises-y-capitales-de-america-latina", ["capitales de América Latina", "países y capitales"]),
    ("preguntas-de-historia-universal", ["historia universal"]),
    ("preguntas-sobre-la-revolucion-francesa", ["Revolución francesa"]),

    # ---- Geografía, segunda tanda (agendada del 14 al 16/12/2026), desde 2026-12-03.2 ----
    # Formas largas a propósito: la intro de cada post va sin enlaces (decisión de Daniel).
    ("rios-de-espana", ["ríos de España"]),
    ("rios-de-europa", ["ríos de Europa"]),
    ("rios-de-america-del-norte", ["ríos de América del Norte"]),
    ("rios-de-america-del-sur", ["ríos de América del Sur"]),
    ("mares-del-mundo", ["mares del mundo", "mares y océanos del mundo"]),
    ("fronteras-entre-paises", ["fronteras entre países", "límites entre países"]),
    ("volcanes", ["volcanes del mundo"]),
    ("cordillera-de-los-andes", ["cordillera de los Andes"]),
    ("montanas-de-america", ["montañas de América"]),

    # ---- Sopas de letras (categoría 20), desde 2026-12-21.1 ----
    # Siempre con "sopa de letras" en la forma: el tema suelto pertenece a los tests.
    ("sopa-de-letras-de-animales", ["sopa de letras de animales", "sopas de letras de animales"]),
    ("sopa-de-letras-de-la-biblia", ["sopa de letras de la Biblia", "sopas de letras de la Biblia", "sopa de letras bíblica"]),
    ("sopa-de-letras-de-numeros", ["sopa de letras de números", "sopa de números"]),
    ("sopa-de-letras-de-navidad", ["sopa de letras de Navidad"]),
    ("sopa-de-letras-en-ingles", ["sopa de letras en inglés"]),
    ("sopa-de-letras-de-comidas", ["sopa de letras de comidas"]),
    ("sopa-de-letras-de-matematicas", ["sopa de letras de matemáticas"]),
    ("sopa-de-letras-de-paises", ["sopa de letras de países"]),
    ("sopa-de-letras-de-futbol", ["sopa de letras de fútbol"]),
    ("sopa-de-letras-de-valores", ["sopa de letras de valores"]),

    # ---- Geografía y ciencia que faltaban, y segunda tanda de sopas, desde 2026-12-21.3 ----
    ("capitales-del-mundo", ["capitales del mundo"]),
    ("islas-y-archipielagos", ["islas y archipiélagos"]),
    ("lagos-y-lagunas", ["lagos y lagunas", "lago Titicaca"]),
    ("desiertos-del-mundo", ["desiertos del mundo", "desierto del Sahara"]),
    ("cordilleras-de-europa-y-asia", ["cordilleras de Europa y Asia", "Himalaya"]),
    ("estrechos-y-canales", ["estrecho de Magallanes", "canal de Panamá"]),
    ("peninsulas-del-mundo", ["penínsulas del mundo"]),
    ("banderas-del-mundo", ["banderas del mundo", "banderas de países"]),
    ("oceanos-del-mundo", ["océanos del mundo", "océano Pacífico", "océano Atlántico"]),
    ("golfos-y-bahias", ["golfos y bahías"]),
    ("rios-de-asia", ["ríos de Asia"]),
    ("rios-de-africa", ["ríos de África"]),
    ("cataratas-y-cascadas", ["cataratas del Iguazú", "Salto Ángel"]),
    ("glaciares-del-mundo", ["glaciares del mundo", "Perito Moreno"]),
    ("montanas-de-europa", ["montañas de Europa"]),
    ("montanas-de-asia", ["montañas de Asia", "Everest"]),
    ("paises-de-europa", ["países de Europa"]),
    ("paises-de-asia", ["países de Asia"]),
    ("paises-de-africa", ["países de África"]),
    ("paises-de-oceania", ["países de Oceanía"]),
    ("paises-de-america-central-y-el-caribe", ["países de América Central y el Caribe"]),
    ("paises-mas-grandes-del-mundo", ["países más grandes del mundo"]),
    ("paises-mas-pequenos-del-mundo", ["países más pequeños del mundo"]),
    ("paises-sin-salida-al-mar", ["países sin salida al mar"]),
    ("comunidades-autonomas-de-espana", ["comunidades autónomas de España"]),
    ("provincias-de-espana", ["provincias de España"]),
    ("estados-de-estados-unidos", ["estados de Estados Unidos"]),
    ("estados-de-mexico", ["estados de México"]),
    ("provincias-de-argentina", ["provincias de Argentina"]),
    ("estados-de-brasil", ["estados de Brasil"]),
    ("ciudades-mas-pobladas-del-mundo", ["ciudades más pobladas del mundo"]),
    ("capitales-a-orillas-de-rios", ["capitales a orillas de ríos"]),
    ("preguntas-de-biologia-sobre-la-celula", ["partes de la célula", "mitocondrias"]),
    ("preguntas-de-biologia-sobre-las-plantas", ["fotosíntesis"]),
    ("preguntas-de-quimica-sobre-la-tabla-periodica", ["tabla periódica"]),
    ("preguntas-de-quimica-sobre-la-vida-cotidiana", ["química en la cocina", "química de la vida cotidiana"]),
    ("preguntas-de-fisica-sobre-la-luz-y-el-sonido", ["velocidad del sonido", "velocidad de la luz"]),
    ("preguntas-de-fisica-sobre-la-electricidad-y-el-magnetismo", ["electricidad y magnetismo", "campo magnético"]),
    ("preguntas-de-biologia-sobre-genetica", ["genética", "ADN"]),
    ("preguntas-de-biologia-sobre-la-evolucion", ["evolución de las especies", "fósiles"]),
    ("preguntas-de-biologia-sobre-los-hongos", ["hongos y microbios"]),
    ("preguntas-de-quimica-organica", ["química orgánica"]),
    ("preguntas-de-quimica-sobre-el-agua", ["ciclo del agua"]),
    ("preguntas-de-quimica-sobre-los-metales", ["metales y aleaciones", "aleación"]),
    ("preguntas-de-fisica-sobre-las-maquinas-simples", ["máquinas simples", "ley de la palanca"]),
    ("preguntas-de-fisica-sobre-la-radiactividad", ["radiactividad", "energía nuclear"]),
    ("preguntas-de-fisica-sobre-las-unidades-de-medida", ["unidades de medida", "sistema métrico"]),
    ("preguntas-de-matematicas-sobre-la-geometria", ["geometría"]),
    ("preguntas-de-matematicas-sobre-fracciones-y-porcentajes", ["fracciones y porcentajes"]),
    ("preguntas-de-matematicas-sobre-la-probabilidad", ["probabilidad y azar"]),
    ("preguntas-de-quimica-sobre-los-acidos-y-las-bases", ["ácidos y bases"]),
    ("preguntas-de-quimica-sobre-el-fuego", ["triángulo del fuego", "fuegos artificiales"]),
    ("preguntas-de-quimica-sobre-los-gases", ["efecto invernadero", "capa de ozono"]),
    ("preguntas-de-fisica-sobre-la-gravedad", ["ley de la gravedad", "fuerza de gravedad"]),
    ("preguntas-de-fisica-sobre-el-movimiento", ["leyes de Newton"]),
    ("preguntas-de-fisica-sobre-el-calor", ["calor y temperatura"]),
    ("preguntas-de-anatomia", ["anatomía"]),
    ("preguntas-de-anatomia-sobre-los-huesos", ["esqueleto humano", "osteoporosis"]),
    ("preguntas-de-anatomia-sobre-el-corazon", ["circulación de la sangre", "grupo sanguíneo"]),
    ("preguntas-de-matematicas-sobre-la-logica", ["acertijos de lógica"]),
    ("preguntas-de-matematicas-sobre-el-calendario", ["año bisiesto"]),
    ("preguntas-de-quimica-sobre-los-cristales", ["piedras preciosas"]),
    ("preguntas-de-quimica-sobre-el-plastico", ["reciclaje"]),
    ("preguntas-de-fisica-sobre-la-flotacion", ["Arquímedes"]),
    ("preguntas-de-fisica-sobre-las-energias-renovables", ["energías renovables"]),
    ("preguntas-de-biologia", ["preguntas de biología"]),
    ("preguntas-de-quimica", ["preguntas de química"]),
    ("preguntas-de-fisica", ["preguntas de física"]),
    ("preguntas-de-matematicas", ["preguntas de matemáticas"]),
    ("sopa-de-letras-de-dinosaurios", ["sopa de letras de dinosaurios"]),
    ("sopa-de-letras-de-los-10-mandamientos", ["sopa de letras de los 10 mandamientos"]),
    ("sopa-de-letras-de-animales-en-ingles", ["sopa de letras de animales en inglés"]),
    ("sopa-de-letras-de-frutas-y-verduras", ["sopa de letras de frutas y verduras"]),
    ("sopa-de-letras-del-cuerpo-humano", ["sopa de letras del cuerpo humano"]),
    ("sopa-de-letras-de-san-valentin", ["sopa de letras de San Valentín"]),
    ("sopa-de-letras-de-geografia", ["sopa de letras de geografía"]),
    ("sopa-de-letras-de-instrumentos-musicales", ["sopa de letras de instrumentos musicales"]),
    ("sopa-de-letras-de-profesiones-y-oficios", ["sopa de letras de profesiones y oficios"]),
    # tercera tanda de sopas, 2026-12-21.5
    ("sopa-de-letras-de-aves", ["sopa de letras de aves"]),
    ("sopa-de-letras-de-la-creacion", ["sopa de letras de la creación"]),
    ("sopa-de-letras-de-verbos-en-ingles", ["sopa de letras de verbos en inglés"]),
    ("sopa-de-letras-de-cocina", ["sopa de letras de cocina"]),
    ("sopa-de-letras-del-universo", ["sopa de letras del universo"]),
    ("sopa-de-letras-de-primavera", ["sopa de letras de primavera"]),
    ("sopa-de-letras-de-la-independencia-de-mexico", ["sopa de letras de la independencia de México"]),
    ("sopa-de-letras-de-juegos-tradicionales", ["sopa de letras de juegos tradicionales"]),
    ("sopa-de-letras-de-las-emociones", ["sopa de letras de las emociones"]),
    ("sopa-de-letras-de-autos-y-senales-de-transito", ["sopa de letras de autos y señales de tránsito"]),
    # cuarta tanda de sopas (título = tópico: tema específico), 2026-12-21.6
    ("sopa-de-letras-de-animales-insectos-del-jardin", ["sopa de letras de los insectos del jardín"]),
    ("sopa-de-letras-de-la-biblia-los-milagros-de-jesus", ["sopa de letras de los milagros de Jesús"]),
    ("sopa-de-letras-en-ingles-los-colores", ["sopa de letras de los colores en inglés"]),
    ("sopa-de-letras-de-comida-mexicana-tacos-y-antojitos", ["sopa de letras de tacos y antojitos"]),
    ("sopa-de-letras-del-medio-ambiente-el-cuidado-del-agua", ["sopa de letras del cuidado del agua"]),
    ("sopa-de-letras-de-verano-un-dia-de-playa", ["sopa de letras de un día de playa"]),
    ("sopa-de-letras-de-historia-el-antiguo-egipto", ["sopa de letras del antiguo Egipto"]),
    ("sopa-de-letras-de-deportes-el-atletismo", ["sopa de letras de atletismo"]),
    ("sopa-de-letras-de-derechos-humanos-los-derechos-de-los-ninos", ["sopa de letras de los derechos de los niños"]),
    # quinta tanda de sopas, 2026-12-21.7
    ("sopa-de-letras-de-halloween-monstruos-y-criaturas", ["sopa de letras de Halloween"]),
    ("sopa-de-letras-de-animales-los-de-la-selva", ["sopa de letras de animales de la selva"]),
    ("sopa-de-letras-en-ingles-las-frutas", ["sopa de letras de frutas en inglés"]),
    ("sopa-de-letras-del-cuerpo-humano-el-sistema-digestivo", ["sopa de letras del sistema digestivo"]),
    ("sopa-de-letras-de-la-biblia-el-libro-de-reyes", ["sopa de letras del libro de Reyes"]),
    ("sopa-de-letras-de-comidas-postres-y-dulces", ["sopa de letras de postres y dulces"]),
    ("sopa-de-letras-de-valores-la-amistad", ["sopa de letras de la amistad"]),
    ("sopa-de-letras-de-videojuegos-el-vocabulario-del-jugador", ["sopa de letras de videojuegos"]),
    ("sopa-de-letras-de-historia-el-imperio-romano", ["sopa de letras del Imperio romano"]),
    # sexta tanda de sopas, 2026-12-21.8
    ("sopa-de-letras-de-tecnologia-la-computadora", ["sopa de letras de tecnología", "sopa de letras de la computadora"]),
    ("sopa-de-letras-de-dia-de-muertos-la-ofrenda", ["sopa de letras de Día de Muertos"]),
    ("sopa-de-letras-de-animales-los-domesticos", ["sopa de letras de animales domésticos"]),
    ("sopa-de-letras-de-la-biblia-el-hijo-prodigo", ["sopa de letras del hijo pródigo"]),
    ("sopa-de-letras-en-ingles-los-meses-y-los-dias", ["sopa de letras de los meses y los días en inglés"]),
    ("sopa-de-letras-de-paises-europa-y-sus-capitales", ["sopa de letras de Europa y sus capitales"]),
    ("sopa-de-letras-de-educacion-fisica-ejercicios-y-calentamiento", ["sopa de letras de educación física"]),
    ("sopa-de-letras-de-emociones-la-autoestima", ["sopa de letras de la autoestima"]),
    ("sopa-de-letras-de-comidas-el-desayuno", ["sopa de letras del desayuno"]),
    # séptima tanda de sopas (18), 2026-12-21.9
    ("sopa-de-letras-del-cuerpo-humano-el-sistema-respiratorio", ["sopa de letras del sistema respiratorio"]),
    ("sopa-de-letras-de-futbol-el-mundial", ["sopa de letras del Mundial"]),
    ("sopa-de-letras-de-la-biblia-el-arca-de-noe", ["sopa de letras del arca de Noé"]),
    ("sopa-de-letras-de-animales-los-del-mar", ["sopa de letras de animales del mar"]),
    ("sopa-de-letras-en-ingles-la-familia", ["sopa de letras de la familia en inglés"]),
    ("sopa-de-letras-de-flores-las-de-primavera", ["sopa de letras de flores"]),
    ("sopa-de-letras-de-historia-la-revolucion-francesa", ["sopa de letras de la Revolución francesa"]),
    ("sopa-de-letras-de-frutas-las-tropicales", ["sopa de letras de frutas tropicales"]),
    ("sopa-de-letras-de-oficios-los-de-la-construccion", ["sopa de letras de la construcción"]),
    ("sopa-de-letras-de-biologia-la-celula", ["sopa de letras de la célula"]),
    ("sopa-de-letras-de-arte-la-pintura", ["sopa de letras de la pintura", "sopa de letras de arte"]),
    ("sopa-de-letras-de-la-biblia-moises-y-el-exodo", ["sopa de letras de Moisés"]),
    ("sopa-de-letras-de-animales-las-razas-de-perros", ["sopa de letras de perros", "sopa de letras de razas de perros"]),
    ("sopa-de-letras-en-ingles-los-numeros", ["sopa de letras de los números en inglés"]),
    ("sopa-de-letras-de-halloween-los-disfraces", ["sopa de letras de los disfraces"]),
    ("sopa-de-letras-de-paises-america-del-sur-y-sus-capitales", ["sopa de letras de América del Sur"]),
    ("sopa-de-letras-de-comida-mexicana-chiles-y-salsas", ["sopa de letras de chiles y salsas"]),
    ("sopa-de-letras-de-valores-las-normas-de-convivencia", ["sopa de letras de las normas de convivencia"]),
    # octava tanda de sopas (22), 2026-12-21.10
    ("sopa-de-letras-del-medio-ambiente-el-reciclaje", ["sopa de letras de reciclaje", "sopa de letras del reciclaje"]),
    ("sopa-de-letras-de-la-biblia-la-parabola-del-sembrador", ["sopa de letras del sembrador", "sopa de letras de la parábola del sembrador"]),
    ("sopa-de-letras-de-futbol-posiciones-y-jugadas", ["sopa de letras de posiciones de fútbol"]),
    ("sopa-de-letras-en-ingles-los-utiles-escolares", ["sopa de letras de útiles escolares en inglés"]),
    ("sopa-de-letras-de-cumpleanos-la-fiesta", ["sopa de letras de cumpleaños"]),
    ("sopa-de-letras-de-animales-los-mamiferos", ["sopa de letras de mamíferos"]),
    ("sopa-de-letras-de-arte-el-teatro", ["sopa de letras de teatro"]),
    ("sopa-de-letras-de-historia-la-antigua-grecia", ["sopa de letras de la antigua Grecia"]),
    ("sopa-de-letras-de-comidas-las-bebidas", ["sopa de letras de bebidas"]),
    ("sopa-de-letras-de-valores-la-solidaridad", ["sopa de letras de la solidaridad"]),
    ("sopa-de-letras-del-cuerpo-humano-los-cinco-sentidos", ["sopa de letras de los sentidos", "sopa de letras de los cinco sentidos"]),
    ("sopa-de-letras-de-la-biblia-el-salmo-23", ["sopa de letras del Salmo 23"]),
    ("sopa-de-letras-de-deportes-los-juegos-olimpicos", ["sopa de letras de los Juegos Olímpicos"]),
    ("sopa-de-letras-en-ingles-los-adjetivos", ["sopa de letras de adjetivos en inglés"]),
    ("sopa-de-letras-de-invierno-la-nieve-y-el-frio", ["sopa de letras de invierno"]),
    ("sopa-de-letras-de-aves-las-rapaces", ["sopa de letras de aves rapaces"]),
    ("sopa-de-letras-de-arte-el-cine", ["sopa de letras de cine"]),
    ("sopa-de-letras-de-paises-asia-y-sus-capitales", ["sopa de letras de Asia y sus capitales"]),
    ("sopa-de-letras-de-alimentos-los-saludables", ["sopa de letras de alimentos saludables"]),
    ("sopa-de-letras-de-profesiones-las-de-la-salud", ["sopa de letras de profesiones de la salud"]),
    ("sopa-de-letras-de-autos-las-marcas", ["sopa de letras de marcas de autos"]),
    ("sopa-de-letras-de-automovilismo-los-circuitos", ["sopa de letras de circuitos de carreras", "sopa de letras de circuitos de automovilismo"]),
]


def main(version):
    entradas, vistos = [], {}
    for slug, formas in FILAS:
        for f in formas:
            if f in vistos and vistos[f] != slug:
                raise SystemExit(f'Forma duplicada: {f!r} -> {vistos[f]} y {slug}')
            vistos[f] = slug
            entradas.append([f, slug])
    out = {"sitio": "jugamos.us", "version": version, "tope": 30, "entradas": entradas}
    dest = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'jugamos.json')
    json.dump(out, open(dest, 'w', encoding='utf-8'), ensure_ascii=False)
    print(len({s for _, s in entradas}), 'slugs,', len(entradas), 'formas ->', dest)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '0')
