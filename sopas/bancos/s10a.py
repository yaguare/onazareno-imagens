def L(s): return [x.strip() for x in s.split(',')]
def J(t,f,m,d,a=10,b=14,c=16): return {"tema":t,"niveles":{"facil":{"lado":a,"palabras":L(f)},"medio":{"lado":b,"palabras":L(m)},"dificil":{"lado":c,"palabras":L(d)}}}
def D(s): return [tuple(x.strip().split(': ',1)) for x in s.strip().split('\n')]
S={}
S['aire']=dict(titulo='Sopa de letras del medio ambiente: la pureza del aire',slug='sopa-de-letras-del-medio-ambiente-la-pureza-del-aire',cat=25,fecha='2027-01-20 06:38:00',
seo=('Sopa de letras del aire puro para jugar gratis online','Sopa de letras de la pureza del aire gratis: ozono, hollín, polen, filtro y más, con una explicación corta de cada palabra y tres niveles.','sopa de letras del medio ambiente, sopa de letras sobre el medio ambiente, sopa de letras del aire'),
exc='Ozono, hollín, polen: dieciséis palabras sobre lo que respiramos, y cinco gestos que limpian el aire de tu casa.',
json=J('la pureza del aire','aire, viento, humo, árbol, polvo, cielo, bosque, smog, hojas, auto','oxígeno, ozono, partículas, hollín, emisiones, chimenea, filtro, mascarilla, bicicleta, ceniza, incendio, polen, asma, escape, combustible, ventilación','contaminación, atmósfera, monóxido, carbono, metano, azufre, catalizador, eólica, inversión térmica, estratosfera, lluvia ácida, liquen, purificador, radón, diésel, nitrógeno, inhalador, sensor, transporte, humedad'),
intro=['No se ve, no se paga y nadie le da las gracias. Solo nos acordamos de él cuando huele mal o cuando desaparece la montaña del fondo. Esta <strong>sopa de letras del medio ambiente</strong> está dedicada al aire, limpio y del otro.','Las primeras diez palabras se encuentran con abrir la ventana. Las dieciséis siguientes cuentan qué lo ensucia y qué lo protege. El último nivel ya suena a informe del clima.'],
h2='Lo que flota a tu alrededor',lead='Unas ayudan, otras estorban y alguna hace las dos cosas.',
defs=D('''Oxígeno: solo 21 de cada 100 partes del aire. Con eso nos alcanza.
Ozono: arriba nos cubre de los rayos ultravioleta. A la altura de la calle irrita los pulmones.
Partículas: las más finas miden treinta veces menos que el grosor de un cabello y llegan hasta la sangre.
Hollín: el polvo negro que deja una combustión mal hecha.
Emisiones: todo lo que sale hacia la atmósfera por un tubo, una vaca o un volcán.
Chimenea: muy bonita en las postales. En un barrio entero encendido, no tanto.
Filtro: el del aire acondicionado también se limpia. Hace cuánto no lo miras es otra pregunta.
Mascarilla: para el humo sirven las de tipo N95 o FFP2, bien ajustadas. Un pañuelo no detiene lo más fino.
Bicicleta: cero gases, salvo el resoplido en la subida.
Ceniza: la de un volcán puede cancelar vuelos en otro continente.
Incendio: el humo de un bosque viaja miles de kilómetros.
Polen: natural, amarillo y responsable de medio pañuelo en primavera.
Asma: los bronquios se estrechan y cuesta sacar el aire. El humo la empeora.
Escape: por ahí respira el motor, y nosotros detrás.
Combustible: cuanto menos se quema, mejor se ve el cielo.
Ventilación: abrir diez minutos renueva el aire de una habitación.'''),
cuerpo=[('h','Cinco días sin ver los pies'),('p','En diciembre de 1952, Londres quedó atrapada bajo una niebla amarillenta. No era niebla corriente: el humo del carbón se acumuló bajo una tapa de aire cálido, lo que se llama <strong>inversión térmica</strong>. Los conductores de autobús avanzaban con alguien caminando delante, y murieron miles de personas. Cuatro años más tarde, el país aprobó su ley de aire limpio.'),
('h','Buenas noticias que casi nadie cuenta'),('p','La gasolina con plomo dejó de venderse para autos en todo el mundo en 2021, cuando Argelia agotó la última. Y la capa de ozono se está recuperando gracias a un acuerdo firmado en Montreal en 1987. Cuando los países se ponen de acuerdo, el cielo lo nota.'),
('h','El inspector que vive en los troncos'),('p','El <strong>liquen</strong> es esa costra gris, verde o naranja que crece sobre la corteza. No tiene raíces y toma casi todo del aire, así que muchas especies desaparecen donde hay contaminación. Si en tu parque abundan los líquenes con forma de barba o de arbustito, respira hondo.'),
('h','Para mejorar el aire de casa'),('p','Enciende la campana al cocinar, no fumes adentro y ventila cuando haya menos tráfico. Seca bien los rincones con <strong>humedad</strong>. Y si calientas con gas o leña, instala un detector de <strong>monóxido</strong> de carbono: ese gas no huele, y puede matar.')],
rel='El otro gran bien común se juega en la sopa de letras del cuidado del agua. Lo que evitamos quemar está en la sopa de letras del reciclaje. Y el camino que hace el aire una vez dentro lo recorre la sopa de letras del sistema respiratorio.',
fr='Abre la ventana y contesta con calma:',tests=['preguntas-de-quimica-sobre-los-gases','preguntas-de-fisica-sobre-las-energias-renovables','preguntas-de-quimica-sobre-el-fuego','preguntas-de-biologia-sobre-las-plantas'],
faq=[('¿Cuánta gente respira aire contaminado?','Casi toda. La Organización Mundial de la Salud calcula que el 99 % de la población vive en lugares que no cumplen sus valores recomendados.'),('¿Los árboles limpian el aire de la ciudad?','Ayudan: retienen polvo en las hojas y dan sombra. Pero no compensan el tráfico. Lo que más funciona es ensuciar menos.'),('¿Cuándo es el día del aire limpio?','El 7 de septiembre. Las Naciones Unidas lo celebran desde 2020.')])

S['daniel']=dict(titulo='Sopa de letras de la Biblia: el libro de Daniel',slug='sopa-de-letras-de-la-biblia-el-libro-de-daniel',cat=22,fecha='2027-01-20 10:07:00',
seo=('Sopa de letras del libro de Daniel para jugar gratis','Sopa de letras del libro de Daniel gratis: Nabucodonosor, el foso, el horno y la pared, con el versículo de cada palabra y tres niveles.','sopa de letras de la biblia, sopa de letras del libro de daniel, sopa de letras biblicas'),
exc='Un foso, un horno y una mano que escribe en la pared: el libro de Daniel en dieciséis palabras, con su capítulo.',
json=J('el libro de Daniel','Daniel, foso, leones, ángel, sueño, horno, fuego, oración, trono, ayuno','Nabucodonosor, Babilonia, Beltsasar, legumbres, Ananías, estatua, Sadrac, Mesac, Belsasar, pared, Darío, ventanas, Gabriel, púrpura, balanza, bestias','Abed nego, Misael, Azarías, Aspenaz, Melsar, Arioc, Joacim, caldeos, astrólogos, Uparsin, sátrapas, edicto, Susa, Ulai, Hidekel, macho cabrío, setenta semanas, Miguel, anciano, barro cocido'),
intro=['A un muchacho lo arrancan de su ciudad, le cambian el nombre y le ofrecen la mejor mesa del palacio. Dice que no a la comida, con mucha educación. Ahí empieza esta <strong>sopa de letras de la Biblia</strong>, que termina con visiones que todavía se discuten.','Con la primera grilla repasas la historia que se cuenta a los niños. La segunda recorre los doce capítulos. La tercera es para quien distingue a Aspenaz de Arioc sin abrir el libro.'],
h2='Capítulo por capítulo',lead='Todo sale del libro de Daniel, y los números son los de la Reina-Valera 1960.',
defs=D('''Nabucodonosor: el rey que sitió Jerusalén y soñaba demasiado (1:1 y 2:1).
Babilonia: la ciudad del destierro. Él presumía de haberla edificado (4:30).
Beltsasar: el nombre nuevo que le pusieron a Daniel (1:7).
Legumbres: diez días de prueba a base de esto y agua (1:12).
Ananías: uno de los tres amigos, antes del cambio de nombre (1:6).
Estatua: cabeza de oro y pies de hierro mezclado con barro (2:31-33).
Sadrac: así llamaron a Ananías en la corte (1:7).
Mesac: así llamaron a Misael. Los dos entraron al horno sin arrodillarse (3:16-18).
Belsasar: el del banquete con las copas robadas del templo (5:1-3).
Pared: donde escribió una mano sin cuerpo (5:5).
Darío: firmó una ley sin pensarla y pasó la noche sin dormir (6:9 y 6:18).
Ventanas: abiertas hacia Jerusalén, tres veces al día (6:10).
Gabriel: el que explica la visión (8:16).
Púrpura: el color del premio por leer el mensaje (5:7).
Balanza: en ella pesaron al rey, y le faltó peso (5:27).
Bestias: cuatro, y salían del mar (7:3).'''),
cuerpo=[('h','La frase que se escapó del libro'),('p','Cuando alguien dice que «la escritura está en la pared», quiere decir que el final se veía venir. Sale del capítulo 5. Las palabras eran MENE, MENE, TEKEL, <strong>UPARSIN</strong>, y Daniel las tradujo así: contado, pesado y dividido. Esa misma noche mataron al rey.'),
('h','El cuarto del horno'),('p','Calentaron el horno siete veces más de lo acostumbrado y echaron a tres hombres. El rey miró y contó cuatro, paseando entre las llamas. Salieron sin un cabello quemado, y el texto añade un detalle de testigo: ni siquiera olían a fuego (3:27).'),
('h','¿Era joven en el foso?'),('p','En los dibujos aparece un adolescente entre los <strong>leones</strong>. Las cuentas dicen otra cosa. Llegó a Babilonia de muchacho y ya habían pasado varios reyes, así que tendría unos ochenta años. Llevaba toda la vida rezando a la misma hora, y no iba a cambiar por un <strong>edicto</strong>.'),
('h','Un libro en dos lenguas'),('p','Empieza en hebreo, pasa al arameo a mitad del capítulo 2 y vuelve al hebreo en el 8. Lean en familia un capítulo por noche: en menos de dos semanas lo terminan, y las historias de la primera mitad se cuentan solas.')],
rel='Los reyes que perdieron la ciudad antes del destierro están en la sopa de letras del libro de Reyes. Otro que recibió órdenes difíciles aparece en la sopa de letras de Abraham. Y para las noches sin dormir, como la de Darío, sirve la sopa de letras del Salmo 23.',
fr='Ayuno de pantalla, no de preguntas:',tests=['preguntas-biblicas-del-antiguo-testamento','preguntas-de-personajes-biblicos','preguntas-biblicas-para-jovenes','preguntas-biblicas-del-apocalipsis'],
faq=[('¿Quién metió a Daniel en el foso?','Darío, obligado por una ley que él mismo había firmado. Los que la tramaron fueron los otros gobernadores y sátrapas.'),('¿Cuántos capítulos tiene el libro?','Doce en las Biblias protestantes. Las católicas suman dos, con la historia de Susana y la de Bel y el dragón.'),('¿Cómo se llamaban los tres amigos?','Ananías, Misael y Azarías. En Babilonia les pusieron Sadrac, Mesac y Abed-nego.')])

S['sabana']=dict(titulo='Sopa de letras de animales: los de la sabana africana',slug='sopa-de-letras-de-animales-los-de-la-sabana-africana',cat=21,fecha='2027-01-20 13:34:00',
seo=('Sopa de letras de animales de la sabana, gratis','Sopa de letras de animales de la sabana africana gratis: guepardo, licaón, facóquero, serval y más, con un dato de cada uno y tres niveles.','sopa de letras de animales, sopa de letras de animales de la sabana, sopa de letras de animales de africa'),
exc='Guepardos que maúllan, perros que votan estornudando: dieciséis animales de la sabana y sus mejores rarezas.',
json=J('los animales de la sabana','león, cebra, jirafa, elefante, hiena, gacela, búfalo, mono, buitre, chita','guepardo, rinoceronte, hipopótamo, avestruz, babuino, facóquero, chacal, suricata, impala, serval, leopardo, mangosta, marabú, licaón, termitas, jineta','Serengueti, Masái Mara, Kilimanjaro, Kalahari, migración, manada, herbívoro, carroñero, arbusto, charca, camuflaje, sequía, secretario, caracal, kudú, damán, picabueyes, pangolín, melena, órice'),
intro=['Seis de la mañana, pasto alto y un silencio que no dura. En esta <strong>sopa de letras de animales</strong> vas de safari sin vacunas ni madrugón, y la cámara se queda en casa.','El recorrido corto pasa por los famosos. El de media jornada obliga a mirar entre los arbustos. El completo incluye parques, paisajes y al damán, que parece un conejillo de Indias y es pariente del elefante.'],
h2='Cuaderno del guía',lead='Lo que conviene saber antes de bajar el vidrio.',
defs=D('''Guepardo: roza los 100 kilómetros por hora, y se cansa enseguida. No ruge: maúlla y ronronea.
Rinoceronte: ve muy mal y huele de maravilla. El cuerno no tiene hueso: es material de pelo y uñas, muy apretado.
Hipopótamo: suda un líquido rojizo que le sirve de protector solar. Con el mal genio no hay crema que valga.
Avestruz: no esconde la cabeza. Se agacha para dar vuelta a los huevos en el nido.
Babuino: vive en tropas numerosas, con parientes, aliados y chismes.
Facóquero: come de rodillas y corre con la cola levantada, como una antena.
Chacal: suele tener pareja para toda la vida.
Suricata: una vigila mientras las demás buscan comida. Se turnan.
Impala: salta unos diez metros de largo cuando se asusta.
Serval: patas larguísimas y orejas de radar. Caza de oído.
Leopardo: sube la cena a un árbol para que no se la roben.
Mangosta: pequeña, rápida y capaz de enfrentarse a una cobra.
Marabú: una cigüeña calva con aspecto de abogado antiguo. Come carroña.
Licaón: perro salvaje de manchas irregulares, cada uno con las suyas.
Termitas: construyen torres más altas que una persona, con ventilación incluida.
Jineta: cola anillada y vida nocturna.'''),
cuerpo=[('h','Se vota con la nariz'),('p','En Botsuana, unos investigadores observaron que los licaones se reúnen antes de salir a cazar y estornudan. Cuantos más estornudos, más probable es que el grupo se ponga en marcha. Si quien empieza es un jefe, bastan pocos. Si es uno cualquiera, necesita más apoyos.'),
('h','La mudanza más grande'),('p','Los ñus pasan el año dando vueltas. Son más de un millón, con cebras y gacelas de compañía, y cruzan sin visado de Tanzania a Kenia: del <strong>Serengueti</strong> al <strong>Masái Mara</strong> y otra vez al principio. Persiguen la lluvia, que es como perseguir el pasto. El ñu no está en el tablero porque su nombre tiene solo dos letras.'),
('h','La jirafa ya no es una sola'),('p','En agosto de 2025, la Unión Internacional para la Conservación de la Naturaleza reconoció cuatro especies distintas: la del norte, la reticulada, la masái y la del sur. Todas tienen siete vértebras en el cuello, igual que tú. Las suyas son bastante más largas.'),
('h','Safari de sofá'),('p','Un jugador imita a un animal del tablero sin hacer ruido y los demás lo buscan entre las letras. Quien imite al <strong>facóquero</strong> tiene que hacerlo de rodillas. Son las reglas.')],
rel='Con más árboles y más humedad cambia el elenco: lo encuentras en la sopa de letras de animales de la selva. Los países de este viaje están en la sopa de letras de África y sus capitales. Y los que planean esperando las sobras, en la sopa de letras de aves rapaces.',
fr='Baja la voz, que se acercan las preguntas:',tests=['preguntas-de-biologia-sobre-los-animales','paises-de-africa','rios-de-africa','preguntas-de-biologia-sobre-la-evolucion'],
faq=[('¿Qué es una sabana?','Una llanura con pasto y árboles sueltos, que alterna una temporada de lluvias con otra muy seca. La africana es la más conocida, pero hay sabanas en Sudamérica y en Australia.'),('¿Chita y guepardo son el mismo animal?','Sí. Chita viene del inglés cheetah. Se reconoce por las dos líneas negras que bajan de los ojos a la boca.'),('¿Cuáles son los cinco grandes?','León, leopardo, elefante, búfalo y rinoceronte. La lista la inventaron los cazadores por lo difícil que era enfrentarlos a pie.')])

S['ropa']=dict(titulo='Sopa de letras en inglés: la ropa',slug='sopa-de-letras-en-ingles-la-ropa',cat=23,fecha='2027-01-20 17:12:00',
seo=('Sopa de letras de la ropa en inglés para jugar gratis','Sopa de letras de la ropa en inglés gratis: sweater, sneakers, raincoat, pajamas y más, con su traducción, frases de tienda y tres niveles.','sopa de letras en ingles, sopa de letras de la ropa en ingles, sopa de letras de ropa'),
exc='Sneakers, pajamas, raincoat: dieciséis prendas en inglés y lo que hay que decir en el probador.',
json=J('la ropa en inglés','shirt, pants, shoes, dress, skirt, socks, coat, scarf, boots, belt','sweater, jacket, gloves, sneakers, sandals, underwear, pajamas, raincoat, swimsuit, hoodie, shorts, blouse, jeans, vest, slippers, pocket','turtleneck, overalls, leggings, tuxedo, cardigan, sleeveless, buttons, zipper, collar, shoelace, wardrobe, laundry, fitting room, wrinkled, plaid, striped, polka dots, high heels, bathrobe, flip flops'),
intro=['La vendedora sonríe y pregunta <em>Can I help you?</em> Tú querías unos calcetines y de pronto no recuerdas cómo se dicen. Para ese momento está hecha esta <strong>sopa de letras en inglés</strong>.','El primer cajón guarda lo básico: son <em>socks</em>, por cierto. En el segundo hay ropa para cada clima. En el tercero encontrarás telas, broches y la palabra para «arrugado».'],
h2='Qué es cada prenda',lead='La palabra del tablero, su traducción y un detalle para no olvidarla.',
defs=D('''Sweater: suéter. Viene de <em>sweat</em>, sudar, porque nació para hacer ejercicio.
Jacket: chaqueta o chamarra.
Gloves: guantes. La palabra <em>love</em> está escondida adentro.
Sneakers: zapatillas o tenis. <em>To sneak</em> es andar sin hacer ruido, y la suela de goma ayuda.
Sandals: sandalias.
Underwear: ropa interior. No lleva plural.
Pajamas: pijama. En Inglaterra lo escriben <em>pyjamas</em>.
Raincoat: impermeable, o sea, abrigo de lluvia.
Swimsuit: traje de baño.
Hoodie: sudadera con capucha. La capucha sola es <em>hood</em>.
Shorts: pantalones cortos.
Blouse: blusa. Rima con <em>house</em> para muchos estadounidenses.
Jeans: vaqueros. El nombre recuerda a Génova, de donde salía una tela parecida.
Vest: chaleco. Pero en Inglaterra es una camiseta interior.
Slippers: pantuflas.
Pocket: bolsillo. El de los pantalones de mujer suele ser un chiste.'''),
cuerpo=[('h','Una palabra que puede dar risa'),('p','<em>Pants</em> son pantalones en Estados Unidos y calzoncillos en el Reino Unido. Si en Londres anuncias que mancharon tus <em>pants</em>, tendrás la atención de toda la mesa. Allí se dice <em>trousers</em>.'),
('h','Siempre de a dos'),('p','El inglés trata como plurales las prendas con dos piernas: <em>these jeans are too long</em>, aunque sea un solo pantalón. Para contarlas se usa <em>a pair of</em>. Lo mismo pasa con las tijeras y los anteojos.'),
('h','El remache que hizo historia'),('p','En 1873, el sastre Jacob Davis y el comerciante Levi Strauss patentaron en Estados Unidos unos pantalones de trabajo reforzados con remaches de cobre. Se rompían siempre por los bolsillos, y esa fue la solución. El <strong>tuxedo</strong> también tiene partida de nacimiento: se llama así por Tuxedo Park, un club elegante del estado de Nueva York.'),
('h','Frases para el probador'),('p','<em>Can I try this on?</em> es para pedir permiso. <em>Do you have it in a medium?</em>, para otra talla. <em>It’s too tight</em> si aprieta y <em>it’s too loose</em> si baila. Y la que salva cualquier compra: <em>I’m just looking, thanks</em>.')],
rel='Para decir de qué color la quieres, practica con la sopa de letras de los colores en inglés. Para decir si es cara o barata, con la sopa de letras de adjetivos en inglés. Y para entender la etiqueta del precio, con la sopa de letras de los números en inglés.',
fr='Cuelga el abrigo y prueba en español:',tests=['estados-de-estados-unidos','nueva-york','preguntas-de-quimica-sobre-el-plastico','banderas-del-mundo'],
faq=[('¿Clothes o cloth?','Clothes es ropa. Cloth es tela o trapo. Al hablar, muchos nativos pronuncian clothes casi igual que close, cerrar.'),('¿Cómo se dice «me queda bien»?','It fits me si hablas de la talla. It suits me si quieres decir que te favorece.'),('¿Cuál es la diferencia entre wear y put on?','Put on es ponerse la prenda. Wear es llevarla puesta.')])

S['dulces']=dict(titulo='Sopa de letras de Halloween: los dulces',slug='sopa-de-letras-de-halloween-los-dulces',cat=26,fecha='2027-01-21 06:44:00',
seo=('Sopa de letras de dulces de Halloween para jugar gratis','Sopa de letras de Halloween sobre dulces, gratis: malvavisco, regaliz, piruleta, maíz dulce y más, con historia y tres niveles.','sopa de letras de halloween, sopa de letras de dulces, sopa de letras halloween'),
exc='El botín de la noche del 31: dieciséis palabras dulces, su historia y lo que debe revisar un adulto.',
json=J('los dulces de Halloween','caramelo, chicle, paleta, gomitas, truco, trato, bolsa, puerta, disfraz, calabaza','chocolatina, malvavisco, regaliz, piruleta, gragea, envoltorio, gominola, maíz dulce, golosina, vecinos, canasta, timbre, linterna, caries, azúcar, empacho','algodón de azúcar, manzana dulce, jarabe de maíz, pastillas, gelatina, colorante, alergia, etiqueta, botín, intercambio, menta, masticable, bombones, mazapán, calaveritas, barquillo, crocante, toffee, confitería, octubre'),
intro=['Son las ocho, duelen los pies y la bolsa ya pesa. Falta lo mejor: vaciarla sobre la alfombra y empezar a negociar. Esta <strong>sopa de letras de Halloween</strong> se juega en ese momento, con un papel de caramelo en la mano.','La vuelta a la manzana trae diez palabras. La del barrio, dieciséis. La última recorrida es por la fábrica, con jarabes, colorantes y nombres que solo conoce el confitero.'],
h2='Inventario de la bolsa',lead='Qué hay dentro, quién lo puso y qué consecuencias tiene.',
defs=D('''Chocolatina: la moneda fuerte de la noche. Vale por tres de cualquier otra cosa.
Malvavisco: antes se hacía con la raíz de una planta de ese nombre. Hoy lleva azúcar y gelatina.
Regaliz: sale de una raíz. Divide a las familias más que la política.
Piruleta: caramelo con palito, chupetín o paleta, según tu país.
Gragea: pequeña, brillante y con cobertura dura.
Envoltorio: aparece debajo del sofá hasta marzo.
Gominola: goma de fruta cubierta de azúcar.
Maíz dulce: triángulo de tres colores, muy estadounidense. Se ama o se regala.
Golosina: el nombre general. Todo lo que no alimenta y sí alegra.
Vecinos: algunos apagan la luz. Tienen derecho.
Canasta: la de calabaza plástica se llena rápido. Los veteranos llevan una funda de almohada.
Timbre: se toca una vez y se espera.
Linterna: para ver los escalones y para que te vean los autos.
Caries: el fantasma que sí existe.
Azúcar: la protagonista, con mil disfraces.
Empacho: lo que pasa a las diez de la noche.'''),
cuerpo=[('h','El dulce que era comida de gallinas'),('p','El maíz dulce se inventó en Estados Unidos en la década de 1880, y se atribuye a George Renninger, empleado de una fábrica de Filadelfia. Una de las compañías que lo popularizó lo vendía como <em>Chicken Feed</em>, con un gallo en la caja. En un país de granjeros, la broma se entendía a la primera.'),
('h','Un dentista en la feria'),('p','El <strong>algodón de azúcar</strong> hecho a máquina tiene un padre inesperado. William Morrison, dentista de Nashville, patentó el aparato junto a un confitero a finales del siglo XIX. Nadie ha demostrado que buscara pacientes.'),
('h','Pasteles por las almas'),('p','Mucho antes del plástico y el celofán, en Inglaterra y en Irlanda había niños y pobres que iban de puerta en puerta por estas fechas. Recibían unos panecillos y a cambio rezaban por los difuntos de la casa. En México se pide <strong>calaverita</strong>, con otra canción y la misma cara de inocencia.'),
('h','Antes de repartir'),('p','Que un adulto revise la bolsa y tire lo que esté abierto. Los caramelos duros, los chicles y los frutos secos enteros no son para menores de cuatro años, porque pueden atragantarse. Si en alguna puerta ves una calabaza pintada de turquesa, allí ofrecen regalos sin comida para niños con <strong>alergia</strong>.')],
rel='Primero hay que elegir de qué salir, y para eso está la sopa de letras de los disfraces. Quien quiera más miedo y menos caramelo puede pasar por la sopa de letras de las brujas. Y el resto del año el azúcar vive en la sopa de letras de postres y dulces.',
fr='Una pregunta por cada caramelo. Es lo justo:',tests=['preguntas-de-quimica-sobre-la-vida-cotidiana','preguntas-de-quimica-organica','preguntas-de-matematicas-sobre-fracciones-y-porcentajes','estados-de-estados-unidos'],
faq=[('¿Qué significa «truco o trato»?','Es la traducción de trick or treat: o me das algo rico o te hago una travesura. En la práctica, casi siempre hay trato.'),('¿Cuánto duran los dulces guardados?','Los caramelos duros, muchos meses en un lugar seco. El chocolate, menos, y puede ponerse blanquecino. No está malo: es la grasa que sube a la superficie.'),('¿Cuándo se celebra Halloween?','El 31 de octubre, la víspera de Todos los Santos.')])

S['caribe']=dict(titulo='Sopa de letras de países: América Central y el Caribe, con sus capitales',slug='sopa-de-letras-de-paises-america-central-y-el-caribe',cat=27,fecha='2027-01-21 10:13:00',
seo=('Sopa de letras de América Central y el Caribe, gratis','Sopa de letras de países de América Central y el Caribe con sus capitales, gratis: Tegucigalpa, Belmopán, Bridgetown y más, en tres niveles.','sopa de letras de paises, sopa de letras de paises y capitales, sopa de letras de america central'),
exc='Siete países en un istmo y trece en islas: sus nombres, sus capitales y por qué Belice mudó la suya.',
json=J('América Central y el Caribe','Cuba, Panamá, Belice, Honduras, Haití, Jamaica, Nicaragua, Managua, Nasáu, Granada','Guatemala, El Salvador, Costa Rica, San José, Tegucigalpa, San Salvador, Belmopán, La Habana, Santo Domingo, Puerto Príncipe, Kingston, Dominica, Barbados, Bahamas, Santa Lucía, Bridgetown','Roseau, Castries, Kingstown, Basseterre, Saint John’s, Puerto España, Saint George, Trinidad, Tobago, Antigua, Barbuda, San Cristóbal, Nieves, San Vicente, Granadinas, Antillas, istmo, archipiélago, caribeño, garífuna'),
intro=['Entre México y Colombia hay una cintura de tierra con siete países, y al lado, un mar lleno de islas con otros trece. En el mapa del aula ocupan un rincón. En esta <strong>sopa de letras de países</strong> ocupan todo el tablero.','Se empieza por los que suenan de siempre. Después llegan las capitales, que tienen su dificultad. El tramo final va de isla en isla por las Antillas Menores, donde se equivocan hasta los profesores.'],
h2='Escalas del viaje',lead='País o capital, con algo que contar en cada parada.',
defs=D('''Guatemala: su capital, Ciudad de Guatemala, es de 1776. La anterior, hoy Antigua, quedó en ruinas por los terremotos de 1773.
El Salvador: el más pequeño de la América continental, y el único centroamericano sin costa en el Caribe.
Costa Rica: abolió el ejército en 1948.
San José: la capital costarricense, en un valle rodeado de montañas.
Tegucigalpa: capital de Honduras. Si lo dices rápido tres veces, ganas.
San Salvador: capital, con un volcán como vecino.
Belmopán: capital de Belice y una de las más chicas de América.
La Habana: malecón, autos antiguos y mucho son.
Santo Domingo: la ciudad más antigua fundada por europeos en América que sigue habitada.
Puerto Príncipe: capital de Haití, el primer país latinoamericano en independizarse, en 1804.
Kingston: Jamaica. Aquí creció el reggae.
Dominica: no es la República Dominicana. En su bandera hay un loro.
Barbados: república desde el 30 de noviembre de 2021. Antes, su jefa de Estado era Isabel II.
Bahamas: unas setecientas islas y muchos cayos. Vive gente en unas treinta.
Santa Lucía: tiene dos premios Nobel, y su población cabría en un barrio de Ciudad de México.
Bridgetown: capital de Barbados. Quiere decir «pueblo del puente».'''),
cuerpo=[('h','La capital que huyó del mar'),('p','En 1961, el huracán Hattie arrasó Ciudad de Belice. Los gobernantes decidieron no volver a tentar a la suerte y levantaron una capital nueva tierra adentro, a unos ochenta kilómetros. <strong>Belmopán</strong> se estrenó en 1970. La ciudad vieja sigue siendo, con diferencia, la más poblada del país.'),
('h','Parejas que se confunden'),('p','<strong>Kingston</strong> es la capital de Jamaica, y <strong>Kingstown</strong>, con W, la de San Vicente y las Granadinas. San José es de Costa Rica. Saint John’s, de Antigua y Barbuda. Y San Juan es de Puerto Rico, que no figura en la lista porque es un territorio de Estados Unidos.'),
('h','Un amanecer al revés'),('p','Panamá está acostada en forma de S, de modo que en algunos puntos el sol sale por el Pacífico y se pone por el Caribe. Por el mismo capricho, un barco que cruza el canal desde el Caribe hacia el Pacífico termina más al este de donde empezó.'),
('h','Para jugar con mapa'),('p','Pongan un mapa mudo en la mesa. Cada vez que alguien encuentre una palabra, debe señalarla en menos de cinco segundos. En las <strong>Antillas</strong> Menores se permiten diez.')],
rel='Hacia el sur continúa el paseo en la sopa de letras de América del Sur. Con ritmo se recuerda mejor, y por eso conviene pasar por la sopa de letras de danza. Para entender por qué en estas islas se hablan tantos idiomas, juega la sopa de letras de la época colonial.',
fr='Sin salir del Caribe, o casi:',tests=['paises-de-america-central-y-el-caribe','paises-y-capitales-de-america-latina','islas-y-archipielagos','estrechos-y-canales'],
faq=[('¿Cuántos países hay en América Central?','Siete: Belice, Costa Rica, El Salvador, Guatemala, Honduras, Nicaragua y Panamá.'),('¿Y en el Caribe?','Trece países independientes, además de varios territorios de Francia, el Reino Unido, los Países Bajos y Estados Unidos.'),('¿Qué idiomas se hablan?','Español, inglés, francés, criollo haitiano, neerlandés y papiamento, entre otros. En la costa de Honduras, Guatemala, Belice y Nicaragua se habla además garífuna.')])

S['espanola']=dict(titulo='Sopa de letras de comidas: la cocina española',slug='sopa-de-letras-de-comidas-la-cocina-espanola',cat=24,fecha='2027-01-21 13:41:00',
seo=('Sopa de letras de la cocina española para jugar gratis','Sopa de letras de comida española gratis: fabada, salmorejo, sobrasada, pisto y más, con la región de cada plato y tres niveles.','sopa de letras de comidas, sopa de letras comidas, sopa de letras de comida española'),
exc='De la fabada al salmorejo: dieciséis platos españoles con su región, y la pelea eterna por la cebolla.',
json=J('la cocina española','paella, jamón, tortilla, gazpacho, chorizo, aceite, queso, pulpo, croqueta, tapas','fabada, salmorejo, migas, pisto, cocido, calamares, boquerones, gambas, empanada, churros, sobrasada, morcilla, azafrán, garbanzos, crema catalana, pimentón','butifarra, escalivada, marmitako, angulas, percebes, ajoblanco, manchego, Cabrales, torrijas, ensaimada, romesco, alioli, callos, lacón, patatas bravas, huevos rotos, bacalao, cecina, pintxos, salpicón'),
intro=['Dos de la tarde, y en España todavía no ha empezado la comida. Hay tiempo de sobra para esta <strong>sopa de letras de comidas</strong>, que recorre el país de cuchara en cuchara y de barra en barra.','De aperitivo, diez clásicos. De plato principal, dieciséis recetas y sus ingredientes. La sobremesa es larga, como debe ser, e incluye mariscos difíciles de pescar y de deletrear.'],
h2='La carta, región por región',lead='De dónde viene cada cosa y con qué cara se come.',
defs=D('''Fabada: Asturias. Alubias grandes, embutido y siesta obligatoria.
Salmorejo: Córdoba. Más espeso que el gazpacho, con pan, huevo duro y jamón por encima.
Migas: pan duro que tuvo una segunda oportunidad. Comida de pastores.
Pisto: La Mancha. Verduras pochadas sin prisa, con un huevo frito de sombrero.
Cocido: el madrileño se sirve en tres vuelcos: la sopa, los garbanzos y la carne.
Calamares: en Madrid van fritos dentro de un pan, a trescientos kilómetros del mar.
Boquerones: en vinagre o fritos. Son los mismos peces que las anchoas, con otro destino.
Gambas: al ajillo, y con pan para el aceite.
Empanada: la gallega es grande, plana y se corta en porciones.
Churros: desayuno de domingo y de fin de fiesta.
Sobrasada: Mallorca. Embutido rojo que se unta.
Morcilla: la de Burgos lleva arroz.
Azafrán: tres hebras tiñen una paella entera.
Garbanzos: se ponen en remojo la noche anterior. Quien lo olvida, come tortilla.
Crema catalana: azúcar quemado arriba, y el placer de romperlo con la cuchara.
Pimentón: el de La Vera, en Extremadura, se seca con humo de leña.'''),
cuerpo=[('h','Con cebolla o sin ella'),('p','La tortilla de patatas divide al país en dos bandos, y no hay tregua a la vista. Los partidarios de la cebolla hablan de jugosidad. Los contrarios, de pureza. Si te invitan a comer, elogia la que te pongan y no digas de qué lado estás.'),
('h','Un gazpacho sin tomate'),('p','El tomate llegó de América, así que el gazpacho antiguo era otra cosa: pan, ajo, aceite, vinagre y agua. El <strong>ajoblanco</strong> malagueño, con almendras, se parece más a aquellos abuelos. La patata, el pimiento y el pimentón también cruzaron el océano. Cuesta imaginar qué se cenaba en Sevilla en 1490.'),
('h','La sartén que se comió el nombre'),('p','En valenciano, <strong>paella</strong> es la sartén, y de ahí pasó al arroz que se cocina en ella. La receta tradicional lleva pollo, conejo y judías verdes. A cualquier otra mezcla, los valencianos la llaman «arroz con cosas», y no es un cumplido.'),
('h','Ruta de tapas en casa'),('p','Cada jugador elige una palabra del tablero y prepara su versión en miniatura. Se comen de pie y en platos pequeños. Los <strong>percebes</strong> quedan excluidos por razones de presupuesto.')],
rel='Al otro lado del Mediterráneo se cocina igual de serio, y ahí está la sopa de letras de la cocina italiana. El tomate, el pimiento y compañía crecen en la sopa de letras de la huerta. Y lo que México hizo con el maíz se saborea en la sopa de letras de tacos y antojitos.',
fr='Mientras reposa el arroz, contesta:',tests=['comunidades-autonomas-de-espana','provincias-de-espana','rios-de-espana','preguntas-de-quimica-sobre-la-vida-cotidiana'],
faq=[('¿Qué diferencia hay entre gazpacho y salmorejo?','El gazpacho se bebe: lleva agua, pepino y pimiento. El salmorejo se come con cuchara, porque el pan lo espesa.'),('¿Por qué se llaman tapas?','La explicación más repetida es que una loncha o un platito tapaba la copa para que no entraran moscas. Hay varias leyendas con reyes, y ninguna está probada.'),('¿Pintxo y tapa son lo mismo?','Casi. El pintxo es del País Vasco y Navarra, y muchas veces viene sobre pan y sujeto con un palillo.')])
