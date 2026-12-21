def L(s): return [x.strip() for x in s.split(',')]
def J(t,f,m,d,a=10,b=14,c=16): return {"tema":t,"niveles":{"facil":{"lado":a,"palabras":L(f)},"medio":{"lado":b,"palabras":L(m)},"dificil":{"lado":c,"palabras":L(d)}}}
def D(s): return [tuple(x.strip().split(': ',1)) for x in s.strip().split('\n')]
S={}
S['respiratorio']=dict(titulo='Sopa de letras del cuerpo humano: el sistema respiratorio',slug='sopa-de-letras-del-cuerpo-humano-el-sistema-respiratorio',cat=25,fecha='2027-01-04 13:31:00',
seo=('Sopa de letras del sistema respiratorio para jugar gratis','Sopa de letras del sistema respiratorio gratis: tráquea, bronquios, alvéolos y más, con lo que hace cada parte y tres niveles.','sopa de letras del sistema respiratorio, sopa de letras sistema respiratorio'),
exc='De la nariz a los alvéolos: dieciséis palabras del sistema respiratorio y lo que hace cada una mientras lees.',
json=J('el sistema respiratorio','nariz, aire, pulmón, pecho, boca, hipo, bostezo, suspiro, oxígeno, soplar','tráquea, bronquios, alvéolos, diafragma, laringe, faringe, epiglotis, estornudo, ronquido, inhalar, exhalar, mucosa, pleura, costillas, cuerdas vocales, sangre','bronquiolos, hemoglobina, respiración, ventilación, inspiración, nitrógeno, dióxido, capilares, cilios, tabique, senos nasales, surfactante, neumonía, bronquitis, resfriado, inhalador, estetoscopio, carraspeo, apnea, aliento'),
intro=['Ahora que lo lees, vas a empezar a notar cómo respiras. Perdón. Esta <strong>sopa de letras del sistema respiratorio</strong> sigue el camino de una bocanada, desde que entra por la nariz hasta que llega a la sangre.','En el fácil hay cosas que todos hicimos hoy, como bostezar o soplar la sopa de verdad. El medio trae las piezas por su nombre. El difícil ya parece un examen de enfermería.'],
h2='Por dónde pasa el aire',lead='Dieciséis palabras y un trabajo para cada una.',
defs=D('''Tráquea: el tubo principal. Tócate el cuello por delante: esos anillos duros la mantienen abierta.
Bronquios: la tráquea se parte en dos, uno para cada pulmón. Después se siguen dividiendo como ramas.
Alvéolos: globitos diminutos donde el oxígeno cambia de manos. Tienes unos 480 millones.
Diafragma: el músculo que hace el trabajo pesado. Baja, y el aire entra solo.
Laringe: el órgano de la voz. En muchos hombres sobresale: es la nuez.
Faringe: pasillo compartido, que usan el aire y la comida.
Epiglotis: una tapita que cierra el paso cuando tragas. Si llega tarde, toses.
Estornudo: la nariz echando a un intruso sin previo aviso.
Ronquido: la garganta se afloja al dormir y vibra. El dueño es el único que no lo oye.
Inhalar: meter aire.
Exhalar: sacarlo. Sale más húmedo, más tibio y con menos oxígeno.
Mucosa: el forro mojado de la nariz, que calienta el aire y atrapa el polvo.
Pleura: dos capas finas que envuelven cada pulmón y lo dejan resbalar sin roce.
Costillas: se abren hacia arriba y hacia afuera en cada bocanada.
Cuerdas vocales: dos pliegues que vibran cuando pasa el aire. Sin aire no hay palabra.
Sangre: el autobús que reparte el oxígeno por el resto del cuerpo.'''),
cuerpo=[('h','Veinte mil veces al día'),('p','Más o menos eso respira un adulto, casi siempre sin enterarse. Lo curioso es que también se puede hacer a propósito: contener el aire, soltarlo despacio, cantar una nota larga. Pocas cosas del cuerpo funcionan así, en automático y en manual.'),
('h','El izquierdo es más chico'),('p','El pulmón derecho tiene tres partes, llamadas lóbulos, y el izquierdo, solo dos. Le falta espacio porque comparte su lado del pecho con el corazón. Si se extendieran todos los <strong>alvéolos</strong> en el suelo, cubrirían como media cancha de tenis.'),
('h','Un rollo de papel muy útil'),('p','En 1816, al médico francés René Laennec le dio pudor acercar la oreja a una paciente para oírle el corazón. Enrolló unas hojas, apoyó un extremo sobre ella y escuchó por el otro. Se oía mejor que antes. Así empezó el <strong>estetoscopio</strong>.'),
('h','Del nivel difícil'),('p','Los <strong>cilios</strong> son pelitos microscópicos que barren la suciedad hacia arriba, sin descanso. La <strong>hemoglobina</strong> carga el oxígeno y le da a la sangre su color. Y el <strong>nitrógeno</strong> es casi todo lo que respiras, un 78 %, aunque el cuerpo lo devuelve sin usarlo.')],
rel='Todo ese aire le hace falta a quien corre: compruébalo en la sopa de letras de atletismo. Para seguir la otra ruta, la del bocado, está la sopa de letras del sistema digestivo. Y el mapa completo, de la cabeza a los pies, es la sopa de letras del cuerpo humano.',
fr='Toma aire y contesta:',tests=['preguntas-de-anatomia','preguntas-de-anatomia-sobre-el-corazon','preguntas-de-quimica-sobre-los-gases','preguntas-de-biologia-sobre-el-cuerpo-humano'],
faq=[('¿Por qué se contagia el bostezo?','No está del todo claro. La explicación más repetida es que tiene que ver con la empatía y con imitar a los demás. También se contagia al leer la palabra, así que mucha suerte.'),('¿Cómo se quita el hipo?','Casi siempre se va solo en unos minutos. Contener la respiración o beber agua fría ayuda a algunas personas. Un hipo que pasa de los dos días merece una visita al médico.'),('¿Es mejor respirar por la nariz o por la boca?','Por la nariz, que filtra, humedece y entibia el aire. La boca queda para cuando hace falta más, como al correr o durante un resfriado.')])

S['mundial']=dict(titulo='Sopa de letras de fútbol: el Mundial',slug='sopa-de-letras-de-futbol-el-mundial',cat=28,fecha='2027-01-04 17:08:00',
seo=('Sopa de letras del Mundial de fútbol para jugar gratis','Sopa de letras del Mundial de fútbol gratis: anfitrión, trofeo, repechaje, mascota y los ocho países campeones, en tres niveles.','sopa de letras del mundial, sopa de letras mundial, sopa de letras de futbol'),
exc='Los ocho campeones, el trofeo robado y el récord que cayó en 2026: el Mundial de fútbol en una sopa de letras.',
json=J('el Mundial de fútbol','Uruguay, Brasil, Italia, Alemania, Francia, España, Argentina, Inglaterra, copa, torneo','anfitrión, trofeo, selección, octavos, semifinal, goleada, mascota, himno, camiseta, campeón, sorteo, repechaje, bandera, Maracaná, Azteca, podio','Jules Rimet, Montevideo, Wembley, Maradona, Ronaldo, Mbappé, Klose, Fontaine, vuvuzela, Catar, Sudáfrica, Estocolmo, Naranjito, Telstar, tribuna, subcampeón, fase de grupos, cuartos, convocatoria, relator'),
intro=['Cada cuatro años, gente que nunca mira un partido discute alineaciones con el panadero. Esta <strong>sopa de letras del Mundial</strong> es para los dos: el que se sabe todas las finales y el que solo se acuerda de la mascota.','Los ocho países del nivel fácil son los únicos que han levantado la copa. En el medio están las palabras del torneo. En el difícil, goleadores, sedes y hasta una trompeta de plástico.'],
h2='Lo que hay detrás de cada palabra',lead='Con fechas, para resolver discusiones.',
defs=D('''Anfitrión: el país que pone la casa. En 2026 fueron tres a la vez: Estados Unidos, México y Canadá.
Trofeo: el actual se entrega desde 1974 y lo diseñó el italiano Silvio Gazzaniga.
Selección: los mejores del país, con permiso del club.
Octavos: a partir de ahí, casi nadie duerme la noche anterior.
Semifinal: la de 2014 terminó Alemania 7, Brasil 1, en Brasil.
Goleada: en 1982, Hungría le hizo diez a El Salvador, que descontó con uno y lo gritó como si ganara.
Mascota: la primera fue Willie, un león inglés, en 1966.
Himno: noventa segundos en los que se ve quién se sabe la letra.
Camiseta: se compra antes del debut y se guarda aunque se pierda.
Campeón: Brasil es el que más veces lo fue, cinco.
Sorteo: unas bolitas deciden el humor de un país entero.
Repechaje: la última puerta para entrar. También le dicen repesca.
Bandera: aparece en balcones, autos y mejillas.
Maracaná: el estadio de Río donde se jugó la final de 2014.
Azteca: el primero que recibió partidos de tres Mundiales: 1970, 1986 y 2026.
Podio: en 2026 lo ocuparon España, Argentina e Inglaterra.'''),
cuerpo=[('h','El primero cabía en una ciudad'),('p','En 1930 participaron trece equipos y todos los partidos se jugaron en <strong>Montevideo</strong>. Los europeos llegaron en barco, después de dos semanas de viaje. En la final, uruguayos y argentinos no se pusieron de acuerdo con la pelota. La solución fue usar una en cada tiempo. Ganó Uruguay, 4 a 2.'),
('h','Una copa con mala suerte'),('p','El trofeo anterior llevaba el nombre de <strong>Jules Rimet</strong>, el francés que impulsó el torneo. Brasil se lo quedó para siempre en 1970, al ganar por tercera vez. En 1983 lo robaron de una vitrina en Río de Janeiro y nunca apareció. Se cree que lo fundieron.'),
('h','2026: el año en que cayó el récord'),('p','Fue el primero con 48 selecciones. España venció 1 a 0 a Argentina en el alargue y ganó su segundo título. El francés Kylian <strong>Mbappé</strong> marcó diez goles y llegó a 22 en total, más que nadie en la historia. La marca anterior, 16, era del alemán Miroslav <strong>Klose</strong>. Sigue en pie otra más antigua: los trece de Just <strong>Fontaine</strong> en un solo torneo, el de 1958.'),
('h','Un campeonato en la sala'),('p','Cada jugador saca un país del nivel fácil. Todos abren la misma sopa a la vez, y cada palabra es un gol para su equipo. Los dos con más goles juegan la final en el nivel difícil. El que pierde hace el café.')],
rel='Las palabras de cualquier domingo, con gambeta y vestuario, están en la sopa de letras de fútbol. Para repasar los países que participan sirve la sopa de letras de Europa y sus capitales. Y si prefieres correr sin pelota, la sopa de letras de atletismo.',
fr='Medio tiempo. Mientras tanto, preguntas de banderas y países:',tests=['banderas-del-mundo','paises-y-capitales-de-america-latina','paises-de-europa','preguntas-de-fisica-sobre-el-movimiento'],
faq=[('¿Qué países han ganado el Mundial masculino?','Ocho: Brasil, Alemania, Italia, Argentina, Uruguay, Francia, España e Inglaterra. Son los del nivel fácil.'),('¿Dónde se juega el próximo?','En 2030, en España, Portugal y Marruecos. Para celebrar los cien años del torneo, Uruguay, Argentina y Paraguay reciben un partido inaugural cada uno.'),('¿Quién era Naranjito?','La mascota de España 1982: una naranja con uniforme de futbolista. En su momento recibió críticas, y hoy es una de las más recordadas.')])

S['arca']=dict(titulo='Sopa de letras de la Biblia: el arca de Noé',slug='sopa-de-letras-de-la-biblia-el-arca-de-noe',cat=22,fecha='2027-01-05 06:42:00',
seo=('Sopa de letras de la Biblia: el arca de Noé, gratis','Sopa de letras del arca de Noé gratis: diluvio, gofer, brea, Ararat y más, con el versículo de Génesis de cada palabra y tres niveles.','sopa de letras del arca de noé, sopa de letras arca de noe, sopa de letras de la biblia'),
exc='Gofer, brea, codos y una paloma: el arca de Noé en dieciséis palabras, con el versículo de Génesis de cada una.',
json=J('el arca de Noé','arca, lluvia, agua, paloma, cuervo, animales, arcoíris, olivo, madera, pareja','diluvio, gofer, brea, codos, Ararat, ventana, altar, pacto, familia, Jafet, puerta, aposentos, cuarenta, holocausto, montes, generación','Matusalén, Lamec, Enoc, Génesis, violencia, corrupción, obediente, reptiles, ganado, cataratas, abismo, inundación, descendencia, viña, calafatear, trescientos, siete parejas, señal, bendición, navegar'),
intro=['Imagina explicarles a los vecinos por qué estás haciendo un barco enorme lejos del mar. Esta <strong>sopa de letras de la Biblia</strong> cuenta la historia del arca de Noé con las palabras que usa el Génesis, medidas y materiales incluidos.','El nivel fácil es el de los libros con dibujos. El medio pide recordar los detalles de la obra. En el difícil aparecen el abuelo de Noé y lo que pasó después, cuando ya había bajado el agua.'],
h2='El relato, palabra por palabra',lead='Todas las citas son del Génesis, según se numeran en la Reina-Valera 1960.',
defs=D('''Diluvio: Noé tenía seiscientos años cuando empezó (7:6).
Gofer: la madera del arca. Nadie sabe con certeza qué árbol era (6:14).
Brea: se untaba por dentro y por fuera para que no entrara agua (6:14).
Codos: la medida de entonces, del codo a la punta de los dedos: unos 45 centímetros.
Ararat: la región donde se detuvo. El texto habla de «los montes», no de una sola cumbre (8:4).
Ventana: la abrió para soltar a las aves (8:6).
Altar: lo primero que construyó al bajar (8:20).
Pacto: la promesa de que no habría otro diluvio que destruyera la tierra (9:11).
Familia: eran ocho a bordo: Noé, su esposa, tres hijos y tres nueras (7:13).
Jafet: uno de los tres hijos. Los otros dos eran Sem y Cam (6:10).
Puerta: estaba en un costado. Cuando todos entraron, la cerró Dios (7:16).
Aposentos: los compartimentos, repartidos en tres pisos (6:14-16).
Cuarenta: los días y las noches que duró la lluvia (7:12).
Holocausto: la ofrenda quemada que hizo al salir (8:20).
Montes: quedaron todos cubiertos (7:19).
Generación: a Noé se lo llama justo entre los de la suya (7:1).'''),
cuerpo=[('h','Qué tan grande era'),('p','El largo era de <strong>trescientos</strong> codos. El ancho, de cincuenta, y el alto, de treinta. En medidas de hoy, unos 135 metros por 22 por 13. Es más largo que una cancha de fútbol y alto como un edificio de cuatro pisos. No tenía timón ni velas: no iba a ninguna parte, solo tenía que flotar.'),
('h','No eran siempre dos'),('p','La imagen de las parejitas subiendo por la rampa es verdadera, pero incompleta. De los animales considerados limpios entraron <strong>siete parejas</strong> (7:2). Eso explica que Noé pudiera ofrecer algunos en el altar sin dejar al mundo sin ellos.'),
('h','Las aves mensajeras'),('p','Primero salió un cuervo, que iba y venía. Después, una paloma que no encontró dónde posarse. A los siete días la soltó otra vez, y regresó trayendo una hoja de olivo. La tercera vez se quedó afuera (8:7-12). De ahí viene que la paloma con la ramita sea un símbolo de paz.'),
('h','Más de un año encerrados'),('p','La lluvia duró cuarenta días, pero el agua tardó mucho más en irse. Según las fechas del propio texto (7:11 y 8:14), pasaron adentro un año y unos diez días. Para comentar en familia: ¿quién habría limpiado qué?')],
rel='Lo que ocurrió antes, desde el primer día, está en la sopa de letras de la creación. Si te gustan los personajes de este libro, sigue con la sopa de letras de la Biblia. Y para pasar lista a los pasajeros, la sopa de letras de animales.',
fr='Cuando baje el agua, responde estas:',tests=['preguntas-biblicas-del-libro-de-genesis','preguntas-biblicas-del-antiguo-testamento','preguntas-biblicas-sobre-la-familia','preguntas-capciosas-de-la-biblia'],
faq=[('¿En qué capítulos de la Biblia está?','En Génesis, del capítulo 6 al 9. Jesús también la menciona en Mateo 24:37-39.'),('¿Quién era Matusalén?','El abuelo de Noé. Vivió 969 años, más que nadie en la Biblia (Génesis 5:27). Su nieto llegó a los 950.'),('¿El arca y el arca del pacto son lo mismo?','No. La de Noé era una embarcación. La del pacto era un cofre recubierto de oro donde se guardaban las tablas de la ley. En hebreo, además, se nombran con palabras distintas.')])

S['mar']=dict(titulo='Sopa de letras de animales: los del mar',slug='sopa-de-letras-de-animales-los-del-mar',cat=21,fecha='2027-01-05 10:11:00',
seo=('Sopa de letras de animales del mar para jugar gratis','Sopa de letras de animales del mar gratis: caballito de mar, cachalote, manatí, erizo y más, con un dato de cada uno y tres niveles.','sopa de letras de animales marinos, sopa de letras de animales del mar'),
exc='Uno duerme de pie, otro no tiene cerebro y en otro se embaraza el padre: dieciséis animales del mar por encontrar.',
json=J('los animales del mar','delfín, ballena, pulpo, foca, tiburón, cangrejo, medusa, atún, almeja, orca','caballito de mar, calamar, langosta, erizo, morsa, manatí, anguila, raya, sardina, camarón, coral, esponja, cachalote, nutria, salmón, pez payaso','narval, beluga, marsopa, barracuda, mantarraya, pez espada, pez globo, rape, krill, plancton, anémona, nautilus, percebe, mejillón, ostra, vieira, lamprea, abisal, dugongo, celacanto'),
intro=['Contén la respiración, que bajamos. En esta <strong>sopa de letras de animales del mar</strong> hay mamíferos, peces, bichos con pinzas y dos que casi todo el mundo toma por plantas.','El nivel fácil se ve desde la orilla. En el medio ya hace falta una máscara. El difícil está tan abajo que algunos llevan su propia luz.'],
h2='Secretos de dieciséis vecinos del agua',lead='Uno por animal, para contar en la playa.',
defs=D('''Caballito de mar: el que se embaraza es el macho. Lleva los huevos en una bolsa en el vientre.
Calamar: tiene tres corazones y la sangre azulada.
Langosta: para crecer tiene que salirse de su caparazón y fabricar otro.
Erizo: come con cinco dientes que lleva en la parte de abajo.
Morsa: los colmillos le sirven para subirse al hielo. Con los bigotes busca almejas en el fondo.
Manatí: pariente lejano del elefante. Pasa buena parte del día pastando.
Anguila: las de Europa cruzan el Atlántico para tener a sus crías en el mar de los Sargazos.
Raya: ni un hueso en todo el cuerpo, solo cartílago, como su primo el tiburón.
Sardina: vive en multitud. Miles giran a la vez, y al cazador se le hace difícil elegir una.
Camarón: tiene el corazón muy cerca de la cabeza, debajo del mismo caparazón.
Coral: parece roca o planta, y es una colonia de animales pequeñísimos.
Esponja: animal también. Vive sin cerebro, sin corazón y sin estómago.
Cachalote: duerme siestas cortas en posición vertical, como un poste flotante.
Nutria: la marina rompe las conchas golpeándolas con una piedra sobre la barriga.
Salmón: nace en un río, vive en el mar y vuelve al mismo río para reproducirse.
Pez payaso: todos nacen machos. Cuando falta la hembra del grupo, el más grande ocupa su lugar.'''),
cuerpo=[('h','El pez que volvió de los libros'),('p','Del <strong>celacanto</strong> solo se conocían fósiles. Los científicos creían que había desaparecido con los dinosaurios. En 1938, un barco de pesca sacó uno frente a Sudáfrica, y lo reconoció Marjorie Courtenay-Latimer, encargada del museo local. Fue como encontrarse a un dinosaurio en el mercado.'),
('h','El unicornio existe y nada'),('p','El <strong>narval</strong> vive en el Ártico, y lo que parece un cuerno es un diente que atraviesa el labio y crece en espiral. Puede medir más de dos metros. Durante siglos se vendieron en Europa como cuernos de unicornio, a precios de locura.'),
('h','El gigante come migajas'),('p','La ballena azul es el animal más grande que se conoce, dinosaurios incluidos. Se alimenta casi solo de <strong>krill</strong>, unos crustáceos que caben en un dedo. Abre la boca, traga agua y la cuela. En un día de buena cosecha se come toneladas.'),
('h','Para jugar con niños'),('p','Al encontrar un animal, hay que imitarlo antes de seguir. La medusa y el cangrejo salen solos. Con la esponja se ríe todo el mundo.')],
rel='Los de tierra firme están en la sopa de letras de animales y en la sopa de letras de animales domésticos. Si en vez de bajar prefieres subir, tienes la sopa de letras de aves. Y si te quedas en la arena, la sopa de letras de un día de playa.',
fr='¿Seguimos en el agua? Estos tests no salpican:',tests=['oceanos-del-mundo','mares-del-mundo','preguntas-de-biologia-sobre-los-animales','golfos-y-bahias','preguntas-de-fisica-sobre-la-flotacion'],
faq=[('¿La ballena y el delfín son peces?','No, son mamíferos. Respiran aire, tienen sangre caliente y amamantan a sus crías. Una pista rápida: mueven la cola de arriba abajo, y los peces, de lado a lado.'),('¿La orca es una ballena?','Pertenece a la familia de los delfines, y es la más grande de todos ellos. El apodo de ballena asesina confunde bastante.'),('¿Qué quiere decir abisal?','Que vive en las grandes profundidades, donde no llega la luz. Algunos peces de esa zona, como ciertos rapes, llevan una lucecita propia para atraer a sus presas.')])

S['familia']=dict(titulo='Sopa de letras en inglés: la familia',slug='sopa-de-letras-en-ingles-la-familia',cat=23,fecha='2027-01-05 13:38:00',
seo=('Sopa de letras de la familia en inglés para jugar gratis','Sopa de letras de la familia en inglés gratis: husband, nephew, stepfather y más parientes, con traducción, trucos y tres niveles.','sopa de letras de la familia en inglés, sopa de letras de familia en ingles'),
exc='De husband a mother-in-law: la familia entera en inglés, con traducción y los errores que cometemos todos.',
json=J('la familia en inglés','mother, father, sister, brother, baby, uncle, aunt, cousin, wife, love','husband, daughter, grandmother, grandfather, nephew, niece, parents, children, twins, relatives, grandson, stepfather, newborn, teenager, marriage, wedding','mother-in-law, brother-in-law, godmother, godfather, granddaughter, stepmother, half-brother, sibling, only child, orphan, widow, spouse, bride, groom, ancestor, toddler, adopted, household, great-grandma, surname'),
intro=['En la escuela de los hijos, en el médico y en cualquier formulario te lo van a preguntar: quién es quién en tu casa. Esta <strong>sopa de letras de la familia en inglés</strong> reúne a todos, también a los que solo aparecen en Navidad.','El fácil es la foto de la sala. En el medio llegan los abuelos y los sobrinos. En el difícil está la suegra, que en inglés tiene once letras.'],
h2='Quién es quién, con traducción',lead='Más un aviso donde solemos tropezar.',
defs=D('''Husband: esposo. La «s» suena como un zumbido, parecida a una abeja.
Daughter: hija. Las letras «gh» están de adorno, no se pronuncian.
Grandmother: abuela. En confianza, «grandma».
Grandfather: abuelo. En confianza, «grandpa».
Nephew: sobrino. Ese «ph» suena como una efe.
Niece: sobrina. Se dice «nis», con la i larga.
Parents: los padres, mamá y papá. No son los parientes.
Children: niños, o hijos de cualquier edad. El singular es «child».
Twins: gemelos o mellizos. El inglés usa la misma palabra para los dos.
Relatives: estos sí son los parientes.
Grandson: nieto.
Stepfather: padrastro. «Step-» sirve para toda la familia que llega con un nuevo matrimonio.
Newborn: recién nacido, tal cual: «new» y «born».
Teenager: de los trece a los diecinueve, los números que terminan en «teen».
Marriage: el matrimonio, la vida juntos.
Wedding: la boda, la fiesta de un solo día.'''),
cuerpo=[('h','La trampa de los padres'),('p','Es el error más común. «My parents» son solamente mi mamá y mi papá. Si quieres hablar de tíos, primos y demás, la palabra es «relatives». Otra diferencia: en español decimos «mis hermanos» aunque haya hermanas. En inglés, «my brothers» son solo varones. Para incluir a todos se dice «brothers and sisters», o <strong>siblings</strong>.'),
('h','Parientes por ley'),('p','La familia política se arma con una terminación, «-in-law», que quiere decir algo como «según la ley». Suegra es <strong>mother-in-law</strong>, y cuñado, <strong>brother-in-law</strong>. Si hay varios, el plural va en el primer pedazo: «brothers-in-law».'),
('h','Lo que el inglés no distingue'),('p','«Cousin» vale para primo y para prima. «In-laws», dicho así, son los suegros o toda la familia del cónyuge. En cambio, no hay una palabra corriente para consuegro. Toca explicarlo: «my son’s father-in-law».'),
('h','Practica con una foto'),('p','Busca una de una fiesta familiar y señala a cada persona: «This is my aunt Rosa. She is my mother’s sister». Con diez fotos ya tienes media conversación preparada.')],
rel='Para contar qué hace cada pariente te sirve la sopa de letras de verbos en inglés. Los cumpleaños se dicen con la sopa de letras de los meses y los días en inglés. ¿Y cuántos son en casa? Cuéntalos en la sopa de letras de los números en inglés.',
fr='De vuelta al español, también en familia:',tests=['preguntas-biblicas-sobre-la-familia','estados-de-estados-unidos','preguntas-de-biologia-sobre-genetica','preguntas-de-matematicas-sobre-la-logica'],
faq=[('¿Cómo se dice «hijo único» en inglés?','Only child, y sirve también para «hija única». Está en el nivel difícil.'),('¿Mom o mum?','Las dos son «mamá». En Estados Unidos se escribe «mom», y en Inglaterra, «mum».'),('¿Qué diferencia hay entre baby, toddler y child?','«Baby» es el bebé. «Toddler» es el que empieza a caminar, más o menos de uno a tres años. Después ya es «child», hasta la adolescencia.')])

S['flores']=dict(titulo='Sopa de letras de flores: las de primavera',slug='sopa-de-letras-de-flores-las-de-primavera',cat=26,fecha='2027-01-05 17:21:00',
seo=('Sopa de letras de flores de primavera para jugar gratis','Sopa de letras de flores gratis: narciso, peonía, camelia, hortensia y más, con la historia del nombre de cada una y tres niveles.','sopa de letras de flores, sopa de letras de primavera'),
exc='Narciso, peonía, gardenia: dieciséis flores de primavera y la historia que esconde el nombre de cada una.',
json=J('las flores de primavera','rosa, lirio, clavel, dalia, violeta, ramo, tallo, raíz, maceta, aroma','narciso, jacinto, peonía, azalea, camelia, magnolia, gardenia, geranio, pensamiento, hortensia, lavanda, amapola, fresia, begonia, glicina, alhelí','floristería, crisantemo, gladiolo, anémona, azucena, caléndula, nomeolvides, madreselva, petunia, verbena, zinnia, prímula, buganvilla, rododendro, estambre, pistilo, corola, néctar, bulbo, ramillete'),
intro=['Hay flores que llevan el nombre de un dios, otras el de un médico y una el de un funcionario francés. En esta <strong>sopa de letras de flores</strong> buscas las de primavera, y de paso te enteras de quién las bautizó.','El nivel fácil se regala en cualquier esquina. El medio es un jardín cuidado. El difícil incluye las partes de la flor, para quien quiera mirarla con lupa.'],
h2='De dónde sale cada nombre',lead='O qué tiene de especial, cuando el nombre no cuenta mucho.',
defs=D('''Narciso: por el muchacho del mito griego que se enamoró de su reflejo en el agua.
Jacinto: otro joven griego. Murió por accidente jugando con Apolo, y de su sangre brotó la flor.
Peonía: por Peón, médico de los dioses. Se usaba como remedio.
Azalea: del griego «seco», por el suelo donde se creía que le gustaba crecer.
Camelia: honra a Georg Joseph Kamel, un jesuita que estudió las plantas de Filipinas.
Magnolia: por el botánico francés Pierre Magnol. Hay fósiles de su familia anteriores a las abejas.
Gardenia: no viene de jardín, sino del doctor Alexander Garden.
Geranio: del griego «grulla», porque su fruto parece el pico de esa ave.
Pensamiento: sus manchas recuerdan una cara. En francés se llama igual, «pensée».
Hortensia: en suelo ácido tiende al azul, y en suelo alcalino, al rosado.
Lavanda: se relaciona con «lavar», porque perfumaba el agua del baño y la ropa.
Amapola: sus pétalos duran poquísimo. En un florero, casi nada.
Fresia: por Friedrich Freese, médico alemán.
Begonia: por Michel Bégon, funcionario francés y aficionado a las plantas.
Glicina: trepadora de racimos lila. Puede vivir más que la casa que adorna.
Alhelí: palabra que nos llegó del árabe, igual que azahar y azucena.'''),
cuerpo=[('h','Cuando un bulbo valía una casa'),('p','En la Holanda de 1637, algunos bulbos de tulipán se vendían por sumas absurdas. Había contratos por flores que seguían bajo tierra. Un día de febrero los compradores dejaron de aparecer y los precios se desplomaron. Todavía se pone de ejemplo cuando algo sube demasiado rápido.'),
('h','Anatomía de una flor'),('p','La <strong>corola</strong> es el conjunto de los pétalos, y sirve de cartel luminoso para los insectos. El <strong>estambre</strong> produce el polen. El <strong>pistilo</strong> lo recibe, y de ahí saldrá el fruto. El <strong>néctar</strong> es la propina que se lleva la abeja por el servicio.'),
('h','Que duren más en el florero'),('p','Corta los tallos en diagonal, quita las hojas que queden bajo el agua y cámbiala cada dos días. Aléjalas del sol directo y también del frutero: la fruta madura suelta un gas que las marchita antes.'),
('h','Un ramo de palabras'),('p','Elige a alguien y arma su <strong>ramillete</strong> con cinco flores de la sopa. Explica por qué le tocó cada una. Es más barato que la <strong>floristería</strong>, y lo van a recordar igual.')],
rel='Los bichos que las visitan están en la sopa de letras de los insectos del jardín. El resto de la estación, con lluvias y nidos, va en la sopa de letras de primavera. Y si las flores son para alguien en especial, quizá te sirva la sopa de letras de San Valentín.',
fr='Para saber más de lo que pasa entre las raíces y los pétalos:',tests=['preguntas-de-biologia-sobre-las-plantas','preguntas-de-quimica-sobre-los-acidos-y-las-bases','preguntas-de-matematicas-sobre-el-calendario','preguntas-de-biologia-sobre-la-evolucion'],
faq=[('¿Todas estas flores salen en primavera?','La mayoría florece entonces, y varias siguen en verano. Depende mucho del clima. La dalia, el crisantemo y el gladiolo suelen llegar más tarde.'),('¿Cuáles crecen de un bulbo?','El narciso, el jacinto, el tulipán y la azucena, entre otras. Muchas se plantan en otoño para verlas en primavera.'),('¿Son peligrosas para las mascotas?','Algunas sí. Los lirios y las azucenas son muy tóxicos para los gatos, y también conviene alejarlos de los narcisos y las azaleas. Si un animal mordió una, hay que llamar al veterinario cuanto antes.')])
