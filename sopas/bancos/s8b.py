def L(s): return [x.strip() for x in s.split(',')]
def J(t,f,m,d,a=10,b=14,c=16): return {"tema":t,"niveles":{"facil":{"lado":a,"palabras":L(f)},"medio":{"lado":b,"palabras":L(m)},"dificil":{"lado":c,"palabras":L(d)}}}
def D(s): return [tuple(x.strip().split(': ',1)) for x in s.strip().split('\n')]
S={}
S['teatro']=dict(titulo='Sopa de letras de arte: el teatro',slug='sopa-de-letras-de-arte-el-teatro',cat=33,fecha='2027-01-10 13:41:00',
seo=('Sopa de letras de teatro para jugar gratis online','Sopa de letras de teatro gratis: telón, camerino, apuntador, tragedia y más, con lo que pasa detrás del escenario y tres niveles.','sopa de letras de teatro, sopa de letras de arte, sopa de letras de obras de teatro'),
exc='Por qué el amarillo da mala suerte y otras quince palabras del teatro, delante y detrás del telón.',
json=J('el teatro','actor, actriz, telón, obra, drama, escena, máscara, butaca, aplauso, público','comedia, tragedia, guion, ensayo, vestuario, maquillaje, camerino, apuntador, escenario, monólogo, director, estreno, palco, taquilla, personaje, títeres','Shakespeare, Lope de Vega, Sófocles, Hamlet, Cervantes, entremés, zarzuela, improvisación, bambalinas, tramoya, proscenio, iluminación, escenografía, acomodador, intermedio, dramaturgo, marioneta, mímica, utilería, función'),
intro=['Se apagan las luces, alguien tose y otro desenvuelve un caramelo con mucho ruido. Ya puede empezar. Esta <strong>sopa de letras de teatro</strong> tiene lo que se ve desde la platea y también lo que ocurre a oscuras, detrás.','El nivel fácil se compra con la entrada. Para el medio hay que colarse en los camerinos. El difícil está reservado a los que se quedan hasta que barren la sala.'],
h2='De la taquilla al camerino',lead='Las palabras en el orden en que uno se las va cruzando.',
defs=D('''Comedia: la que termina bien, o al menos con risas.
Tragedia: la que termina mal, y lo sabemos desde el primer acto.
Guion: en teatro se le dice más bien texto o libreto.
Ensayo: semanas repitiendo la misma puerta que se abre.
Vestuario: a veces hay que cambiarse entero en veinte segundos.
Maquillaje: tiene que verse desde la última fila, por eso de cerca asusta.
Camerino: el cuarto del espejo con bombillas.
Apuntador: soplaba la frase al que se quedaba en blanco, escondido en una caja.
Escenario: su derecha es la izquierda del público, y eso causa discusiones.
Monólogo: una persona hablando sola a la que, por una vez, todos escuchan.
Director: manda hasta el día del estreno. Después sufre desde el fondo.
Estreno: los mismos nervios que un examen, con flores.
Palco: el balcón lateral. Durante siglos importó más ser visto que ver.
Taquilla: la ventanilla de las entradas, y también el dinero que juntó.
Personaje: se deja en la percha al salir.
Títeres: actores que nunca olvidan la letra.'''),
cuerpo=[('h','El primero que se salió del coro'),('p','En la antigua Grecia las historias las cantaba un grupo. Cuenta la tradición que, hacia el año 534 antes de Cristo, un tal Tespis dio un paso al frente y contestó como si fuera otra persona. Con eso inventó el oficio. En inglés, a los actores todavía se los llama «thespians».'),
('h','Nadie quiere el amarillo'),('p','En España y en buena parte de América Latina, vestirse de ese color para actuar trae mala suerte. Se le echa la culpa a Molière. En febrero de 1673 se sintió muy mal haciendo de enfermo imaginario, y murió esa misma noche en su casa. Dicen que iba de amarillo, aunque hay quien asegura que el traje era de otro tono. En Francia, el color prohibido es el verde.'),
('h','Palabras que dan mala suerte'),('p','En inglés no se desea suerte: se dice «break a leg», rómpete una pierna. Y dentro del edificio no se pronuncia el nombre de Macbeth. Los supersticiosos la llaman «la obra escocesa». Si a alguien se le escapa, tiene que salir, dar tres vueltas y pedir permiso para volver.'),
('h','Una función en la sala'),('p','Cada jugador encuentra tres palabras y con ellas improvisa una escena de un minuto. No se puede decir que no a lo que propone el otro. Es la regla de oro de la <strong>improvisación</strong>, y también mejora mucho las cenas familiares.')],
rel='Quien prefiera los pinceles tiene la sopa de letras de la pintura. La orquesta que toca en el foso está afinando en la sopa de letras de instrumentos musicales. Y para salir disfrazado sin saberse ningún texto, la sopa de letras de los disfraces.',
fr='Segundo acto, con preguntas:',tests=['preguntas-de-historia-universal','preguntas-de-fisica-sobre-la-luz-y-el-sonido','comunidades-autonomas-de-espana','paises-de-europa'],
faq=[('¿Qué es un entremés?','Una pieza corta y cómica que se hacía entre un acto y otro de la obra principal. Cervantes escribió ocho muy conocidos.'),('¿Qué diferencia hay entre títere y marioneta?','«Títere» sirve para todos. La marioneta es el que se mueve con hilos, desde arriba.'),('¿Qué son las bambalinas?','Las tiras de tela que cuelgan arriba y tapan los focos. «Entre bambalinas» se usa para todo lo que pasa sin que el público lo vea.')])

S['grecia']=dict(titulo='Sopa de letras de historia: la antigua Grecia',slug='sopa-de-letras-de-historia-la-antigua-grecia',cat=27,fecha='2027-01-10 17:16:00',
seo=('Sopa de letras de la antigua Grecia para jugar gratis','Sopa de letras de la antigua Grecia gratis: Partenón, Sócrates, ágora, Maratón y más, con la historia de cada palabra y tres niveles.','sopa de letras de la antigua grecia, sopa de letras de historia'),
exc='Dioses, filósofos y una carrera de cuarenta kilómetros: la antigua Grecia en dieciséis palabras.',
json=J('la antigua Grecia','Zeus, Atenas, Homero, templo, mito, héroe, dioses, Esparta, barco, Troya','Partenón, Acrópolis, filósofo, Sócrates, Platón, Aristóteles, democracia, Olimpia, Apolo, Poseidón, Maratón, ágora, Delfos, columna, Alejandro, falange','Peloponeso, Pitágoras, Hipócrates, Heródoto, Termópilas, Pericles, Leónidas, Minotauro, Odiseo, Aquiles, Afrodita, hoplita, ostracismo, trirreme, ánfora, túnica, sátiro, Macedonia, corintio, alfabeto'),
intro=['Hace unos dos mil quinientos años, en unas ciudades pequeñas que se llevaban fatal entre ellas, a la gente le dio por discutirlo todo. Seguimos en eso. Esta <strong>sopa de letras de la antigua Grecia</strong> va de aquellos vecinos tan preguntones.','En el nivel fácil mandan los dioses y la guerra de Troya. En el medio ya se piensa y se vota. En el difícil hay batallas, monstruos y un barco con tres filas de remos.'],
h2='Quién, dónde y para qué',lead='Con lo justo para seguir la conversación en un museo.',
defs=D('''Partenón: el templo de Atenea en lo alto de Atenas. Se empezó en el año 447 antes de Cristo.
Acrópolis: «ciudad alta». Muchas ciudades tenían una, pero la famosa es la de Atenas.
Filósofo: el que ama la sabiduría. No dice que la tenga.
Sócrates: no dejó nada escrito. Lo conocemos por lo que contaron otros.
Platón: su alumno. Se cree que era un apodo, por sus espaldas anchas.
Aristóteles: alumno del anterior y maestro de un príncipe que llegaría lejos.
Democracia: el poder del pueblo, aunque entonces dejaba afuera a mujeres, esclavos y extranjeros.
Olimpia: la sede de los juegos. El monte de los dioses, el Olimpo, queda en otra parte.
Apolo: dios de la música, la luz y las profecías.
Poseidón: el del tridente. Mandaba en el mar y en los terremotos.
Maratón: una llanura antes que una carrera.
Ágora: la plaza del mercado, los chismes y la política.
Delfos: allí una sacerdotisa contestaba preguntas sobre el futuro, casi siempre de forma confusa.
Columna: dórica, jónica o corintia, de la más sencilla a la más adornada.
Alejandro: el príncipe de antes. A los treinta y dos años ya había llegado a la India.
Falange: soldados hombro con hombro, escudo con escudo.'''),
cuerpo=[('h','Cuarenta kilómetros y un mensaje'),('p','En el 490 antes de Cristo, los atenienses vencieron a los persas en <strong>Maratón</strong>. La leyenda dice que Filípides corrió hasta Atenas, anunció la victoria y cayó muerto. La historia más antigua es distinta: habría corrido antes, hasta Esparta, para pedir ayuda, y eso son más de doscientos kilómetros. Nos quedamos con la versión corta, y con razón.'),
('h','Votar para que alguien se fuera'),('p','Una vez al año, los atenienses podían desterrar a un político por diez años. Escribían su nombre en un trozo de cerámica, el «óstrakon». Hacían falta miles de votos. De ahí viene <strong>ostracismo</strong>. Hoy existen maneras más rápidas de dejar de seguir a alguien.'),
('h','Letras prestadas'),('p','Los griegos tomaron los signos de los fenicios y les agregaron algo que casi no tenían: las vocales. Las dos primeras letras, alfa y beta, le dieron nombre al <strong>alfabeto</strong>. Es decir que esta sopa no existiría sin ellos.'),
('h','Un debate como los de antes'),('p','Sócrates enseñaba preguntando. Pruébalo: elige una palabra del tablero y pide a alguien que la defina. A cada respuesta, contesta con un «¿y eso qué es?». Aguanta cuatro rondas antes de que te echen de la mesa.')],
rel='Los que vinieron después y copiaron media lista de dioses están en la sopa de letras del Imperio romano. Mucho antes, junto al Nilo, empezaba la sopa de letras del antiguo Egipto. Los juegos que nacieron en Olimpia siguen en la sopa de letras de los Juegos Olímpicos.',
fr='Baja al ágora, que hay preguntas para todos:',tests=['preguntas-de-historia-universal','preguntas-de-fisica-sobre-la-flotacion','preguntas-de-matematicas-sobre-la-geometria','capitales-del-mundo','montanas-de-europa'],
faq=[('¿La antigua Grecia era un país?','No. Eran cientos de ciudades independientes que compartían lengua y dioses, y que a menudo peleaban entre sí.'),('¿Quién escribió la Ilíada y la Odisea?','Se atribuyen a Homero, pero no se sabe si existió ni si fue una sola persona. Antes de escribirse se recitaban de memoria.'),('¿Los templos eran blancos?','No, estaban pintados de colores vivos. El tiempo borró la pintura, y nosotros nos acostumbramos al mármol desnudo.')])

S['bebidas']=dict(titulo='Sopa de letras de comidas: las bebidas',slug='sopa-de-letras-de-comidas-las-bebidas',cat=24,fecha='2027-01-11 06:31:00',
seo=('Sopa de letras de bebidas para jugar gratis online','Sopa de letras de bebidas gratis: horchata, atole, tereré, tepache, chicha y más, con el país y el secreto de cada una y tres niveles.','sopa de letras de bebidas, sopa de letras de comidas'),
exc='Horchata, tereré, champurrado, guarapo: dieciséis bebidas, de dónde vienen y con qué se hacen.',
json=J('las bebidas','agua, leche, café, jugo, soda, mate, limonada, batido, malta, hielo','horchata, jamaica, tamarindo, champurrado, atole, chicha, tereré, tepache, infusión, manzanilla, refresco, chocolate, espresso, guarapo, sidra, licuado','kombucha, capuchino, hierbabuena, jengibre, granadina, sangría, michelada, gaseosa, té helado, café con leche, aguardiente, tequila, agua de coco, mosto, cerveza, pisco, lulada, sorbete, moca, canelazo'),
intro=['Pide «una soda» en cinco países y te traerán cinco cosas distintas, y en alguno te mandarán a un restaurante. Por eso esta <strong>sopa de letras de bebidas</strong> viene con explicaciones.','El fácil está en tu nevera. El medio recorre los puestos de la calle, de México a Paraguay. En el difícil hay algunas solo para adultos, y otras que se ponen de moda cada tantos años.'],
h2='Dieciséis vasos y una historia en cada uno',lead='De la olla, del puesto o de la planta.',
defs=D('''Horchata: de arroz y canela en México, de chufa en Valencia. Comparten el nombre y el color.
Jamaica: no es la isla, sino una flor roja y ácida. Fría quita la sed como pocas.
Tamarindo: pulpa agridulce que sale de una vaina color café.
Champurrado: un atole con chocolate, espeso, ideal para acompañar un tamal.
Atole: maíz molido, agua o leche y una olla que no se puede dejar sola.
Chicha: en casi toda Sudamérica, de maíz. La morada peruana no lleva alcohol.
Tereré: el mate de Paraguay, con agua helada y hierbas.
Tepache: cáscara de piña, azúcar morena y un par de días de paciencia.
Infusión: hojas o flores en agua caliente. El té es una de ellas.
Manzanilla: el remedio de todas las abuelas para todos los males.
Refresco: gaseosa, soda, cola, bebida, fresco. Depende de la frontera.
Chocolate: los mexicas lo tomaban espumoso, amargo y a veces con chile.
Espresso: agua a presión durante menos de medio minuto.
Guarapo: jugo de caña recién exprimido. Se toma ahí mismo, antes de que cambie.
Sidra: manzana fermentada. En muchas casas aparece solo en diciembre.
Licuado: fruta, leche y el ruido que despierta a todos.'''),
cuerpo=[('h','Las cabras que no dormían'),('p','Dice una leyenda etíope que un pastor llamado Kaldi vio a sus cabras muy animadas después de comer unos frutos rojos. Los probó y se animó también. Lo de las cabras es un cuento, pero el lugar es correcto: el <strong>café</strong> es originario de Etiopía, y donde primero se bebió con seguridad fue al otro lado del mar, en Yemen.'),
('h','Caliente o helado, pero en ronda'),('p','El <strong>mate</strong> y el <strong>tereré</strong> salen de la misma hoja. Uno lleva agua caliente, y el otro, agua muy fría con yuyos machacados. Los dos se comparten: una persona ceba, todos esperan su turno y se devuelve sin decir gracias. Quien da las gracias avisa que ya no quiere más. La Unesco reconoció la tradición del tereré en 2020.'),
('h','Una soda no es una soda'),('p','En Costa Rica, una soda es un local pequeño de comida casera. En Estados Unidos es la gaseosa. En otros sitios es solo agua con burbujas. Si viajas, señala la botella con el dedo: no falla nunca.'),
('h','La ronda de los vasos'),('p','Por cada bebida que encuentres, di con qué la acompañarías. Vale discutir. El champurrado sin tamal ha roto amistades.')],
rel='Lo que se sirve al lado, a primera hora, está en la sopa de letras del desayuno. Para una comida entera sigue con la sopa de letras de tacos y antojitos. Los jugos se preparan con la sopa de letras de frutas tropicales.',
fr='Sírvete algo y sigue jugando:',tests=['preguntas-de-quimica-sobre-el-agua','preguntas-de-quimica-sobre-la-vida-cotidiana','paises-y-capitales-de-america-latina','preguntas-de-quimica-sobre-los-acidos-y-las-bases'],
faq=[('¿Qué diferencia hay entre jugo y zumo?','Ninguna en el vaso. Zumo se dice en España, y jugo, en América.'),('¿La kombucha qué es?','Té fermentado con azúcar y una colonia de bacterias y levaduras. Sale ácido y con un poco de gas, y puede tener algo de alcohol.'),('¿El té y la manzanilla son lo mismo?','No. El té verdadero sale de una sola planta, la Camellia sinensis, y tiene cafeína. La manzanilla es una flor y no tiene.')])

S['solidaridad']=dict(titulo='Sopa de letras de valores: la solidaridad',slug='sopa-de-letras-de-valores-la-solidaridad',cat=29,fecha='2027-01-11 09:58:00',
seo=('Sopa de letras de la solidaridad para jugar gratis','Sopa de letras de la solidaridad gratis: voluntario, empatía, colecta, rescate y más, con ejemplos de la vida diaria y tres niveles.','sopa de letras de solidaridad, sopa de letras de valores'),
exc='Minga, tequio y una olla en la esquina: la solidaridad en dieciséis palabras y varias historias reales.',
json=J('la solidaridad','ayuda, amor, compartir, regalar, vecino, manos, donar, unión, apoyo, grupo','voluntario, generosidad, empatía, colecta, refugio, bomberos, donación, alimentos, comunidad, cooperar, escuchar, acompañar, rescate, abrigo, causa, servicio','Cruz Roja, beneficencia, altruismo, compasión, filantropía, hermandad, desinterés, fundación, campaña, damnificados, emergencia, comedor popular, recaudación, minga, tequio, gratitud, tender la mano, igualdad, colaborador, fraternidad'),
intro=['A veces empieza con una inundación. Otras, con una vecina que toca la puerta porque hizo sopa de más. Esta <strong>sopa de letras de la solidaridad</strong> junta las palabras de los dos casos, el grande y el chiquito.','El nivel fácil lo entiende un niño de seis años, que suele practicarlo mejor que nosotros. El medio está lleno de cosas por hacer. El difícil trae dos palabras indígenas que valen por un discurso.'],
h2='Dieciséis maneras de echar una mano',lead='Ninguna exige ser millonario.',
defs=D('''Voluntario: el que va sin que le paguen y encima lleva galletas.
Generosidad: dar algo que uno también quería.
Empatía: imaginar los zapatos del otro, con sus piedritas adentro.
Colecta: muchas monedas pequeñas que juntas hacen algo grande.
Refugio: un techo prestado mientras pasa lo peor.
Bomberos: en Chile y en otros países, casi todos lo hacen sin sueldo.
Donación: de ropa, sí, pero en buen estado. Si no te la pondrías, no la mandes.
Alimentos: los que duran más, como arroz y latas, son los que más sirven.
Comunidad: los que saben tu nombre en la cuadra.
Cooperar: trabajar hacia el mismo lado.
Escuchar: gratis, difícil y muy escaso.
Acompañar: a veces basta con sentarse al lado y no decir nada.
Rescate: el que llega cuando los demás se van.
Abrigo: el que ya no te queda puede pasar otro invierno con alguien.
Causa: el motivo que hace levantarse temprano un sábado.
Servicio: la palabra que usan los que no quieren que se les note.'''),
cuerpo=[('h','Una palabra de abogados'),('p','«Solidario» viene del derecho. Los romanos decían que varias personas se obligaban «in solidum» cuando cada una respondía por la deuda entera, no solo por su parte. Si uno no podía pagar, pagaba otro. La idea salió de los juzgados y sigue siendo la misma: lo que te pasa a ti también es asunto mío.'),
('h','Un empresario que iba de paso'),('p','En 1859, el suizo Henry Dunant llegó a Solferino, en Italia, al terminar una batalla. Había miles de heridos sin atención. Organizó a la gente del pueblo para cuidarlos, sin preguntar de qué bando eran. De esa experiencia nació la <strong>Cruz Roja</strong>, y él recibió en 1901 una mitad del primer Nobel de la Paz.'),
('h','Minga y tequio'),('p','En los Andes, la <strong>minga</strong> es el trabajo que hace todo el pueblo junto: un camino, una cosecha, el techo de un vecino. En Oaxaca y otras zonas de México se llama <strong>tequio</strong>. No se cobra. Se come al final, y la próxima vez le toca a otro recibir.'),
('h','Un favor antes de dormir'),('p','Elige una palabra del nivel medio y conviértela en algo que puedas hacer mañana. Que sea pequeño y con nombre: llamar a tal persona, llevar tal bolsa. Lo grande suele quedarse en la lista de pendientes.')],
rel='El valor hermano, el de quienes se conocen de memoria, está en la sopa de letras de la amistad. Para la convivencia de todos los días, con ruidos y turnos, abre la sopa de letras de las normas de convivencia. La lista completa va en la sopa de letras de valores.',
fr='Y ahora, a jugar en equipo:',tests=['preguntas-biblicas-sobre-la-familia','preguntas-biblicas-sobre-jesus','preguntas-de-historia-universal','preguntas-de-anatomia-sobre-el-corazon'],
faq=[('¿Solidaridad y caridad son lo mismo?','Se parecen, pero no del todo. La caridad suele ir de quien tiene a quien no tiene. La solidaridad es entre iguales: hoy por ti, mañana por mí.'),('¿Cuándo es el Día de los Voluntarios?','El 5 de diciembre. Lo estableció la ONU en 1985.'),('¿Cómo explicarle la solidaridad a un niño?','Con un caso concreto. Por ejemplo: a tu compañera se le rompió el lápiz y tú tienes dos. ¿Qué haces?')])

S['sentidos']=dict(titulo='Sopa de letras del cuerpo humano: los cinco sentidos',slug='sopa-de-letras-del-cuerpo-humano-los-cinco-sentidos',cat=25,fecha='2027-01-11 13:27:00',
seo=('Sopa de letras de los cinco sentidos para jugar gratis','Sopa de letras de los sentidos gratis: retina, tímpano, papilas, cosquillas y más, con experimentos para hacer en casa y tres niveles.','sopa de letras de los sentidos, sopa de letras de los 5 sentidos, sopa de letras del cuerpo humano'),
exc='Un punto donde no ves nada, un mapa falso de la lengua y dieciséis palabras sobre los cinco sentidos.',
json=J('los cinco sentidos','vista, oído, olfato, gusto, tacto, nariz, lengua, ojos, piel, manos','pupila, retina, tímpano, papilas, lágrima, pestañas, párpado, oreja, saliva, cosquillas, perfume, amargo, salado, dulce, caracol, textura','córnea, cristalino, nervio óptico, iris, conos, bastones, yunque, estribo, martillo, umami, braille, daltonismo, miopía, percepción, equilibrio, receptores, temperatura, frecuencia, punto ciego, sinestesia'),
intro=['Para jugar a esto solo usas uno, la vista, y quizá el tacto si estás en el teléfono. Los otros tres descansan, salvo que tengas un café al lado. Esta <strong>sopa de letras de los sentidos</strong> repasa por dónde te entra el mundo.','El nivel fácil se señala con el dedo. En el medio aparecen las piezas. El difícil baja hasta los huesecitos del oído y sube con un truco para ver que no ves.'],
h2='Las piezas y para qué sirven',lead='Mira, toca y prueba.',
defs=D('''Pupila: no es una mancha negra, es un agujero. Crece en la oscuridad y con lo que te gusta.
Retina: la pantalla del fondo del ojo. La imagen llega al revés, y el cerebro la endereza.
Tímpano: una piel finita y tensa que vibra con cada ruido.
Papilas: los bultitos de la lengua. Se ven mejor después de beber leche.
Lágrima: limpia, moja y a veces cuenta cosas.
Pestañas: atrapan el polvo antes de que llegue.
Párpado: baja unas quince veces por minuto sin pedirte permiso.
Oreja: la parte de afuera. Sus pliegues ayudan a saber si algo suena arriba o abajo.
Saliva: sin ella no hay sabor. Sécate la lengua y prueba una galleta.
Cosquillas: no puedes hacértelas tú mismo, porque el cerebro ya sabe lo que viene.
Perfume: huele fuerte los primeros minutos y después dejas de notarlo. Los demás, no.
Amargo: el sabor que más rechazan los niños. Muchos venenos lo son.
Salado: el que despierta al resto de los sabores.
Dulce: el preferido desde el primer día de vida.
Caracol: la parte enroscada del oído interno, donde el temblor se vuelve señal.
Textura: el motivo por el que alguien odia el champiñón sin haberlo pensado.'''),
cuerpo=[('h','Descubre tu punto ciego'),('p','Dibuja en un papel una cruz a la izquierda y un punto a la derecha, separados unos ocho centímetros. Tápate el ojo izquierdo y mira fijo la cruz con el derecho. Acerca el papel despacio. En algún momento el punto desaparece. Ahí sale el <strong>nervio óptico</strong>, y no hay células que vean. El cerebro rellena el hueco y no te avisa.'),
('h','El mapa de la lengua es falso'),('p','Aquel dibujo escolar con lo dulce en la punta y lo amargo atrás viene de un estudio alemán de 1901 mal interpretado. En realidad, todos los sabores se notan en toda la lengua, con diferencias mínimas. Y no son cuatro, sino cinco. El quinto es el <strong>umami</strong>, el del caldo y el queso curado, que describió el japonés Kikunae Ikeda en 1908.'),
('h','¿De verdad son cinco?'),('p','Son los de siempre desde Aristóteles, pero hay más. Notas la <strong>temperatura</strong>. Mantienes el <strong>equilibrio</strong> gracias al oído interno. Y con los ojos cerrados puedes tocarte la nariz, porque el cuerpo sabe dónde está cada parte. Ese se llama propiocepción, una palabra que no quisimos poner en el tablero.'),
('h','Prueba a ciegas'),('p','Venda los ojos a alguien, pídele que se tape la nariz y dale un trocito de manzana y otro de papa cruda. Le va a costar distinguirlos. Casi todo lo que llamamos sabor es, en realidad, <strong>olfato</strong>.')],
rel='El resto de la máquina está en la sopa de letras del cuerpo humano. Por la nariz también pasa el aire, y su recorrido sigue en la sopa de letras del sistema respiratorio. Si se te abrió el apetito, continúa por la sopa de letras del sistema digestivo.',
fr='Abre bien los ojos, que siguen las preguntas:',tests=['preguntas-de-fisica-sobre-la-luz-y-el-sonido','preguntas-de-anatomia','preguntas-de-anatomia-sobre-los-huesos','preguntas-de-biologia-sobre-el-cuerpo-humano'],
faq=[('¿Qué hueso es el más chico de todos?','El estribo, en el oído medio. Mide unos tres milímetros y está en el nivel difícil, junto a sus vecinos, el martillo y el yunque.'),('¿Quién inventó el braille?','Louis Braille, un francés que perdió la vista de niño. Tenía quince años cuando creó el sistema, con seis puntos en relieve.'),('¿Qué es la sinestesia?','Una mezcla de sentidos: hay personas que ven un color al oír una nota o al leer una letra. No es una enfermedad.')])

S['salmo']=dict(titulo='Sopa de letras de la Biblia: el Salmo 23',slug='sopa-de-letras-de-la-biblia-el-salmo-23',cat=22,fecha='2027-01-11 17:04:00',
seo=('Sopa de letras del Salmo 23 para jugar gratis online','Sopa de letras del Salmo 23 gratis: cayado, sendas, valle, reposo y más, con el versículo y el sentido de cada palabra y tres niveles.','sopa de letras salmo 23, sopa de letras salmos, sopa de letras de la biblia'),
exc='Vara, cayado, valle y copa: el Salmo 23 palabra por palabra, y lo que hacía de verdad un pastor.',
json=J('el Salmo 23','pastor, valle, vara, copa, mesa, aguas, aceite, alma, casa, bien','Jehová, pastos, reposo, delicados, sendas, justicia, nombre, sombra, muerte, temeré, cayado, aliento, aderezas, angustiadores, misericordia, rebosando','David, rebaño, ovejas, redil, honda, lana, Belén, arpa, Goliat, Saúl, Isaí, lobos, pozo, cabras, salterio, ungido, alabanza, confianza, protección, eternidad'),
intro=['Mucha gente que nunca abrió una Biblia reconoce este salmo. Se lee en los hospitales, en los velorios y en las noches largas. Esta <strong>sopa de letras de la Biblia</strong> te lo devuelve en pedazos, para que lo vuelvas a mirar despacio.','El nivel fácil y el medio usan palabras del propio texto. El difícil sale al campo con David: la honda, el redil, el pozo y las ovejas que cuidaba antes de ser rey.'],
h2='Las palabras y su versículo',lead='El salmo tiene solo seis versículos. Seguimos la Reina-Valera 1960.',
defs=D('''Jehová: el primer nombre del salmo. En otras versiones se lee «el Señor» (v. 1).
Pastos: el lugar del descanso, no solo de la comida (v. 2).
Reposo: así son las aguas, quietas. Las ovejas desconfían de la corriente (v. 2).
Delicados: tiernos, recién brotados (v. 2).
Sendas: los caminos marcados por donde el rebaño no se pierde (v. 3).
Justicia: adonde llevan esos caminos (v. 3).
Nombre: el motivo por el que guía, su propia fama (v. 3).
Sombra: en la Judea hay barrancos donde el sol apenas entra (v. 4).
Muerte: la palabra más dura del texto. Aparece para decir que se cruza acompañado (v. 4).
Temeré: va con un «no» delante (v. 4).
Cayado: el bastón largo. Con la vara se defendía, y con este se guiaba (v. 4).
Aliento: lo que dan esas dos herramientas (v. 4).
Aderezas: preparas, sirves. A mitad del salmo, el campo se convierte en un banquete (v. 5).
Angustiadores: los enemigos, que miran la mesa sin poder hacer nada (v. 5).
Misericordia: junto con el bien, va detrás de quien habla todos los días (v. 6).
Rebosando: la copa de un anfitrión que no mide (v. 5).'''),
cuerpo=[('h','Quien habla es la oveja'),('p','El salmo se atribuye a <strong>David</strong>, que de joven cuidaba los animales de su padre cerca de <strong>Belén</strong>. Lo curioso es el lugar que elige. Conocía el oficio desde el lado del que manda, y escribió desde el otro: el de quien se deja llevar.'),
('h','Cambia la persona a mitad de camino'),('p','En los primeros versículos se habla de Dios: él guía, él conforta. Al llegar al valle oscuro, el texto pasa a hablarle directamente, de tú. Es un detalle de gramática que muchos lectores notan recién a la décima vez. Vuelve a leerlo y fíjate en el versículo 4.'),
('h','Dos números para el mismo salmo'),('p','En algunas Biblias católicas y en los libros de la misa aparece como Salmo 22. No es otro texto. La antigua traducción griega unió dos salmos anteriores en uno, y desde ahí la cuenta va corrida. Por eso a veces se escribe 23 (22).'),
('h','Para aprenderlo de memoria'),('p','Busca las palabras del nivel medio, anótalas en el orden de los versículos y trata de reconstruir el salmo solo con ellas. Son dieciséis apoyos para seis frases. En dos o tres noches ya no hace falta el papel.')],
rel='La vida del siguiente rey y de los que vinieron detrás está en la sopa de letras del libro de Reyes. Otro que pasó años entre rebaños antes de ser llamado protagoniza la sopa de letras de Moisés. Si buscas personajes y lugares variados, abre la sopa de letras de la Biblia.',
fr='Sigue por estos caminos:',tests=['preguntas-biblicas-del-antiguo-testamento','preguntas-de-personajes-biblicos','preguntas-biblicas-para-adultos','preguntas-biblicas-para-jovenes'],
faq=[('¿Quién escribió el Salmo 23?','El título del propio salmo lo relaciona con David. No se sabe en qué momento de su vida.'),('¿Qué diferencia hay entre la vara y el cayado?','La vara era corta y firme, para defender al rebaño. El cayado era largo, a menudo con la punta curva, y servía para guiar a las ovejas y apoyarse.'),('¿Cuántos salmos hay?','Ciento cincuenta. El más corto es el 117, con dos versículos, y el más largo, el 119, con 176.')])

S['olimpicos']=dict(titulo='Sopa de letras de deportes: los Juegos Olímpicos',slug='sopa-de-letras-de-deportes-los-juegos-olimpicos',cat=28,fecha='2027-01-12 06:47:00',
seo=('Sopa de letras de los Juegos Olímpicos, gratis','Sopa de letras de los Juegos Olímpicos gratis: pebetero, tregua, esgrima, Coubertin y más, con la historia de cada palabra y tres niveles.','sopa de letras juegos olimpicos, sopa de letras de deportes'),
exc='Medallas para pintores, un pebetero y la próxima cita en Los Ángeles: los Juegos Olímpicos en 16 palabras.',
json=J('los Juegos Olímpicos','medalla, plata, bronce, anillos, antorcha, atleta, podio, récord, equipo, himno','Olimpia, Coubertin, natación, gimnasia, canotaje, esgrima, judo, vela, boxeo, ciclismo, halterofilia, sede, ceremonia, pebetero, juramento, tregua','Atenas, Tokio, Los Ángeles, Barcelona, Phelps, Bolt, Comaneci, Jesse Owens, pentatlón, decatlón, triatlón, paralímpicos, delegación, surf, escalada, taekwondo, waterpolo, breaking, villa olímpica, olimpiada'),
intro=['Cada cuatro años nos volvemos expertos en deportes que no veíamos desde la vez anterior. «Esa entrada al agua fue un desastre», decimos desde el sofá. Esta <strong>sopa de letras de los Juegos Olímpicos</strong> es el entrenamiento ideal.','El nivel fácil se queda en el podio. El medio pasa por la ceremonia y varias disciplinas. En el difícil hay ciudades, apellidos célebres y un deporte que estuvo una sola vez.'],
h2='De la ceremonia al último día',lead='Un dato por palabra, para lucirse en la transmisión.',
defs=D('''Olimpia: el santuario griego donde empezó todo. La fecha tradicional es el 776 antes de Cristo.
Coubertin: el barón francés que revivió los juegos y dibujó los cinco anillos.
Natación: en 1896 se nadó en el mar, con el agua a unos trece grados.
Gimnasia: la palabra viene de «gymnós», desnudo. Así competían los griegos.
Canotaje: en río tranquilo o entre rápidos, según la prueba.
Esgrima: uno de los pocos deportes presentes en todas las ediciones modernas.
Judo: cada combate empieza y termina con una reverencia.
Vela: depende del viento, y el viento no respeta los horarios de la televisión.
Boxeo: el protector bucal es obligatorio. El valor, también.
Ciclismo: en la pista, las bicicletas no llevan frenos.
Halterofilia: levantar en un segundo lo que costó años.
Sede: se elige con mucha anticipación. Las obras terminan la noche antes.
Ceremonia: Grecia siempre desfila primero, y el país anfitrión, al final.
Pebetero: el gran recipiente donde arde el fuego hasta la clausura.
Juramento: un atleta promete jugar limpio en nombre de todos.
Tregua: en la Antigüedad protegía a quienes viajaban para competir.'''),
cuerpo=[('h','El oro es casi todo plata'),('p','La medalla del campeón tiene un baño dorado, de unos seis gramos, sobre plata. Las últimas de oro macizo se entregaron en 1912. En los primeros juegos modernos, los de <strong>Atenas</strong> 1896, el ganador recibía una de plata y una rama de olivo.'),
('h','Pintar también daba medallas'),('p','Entre 1912 y 1948 hubo concursos de arte: pintura, escultura, arquitectura, literatura y música, siempre con tema deportivo. También se compitió tirando de una cuerda, en equipos de ocho, desde 1900 hasta 1920. Por si alguien pensaba que el <strong>breaking</strong>, que estuvo en París 2024, era lo más raro del programa.'),
('h','El diez que no cabía en el tablero'),('p','En Montreal 1976, la rumana Nadia <strong>Comaneci</strong>, de catorce años, hizo un ejercicio perfecto. El marcador mostró un 1.00, porque nadie había previsto que hiciera falta una cifra más. El público tardó unos segundos en entenderlo.'),
('h','La próxima, en California'),('p','<strong>Los Ángeles</strong> será sede por tercera vez, del 14 al 30 de julio de 2028. Vuelven el críquet, que no se jugaba desde 1900, el lacrosse y el béisbol. Se estrenan el squash y el flag football. Queda tiempo para elegir sofá.')],
rel='Las carreras, los saltos y los lanzamientos tienen tablero propio en la sopa de letras de atletismo. Donde nació la idea te lleva la sopa de letras de la antigua Grecia. Para estirar antes de sentarte a mirar, la sopa de letras de educación física.',
fr='Desfile de delegaciones. ¿Las reconoces?',tests=['banderas-del-mundo','capitales-del-mundo','ciudades-mas-pobladas-del-mundo','preguntas-de-fisica-sobre-el-movimiento','paises-de-europa'],
faq=[('¿Quién tiene más medallas olímpicas?','El nadador estadounidense Michael Phelps: 28 en total, 23 de ellas de oro.'),('¿Qué significan los cinco anillos?','La unión de los cinco continentes. Coubertin los presentó en 1913 y eligió los colores porque con ellos, más el fondo blanco, se podían formar las banderas de entonces.'),('¿Es lo mismo olimpiada que Juegos Olímpicos?','En sentido estricto, la olimpiada son los cuatro años entre unos juegos y otros. En la calle se usa para las dos cosas, y el diccionario lo acepta.')])
