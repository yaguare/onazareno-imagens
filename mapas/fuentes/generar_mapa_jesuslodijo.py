"""Mapa de Enlaces iluminados de jesuslodijo.org (castellano neutro).

Una fila por post, existente o futuro: (título, [formas]). El slug es SIEMPRE el
título completo pasado a slug (regla de Daniel, 26/11/2026), así que el título de
un post futuro queda fijado al entrar en el mapa. Cada 30 posts se proponen los
títulos de los 30 siguientes y se agregan aquí.

Uso: python3 generar_mapa_jesuslodijo.py <version>  -> escribe ../jesuslodijo.json
"""
import json, re, sys, unicodedata, os

def slugify(t):
    t = t.lower().replace('ñ', 'n')
    t = ''.join(c for c in unicodedata.normalize('NFD', t) if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')

# (título, formas)  — existentes (IDs 26, 27, 39-42) y tanda de títulos aprobada el 26/11/2026
FILAS = [
    # existentes
    ("Bosquejo del hijo pródigo: el padre que corre al encuentro (Lucas 15:11-32)", ["bosquejo del hijo pródigo"]),
    ("Bosquejo para fin de año: «Hasta aquí nos ayudó Jehová» (1 Samuel 7:12)", ["bosquejo para fin de año", "prédica de fin de año", "predicar en fin de año"]),
    ("Parábola del buen samaritano: significado y enseñanza (Lucas 10:25-37)", ["parábola del buen samaritano", "buen samaritano"]),
    ("Parábola del sembrador: explicación y significado (Mateo 13:1-23)", ["parábola del sembrador"]),
    ("La mujer del flujo de sangre: historia y enseñanza (Marcos 5:25-34)", ["mujer del flujo de sangre", "mujer con flujo de sangre"]),
    ("El ciego Bartimeo: historia y significado (Marcos 10:46-52)", ["ciego Bartimeo", "Bartimeo"]),
    # tanda 2 (posts 7-36), aprobada el 26/11/2026
    ("Parábola del hijo pródigo: historia, personajes y significado (Lucas 15:11-32)", ["parábola del hijo pródigo", "hijo pródigo"]),
    ("Versículos para la ofrenda y palabras para presentarla en el culto", ["versículos para la ofrenda", "palabras para la ofrenda", "palabra de ofrenda"]),
    ("El arca de Noé: la historia completa y su significado (Génesis 6-9)", ["arca de Noé", "Noé"]),
    ("David y Goliat: historia y enseñanza (1 Samuel 17)", ["David y Goliat", "Goliat"]),
    ("Zaqueo: el publicano que subió al árbol para ver a Jesús (Lucas 19:1-10)", ["Zaqueo"]),
    ("Las 7 palabras de Jesús en la cruz: significado de cada una", ["las 7 palabras de Jesús en la cruz", "las siete palabras de Jesús en la cruz", "7 palabras de Jesús", "siete palabras de Jesús"]),
    ("Bosquejo de las 7 palabras de Jesús en la cruz", ["bosquejo de las 7 palabras", "bosquejo de las siete palabras"]),
    ("Historia de Rut y Noemí: resumen y enseñanza del libro de Rut", ["Rut y Noemí", "libro de Rut", "historia de Rut"]),
    ("Las bodas de Caná: el primer milagro de Jesús (Juan 2:1-11)", ["bodas de Caná"]),
    ("Historia de Jonás: resumen y significado del libro de Jonás", ["libro de Jonás", "historia de Jonás", "Jonás"]),
    ("Prédicas para mujeres cristianas: bosquejos y temas bíblicos", ["prédicas para mujeres", "predicaciones para mujeres", "bosquejos para mujeres"]),
    ("Bosquejo de la mujer samaritana: el agua viva (Juan 4:1-42)", ["mujer samaritana"]),
    ("Historia de Elías: el profeta del Carmelo (1 Reyes 17-19)", ["profeta Elías", "historia de Elías", "Elías"]),
    ("Historia de Sansón: resumen y enseñanza (Jueces 13-16)", ["historia de Sansón", "Sansón"]),
    ("Versículos para la Santa Cena y palabras para presentarla", ["versículos para la Santa Cena", "palabras para la Santa Cena", "Santa Cena"]),
    ("Parábola de los talentos: significado y explicación (Mateo 25:14-30)", ["parábola de los talentos"]),
    ("Historia de Gedeón: el hombre de los 300 (Jueces 6-8)", ["historia de Gedeón", "Gedeón"]),
    ("Bosquejo de la armadura de Dios (Efesios 6:10-18)", ["armadura de Dios"]),
    ("Jesús camina sobre el agua: historia y significado (Mateo 14:22-33)", ["camina sobre el agua", "caminó sobre el agua", "caminó sobre las aguas", "camina sobre las aguas"]),
    ("Prédicas para jóvenes cristianos: bosquejos y temas bíblicos", ["prédicas para jóvenes", "predicaciones para jóvenes", "bosquejos para jóvenes"]),
    ("La resurrección de Lázaro: historia y significado (Juan 11:1-44)", ["resurrección de Lázaro"]),
    ("Bosquejo para Pentecostés: la promesa del Espíritu Santo (Hechos 2:1-21)", ["día de Pentecostés", "Pentecostés"]),
    ("Daniel en el foso de los leones: historia y enseñanza (Daniel 6)", ["Daniel en el foso de los leones", "foso de los leones"]),
    ("Parábola de la oveja perdida: significado y enseñanza (Lucas 15:1-7)", ["parábola de la oveja perdida", "oveja perdida"]),
    ("La multiplicación de los panes y los peces: el milagro (Juan 6:1-14)", ["multiplicación de los panes", "los panes y los peces"]),
    ("Bosquejo para predicar en un funeral: la esperanza del creyente (1 Tesalonicenses 4:13-18)", ["bosquejo para un funeral", "predicar en un funeral", "prédica para un funeral"]),
    ("Bosquejo del Salmo 23: «Jehová es mi pastor»", ["bosquejo del Salmo 23", "Salmo 23"]),
    ("Bosquejo de las diez vírgenes (Mateo 25:1-13)", ["parábola de las diez vírgenes", "diez vírgenes", "10 vírgenes"]),
    ("Bosquejo de Marta y María (Lucas 10:38-42)", ["Marta y María"]),
    ("Prédicas para niños: bosquejos bíblicos para la iglesia", ["prédicas para niños", "predicaciones para niños", "bosquejos para niños"]),
]

def main(version):
    entradas, vistos = [], {}
    for titulo, formas in FILAS:
        slug = slugify(titulo)
        for f in formas:
            if f in vistos and vistos[f] != slug:
                raise SystemExit(f'Forma duplicada: {f!r} -> {vistos[f]} y {slug}')
            vistos[f] = slug
            entradas.append([f, slug])
    out = {"sitio": "jesuslodijo.org", "version": version, "tope": 30, "entradas": entradas}
    dest = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'jesuslodijo.json')
    json.dump(out, open(dest, 'w', encoding='utf-8'), ensure_ascii=False)
    print(len({s for _, s in entradas}), 'slugs,', len(entradas), 'formas ->', dest)

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '0')
