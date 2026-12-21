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
