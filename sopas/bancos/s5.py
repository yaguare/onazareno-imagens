def L(s): return [x.strip() for x in s.split(',')]
def J(t,f,m,d,a=10,b=14,c=16): return {"tema":t,"niveles":{"facil":{"lado":a,"palabras":L(f)},"medio":{"lado":b,"palabras":L(m)},"dificil":{"lado":c,"palabras":L(d)}}}
def D(s): return [tuple(x.strip().split(': ',1)) for x in s.strip().split('\n')]
S={}
S['halloween']=dict(titulo='Sopa de letras de Halloween: monstruos y criaturas',slug='sopa-de-letras-de-halloween-monstruos-y-criaturas',cat=26,fecha='2026-12-31 06:48:00',
seo=('Sopa de letras de Halloween: monstruos y criaturas','Sopa de letras de Halloween gratis: Drácula, la Llorona, el kraken y otros monstruos escondidos, con su historia y tres niveles.','sopa de letras de halloween, sopa de letras halloween'),
exc='Dieciséis monstruos escondidos entre las letras, de Drácula al chupacabras, y de dónde salió cada uno.',
json=J('Halloween: monstruos y criaturas','vampiro, fantasma, momia, zombi, ogro, duende, araña, lobo, rata, diablo','Drácula, Frankenstein, hombre lobo, esqueleto, murciélago, gárgola, banshee, minotauro, medusa, kraken, gólem, yeti, Llorona, chupacabras, cuervo, cíclope','Nosferatu, poltergeist, basilisco, quimera, grifo, hidra, Cerbero, arpía, leviatán, mandrágora, trol, wendigo, nahual, Silbón, Cadejo, pombero, licántropo, espantapájaros, mantícora, tarántula'),
intro=['Apaga la luz si te animas. En esta <strong>sopa de letras de Halloween</strong> no hay disfraces ni caramelos: solo monstruos, dieciséis, y ninguno piensa salir a saludarte.','En el nivel fácil aparecen los que cualquiera sabe dibujar. En el difícil esperan los que tu abuela nombraba en voz baja.'],
h2='Ficha de cada monstruo',lead='De dónde viene y qué conviene saber si te lo cruzas.',
defs=D('''Drácula: el conde de la novela que Bram Stoker publicó en 1897. Duerme en Transilvania, pero viaja a Inglaterra.
Frankenstein: así se llama el científico. Su criatura no tiene nombre en el libro.
Hombre lobo: persona corriente durante casi todo el mes. El problema es la luna llena.
Esqueleto: el tuyo tiene unos 206 huesos y también sale de noche.
Murciélago: de más de 1.400 especies, solo tres se alimentan de sangre.
Gárgola: en las catedrales tenía un oficio muy práctico, escupir el agua de lluvia lejos de los muros.
Banshee: espíritu irlandés. Su llanto avisa que alguien de la familia va a morir.
Minotauro: cuerpo de hombre y cabeza de toro, encerrado en el laberinto de Creta.
Medusa: quien la miraba a los ojos quedaba hecho piedra. Tenía serpientes por cabello.
Kraken: terror de los marineros del norte. Detrás de la leyenda puede haber un calamar gigante.
Gólem: figura de barro que cobra vida, según una vieja tradición judía.
Yeti: el abominable hombre de las nieves del Himalaya. Varios de sus supuestos pelos resultaron ser de oso.
Llorona: busca a sus hijos cerca del agua. Su historia se oye en México y también mucho más al sur.
Chupacabras: el más joven de la lista. Se empezó a hablar de él en Puerto Rico en 1995.
Cuervo: en el poema de Edgar Allan Poe contesta siempre lo mismo a todas las preguntas.
Cíclope: gigante de un solo ojo. Ulises escapó de uno escondido bajo una oveja.'''),
cuerpo=[('h','Espantos con acento propio'),('p','No todos los sustos llegaron en inglés. El <strong>Silbón</strong> recorre los llanos de Venezuela y Colombia, y tiene una trampa: si lo oyes cerca, está lejos, y si lo oyes lejos, ya lo tienes al lado. El <strong>Cadejo</strong> es un perro enorme que acompaña de noche a los caminantes de Centroamérica. Hay uno blanco que protege y uno negro que no.'),('p','El <strong>pombero</strong> es de Paraguay y del nordeste argentino. Conviene llevarse bien con él, y para eso se le deja tabaco o miel. En México, el <strong>nahual</strong> es una persona capaz de convertirse en animal.'),
('h','La película que casi desaparece'),('p','<strong>Nosferatu</strong> se estrenó en Alemania en 1922. Contaba la historia de Drácula con otros nombres y sin permiso. La viuda de Stoker fue a juicio, ganó, y se ordenó destruir todas las copias. Algunas se salvaron, y por eso todavía se puede ver.'),
('h','Un juego para la noche del 31'),('p','Cuando termines la sopa, repartan las palabras en papelitos. Cada uno saca un monstruo y lo describe sin nombrarlo. Quien lo adivina elige al próximo asustado.')],
rel='Si te quedaste con ganas de vendas y tumbas, entra en la sopa de letras del antiguo Egipto. Los cuervos de verdad, y otras plumas menos siniestras, están en la sopa de letras de aves. Y para una fiesta sin sustos queda la sopa de letras de Navidad.',
fr='Lo que da miedo suele tener una explicación. Búscala aquí:',tests=['preguntas-de-biologia-sobre-los-animales','preguntas-de-anatomia-sobre-los-huesos','preguntas-de-biologia-sobre-los-hongos','preguntas-de-historia-universal'],
faq=[('¿De dónde viene la palabra Halloween?','De «All Hallows’ Eve», la víspera de Todos los Santos. «Hallow» es una palabra inglesa antigua para decir santo. Por eso cae el 31 de octubre.'),('¿Halloween y Día de Muertos son lo mismo?','No. El Día de Muertos se celebra en México el 1 y el 2 de noviembre para recibir a los seres queridos que ya no están. No busca asustar a nadie.'),('¿Qué significa poltergeist?','Es alemán: «fantasma ruidoso». Se llama así al que mueve muebles y golpea puertas, pero no se deja ver.')])

S['selva']=dict(titulo='Sopa de letras de animales: los de la selva',slug='sopa-de-letras-de-animales-los-de-la-selva',cat=21,fecha='2026-12-31 10:21:00',
seo=('Sopa de letras de animales de la selva, gratis online','Sopa de letras de animales de la selva para jugar gratis: jaguar, anaconda, perezoso, orangután y más, con datos y tres niveles.','sopa de letras de animales de la selva, sopa de letras de la selva'),
exc='Del jaguar al perezoso: dieciséis animales de la selva escondidos entre las letras, y lo más curioso de cada uno.',
json=J('animales de la selva','tigre, gorila, loro, rana, iguana, araña, mariposa, hormiga, serpiente, mono','jaguar, anaconda, perezoso, orangután, tucán, guacamaya, tapir, chimpancé, caimán, capibara, leopardo, piraña, coatí, pantera, ocelote, mandril','águila arpía, tití, aullador, capuchino, gibón, bonobo, tamandúa, pecarí, kinkajú, hoacín, basilisco, casuario, colobo, agutí, jaguarundi, margay, násico, surucucú, binturong, siamang'),
intro=['En la selva casi todos te ven antes de que tú los veas. En esta <strong>sopa de letras de animales de la selva</strong> pasa igual: están ahí, quietos, entre las hojas y las letras.','Hay dieciséis en el nivel medio, de América, África y Asia. El difícil es territorio de binturongs y kinkajús, y no, no son inventados.'],
h2='Quién es quién entre los árboles',lead='Un dato por animal, para reconocerlo si algún día te toca.',
defs=D('''Jaguar: el felino más grande de América. Le gusta el agua y nada muy bien.
Anaconda: la verde es la serpiente más pesada que existe. No tiene veneno, aprieta.
Perezoso: baja del árbol más o menos una vez por semana, y es para ir al baño.
Orangután: su nombre es malayo y quiere decir «persona del bosque».
Tucán: duerme con el pico apoyado sobre la espalda y la cola doblada encima.
Guacamaya: suele volar en pareja, ala con ala.
Tapir: usa la nariz como una trompa corta para arrancar hojas.
Chimpancé: pesca termitas con un palito que prepara él mismo.
Caimán: primo americano de los cocodrilos y pariente cercano del aligátor.
Capibara: el roedor más grande del mundo. También le dicen carpincho o chigüire.
Leopardo: sube la presa a un árbol para que nadie se la quite.
Piraña: su fama exagera. Muchas comen también semillas y frutos que caen al río.
Coatí: camina con la cola levantada como una antena.
Pantera: no es una especie aparte, sino un jaguar o un leopardo de pelaje negro.
Ocelote: ningún otro ocelote tiene sus mismas manchas.
Mandril: cara roja y azul. Es el mono más grande que hay.'''),
cuerpo=[('h','El rey que no vive ahí'),('p','Al león le dicen «el rey de la selva», pero su casa es la sabana, con pasto alto y pocos árboles. Por eso no lo pusimos. El que manda en la selva americana es el jaguar, y en la asiática, el tigre.'),
('h','Raros del nivel difícil'),('p','El <strong>hoacín</strong> es un ave del Amazonas que huele a establo, porque fermenta las hojas en el buche. Sus pichones tienen garras en las alas para trepar. El <strong>binturong</strong>, de Asia, huele a palomitas de maíz. El <strong>násico</strong> es el mono de nariz enorme de la isla de Borneo.'),('p','Al <strong>aullador</strong> se lo oye antes de verlo: su grito atraviesa kilómetros de árboles. Y el <strong>águila arpía</strong> caza monos y perezosos en pleno vuelo, entre las ramas.'),
('h','Una casa de varios pisos'),('p','La selva se vive por alturas. Arriba, a pleno sol, andan las águilas y las guacamayas. Más abajo, monos, tucanes y perezosos. En el suelo, donde casi no llega la luz, caminan el tapir y el jaguar. Prueba a poner cada palabra de la sopa en su piso.')],
rel='La lista general, con granja y mar incluidos, es la sopa de letras de animales. Para mirar más de cerca lo que se mueve entre las hojas está la sopa de letras de los insectos del jardín. Y si lo tuyo son las alas, sigue con la sopa de letras de aves.',
fr='De la selva al cuestionario, sin mosquitos:',tests=['preguntas-de-biologia-sobre-los-animales','preguntas-de-biologia-sobre-las-plantas','rios-de-america-del-sur','paises-de-africa','preguntas-de-biologia-sobre-la-evolucion'],
faq=[('¿Dónde está la selva más grande del mundo?','En América del Sur. La Amazonia se reparte entre nueve territorios, y la mayor parte está en Brasil.'),('¿Selva y jungla son lo mismo?','En el habla de todos los días, sí. «Jungla» llegó del inglés y suele usarse para las de Asia y África.'),('¿Hay tigres en América?','En libertad, no. En muchos lugares llaman «tigre» al jaguar, pero son dos animales distintos: el tigre tiene rayas, y el jaguar, manchas.')])

S['frutas']=dict(titulo='Sopa de letras en inglés: las frutas',slug='sopa-de-letras-en-ingles-las-frutas',cat=23,fecha='2026-12-31 13:47:00',
seo=('Sopa de letras de frutas en inglés para jugar gratis','Sopa de letras de frutas en inglés gratis: strawberry, pineapple, watermelon y más, con su traducción y tres niveles para jugar.','sopa de letras de frutas en inglés, frutas en inglés sopa de letras'),
exc='Dieciséis frutas en inglés escondidas entre las letras, con su traducción y el origen de sus nombres.',
json=J('frutas en inglés','banana, orange, lemon, grape, pear, peach, mango, melon, cherry, plum','strawberry, pineapple, watermelon, blueberry, raspberry, coconut, avocado, papaya, kiwi, lime, grapefruit, apricot, blackberry, tangerine, pomegranate, guava','cranberry, passionfruit, dragonfruit, persimmon, nectarine, cantaloupe, honeydew, plantain, starfruit, soursop, mulberry, gooseberry, elderberry, quince, lychee, clementine, boysenberry, currant, jackfruit, tamarind'),
intro=['El pasillo de frutas del supermercado es una clase de idioma gratis. Esta <strong>sopa de letras de frutas en inglés</strong> te deja practicarlo sin empujar el carrito.','Empieza por el nivel fácil si te suenan «lemon» y «banana». El medio trae casi toda la familia «berry», y el difícil, las frutas que uno señala con el dedo porque no sabe pedirlas.'],
h2='Qué fruta es cada palabra',lead='La traducción, y alguna pista para que no se te olvide.',
defs=D('''Strawberry: fresa o frutilla. «Straw» es paja.
Pineapple: piña o ananá. Antes esa palabra nombraba al fruto del pino.
Watermelon: sandía. Literalmente, melón de agua.
Blueberry: arándano azul. El nombre lo dice todo.
Raspberry: frambuesa. La «p» se escribe pero no se pronuncia.
Coconut: coco. Lleva «nut», aunque no sea una nuez.
Avocado: aguacate o palta. Viene del náhuatl, con escala en el español.
Papaya: igual que en español. El acento cae en la segunda sílaba.
Kiwi: también es el ave de Nueva Zelanda y el apodo de su gente.
Lime: la fruta verde y ácida que en México se llama limón.
Grapefruit: toronja o pomelo. No tiene que ver con la uva, pero crece en racimos.
Apricot: chabacano, damasco o albaricoque, según tu país.
Blackberry: mora o zarzamora.
Tangerine: mandarina. El nombre viene de Tánger, en Marruecos.
Pomegranate: granada. La palabra llegó del francés antiguo.
Guava: guayaba.'''),
cuerpo=[('h','La familia «berry»'),('p','Si termina en «berry», es pequeña y suele ir en un batido. Lo gracioso es que para los botánicos la fresa y la frambuesa no son bayas de verdad, y el plátano sí. El idioma se puso de acuerdo antes que la ciencia.'),
('h','Plurales que se escapan'),('p','Con «-y» al final, cambia por «-ies»: <strong>cherry</strong>, cherries. Con «-ch», agrega «-es»: <strong>peach</strong>, peaches. Con las demás alcanza una «s»: lemons, bananas, grapes. En la lista del supermercado casi siempre las vas a ver en plural.'),
('h','Limón, lima y el lío de siempre'),('p','En inglés, <strong>lemon</strong> es el amarillo y <strong>lime</strong>, el verde. En México, «limón» es el verde, y en España, el amarillo. Si vas a pedir uno en una tienda, guíate por el color y no por la traducción.'),
('h','Frutas que se usan para otra cosa'),('p','«To go bananas» es volverse loco. «A peach» puede ser una persona encantadora. «The cherry on top» es lo mismo que nuestra cereza del pastel. Y a una fruta mala, «a bad apple», se la culpa de arruinar a todo el grupo.')],
rel='Para seguir con el idioma, prueba la sopa de letras de los colores en inglés y ponle uno a cada fruta. Después anímate con la sopa de letras de verbos en inglés. Si prefieres la lista en español, está la sopa de letras de frutas y verduras.',
fr='Para descansar del inglés, algo de jardín y de mapa:',tests=['preguntas-de-biologia-sobre-las-plantas','preguntas-de-quimica-sobre-la-vida-cotidiana','estados-de-estados-unidos','paises-de-oceania'],
faq=[('¿Cómo se dice plátano en inglés?','«Banana» es el que se come crudo. El que se fríe o se cocina es «plantain», y está en el nivel difícil.'),('¿Cómo se dice maracuyá y pitahaya?','«Passionfruit» y «dragonfruit». A menudo se escriben en dos palabras, «passion fruit» y «dragon fruit»; aquí van juntas.'),('¿Se dice «fruit» o «fruits»?','Casi siempre «fruit», aunque hables de varias: «I eat a lot of fruit». «Fruits» se usa para distintos tipos.')])

S['digestivo']=dict(titulo='Sopa de letras del cuerpo humano: el sistema digestivo',slug='sopa-de-letras-del-cuerpo-humano-el-sistema-digestivo',cat=25,fecha='2026-12-31 17:22:00',
seo=('Sopa de letras del sistema digestivo para jugar gratis','Sopa de letras del sistema digestivo gratis: esófago, duodeno, páncreas y más, con lo que hace cada parte y tres niveles.','sopa de letras del sistema digestivo, sopa de letras del aparato digestivo'),
exc='El viaje de la comida en dieciséis palabras: qué hace cada parte del sistema digestivo, explicado en una línea.',
json=J('el sistema digestivo','boca, lengua, dientes, saliva, muelas, labios, comida, panza, hambre, mordisco','estómago, esófago, páncreas, hígado, vesícula, faringe, colon, duodeno, apéndice, recto, bilis, enzimas, digestión, nutrientes, intestino, masticar','yeyuno, íleon, ciego, sigmoide, píloro, cardias, epiglotis, parótida, amilasa, lipasa, pepsina, quimo, quilo, peristalsis, vellosidades, microbiota, incisivos, premolares, mucosa, glucosa'),
intro=['Lo último que comiste está ahora mismo en alguna de estas palabras. La <strong>sopa de letras del sistema digestivo</strong> sigue el camino completo, desde el primer bocado hasta la salida.','El nivel fácil se queda en la boca. El medio baja por todo el tubo, y el difícil usa los nombres que aparecen en el examen de biología.'],
h2='Qué hace cada parte',lead='Las dieciséis del nivel medio, sin necesidad de bata.',
defs=D('''Estómago: mezcla lo que tragas con un jugo muy ácido y lo vuelve papilla.
Esófago: un tubo de unos 25 centímetros que empuja la comida hacia abajo.
Páncreas: fabrica jugos para la digestión, y también insulina.
Hígado: produce la bilis. Es el órgano interno más grande.
Vesícula: bolsita con forma de pera donde la bilis espera su turno.
Faringe: el tramo que comparten el aire y los alimentos.
Colon: recupera el agua antes de que se pierda.
Duodeno: el comienzo del intestino delgado. Su nombre viene del latín: es tan largo como doce dedos puestos uno al lado del otro.
Apéndice: un tubito cerrado, del tamaño de un dedo, que solo se hace notar cuando se inflama.
Recto: la última parada.
Bilis: líquido verdoso que deshace la grasa en gotas pequeñas.
Enzimas: tijeras químicas. Cada una corta un tipo de alimento.
Digestión: el proceso entero de convertir un almuerzo en algo que tus células puedan usar.
Nutrientes: lo que el cuerpo se queda. El resto sigue de largo.
Intestino: el delgado mide unos seis metros, y el grueso, cerca de uno y medio.
Masticar: el único paso que depende de ti.'''),
cuerpo=[('h','El viaje, paso a paso'),('p','Todo empieza con la saliva, que ya ablanda el pan mientras lo muerdes. Al tragar, una tapita llamada <strong>epiglotis</strong> cierra el camino de los pulmones. El esófago aprieta en oleadas, la <strong>peristalsis</strong>, y por eso podrías tragar incluso cabeza abajo.'),('p','En el estómago la comida se convierte en <strong>quimo</strong>. De ahí sale de a poco por el <strong>píloro</strong>, que funciona como una puerta. En el intestino delgado, millones de <strong>vellosidades</strong> atrapan lo útil y lo pasan a la sangre.'),
('h','Los que trabajan sin ver la comida'),('p','El hígado, el páncreas y la vesícula nunca tocan lo que comes. Están al costado y mandan sus líquidos por conductos hasta el duodeno. Son ayudantes, no parte del tubo.'),
('h','Inquilinos'),('p','La <strong>microbiota</strong> son las bacterias que viven sobre todo en el intestino grueso. Se cuentan por billones. Aprovechan la fibra que tú no puedes digerir y a cambio fabrican, entre otras cosas, vitamina K.'),
('h','Para repasar'),('p','Copia las palabras que encuentres y ordénalas desde la boca hasta el final. Si el duodeno te queda antes que el estómago, toca volver a empezar.')],
rel='El resto de las piezas, de la clavícula al tímpano, está en la sopa de letras del cuerpo humano. Para llenar el estómago sirve la sopa de letras de comidas. Al intestino le gusta más la sopa de letras de frutas y verduras.',
fr='Ahora que la comida ya bajó, a responder:',tests=['preguntas-de-anatomia','preguntas-de-biologia-sobre-el-cuerpo-humano','preguntas-de-anatomia-sobre-el-corazon','preguntas-de-quimica-sobre-los-acidos-y-las-bases','preguntas-de-biologia-sobre-la-celula'],
faq=[('¿Cuánto tarda la digestión?','Depende de la persona y de lo que haya comido. El estómago suele vaciarse en unas horas, pero el recorrido completo lleva entre uno y tres días.'),('¿Por qué suenan las tripas?','Por el aire y los líquidos que se mueven cuando el tubo se contrae. Con el estómago vacío no hay nada que amortigüe el ruido, y se oye más.'),('¿Es lo mismo aparato digestivo que sistema digestivo?','En la escuela y en la calle se usan como sinónimos. Las dos formas nombran el mismo conjunto de órganos.')])

S['reyes']=dict(titulo='Sopa de letras de la Biblia: el libro de Reyes',slug='sopa-de-letras-de-la-biblia-el-libro-de-reyes',cat=22,fecha='2027-01-01 06:37:00',
seo=('Sopa de letras de la Biblia: el libro de Reyes, gratis','Sopa de letras de la Biblia con el libro de Reyes: Salomón, Elías, Eliseo, Jezabel y más, con su historia y tres niveles.','sopa de letras de la biblia, sopa de letras del libro de reyes'),
exc='Salomón, Elías, Jezabel y trece nombres más del libro de Reyes, con lo que hizo cada uno y dónde leerlo.',
json=J('el libro de Reyes','reina, trono, corona, templo, fuego, cuervo, aceite, harina, carro, profeta','Salomón, Elías, Eliseo, Acab, Jezabel, Jeroboam, Betsabé, Saba, Carmelo, Naamán, Ezequías, Josías, Baal, Nabot, Samaria, Hiram','Roboam, Adonías, Abisag, Sarepta, Querit, Horeb, Abdías, Micaías, Ocozías, Atalía, Joás, Jehú, sunamita, Giezi, Manasés, Hulda, Senaquerib, Sedequías, Nabuzaradán, Betel'),
intro=['Empieza con un rey anciano que no logra entrar en calor y termina con una ciudad en llamas. En el medio hay profetas, viñas robadas y un carro de fuego. Todo eso cabe en esta <strong>sopa de letras de la Biblia</strong>, dedicada al libro de Reyes.','En el nivel fácil hay un trono, un carro y hasta un cuervo. El medio reúne a los protagonistas. El difícil es para quien haya leído los dos libros sin saltarse ningún nombre.'],
h2='Quién es quién en el libro de Reyes',lead='Con el capítulo, por si quieres ir a leerlo.',
defs=D('''Salomón: pudo pedir cualquier cosa y pidió sabiduría (1 Reyes 3).
Elías: el profeta que anunció la sequía y desafió a un rey (1 Reyes 17).
Eliseo: araba con bueyes cuando Elías le echó su manto encima (1 Reyes 19).
Acab: rey de Israel. Se fue a la cama sin comer porque no le vendían una viña (1 Reyes 21).
Jezabel: esposa de Acab. Persiguió a los profetas (1 Reyes 18).
Jeroboam: primer rey del norte. Mandó hacer dos becerros de oro (1 Reyes 12).
Betsabé: madre de Salomón. Habló con David para que su hijo heredara el reino (1 Reyes 1).
Saba: de allí llegó una reina con preguntas difíciles y camellos cargados de especias (1 Reyes 10).
Carmelo: el monte donde cayó fuego del cielo sobre un altar empapado (1 Reyes 18).
Naamán: general sirio que se lavó siete veces en el Jordán (2 Reyes 5).
Ezequías: recibió quince años más de vida (2 Reyes 20).
Josías: fue rey a los ocho años (2 Reyes 22).
Baal: el dios cananeo al que Elías puso a prueba (1 Reyes 18).
Nabot: dueño de la viña. No quiso venderla, y le costó la vida (1 Reyes 21).
Samaria: capital del reino del norte, levantada sobre un monte comprado (1 Reyes 16).
Hiram: rey de Tiro. Envió la madera de cedro para el templo (1 Reyes 5).'''),
cuerpo=[('h','Un reino que se parte en dos'),('p','Cuando murió Salomón, el pueblo le pidió a su hijo <strong>Roboam</strong> que aflojara la carga. Él escuchó a sus amigos jóvenes en lugar de a los ancianos y contestó que sería más duro que su padre. Diez tribus se fueron. Desde ese capítulo, el 12 del primer libro, hay dos reinos: Israel en el norte y Judá en el sur.'),
('h','Pan, harina y cuervos'),('p','Durante la sequía, Elías se escondió junto al arroyo de <strong>Querit</strong>, y los cuervos le llevaban pan y carne. Después lo recibió una viuda en <strong>Sarepta</strong>. Le quedaba un puñado de harina y un poco de aceite, y no se le acabaron mientras duró la falta de lluvia.'),
('h','Mujeres del nivel difícil'),('p','<strong>Hulda</strong> fue la profetisa a la que consultaron cuando apareció el libro de la Ley en el templo. La <strong>sunamita</strong> le preparó a Eliseo un cuarto con cama, mesa, silla y lámpara. <strong>Atalía</strong> ocupó el trono de Judá unos seis años, mientras el pequeño <strong>Joás</strong> crecía escondido.'),
('h','Cómo termina'),('p','El norte cayó ante Asiria, y el sur, ante Babilonia. <strong>Nabuzaradán</strong>, un jefe del ejército babilonio, quemó el templo que Salomón había tardado siete años en construir.')],
rel='Para seguir en las Escrituras está la sopa de letras de los milagros de Jesús, donde también hay pan que se multiplica. La lista más amplia es la sopa de letras de la Biblia. Y las leyes que tantos reyes olvidaron están en la sopa de letras de los 10 mandamientos.',
fr='Si llegaste hasta el último rey, estas preguntas son para ti:',tests=['preguntas-biblicas-del-antiguo-testamento','preguntas-de-personajes-biblicos','preguntas-biblicas-dificiles','preguntas-biblicas-del-libro-de-exodo','preguntas-de-la-biblia-con-respuestas'],
faq=[('¿Por qué hay dos libros de Reyes?','En hebreo era uno solo. Se dividió al traducirlo al griego. Entre los dos suman 47 capítulos: 22 el primero y 25 el segundo.'),('¿Quién escribió Reyes?','El texto no lo dice. Una antigua tradición judía se lo atribuye al profeta Jeremías.'),('¿David aparece en Reyes?','Sí, pero solo al principio, ya muy mayor. Su historia se cuenta en los libros de Samuel.')])

S['postres']=dict(titulo='Sopa de letras de comidas: postres y dulces',slug='sopa-de-letras-de-comidas-postres-y-dulces',cat=24,fecha='2027-01-01 10:09:00',
seo=('Sopa de letras de comidas: postres y dulces, gratis','Sopa de letras de postres y dulces gratis: alfajor, churros, tres leches, turrón y más, con su origen y tres niveles.','sopa de letras de comidas, sopa de letras de postres'),
exc='Dieciséis postres de América y Europa escondidos entre las letras, y de dónde salió cada uno.',
json=J('postres y dulces','flan, torta, helado, galleta, miel, crema, donas, dulce, bombón, gelatina','alfajor, churros, natillas, brownie, turrón, merengue, buñuelo, brigadeiro, quesillo, tres leches, suspiro, profiteroles, polvorón, cocada, mazapán, macarons','chocotorta, chajá, picarones, mazamorra, ensaimada, torrijas, cannoli, baklava, panna cotta, clafoutis, pavlova, mochi, cheesecake, pastafrola, bienmesabe, capirotada, obleas, milhojas, leche frita, marquesitas'),
intro=['Siempre queda lugar para el postre. En esta <strong>sopa de letras de comidas</strong> nos saltamos el plato principal y vamos directo a los dulces, dieciséis, sin tener que elegir uno solo.','El nivel fácil es un cumpleaños de los de siempre. En el difícil hay postres de Yucatán, Mallorca, Grecia y Japón. Mejor no jugar con hambre.'],
h2='Qué es cada postre',lead='Para saber qué pedir la próxima vez.',
defs=D('''Alfajor: dos tapas y algo dulce en medio. El nombre es de origen árabe.
Churros: masa frita con forma de estría. Piden chocolate caliente.
Natillas: leche, yemas y azúcar, con canela por encima.
Brownie: un bizcocho de chocolate que se sirve denso y húmedo a propósito.
Turrón: almendra y miel. Los más famosos se hacen en la provincia de Alicante.
Merengue: claras batidas con azúcar. También es un baile.
Buñuelo: bolita de masa frita. Cada país tiene la suya.
Brigadeiro: bolita brasileña de leche condensada y cacao, infaltable en los cumpleaños.
Quesillo: en Venezuela, un primo del flan. No lleva queso.
Tres leches: bizcocho empapado en evaporada, condensada y crema.
Suspiro: el limeño es un vaso de manjar blanco con merengue encima.
Profiteroles: bolitas huecas de masa, rellenas de crema.
Polvorón: se deshace en la mano si no tienes cuidado. En España es de Navidad.
Cocada: coco y azúcar. La venden en la playa en medio continente.
Mazapán: en Toledo es de almendra, y en México, casi siempre de cacahuate.
Macarons: dos conchitas de almendra de todos los colores, unidas por una crema.'''),
cuerpo=[('h','Postres con nombre de persona, de pájaro y de manteca'),('p','El <strong>brigadeiro</strong> se llama así por un militar, el brigadier Eduardo Gomes, candidato a presidente de Brasil en los años cuarenta. La <strong>pavlova</strong> es un homenaje a la bailarina rusa Anna Pávlova, y Australia y Nueva Zelanda todavía discuten quién la inventó.'),('p','El <strong>chajá</strong> es uruguayo, de Paysandú, y lleva el nombre de un ave. La <strong>ensaimada</strong> de Mallorca debe el suyo al «saïm», la manteca de cerdo con que se prepara.'),
('h','Dulces de Semana Santa'),('p','Con el pan duro no se tiraba nada. En España se remoja en leche, se fríe y sale una <strong>torrija</strong>. En México se arma en capas con piloncillo y queso, y es la <strong>capirotada</strong>. Las dos aparecen en la misma época del año.'),
('h','Un mismo dulce con cinco nombres'),('p','Leche, azúcar y mucha paciencia al fuego. Un argentino o un uruguayo te dirá dulce de leche. Un colombiano, arequipe. En Chile se queda en manjar, y en Perú le agregan el color: manjar blanco. En México existe la cajeta, que se hace con leche de cabra.'),
('h','Sigue el juego en la mesa'),('p','Que cada uno elija una palabra de la lista y diga quién se la preparaba. Suele salir una historia familiar por postre.')],
rel='Antes del postre viene el plato: lo tienes en la sopa de letras de comidas y, si prefieres algo con salsa, en la sopa de letras de tacos y antojitos. Las ollas, los batidores y todo lo que hace falta para cocinar están en la sopa de letras de cocina.',
fr='El azúcar también se estudia, por ejemplo así:',tests=['preguntas-de-quimica-sobre-la-vida-cotidiana','preguntas-de-quimica-sobre-los-cristales','preguntas-de-fisica-sobre-el-calor','paises-y-capitales-de-america-latina'],
faq=[('¿Torta, pastel o bizcocho?','Depende del país. En México, una torta es un sándwich, y lo del cumpleaños es un pastel. En Argentina o Colombia es torta, y en Puerto Rico, bizcocho.'),('¿Qué diferencia hay entre flan y quesillo?','El quesillo venezolano se hace con leche condensada y huevos enteros. Le quedan agujeritos que recuerdan a un queso, y de ahí el nombre.'),('¿Qué son las marquesitas?','Un barquillo crujiente de Yucatán, enrollado y relleno de queso de bola rallado. Se comen en la calle, recién hechas.')])

S['amistad']=dict(titulo='Sopa de letras de valores: la amistad',slug='sopa-de-letras-de-valores-la-amistad',cat=29,fecha='2027-01-01 13:34:00',
seo=('Sopa de letras de la amistad para jugar gratis online','Sopa de letras de la amistad gratis: confidente, abrazo, complicidad y más palabras para jugar con tus amigos, en tres niveles.','sopa de letras amistad, sopa de letras de la amistad'),
exc='Confidente, promesa, reencuentro: dieciséis palabras que hablan de la amistad, para jugar solo o con quien ya sabes.',
json=J('la amistad','amigo, abrazo, risa, juego, secreto, regalo, charla, equipo, fiesta, saludo','compañero, confidente, cariño, apoyo, compartir, escuchar, consejo, recuerdo, complicidad, reencuentro, carta, aventura, promesa, vecino, sonrisa, disculpa','camarada, colega, cuate, parcero, compadre, inseparables, afinidad, incondicional, hermandad, desahogo, cómplice, acompañar, bienvenida, reciprocidad, aliado, compañerismo, anécdota, broma, pandilla, cercanía'),
intro=['Piensa en esa persona a la que llamarías a las tres de la mañana. Esta <strong>sopa de letras de la amistad</strong> está hecha con palabras que hablan de ella, y de ti cuando te llama.','El nivel fácil se puede jugar con un niño al lado. En el difícil aparecen las maneras de decir «amigo» en distintos países. Si lo hacen de a dos, el celular va en el medio.'],
h2='Lo que cada palabra tiene de amistad',lead='Dieciséis, sin frases de tarjeta.',
defs=D('''Compañero: del latín, el que come del mismo pan.
Confidente: sabe algo de ti que nadie más sabe, y ahí se queda.
Cariño: se nota más en los hechos que en los mensajes.
Apoyo: a veces es ayudar con una mudanza.
Compartir: la mitad del sándwich, cuando tú también tenías hambre.
Escuchar: sin mirar el teléfono.
Consejo: vale más si te lo pidieron.
Recuerdo: mejora cada vez que lo cuentan juntos.
Complicidad: reírse los dos y que nadie entienda de qué.
Reencuentro: diez años sin verse y seguir la charla donde quedó.
Carta: tarda más que un mensaje, y se guarda más tiempo.
Aventura: la que salió mal suele ser la mejor.
Promesa: pocas y cumplidas.
Vecino: muchas amistades empezaron por pedir una taza de azúcar.
Sonrisa: lo primero que se ve al abrir la puerta.
Disculpa: la palabra más corta para arreglar una pelea larga.'''),
cuerpo=[('h','Cómo se dice amigo, según dónde estés'),('p','En México es <strong>cuate</strong>, una palabra que viene del náhuatl y también quiere decir gemelo. En Colombia, <strong>parcero</strong>, o «parce» para abreviar. En Venezuela te dirán pana; en Perú, causa. Y en todas partes hay amigos a los que solo se llama por un apodo que nadie recuerda de dónde salió.'),
('h','¿Cuánto tiempo hace falta?'),('p','Un investigador de la Universidad de Kansas lo midió con personas que acababan de mudarse y con estudiantes nuevos. Hicieron falta unas 50 horas juntos para pasar de conocido a amigo ocasional, y más de 200 para una amistad cercana. Las horas de trabajo contaban menos que las de pasar el rato.'),
('h','Pelearse también cuenta'),('p','Una amistad larga casi siempre tiene algún enojo guardado. La diferencia está en lo que viene después: quién llama primero, quién pide perdón, quién hace como si nada. Por eso <strong>disculpa</strong> está en la lista.'),
('h','Una idea para usar la sopa'),('p','Mándale el enlace a alguien con quien no hablas hace tiempo y desafíalo a terminar el nivel difícil antes que tú. Es una excusa tan buena como cualquier otra para escribir.')],
rel='La lista completa, con honestidad y paciencia, está en la sopa de letras de valores. Lo que se siente cuando un amigo llega, o cuando se va, lo reúne la sopa de letras de las emociones. Y para jugar juntos como antes está la sopa de letras de juegos tradicionales.',
fr='Rétense con uno de estos y vean quién gana:',tests=['preguntas-de-matematicas-sobre-la-logica','preguntas-biblicas-sobre-la-familia','banderas-del-mundo','preguntas-de-historia-universal'],
faq=[('¿Cuándo es el Día de la Amistad?','La ONU eligió el 30 de julio. En Argentina se festeja el 20 de julio, y en México y otros países se celebra el 14 de febrero, junto con el amor.'),('¿Un colega es un amigo?','En España, sí: «colega» se usa entre amigos. En casi toda América es un compañero de profesión, que puede ser amigo o no.'),('¿Sirve para una clase?','Sí. Una buena actividad es que cada alumno elija tres palabras de la lista y cuente una vez en que un compañero hizo eso por él.')])

S['videojuegos']=dict(titulo='Sopa de letras de videojuegos: el vocabulario del jugador',slug='sopa-de-letras-de-videojuegos-el-vocabulario-del-jugador',cat=28,fecha='2027-01-01 17:03:00',
seo=('Sopa de letras de videojuegos para jugar gratis online','Sopa de letras de videojuegos gratis: consola, combo, avatar, joystick y más palabras de jugador, explicadas y en tres niveles.','sopa de letras de videojuegos, sopa de letras videojuegos'),
exc='De la consola al combo: dieciséis palabras que usa cualquier jugador, con su explicación para quien no juega.',
json=J('videojuegos','nivel, vidas, mapa, botón, héroe, jefe, llave, monedas, salto, puntos','consola, mando, pantalla, partida, avatar, arcade, píxel, joystick, misión, combo, enemigo, puntaje, plataformas, tutorial, escudo, inventario','multijugador, simulador, estrategia, cooperativo, speedrun, streamer, gamepad, cartucho, emulador, latencia, checkpoint, respawn, mazmorra, roguelike, sandbox, ranking, loot, actualización, gráficos, torneo'),
intro=['«Una partida más y me voy a dormir.» Si alguna vez lo dijiste, ya conoces la mitad de esta <strong>sopa de letras de videojuegos</strong>. Si lo oyes a diario desde la otra habitación, aquí vas a entender por fin de qué hablan.','El nivel fácil lo pasa cualquiera. El medio tiene dieciséis palabras. El difícil es el jefe final, con términos que se dicen en inglés hasta en la sobremesa.'],
h2='Diccionario para quien mira desde el sofá',lead='Las palabras del nivel medio, explicadas a alguien que no juega.',
defs=D('''Consola: la caja que se conecta al televisor. La primera para el hogar salió en 1972.
Mando: lo que se pierde entre los almohadones. En América también es «control».
Pantalla: además del televisor, cada escenario del juego.
Partida: no se puede pausar, según quien la juega en línea.
Avatar: el personaje que te representa. Viene del sánscrito.
Arcade: las máquinas que funcionaban con monedas en bares y salones.
Píxel: cada puntito que forma la imagen.
Joystick: la palanca. El nombre ya se usaba en los aviones.
Misión: lo que te piden hacer antes de seguir.
Combo: varios golpes seguidos sin que el otro pueda contestar.
Enemigo: casi todo lo que se mueve.
Puntaje: la prueba de que ayer jugaste mejor.
Plataformas: juegos de saltar de un lado a otro sin caerse.
Tutorial: la parte que todos se saltan y después lamentan.
Escudo: aguanta un golpe más.
Inventario: la mochila donde caben tres espadas, un caballo y cuarenta manzanas.'''),
cuerpo=[('h','Palabras del nivel difícil, traducidas'),('p','<strong>Respawn</strong> es volver a aparecer después de perder. <strong>Checkpoint</strong> es el punto donde se guarda el avance, y encontrar uno a tiempo da un alivio enorme. El <strong>loot</strong> es el botín que sueltan los enemigos. Un <strong>speedrun</strong> es terminar un juego lo más rápido posible, a veces en minutos.'),('p','Un <strong>sandbox</strong> es un juego abierto, sin un camino obligado, como el arenero de una plaza. Y <strong>roguelike</strong> se dice de los que cambian en cada intento, por un juego de 1980 llamado Rogue.'),
('h','Un tenis de 1958'),('p','Uno de los primeros videojuegos se mostró en un laboratorio de Nueva York, en un día de visitas. Era un partido de tenis visto de costado, en la pantalla redonda de un osciloscopio. Su autor, el físico William Higinbotham, quería que el recorrido fuera menos aburrido. Hubo fila para jugar.'),
('h','¿Por qué se soplaban los cartuchos?'),('p','Cuando un <strong>cartucho</strong> no arrancaba, todos hacían lo mismo: sacarlo, soplar y volver a ponerlo. Lo que solía arreglarlo era lo último, porque al meterlo de nuevo los contactos se acomodaban. La humedad del soplido, con el tiempo, no les hacía ningún bien.')],
rel='Si creciste sin pantallas, o quieres mostrar cómo se jugaba, abre la sopa de letras de juegos tradicionales. Para moverse un poco están la sopa de letras de fútbol y la sopa de letras de atletismo.',
fr='Modo examen activado. Elige tu misión:',tests=['preguntas-de-matematicas-sobre-la-logica','preguntas-de-matematicas-sobre-la-probabilidad','preguntas-de-fisica-sobre-la-electricidad-y-el-magnetismo','preguntas-de-fisica-sobre-la-luz-y-el-sonido'],
faq=[('¿Qué significa píxel?','Es un invento del inglés que junta «picture» y «element»: elemento de imagen.'),('¿Qué es la latencia?','El retraso entre apretar un botón y ver el resultado. Cuando es alta, los jugadores dicen que hay «lag».'),('¿Por qué no hay nombres de juegos famosos?','Porque elegimos palabras que sirven para cualquiera, de los de antes y de los de ahora. Así juega igual quien no tiene consola.')])

S['roma']=dict(titulo='Sopa de letras de historia: el Imperio romano',slug='sopa-de-letras-de-historia-el-imperio-romano',cat=27,fecha='2027-01-02 06:29:00',
seo=('Sopa de letras de historia: el Imperio romano, gratis','Sopa de letras del Imperio romano gratis: gladiador, Coliseo, Nerón, Aníbal y más, con un dato de cada uno y tres niveles.','sopa de letras de historia, sopa de letras del imperio romano'),
exc='Gladiadores, emperadores y calzadas: dieciséis palabras de la antigua Roma y lo que hay de cierto en cada una.',
json=J('el Imperio romano','Roma, César, toga, espada, león, circo, foro, loba, templo, casco','gladiador, emperador, Coliseo, senado, legión, acueducto, Augusto, Nerón, Pompeya, Cartago, Aníbal, centurión, calzada, termas, Rómulo, latín','Constantinopla, Trajano, Adriano, Calígula, Espartaco, Escipión, Vespasiano, basílica, Rubicón, cuadriga, patricio, plebeyo, tribuno, cónsul, denario, vestal, Panteón, lictor, Hispania, Diocleciano'),
intro=['Todos los caminos llevan a Roma, y en esta <strong>sopa de letras de historia</strong> algunos van en diagonal. Hay dieciséis palabras del Imperio romano para encontrar sin que te suelten los leones.','El nivel fácil se resuelve con lo que sabemos por las películas. El difícil pide nombres de emperadores que pocos recuerdan.'],
h2='Roma en dieciséis palabras',lead='Con alguna leyenda corregida por el camino.',
defs=D('''Gladiador: no siempre peleaba a muerte. Entrenarlo costaba mucho dinero.
Emperador: Julio César nunca lo fue. El primero llegó después de él.
Coliseo: se inauguró en el año 80, con cien días de espectáculos.
Senado: la asamblea de los poderosos. Ya existía antes de los emperadores.
Legión: unos cinco mil soldados que también construían caminos y puentes.
Acueducto: llevaba agua a la ciudad solo con la pendiente. El de Segovia sigue en pie.
Augusto: el primer emperador, desde el 27 antes de Cristo.
Nerón: no tocó el violín mientras ardía Roma. Faltaban siglos para que existiera el violín.
Pompeya: quedó enterrada por el Vesubio en el año 79.
Cartago: la gran rival, en el norte de África. Fue destruida en el 146 antes de Cristo.
Aníbal: cruzó los Alpes con elefantes para atacar Italia.
Centurión: pese al nombre, solía mandar a unos ochenta hombres, no a cien.
Calzada: camino de piedra hecho para durar. Algunos tramos todavía se pisan.
Termas: baños públicos con agua fría, tibia y caliente, y mucha conversación.
Rómulo: el fundador según la leyenda, criado por una loba junto a su hermano Remo.
Latín: de ahí salieron el español, el italiano, el francés, el portugués y el rumano.'''),
cuerpo=[('h','Lo que nos quedó de Roma'),('p','Julio y agosto se llaman así por Julio César y por Augusto. La palabra «dinero» viene del <strong>denario</strong>, una moneda de plata. «Cruzar el <strong>Rubicón</strong>» es tomar una decisión sin vuelta atrás, como hizo César en el año 49 antes de Cristo al pasar ese río con sus tropas.'),
('h','Emperadores con apodo y con muro'),('p','<strong>Calígula</strong> quiere decir «botitas». Se lo pusieron los soldados de su padre, porque de niño andaba por el campamento con calzado militar en miniatura. <strong>Trajano</strong> nació en <strong>Hispania</strong>, cerca de la actual Sevilla, y con él el imperio llegó a su mayor tamaño. <strong>Adriano</strong> prefirió ponerle límites: su muro todavía cruza el norte de Inglaterra.'),
('h','El esclavo que asustó a la república'),('p','<strong>Espartaco</strong> escapó de una escuela de gladiadores en el año 73 antes de Cristo. Se le sumaron decenas de miles de esclavos, y durante dos años derrotó a un ejército tras otro. Al final perdió, pero nadie olvidó su nombre.'),
('h','Una caída muy lenta'),('p','En el año 476 fue depuesto el último emperador de Occidente. En Oriente la historia siguió casi mil años más, con capital en <strong>Constantinopla</strong>, la actual Estambul, hasta 1453. Sus habitantes se seguían llamando romanos.')],
rel='Si te gustan las civilizaciones antiguas, cruza el mar hasta la sopa de letras del antiguo Egipto, donde también manda Cleopatra. Para otra guerra y otro continente está la sopa de letras de la independencia de México. Y los lugares que Roma quiso conquistar aparecen en la sopa de letras de países.',
fr='Preguntas para antes de que baje el pulgar del público:',tests=['preguntas-de-historia-universal','preguntas-biblicas-del-libro-de-hechos','paises-de-europa','rios-de-europa','mares-del-mundo'],
faq=[('¿Cuándo empezó y cuándo terminó el Imperio romano?','Empezó en el 27 antes de Cristo, con Augusto. En Occidente terminó en el 476, y en Oriente, en 1453.'),('¿Por qué se llama Coliseo?','Lo más probable es que venga de una estatua gigante de Nerón que había al lado, un coloso. Su nombre original era Anfiteatro Flavio.'),('¿Los romanos usaban toga todos los días?','No. Era una prenda de ceremonia, pesada e incómoda, solo para ciudadanos. Para lo cotidiano llevaban una túnica.')])
