def L(s): return [x.strip() for x in s.split(',')]
def J(t,f,m,d,a=10,b=14,c=16): return {"tema":t,"niveles":{"facil":{"lado":a,"palabras":L(f)},"medio":{"lado":b,"palabras":L(m)},"dificil":{"lado":c,"palabras":L(d)}}}
def D(s): return [tuple(x.strip().split(': ',1)) for x in s.strip().split('\n')]
S={}
S['danza']=dict(titulo='Sopa de letras de arte: la danza',slug='sopa-de-letras-de-arte-la-danza',cat=33,fecha='2027-01-16 10:15:00',
seo=('Sopa de letras de danza y bailes para jugar gratis','Sopa de letras de danza gratis: flamenco, bachata, cueca, pirueta y más, con el origen de cada baile y tres niveles.','sopa de letras de danza, sopa de letras de arte, sopa de letras de bailes'),
exc='Del tutú al zapateado: dieciséis palabras de la danza, de dónde viene cada baile y cuáles protege la Unesco.',
json=J('la danza','baile, tango, salsa, ballet, vals, polca, mambo, ritmo, paso, rumba','flamenco, bachata, merengue, cumbia, coreografía, bailarina, zapateado, pasodoble, samba, pirueta, zapatillas, tutú, milonga, joropo, danzón, cueca','contemporánea, castañuelas, tarantela, charlestón, jazz, claqué, capoeira, marinera, jarabe tapatío, huayno, contradanza, foxtrot, lambada, bolero, plié, arabesque, relevé, sardana, reguetón, escenario'),
intro=['Hay quien dice que no sabe bailar y sin embargo mueve el pie debajo de la mesa. Para esa persona es esta <strong>sopa de letras de arte</strong>: aquí se practica sentado y nadie mira.','El calentamiento son diez ritmos conocidos. La clase tiene dieciséis pasos, prendas y bailes de medio mundo. La función de gala incluye francés, que es el idioma del ballet.'],
h2='El programa de la noche',lead='Cada palabra con su país o con su dificultad.',
defs=D('''Flamenco: Andalucía. Cante, toque y baile, con mucho peso de la cultura gitana.
Bachata: República Dominicana. Nació en los barrios humildes y durante años las emisoras la despreciaron.
Merengue: la otra gran dominicana, y la que no deja sentarse a nadie.
Cumbia: del Caribe colombiano. Luego cada país se hizo la suya.
Coreografía: el dibujo de los pasos antes de que existan.
Bailarina: sonríe mientras le duelen los pies.
Zapateado: percusión con los tacones. El piso es el instrumento.
Pasodoble: marcha española que terminó en las bodas.
Samba: Río de Janeiro, aunque con raíces en Bahía.
Pirueta: vuelta completa sobre un pie. El truco está en fijar la mirada en un punto.
Zapatillas: las de punta llevan un refuerzo duro. A una profesional pueden durarle una sola función.
Tutú: la falda de tul. El corto permite ver el trabajo de las piernas.
Milonga: un ritmo, y también el lugar adonde se va a bailar tango.
Joropo: de los llanos de Venezuela y Colombia, con arpa, cuatro y maracas.
Danzón: cubano de nacimiento y veracruzano de adopción.
Cueca: el baile nacional de Chile. Se hace con pañuelo.'''),
cuerpo=[('h','Bailes con diploma'),('p','La Unesco tiene una lista de tradiciones vivas de la humanidad, y varias se bailan. Entró el <strong>tango</strong> en 2009, presentado en conjunto por Argentina y Uruguay. Siguieron el flamenco en 2010, el merengue en 2016 y la bachata en 2019. Los más recientes son el son cubano y el joropo venezolano, incorporados en diciembre de 2025.'),
('h','El vals fue un escándalo'),('p','Hoy lo bailan las quinceañeras con su abuelo. Hacia 1800, en cambio, muchos lo consideraban una indecencia, porque las parejas giraban abrazadas en lugar de tomarse apenas de la mano. Con el tango ocurrió algo parecido un siglo después. Parece que todo baile elegante empieza siendo una mala idea.'),
('h','Francés para bailarines'),('p','<strong>Plié</strong> es doblar las rodillas. <strong>Relevé</strong>, subir a media punta. <strong>Arabesque</strong>, sostenerse en una pierna con la otra estirada hacia atrás. Una clase en Lima, en Tokio o en Houston usa las mismas palabras, así que el alumno que viaja nunca se pierde.'),
('h','Una lista de reproducción'),('p','Por cada baile que encuentres, pon una canción y levántate treinta segundos. Al terminar el nivel medio habrás hecho ocho minutos de ejercicio sin darte cuenta.')],
rel='Quien baila necesita quien toque: ahí está la sopa de letras de instrumentos musicales. El telón y los camerinos se comparten con la sopa de letras de teatro. Y para mirar a las bailarinas de Degas desde un museo, la sopa de letras de la pintura.',
fr='Baja el volumen, que viene la ronda de preguntas:',tests=['preguntas-de-fisica-sobre-el-movimiento','preguntas-de-anatomia-sobre-los-huesos','paises-de-america-central-y-el-caribe','preguntas-de-fisica-sobre-la-luz-y-el-sonido'],
faq=[('¿Cuándo es el Día Internacional de la Danza?','El 29 de abril. Recuerda el nacimiento de Jean-Georges Noverre, un maestro francés del siglo XVIII que cambió el ballet.'),('¿Cuántas posiciones básicas tiene el ballet?','Cinco para los pies. Todos los pasos empiezan o terminan en alguna de ellas.'),('¿Cuál es el baile nacional de México?','El más conocido es el jarabe tapatío, de Jalisco. Está escondido en el nivel difícil.')])

S['mesa']=dict(titulo='Sopa de letras de juegos tradicionales: los de mesa',slug='sopa-de-letras-de-juegos-tradicionales-los-de-mesa',cat=28,fecha='2027-01-16 13:43:00',
seo=('Sopa de letras de juegos de mesa para jugar gratis','Sopa de letras de juegos de mesa gratis: parchís, backgammon, enroque, mahjong y más, con reglas, historia y tres niveles.','sopa de letras de juegos tradicionales, sopa de letras de juegos de mesa'),
exc='Dieciséis palabras de tablero, cartas y dados, y la partida de ajedrez que duró más de veinte horas.',
json=J('los juegos de mesa','ajedrez, damas, dominó, cartas, dados, ficha, tablero, peón, reina, bingo','parchís, backgammon, baraja, mahjong, solitario, lotería, perinola, alfil, caballo, torre, enroque, casilla, cubilete, ludo, póker, molino','serpientes, escaleras, jaque mate, comodín, turno, estrategia, apertura, ahogado, senet, canasta, brisca, truco, chinchón, ventaja, revancha, trampa, damas chinas, gambito, reloj de arena, mancala'),
intro=['Llueve, se cortó la luz y en el armario hay una caja a la que le faltan dos fichas. De tardes así salió esta <strong>sopa de letras de juegos tradicionales</strong>, dedicada a los que se juegan sentados y terminan en discusión.','El fácil cabe en cualquier cajón. El medio suma piezas de ajedrez y juegos venidos de lejos. En el difícil hay vocabulario de quien pide la revancha antes de guardar.'],
h2='Se reparten las palabras',lead='Una por turno, y sin mirar las del vecino.',
defs=D('''Parchís: viene del pachisi de la India. Comerse una ficha ajena vale veinte y da mucha satisfacción.
Backgammon: quince fichas por jugador y veinticuatro triángulos. Mitad suerte, mitad cálculo.
Baraja: la española no tiene reina. Va de la sota al caballo y del caballo al rey.
Mahjong: el original es chino y para cuatro. El de emparejar fichas en la computadora es otra cosa.
Solitario: nadie sabe si hiciste trampa. Tú sí.
Lotería: gana quien llena primero la tabla y grita más fuerte.
Perinola: «toma todo» es la cara que siempre le sale a otro.
Alfil: avanza en diagonal y nunca cambia de color.
Caballo: salta por encima de los demás, y su camino tiene forma de L.
Torre: va en línea recta. Al principio está encerrada en la esquina, y al final manda.
Enroque: la única jugada en la que mueves dos piezas propias a la vez.
Casilla: sesenta y cuatro en el ajedrez.
Cubilete: el vaso para agitar los dados. Hace más ruido del necesario, y de eso se trata.
Ludo: el primo inglés del parchís.
Póker: cinco cartas y una cara que no diga nada.
Molino: tres en línea para quitarle una pieza al rival. Ya se jugaba en tiempos de Roma.'''),
cuerpo=[('h','La partida que no terminaba'),('p','Belgrado, 1989. Ivan Nikolić y Goran Arsović se sentaron a jugar al ajedrez y se levantaron unas veinte horas y 269 jugadas después. Resultado: empate. Sigue siendo la partida de torneo con más movimientos que se recuerda.'),
('h','Las damas chinas no son chinas'),('p','Tampoco son damas. El tablero en forma de estrella nació en Alemania a finales del siglo XIX, y el nombre oriental se lo pusieron en Estados Unidos, décadas más tarde, para vender más cajas. Funcionó.'),
('h','Dos secretos de los dados y el dominó'),('p','En un dado bien hecho, las caras opuestas siempre suman siete. En el dominó hay 28 fichas, y todos sus puntos juntos dan 168. Quien lleva la cuenta de lo que ya salió sabe bastante de lo que falta por salir.'),
('h','Reglas de la casa'),('p','Antes de empezar, pónganlas por escrito: si se puede pedir ayuda, si el <strong>turno</strong> tiene límite de tiempo, quién lava los platos. Un <strong>reloj de arena</strong> evita más peleas que cualquier árbitro.')],
rel='Los que piden patio, trompo y rodillas raspadas están en la sopa de letras de juegos tradicionales. Los de botones y pantalla, en la sopa de letras de videojuegos. Y si te gusta contar puntos, hay cifras de sobra en la sopa de letras de matemáticas.',
fr='Te toca a ti. Elige una carta:',tests=['preguntas-de-matematicas-sobre-la-probabilidad','preguntas-de-matematicas-sobre-la-logica','preguntas-de-matematicas','preguntas-capciosas-de-la-biblia'],
faq=[('¿Qué significa jaque mate?','Viene del persa, y suele traducirse como «el rey está indefenso». En el ajedrez, la partida acaba ahí: al rey no se lo captura.'),('¿Qué es quedar ahogado?','No estar en jaque y no tener ninguna jugada legal. Es empate, y a veces la salvación del que iba perdiendo.'),('¿Cuántas cartas tiene la baraja española?','Cuarenta en la versión corta y cuarenta y ocho en la completa, sin contar los comodines.')])

S['tradicionales']=dict(titulo='Sopa de letras de oficios: los tradicionales',slug='sopa-de-letras-de-oficios-los-tradicionales',cat=29,fecha='2027-01-16 17:21:00',
seo=('Sopa de letras de oficios tradicionales y antiguos','Sopa de letras de oficios tradicionales gratis: afilador, sereno, alfarero, boticario y más, con lo que hacía cada uno y tres niveles.','sopa de letras de oficios, sopa de letras de oficios y profesiones, sopa de letras oficios antiguos'),
exc='El sereno, el afilador, el deshollinador: dieciséis oficios de antes, qué hacían y cuáles siguen vivos.',
json=J('los oficios tradicionales','sastre, herrero, zapatero, pastor, barbero, lechero, minero, cartero, panadero, tejedor','alfarero, relojero, sombrerero, talabartero, afilador, costurera, sereno, organillero, carbonero, aguador, platero, boticario, tipógrafo, campanero, deshollinador, orfebre','encuadernador, lutier, cestero, curtidor, hojalatero, ebanista, vidriero, tonelero, cerero, hilandera, pregonero, farolero, arriero, telegrafista, mecanógrafa, calderero, bordadora, cantero, yunque, aprendiz'),
intro=['Antes de que existieran los tutoriales había un señor en la esquina que sabía hacerlo. Esta <strong>sopa de letras de oficios</strong> recorre su calle: la del yunque, la del horno y la del que pasaba silbando para afilar cuchillos.','Los diez del fácil todavía abren por la mañana. En el medio, algunos cerraron y otros resisten. En el difícil están los que tu bisabuelo saludaba por su nombre.'],
h2='Qué hacía cada uno',lead='Si alguno sigue trabajando en tu barrio, llévale algo.',
defs=D('''Alfarero: barro, torno y manos mojadas. Es de los trabajos más antiguos que hay.
Relojero: lupa en un ojo y ninguna prisa, curiosamente.
Sombrerero: indispensable cuando salir con la cabeza descubierta era de mala educación.
Talabartero: hace sillas de montar, cinturones y todo lo que sea de cuero grueso.
Afilador: llegaba en bicicleta, y se anunciaba con una flauta que subía y bajaba.
Costurera: subía el ruedo, soltaba la cintura y guardaba secretos.
Sereno: cuidaba la calle de noche, cantaba la hora y el clima, y abría el portal al que olvidó las llaves.
Organillero: una manivela, cinco o seis melodías y una gorra para las monedas.
Carbonero: traía el calor en sacos y se iba más negro de lo que vino.
Aguador: vendía agua por cántaros cuando no había cañerías.
Platero: trabaja la plata. También era el burro de Juan Ramón Jiménez.
Boticario: preparaba los remedios a mano. El abuelo del farmacéutico.
Tipógrafo: armaba cada página letra por letra, y al revés.
Campanero: sus toques avisaban de bodas, incendios y muertos.
Deshollinador: limpiaba chimeneas. En Alemania aún se cree que da suerte cruzarse con uno.
Orfebre: oro, paciencia y una mesa donde no se barre sin revisar primero.'''),
cuerpo=[('h','El oficio está en el apellido'),('p','Mucha gente lleva en el documento el trabajo de un antepasado. Herrero, Zapatero, Pastor, Sastre, Molinero y Cantero no necesitan explicación. En inglés pasa lo mismo: Smith es herrero, Taylor es sastre y Baker es panadero. Pregunta en tu próxima reunión cuántos hay.'),
('h','La flauta del afilador'),('p','Muchos de los que recorrían España y América salían de Ourense, en Galicia. Empujaban una rueda de afilar y tocaban el chiflo, un silbato de varios tubos. En algunas ciudades todavía se oye, y hay quien se toca el bolsillo o pide un deseo al escucharlo.'),
('h','Desaparecidos y resucitados'),('p','El <strong>farolero</strong> se quedó sin faroles y la <strong>telegrafista</strong> sin telégrafo. En cambio, el <strong>lutier</strong> sigue haciendo violines y guitarras, y al <strong>encuadernador</strong> y al <strong>cestero</strong> les llegan alumnos jóvenes que se cansaron de lo desechable.'),
('h','Una entrevista pendiente'),('p','Elige a la persona mayor que tengas más cerca y pregúntale cuál fue su primer trabajo, cuánto le pagaban y quién le enseñó. Anota la respuesta. En veinte años valdrá más que el tablero resuelto.')],
rel='Los que levantan paredes tienen su propio equipo en la sopa de letras de la construcción. Los de bata blanca, en la sopa de letras de profesiones de la salud. Y el panorama completo, con los trabajos de ahora, en la sopa de letras de profesiones y oficios.',
fr='Manos a la obra con estos:',tests=['preguntas-de-fisica-sobre-las-maquinas-simples','preguntas-de-quimica-sobre-los-metales','preguntas-de-quimica-sobre-los-cristales','preguntas-de-fisica-sobre-las-unidades-de-medida'],
faq=[('¿Qué hacía un sereno?','Vigilaba las calles por la noche, encendía faroles y anunciaba la hora. En varias ciudades de España trabajaron hasta la década de 1970.'),('¿Qué diferencia hay entre un carpintero y un ebanista?','El carpintero hace puertas, techos y estructuras. El ebanista se dedica a los muebles finos.'),('¿Quién era el arriero?','El que llevaba mercancías a lomo de mula por caminos donde no pasaba una rueda. Lo recuerda el refrán: arrieros somos, y en el camino andamos.')])

S['mitos']=dict(titulo='Sopa de letras de mitos y leyendas: América Latina',slug='sopa-de-letras-de-mitos-y-leyendas-america-latina',cat=34,fecha='2027-01-17 06:38:00',
seo=('Sopa de letras de mitos y leyendas de América Latina','Sopa de letras de mitos y leyendas gratis: Silbón, Caleuche, Ciguapa, chupacabras y más, con su historia, su país y tres niveles.','sopa de letras de mitos y leyendas, sopa de letras mitos y leyendas'),
exc='El Silbón, la Ciguapa, el Caleuche: dieciséis seres de leyenda de América Latina, de qué país son y cómo reconocerlos.',
json=J('mitos y leyendas de América Latina','duende, bruja, sirena, llorona, diablo, alma, fantasma, leyenda, susto, monte','chupacabras, cadejo, nahual, Silbón, Sombrerón, Siguanaba, Pombero, lobizón, Caleuche, Trauco, Curupira, Patasola, Madremonte, Ciguapa, alicanto, Ekeko','Eldorado, Popocatépetl, Iztaccíhuatl, Coquena, Tunda, Luz Mala, Yacuruna, Boitatá, Saci, Chullachaqui, alux, carreta chillona, jinete sin cabeza, Pincoya, Camahueto, Cegua, Bachué, Viracocha, Anahí, Mohán'),
intro=['La abuela baja la voz, alguien apaga la televisión y de pronto todos oyen un ruido en el patio. Así se han contado siempre estas historias. La <strong>sopa de letras de mitos y leyendas</strong> junta dieciséis, y cada una tiene su país y su forma de asustar.','Si juegas de día, empieza por donde quieras. Si juegas de noche, el nivel fácil tiene menos dientes.'],
h2='Cómo reconocer a cada uno',lead='Por si vas de viaje y conviene saber con quién se trata.',
defs=D('''Chupacabras: Puerto Rico. Es el más joven de la lista: se habla de él desde 1995.
Cadejo: Centroamérica. Un perro enorme de ojos encendidos. El blanco te acompaña y el negro te pierde.
Nahual: México y Guatemala. Una persona capaz de volverse animal.
Silbón: los llanos de Venezuela y Colombia. Si su silbido suena cerca, está lejos. Si suena lejos, preocúpate.
Sombrerón: Guatemala. Bajito, con guitarra. Enamora a las muchachas y trenza las crines de los caballos.
Siguanaba: El Salvador y sus vecinos. De espaldas es una belleza. De frente tiene cara de yegua.
Pombero: Paraguay y el nordeste argentino. Conviene dejarle tabaco y no imitar su silbido.
Lobizón: el séptimo hijo varón, en las noches de luna llena.
Caleuche: Chile. Un barco iluminado que navega entre las islas de Chiloé con música a bordo.
Trauco: otro vecino de Chiloé, pequeño, feo y de bosque cerrado.
Curupira: Brasil. Cuida la selva y tiene los pies al revés, para despistar a los cazadores.
Patasola: Colombia. Una sola pierna y muy mal carácter.
Madremonte: también colombiana, cubierta de hojas y musgo. Castiga al que daña el bosque.
Ciguapa: República Dominicana. Pelo larguísimo y pies hacia atrás. Nadie logra seguirle el rastro.
Alicanto: el desierto de Atacama. Un pájaro que come metales y guía al minero honrado.
Ekeko: el altiplano de Bolivia y Perú. Trae abundancia, cargado de todo lo que deseas.'''),
cuerpo=[('h','Un monstruo con fecha de nacimiento'),('p','En agosto de 1995, una vecina de Canóvanas, en Puerto Rico, describió una criatura de ojos rasgados y púas en la espalda. La noticia corrió por todo el continente. Un investigador, Benjamin Radford, notó más tarde que el retrato se parecía muchísimo al monstruo de una película estrenada en la isla ese mismo verano. Los animales que se han analizado desde entonces eran coyotes y perros con sarna.'),
('h','El lobizón y el presidente'),('p','En Argentina, el presidente es padrino de los séptimos hijos varones y de las séptimas hijas mujeres. La costumbre empezó en 1907, a pedido de una familia llegada de Rusia, donde el zar hacía lo mismo, y es ley desde 1974. Mucha gente asegura que el padrinazgo sirve para que el niño no se convierta en <strong>lobizón</strong>.'),
('h','Para qué sirven los monstruos'),('p','Fíjate en cuántos protegen algo. La Madremonte y el Curupira defienden los árboles. El Silbón persigue a los borrachos y a los parranderos. La Llorona aleja a los niños del río cuando oscurece. Más que susto, son consejos con colmillos.'),
('h','La ronda de la linterna'),('p','Cada jugador encuentra un nombre, enciende la linterna bajo la barbilla y tiene un minuto para inventar cómo se lo topó. Gana el relato que haga mirar hacia la puerta.')],
rel='Los monstruos importados, con vampiro y todo, están en la sopa de letras de Halloween. La noche en que los muertos vienen de visita, y bien recibidos, se juega en la sopa de letras de Día de Muertos. Los dioses del otro lado del mar viven en la sopa de letras de la antigua Grecia.',
fr='El mapa de los sustos, ahora con preguntas:',tests=['paises-y-capitales-de-america-latina','volcanes','estados-de-mexico','rios-de-america-del-sur'],
faq=[('¿Qué diferencia hay entre un mito y una leyenda?','El mito explica un origen y suele tener dioses. La leyenda ocurre en un lugar real y se cuenta como si hubiera pasado de verdad.'),('¿Quiénes eran el Popocatépetl y la Iztaccíhuatl?','Un guerrero y una princesa. Ella murió creyendo que él había caído en la batalla, y él se quedó velándola para siempre. Hoy son dos volcanes, uno junto al otro.'),('¿Cuándo se celebra al Ekeko?','En la feria de Alasitas, que empieza el 24 de enero en La Paz. Se compran en miniatura las cosas que uno quiere conseguir durante el año.')])

S['medicinales']=dict(titulo='Sopa de letras de plantas: las medicinales',slug='sopa-de-letras-de-plantas-las-medicinales',cat=25,fecha='2027-01-17 10:07:00',
seo=('Sopa de letras de plantas medicinales para jugar gratis','Sopa de letras de plantas medicinales gratis: manzanilla, boldo, árnica, toronjil y más, con la historia de cada una y tres niveles.','sopa de letras de plantas medicinales, sopa de letras de plantas'),
exc='Manzanilla, boldo, árnica: dieciséis plantas del botiquín de la abuela, de dónde vienen y qué cuidados piden.',
json=J('las plantas medicinales','menta, romero, anís, sábila, ruda, tilo, salvia, hoja, raíz, flor','manzanilla, lavanda, eucalipto, jengibre, valeriana, árnica, caléndula, tomillo, orégano, hierbabuena, boldo, toronjil, cúrcuma, equinácea, cedrón, jamaica','quinina, digital, sauce, herbolario, infusión, cataplasma, jarabe, tintura, botánica, epazote, gordolobo, cola de caballo, diente de león, hipérico, ginseng, pasiflora, malva, ortiga, hamamelis, ungüento'),
intro=['En casi todas las familias hay una olla, un puñado de hojas y alguien que dice «esto te va a caer bien». La <strong>sopa de letras de plantas medicinales</strong> va de esa costumbre, que es más vieja que cualquier farmacia.','Las diez primeras crecen en macetas comunes. Las dieciséis siguientes tienen historia de viaje. Con el último nivel podrías atender una botica del siglo pasado. Es un juego, no una receta: para tratar un malestar, consulta a un profesional.'],
h2='De dónde viene cada planta',lead='Tradición y curiosidades. Las dosis se preguntan en la farmacia.',
defs=D('''Manzanilla: su nombre se debe al olor, que recuerda a una manzana pequeña.
Lavanda: perfumaba la ropa de los romanos. Aún hoy termina en los cajones.
Eucalipto: árbol australiano. Sus hojas alimentan a los koalas y son tóxicas para casi todos los demás.
Jengibre: no es una raíz, sino un tallo que crece bajo tierra.
Valeriana: huele a calcetín guardado. A muchos gatos les encanta.
Árnica: flor amarilla de montaña. Es de uso externo y no debe tragarse.
Caléndula: abre por la mañana y se cierra al caer el sol.
Tomillo: resiste la sequía, las cabras y el horno.
Orégano: el de la pizza es mediterráneo. El mexicano es otra planta, con un aroma parecido.
Hierbabuena: prima de la menta. Si la plantas en el suelo, conquista el jardín.
Boldo: árbol típico del centro de Chile. Se bebe después de un almuerzo exagerado.
Toronjil: también melisa, que en griego significa abeja, porque las atrae.
Cúrcuma: pinta de amarillo el curry, los dedos y la encimera.
Equinácea: una margarita con el centro erizado, de las praderas de Norteamérica.
Cedrón: hoja con aroma a limón, nacida en Sudamérica.
Jamaica: flor de origen africano que México convirtió en agua fresca.'''),
cuerpo=[('h','Del bosque a la pastilla'),('p','Varios medicamentos empezaron siendo plantas. De la corteza del <strong>sauce</strong> salió la pista que llevó a la aspirina. La <strong>quinina</strong>, contra la malaria, venía de un árbol de los Andes tan importante que figura en el escudo del Perú. Y de la <strong>digital</strong>, una flor en forma de dedal, se obtienen remedios para el corazón. La diferencia es que en el laboratorio se mide la cantidad exacta: esa misma flor, comida, puede matar.'),
('h','Natural no significa inofensivo'),('p','El <strong>hipérico</strong>, o hierba de San Juan, es el mejor ejemplo. Según los Institutos Nacionales de Salud de Estados Unidos, puede restar eficacia a las píldoras anticonceptivas y causar efectos dañinos si se combina con ciertos antidepresivos. Por eso conviene contarle al médico qué infusiones y suplementos tomas, sobre todo en el embarazo o con tratamientos largos.'),
('h','La primera regla del recolector'),('p','Si no estás completamente seguro de qué planta es, no la pruebes. Algunas venenosas se parecen mucho a las buenas. En la tienda, en cambio, vienen con etiqueta.'),
('h','Juega con la nariz'),('p','Pon en vasos tres o cuatro hierbas de la cocina, véndale los ojos a alguien y que adivine. El <strong>orégano</strong> y el <strong>tomillo</strong> provocan discusiones muy serias.')],
rel='Las que se cultivan solo por bonitas están en la sopa de letras de flores. Las que terminan en la olla, en la sopa de letras de cocina. Y para saber quién receta y quién cura, pasa por la sopa de letras de profesiones de la salud.',
fr='Una taza caliente y a contestar:',tests=['preguntas-de-biologia-sobre-las-plantas','preguntas-de-quimica-organica','preguntas-de-anatomia','preguntas-de-quimica-sobre-los-acidos-y-las-bases'],
faq=[('¿Qué es una cataplasma?','Una pasta de hierbas u otros ingredientes que se ponía tibia sobre la piel, envuelta en un paño.'),('¿Cuál es la diferencia entre infusión y decocción?','En la infusión se vierte agua caliente sobre la planta y se deja reposar. En la decocción, la planta hierve dentro del agua, como se hace con raíces y cortezas.'),('¿La sábila y el aloe vera son lo mismo?','Sí. Sábila es el nombre más usado en América.')])

S['abraham']=dict(titulo='Sopa de letras de la Biblia: la historia de Abraham',slug='sopa-de-letras-de-la-biblia-la-historia-de-abraham',cat=22,fecha='2027-01-17 13:34:00',
seo=('Sopa de letras de Abraham para jugar gratis online','Sopa de letras de la historia de Abraham gratis: Canaán, Ismael, Mamre, Moriah y más, con su versículo del Génesis y tres niveles.','sopa de letras de abraham, sopa de letras de la biblia'),
exc='De Harán a Moriah: el viaje de Abraham y Sara en dieciséis palabras, con el versículo de Génesis donde está cada una.',
json=J('la historia de Abraham','Sara, Isaac, Agar, tienda, camino, promesa, altar, estrella, arena, hijo','Canaán, Ismael, Harán, Mamre, encinar, Moriah, carnero, Melquisedec, diezmo, Sodoma, pacto, bendición, leña, cuchillo, risa, Rebeca','Abram, Sarai, caldeos, patriarca, Macpela, Damasco, Eliezer, Cetura, Gomorra, Abimelec, Gerar, Beerseba, descendencia, peregrino, camellos, Salem, Neguev, Nacor, hospitalidad, obediencia'),
intro=['A los setenta y cinco años, cuando cualquiera piensa en quedarse quieto, a este hombre le piden que lo deje todo y camine hacia un lugar que no conoce. Esta <strong>sopa de letras de la Biblia</strong> lo acompaña desde ese primer paso.','Diez palabras alcanzan para contar el viaje a un niño. Con dieciséis ya aparecen los momentos difíciles. Las veinte del final son nombres que obligan a abrir el Génesis.'],
h2='Un viaje en dieciséis paradas',lead='Todas las citas son del Génesis, con los números de la Reina-Valera 1960.',
defs=D('''Canaán: la tierra prometida, que recorrió siempre como extranjero (12:5-7).
Ismael: su primer hijo, el de Agar (16:15).
Harán: la ciudad de donde salió con setenta y cinco años (12:4).
Mamre: el lugar donde acampó, cerca de Hebrón (13:18).
Encinar: la sombra bajo la que recibió a tres visitantes, a la hora de más calor (18:1-2).
Moriah: la tierra del viaje más duro (22:2).
Carnero: estaba trabado por los cuernos en un zarzal (22:13).
Melquisedec: rey y sacerdote, que salió a su encuentro con pan y vino (14:18).
Diezmo: la décima parte del botín, que le entregó a ese rey (14:20).
Sodoma: la ciudad por la que regateó, de cincuenta justos hasta diez (18:23-32).
Pacto: el acuerdo que traía un nombre nuevo (17:4-5).
Bendición: la palabra que más se repite en la primera promesa (12:2-3).
Leña: la cargó Isaac cuesta arriba (22:6).
Cuchillo: una voz lo detuvo a tiempo (22:10-12).
Risa: la de Sara cuando oyó que sería madre. El nombre de Isaac viene de ahí (18:12 y 21:3-6).
Rebeca: dio de beber al criado y a los camellos, y terminó casada con Isaac (24:15-20).'''),
cuerpo=[('h','Dos letras y una vida nueva'),('p','Empezó llamándose <strong>Abram</strong>, y ella, <strong>Sarai</strong>. En el capítulo 17, Dios les cambia el nombre a los dos. Abraham queda explicado allí mismo como padre de muchedumbre de gentes. Tenía noventa y nueve años y un solo hijo, así que hacía falta fe hasta para presentarse.'),
('h','El arte de recibir visitas'),('p','La escena de Mamre todavía se usa como modelo de <strong>hospitalidad</strong>. Ve a tres desconocidos, corre a saludarlos, ofrece «un bocado de pan» y luego les sirve ternera, leche, mantequilla y panes recién hechos. Cumplir más de lo que se prometió también es una forma de respeto.'),
('h','Un padre para tres religiones'),('p','Judíos, cristianos y musulmanes lo reconocen como antepasado en la fe. Unos siguen la línea de Isaac y otros la de Ismael. El propio Génesis los junta en una última escena: los dos hermanos enterraron a su padre en la cueva de <strong>Macpela</strong> (25:9).'),
('h','Cuenta las estrellas'),('p','La promesa del capítulo 15 pide salir y mirar el cielo. Hagan lo mismo una noche despejada. Cada uno elige una estrella y le pone el nombre de alguien de la familia al que quiera agradecerle algo.')],
rel='Lo que pasó antes, con lluvia y animales de a dos, está en la sopa de letras del arca de Noé. Lo que pasó con sus descendientes en Egipto, en la sopa de letras de Moisés. Y si quieres los nombres más conocidos de toda la Escritura, empieza por la sopa de letras de la Biblia.',
fr='Descansa en la tienda y piensa estas respuestas:',tests=['preguntas-biblicas-del-libro-de-genesis','preguntas-de-personajes-biblicos','preguntas-biblicas-del-antiguo-testamento','preguntas-biblicas-sobre-la-familia'],
faq=[('¿Cuántos años tenía Abraham cuando nació Isaac?','Cien, según Génesis 21:5. Sara tenía noventa.'),('¿Cuántos años vivió?','Ciento setenta y cinco (Génesis 25:7).'),('¿Quién fue Cetura?','La mujer con la que se casó después de la muerte de Sara. Tuvieron seis hijos (Génesis 25:1-2).')])

S['gatos']=dict(titulo='Sopa de letras de animales: las razas de gatos',slug='sopa-de-letras-de-animales-las-razas-de-gatos',cat=21,fecha='2027-01-17 17:12:00',
seo=('Sopa de letras de razas de gatos para jugar gratis','Sopa de letras de razas de gatos gratis: Maine Coon, ragdoll, esfinge, manx y más, con el origen de cada una y tres niveles.','sopa de letras de gatos, sopa de letras de razas de gatos, sopa de letras de animales'),
exc='Del Maine Coon al esfinge: dieciséis razas de gatos, de dónde salieron y cuáles tienen el nombre equivocado.',
json=J('las razas de gatos','gato, persa, siamés, angora, bigote, cola, garra, ronroneo, maullido, pelaje','Maine Coon, bengalí, esfinge, ragdoll, abisinio, birmano, burmés, ruso azul, balinés, bobtail, manx, somalí, siberiano, cartujo, himalayo, munchkin','Devon Rex, Cornish Rex, savannah, bombay, tonkinés, ocicat, laperm, snowshoe, toyger, singapura, británico, noruego, chantilly, korat, exótico, mau egipcio, nebelung, selkirk, carey, calicó'),
intro=['Abriste el juego, y un gato ya se sentó encima. Es normal. Mientras negocias que se corra, aquí tienes una <strong>sopa de letras de animales</strong> dedicada a él y a sus parientes con árbol genealógico.','La primera tanda de palabras es de gato en general. La segunda trae dieciséis razas. La tercera reúne rizados, manchados y un par de colores que mucha gente toma por razas.'],
h2='Con quién vives, tal vez',lead='El tuyo probablemente sea mestizo, o sea, una edición única.',
defs=D('''Maine Coon: el grandote de Nueva Inglaterra. Hecho para la nieve y con voz de pajarito.
Bengalí: manchas de leopardo, por un antepasado que era un gato salvaje asiático.
Esfinge: sin pelo y siempre buscando calor. Nació en Toronto, no en Egipto.
Ragdoll: «muñeca de trapo». Se afloja entero cuando lo cargas.
Abisinio: pelaje de liebre y energía de cachorro perpetuo.
Birmano: guantes blancos en las cuatro patas.
Burmés: casi todos descienden de Wong Mau, una gata que llegó a San Francisco en 1930.
Ruso azul: gris plateado, ojos verdes y desconfianza cortés con las visitas.
Balinés: un siamés de pelo largo. En Bali no lo conocen.
Bobtail: la cola es un pompón. El japonés aparece en grabados antiguos.
Manx: de la isla de Man, muchas veces sin cola.
Somalí: el abisinio con abrigo y cola de zorro.
Siberiano: tres capas de pelo, por razones evidentes.
Cartujo: francés, gris y callado. Parece que sonríe.
Himalayo: cruza de persa y siamés, con lo más vistoso de los dos.
Munchkin: patas cortísimas. Varias asociaciones no lo aceptan, por su salud.'''),
cuerpo=[('h','El siamés cambia de color con el frío'),('p','Los gatitos nacen casi blancos. Con los días se oscurecen la cara, las orejas, las patas y la cola, que son las partes más frescas del cuerpo. El color depende de una sustancia que solo trabaja a baja temperatura. Por eso, un siamés de clima frío suele ser más oscuro que uno de playa.'),
('h','¿Por qué casi todas las tricolores son hembras?'),('p','El naranja y el negro van en el cromosoma X. Para mostrar los dos a la vez hacen falta dos X, y eso es lo habitual en las hembras. <strong>Calicó</strong> y <strong>carey</strong>, entonces, no son razas, sino combinaciones de color. Un macho así aparece muy de vez en cuando.'),
('h','La abuela de todos los gatos'),('p','Se llamaba Creme Puff, vivía en Austin, Texas, y murió en 2005 con treinta y ocho años. Nadie ha superado ese récord. Lo normal para un gato de casa ronda los quince.'),
('h','Ponle palabras'),('p','Busca en el tablero tres que describan al tuyo. Si no tienes gato, elige las del vecino que se mete por la ventana. Y si es de la calle y te adoptó, invéntale una raza: suena mejor en el veterinario.')],
rel='Los que mueven la cola por otros motivos están en la sopa de letras de perros. El resto de la casa, con pez y canario, en la sopa de letras de animales domésticos. Y los primos que nunca aceptarían un sofá, en la sopa de letras de mamíferos.',
fr='Por curiosidad, que al gato no lo mató:',tests=['preguntas-de-biologia-sobre-genetica','preguntas-de-biologia-sobre-los-animales','preguntas-de-anatomia-sobre-el-corazon','paises-de-asia'],
faq=[('¿Cuántas razas de gatos hay?','Depende de quién las cuente. La Cat Fanciers’ Association reconoce 45 y The International Cat Association pasa de 70.'),('¿Existe un gato que no dé alergia?','Ninguno está libre del todo, porque la alergia la causa una proteína de la saliva y la piel, no el pelo. Hay personas que toleran mejor unos que otros.'),('¿El angora y el persa son lo mismo?','No. Los dos tienen pelo largo, pero el angora es esbelto y viene de Turquía. El persa es robusto y de cara chata.')])
