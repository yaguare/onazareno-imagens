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
    ("Historia de Jonás: resumen y significado del libro de Jonás", ["libro de Jonás", "historia de Jonás", "profeta Jonás"]),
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
    # tanda 3 (posts 37-66), aprobada el 3/12/2026
    ("Bosquejo de Navidad: «Os ha nacido hoy un Salvador» (Lucas 2:8-14)", ["bosquejo de Navidad", "prédica de Navidad", "predicar en Navidad"]),
    ("Versículos para año nuevo y palabras para el culto de fin de año", ["versículos para año nuevo", "culto de fin de año", "culto de año nuevo"]),
    ("Versículos de agradecimiento y palabras para un culto de acción de gracias", ["culto de acción de gracias", "versículos de agradecimiento"]),
    ("Bosquejo sobre la oración: «Señor, enséñanos a orar» (Lucas 11:1-13)", ["enséñanos a orar", "bosquejo sobre la oración", "prédica sobre la oración"]),
    ("Prédicas sobre la familia: bosquejos cortos para predicar", ["prédicas sobre la familia", "predicar sobre la familia", "bosquejos sobre la familia"]),
    ("Bosquejo del valle de los huesos secos (Ezequiel 37:1-14)", ["valle de los huesos secos", "huesos secos"]),
    ("Bosquejo sobre la fe: los héroes de Hebreos 11", ["héroes de la fe", "bosquejo sobre la fe"]),
    ("Bosquejo para un culto de cumpleaños: versículos y palabras para felicitar", ["culto de cumpleaños", "versículos para cumpleaños"]),
    ("Versículos sobre el diezmo y palabras para presentarlo en el culto", ["versículos sobre el diezmo", "el diezmo", "los diezmos"]),
    ("Bosquejo sobre el amor de Dios (1 Juan 4:7-19)", ["bosquejo sobre el amor de Dios", "Dios es amor"]),
    ("Bosquejo sobre la sanidad divina (Santiago 5:13-16)", ["sanidad divina", "oración por los enfermos"]),
    ("Bosquejo de evangelismo: la gran comisión (Mateo 28:18-20)", ["gran comisión", "bosquejo de evangelismo", "prédica de evangelismo"]),
    ("Prédicas para matrimonios cristianos: bosquejos y temas bíblicos", ["prédicas para matrimonios", "predicar a matrimonios", "bosquejos para matrimonios"]),
    ("Bosquejos cortos para células: temas para grupos en casa", ["bosquejos para células", "grupos en casa", "temas para células"]),
    ("Bosquejo para un culto de alabanza y adoración (Salmo 150)", ["culto de alabanza", "culto de adoración"]),
    ("Bosquejo sobre la esperanza en tiempos difíciles (Lamentaciones 3:21-26)", ["esperanza en tiempos difíciles", "nuevas son cada mañana"]),
    ("Bosquejo sobre el perdón: setenta veces siete (Mateo 18:21-35)", ["setenta veces siete", "bosquejo sobre el perdón", "siervo que no perdonó"]),
    ("Versículos para un bautismo y palabras para la ceremonia", ["versículos para un bautismo", "ceremonia de bautismo", "bautismo en agua"]),
    ("Bosquejo para un culto de ayuno y oración (Isaías 58)", ["ayuno y oración", "culto de ayuno"]),
    ("Bosquejo de Josué 1:9: «Esfuérzate y sé valiente» (Josué 1:6-9)", ["esfuérzate y sé valiente", "Josué 1:9"]),
    ("Bosquejo de las bienaventuranzas (Mateo 5:1-12)", ["bienaventuranzas"]),
    ("Bosquejo del Padre nuestro (Mateo 6:9-13)", ["Padre nuestro"]),
    ("Historia de Abraham: la promesa de Dios (Génesis 12-22)", ["historia de Abraham", "Abraham"]),
    ("Moisés y el paso del mar Rojo (Éxodo 14)", ["paso del mar Rojo", "mar Rojo"]),
    ("Historia de Job: resumen y enseñanza", ["historia de Job", "libro de Job"]),
    ("Los hombres de la Biblia que no pasaron por la muerte: Enoc y Elías", ["no pasaron por la muerte", "Enoc"]),
    ("El monte Sinaí en la Biblia", ["monte Sinaí", "Sinaí"]),
    ("El monte de los Olivos en la Biblia", ["monte de los Olivos"]),
    ("El monte Horeb en la Biblia", ["monte Horeb", "Horeb"]),
    ("El Gólgota: el lugar de la crucifixión", ["Gólgota", "Calvario"]),
    # tanda 4 (posts 67-96), aprobada el 3/12/2026
    ("Bosquejos para Semana Santa: prédicas del domingo de Ramos al domingo de resurrección", ["bosquejos para Semana Santa", "prédicas de Semana Santa", "Semana Santa"]),
    ("Bosquejo para el domingo de Ramos: la entrada triunfal (Mateo 21:1-11)", ["domingo de Ramos", "entrada triunfal"]),
    ("Bosquejo para Viernes Santo: «Herido fue por nuestras rebeliones» (Isaías 53:1-12)", ["Viernes Santo"]),
    ("Bosquejo de la resurrección: «No está aquí, porque ha resucitado» (Mateo 28:1-10)", ["bosquejo de la resurrección", "domingo de resurrección"]),
    ("Versículos para Semana Santa y palabras para el culto de resurrección", ["versículos para Semana Santa", "culto de resurrección"]),
    ("Prédicas para hombres cristianos: bosquejos y temas bíblicos", ["prédicas para hombres", "predicaciones para hombres", "bosquejos para hombres"]),
    ("Prédicas para adolescentes cristianos: bosquejos y temas bíblicos", ["prédicas para adolescentes", "bosquejos para adolescentes"]),
    ("Versículos para iniciar un culto y palabras de bienvenida", ["iniciar un culto", "palabras de bienvenida", "apertura del culto"]),
    ("Versículos para orar por los enfermos y palabras para visitarlos", ["orar por los enfermos", "visitar a los enfermos", "versículos para los enfermos"]),
    ("Versículos de consuelo y palabras para acompañar a una familia en duelo", ["versículos de consuelo", "familia en duelo"]),
    ("Bosquejo para una vigilia de oración", ["vigilia de oración", "culto de vigilia"]),
    ("Bosquejo para un culto misionero (Romanos 10:13-15)", ["culto misionero", "bosquejo misionero"]),
    ("Bosquejo para el aniversario de la iglesia", ["aniversario de la iglesia"]),
    ("Reflexiones cristianas cortas para predicar", ["reflexiones cristianas cortas", "reflexiones para predicar"]),
    ("Devocionales cristianos cortos para cada día de la semana", ["devocionales cristianos", "devocionales cortos"]),
    ("Bosquejo: «El gozo de Jehová es vuestra fortaleza» (Nehemías 8:10)", ["el gozo de Jehová es vuestra fortaleza", "gozo de Jehová"]),
    ("Bosquejo sobre la obediencia: «El obedecer es mejor que los sacrificios» (1 Samuel 15:22)", ["el obedecer es mejor que los sacrificios", "bosquejo sobre la obediencia"]),
    ("Bosquejo sobre el servicio: «Yo y mi casa serviremos a Jehová» (Josué 24:15)", ["yo y mi casa serviremos a Jehová", "bosquejo sobre el servicio"]),
    ("Bosquejo sobre la paz de Dios: «La paz os dejo» (Juan 14:27)", ["bosquejo sobre la paz", "la paz de Dios"]),
    ("Bosquejo sobre la confianza en Dios (Proverbios 3:5-6)", ["confianza en Dios", "fíate de Jehová"]),
    ("Bosquejo sobre la salvación: «Por gracia sois salvos» (Efesios 2:8-10)", ["por gracia sois salvos", "bosquejo sobre la salvación"]),
    ("Bosquejo sobre la santidad: «Sed santos, porque yo soy santo» (1 Pedro 1:13-16)", ["bosquejo sobre la santidad", "sed santos"]),
    ("Bosquejo sobre la sabiduría que viene de Dios (Santiago 1:5-8)", ["sabiduría que viene de Dios", "bosquejo sobre la sabiduría"]),
    ("Bosquejo sobre la ansiedad: «Por nada estéis afanosos» (Filipenses 4:6-7)", ["por nada estéis afanosos", "bosquejo sobre la ansiedad"]),
    ("Cómo preparar un bosquejo para predicar: guía paso a paso", ["cómo preparar un bosquejo", "preparar un sermón", "preparar una prédica"]),
    ("Los milagros de Jesús: lista y significado de cada uno", ["milagros de Jesús"]),
    ("La oración de Jesús en Getsemaní: historia y significado (Mateo 26:36-46)", ["huerto de Getsemaní", "Getsemaní"]),
    ("El joven rico: historia y enseñanza (Mateo 19:16-26)", ["joven rico"]),
    ("El mar de Galilea en la Biblia", ["mar de Galilea"]),
    ("El monte Carmelo en la Biblia", ["monte Carmelo"]),
    # tanda 5 (posts 97-126), aprobada el 3/12/2026
    ("Bosquejo para año nuevo: «He aquí, yo hago nuevas todas las cosas» (Apocalipsis 21:1-7)", ["bosquejo para año nuevo", "prédica de año nuevo", "yo hago nuevas todas las cosas"]),
    ("Prédicas cortas de ánimo y fortaleza: bosquejos para levantar al abatido", ["prédicas de ánimo", "prédicas cortas de ánimo", "bosquejos de ánimo"]),
    ("Temas para predicar en la iglesia: ideas con su texto bíblico", ["temas para predicar", "ideas para predicar"]),
    ("Versículos para pastores y palabras de gratitud para el día del pastor", ["día del pastor", "versículos para pastores"]),
    ("Bosquejo sobre el Espíritu Santo: quién es y qué hace (Juan 16:7-15)", ["bosquejo sobre el Espíritu Santo", "obra del Espíritu Santo", "persona del Espíritu Santo"]),
    ("Prédicas para novios cristianos: bosquejos sobre el noviazgo", ["novios cristianos", "noviazgo cristiano", "prédicas para novios"]),
    ("Bosquejo sobre la bendición de Dios: «Jehová te bendiga, y te guarde» (Números 6:22-27)", ["bendición sacerdotal", "bosquejo sobre la bendición"]),
    ("Bosquejo sobre el pecado: «La paga del pecado es muerte» (Romanos 6:20-23)", ["la paga del pecado", "bosquejo sobre el pecado"]),
    ("Bosquejo sobre la paciencia: el labrador que espera (Santiago 5:7-11)", ["bosquejo sobre la paciencia"]),
    ("Bosquejo sobre la unidad de la iglesia (Efesios 4:1-6)", ["unidad de la iglesia", "unidad del Espíritu"]),
    ("Bosquejo sobre la fidelidad de Dios: «Él permanece fiel» (2 Timoteo 2:11-13)", ["fidelidad de Dios", "Él permanece fiel"]),
    ("Bosquejo de guerra espiritual: las armas de nuestra milicia (2 Corintios 10:3-6)", ["guerra espiritual", "armas de nuestra milicia"]),
    ("Bosquejo sobre el arrepentimiento: «Arrepentíos y convertíos» (Hechos 3:19)", ["arrepentíos y convertíos", "bosquejo sobre el arrepentimiento"]),
    ("Bosquejo sobre el propósito de Dios para tu vida (Jeremías 29:11)", ["propósito de Dios", "pensamientos de paz, y no de mal"]),
    ("Bosquejo para vencer el miedo: «No temas, que yo soy contigo» (Isaías 41:10)", ["vencer el miedo", "No temas, que yo soy contigo"]),
    ("Bosquejo sobre la perseverancia: la carrera de la fe (Hebreos 12:1-3)", ["bosquejo sobre la perseverancia", "carrera de la fe"]),
    ("Versículos de intercesión y palabras para un culto de oración por otros", ["versículos de intercesión", "oración intercesora", "orar por otros"]),
    ("Bosquejo sobre la humildad: el ejemplo de Cristo (Filipenses 2:3-11)", ["bosquejo sobre la humildad", "se humilló a sí mismo"]),
    ("Bosquejo sobre la segunda venida de Cristo (Mateo 24:36-44)", ["segunda venida de Cristo", "segunda venida"]),
    ("Historia de Ana, la madre de Samuel (1 Samuel 1-2)", ["Ana, la madre de Samuel", "historia de Ana", "oración de Ana"]),
    ("Parábola del trigo y la cizaña: significado (Mateo 13:24-30)", ["trigo y la cizaña", "la cizaña"]),
    ("La hija de Jairo: historia y enseñanza (Marcos 5:21-43)", ["hija de Jairo"]),
    ("Parábola del grano de mostaza: significado (Mateo 13:31-32)", ["parábola del grano de mostaza", "parábola de la semilla de mostaza"]),
    ("Pablo y Silas en la cárcel: historia y enseñanza (Hechos 16:16-34)", ["Pablo y Silas", "carcelero de Filipos"]),
    ("Nicodemo: nacer de nuevo (Juan 3:1-21)", ["Nicodemo", "nacer de nuevo"]),
    ("La caída de los muros de Jericó (Josué 6)", ["muros de Jericó", "caída de Jericó"]),
    ("El monte Sion en la Biblia", ["monte Sion", "monte de Sion"]),
    ("La isla de Patmos en la Biblia", ["isla de Patmos", "Patmos"]),
    ("Babilonia en la Biblia", ["Babilonia"]),
    ("El huerto del Edén en la Biblia", ["huerto del Edén", "jardín del Edén", "Edén"]),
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
