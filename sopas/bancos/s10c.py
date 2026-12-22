def L(s): return [x.strip() for x in s.split(',')]
def J(t,f,m,d,a=10,b=14,c=16): return {"tema":t,"niveles":{"facil":{"lado":a,"palabras":L(f)},"medio":{"lado":b,"palabras":L(m)},"dificil":{"lado":c,"palabras":L(d)}}}
def D(s): return [tuple(x.strip().split(': ',1)) for x in s.strip().split('\n')]
S={}
S['casa']=dict(titulo='Sopa de letras en inglés: la casa',slug='sopa-de-letras-en-ingles-la-casa',cat=23,fecha='2027-01-23 13:43:00',
seo=('Sopa de letras de la casa en inglés para jugar gratis','Sopa de letras de la casa en inglés gratis: bedroom, ceiling, drawer, basement y más, con traducción, frases útiles y tres niveles.','sopa de letras en ingles, sopa de letras de la casa en ingles, sopa de letras vocabulario en ingles'),
exc='Del basement al attic: dieciséis palabras para moverte por una casa en inglés, y la diferencia entre house y home.',
json=J('la casa en inglés','house, door, window, kitchen, roof, stairs, garden, lamp, table, chair','bedroom, bathroom, living room, dining room, garage, basement, attic, hallway, ceiling, fireplace, backyard, couch, mirror, curtains, pillow, drawer','dishwasher, refrigerator, washing machine, microwave, bookshelf, nightstand, bathtub, faucet, doorknob, doorbell, mattress, blanket, carpet, driveway, laundry room, landlord, mortgage, neighborhood, roommate, sink'),
intro=['Busca un apartamento en internet y verás desfilar palabras que no estaban en el libro del colegio. Que si <em>basement</em>, que si <em>driveway</em>. Esta <strong>sopa de letras en inglés</strong> te entrega las llaves y te enseña la casa.','Primero, puertas y ventanas. Después, los cuartos, con lo que hay dentro. Y para quien piensa mudarse, el último nivel trae electrodomésticos, hipoteca y casero.'],
h2='Pase, le muestro la casa',lead='De la entrada al último cajón.',
defs=D('''Bedroom: dormitorio, recámara o habitación. Donde está la <em>bed</em>.
Bathroom: baño. En Estados Unidos se llama así aunque no tenga bañera.
Living room: sala.
Dining room: comedor. Muchas veces está de adorno, y se come en la cocina.
Garage: garaje. Caben los autos solo en teoría.
Basement: sótano.
Attic: ático o desván. En las películas nunca hay que subir.
Hallway: pasillo.
Ceiling: el techo que ves desde la cama. El de afuera, con tejas, es <em>roof</em>.
Fireplace: chimenea para sentarse delante. El tubo por donde sale el humo es <em>chimney</em>.
Backyard: patio de atrás. Con <em>barbecue</em>, si hay suerte.
Couch: sofá. Un <em>couch potato</em> es quien no se levanta de él.
Mirror: espejo.
Curtains: cortinas.
Pillow: almohada. El cojín del sofá es <em>cushion</em> o <em>throw pillow</em>.
Drawer: cajón. Leído al revés dice <em>reward</em>, recompensa.'''),
cuerpo=[('h','House no es home'),('p','<em>House</em> es el edificio. <em>Home</em> es el lugar al que vuelves, aunque sea un cuarto alquilado. Por eso se dice <em>I’m going home</em>, sin preposición. En las paredes de medio país cuelga el mismo cartel: <em>Home sweet home</em>.'),
('h','¿En qué piso vives?'),('p','En Estados Unidos, el <em>first floor</em> es la planta que está a la altura de la calle. En el Reino Unido esa es la <em>ground floor</em>, y la <em>first</em> queda un piso más arriba. Pregunta antes de subir las cajas.'),
('h','El vocabulario del alquiler'),('p','El <strong>landlord</strong> es el dueño, y si es mujer, <em>landlady</em>. <em>Rent</em> es la renta y <em>deposit</em>, la garantía. <em>Utilities included</em> avisa que el agua y la luz ya están en el precio. <strong>Mortgage</strong>, la hipoteca, tiene una T que no se pronuncia, como para que no la oigas venir.'),
('h','Papelitos por todas partes'),('p','Escribe cada palabra en una nota adhesiva y pégala en su sitio: el espejo, el cajón, la nevera. Déjalas una semana. Cuando las saques, seguirás viendo los nombres.')],
rel='Quién vive en cada cuarto se explica con la sopa de letras de la familia en inglés. Lo que hay en el escritorio está en la sopa de letras de útiles escolares en inglés. Y para recibir a las visitas como corresponde, repasa la sopa de letras de saludos en inglés.',
fr='Ponte cómodo. Estas no necesitan traducción:',tests=['estados-de-estados-unidos','ciudades-mas-pobladas-del-mundo','preguntas-de-matematicas-sobre-la-geometria','california'],
faq=[('¿Cómo se pide el baño con educación?','Where is the restroom, please? sirve en cualquier local público de Estados Unidos. En una casa se dice bathroom.'),('¿Qué diferencia hay entre yard y garden?','En Estados Unidos, yard es el patio con pasto y garden, la parte con flores o verduras. En Inglaterra, garden es todo.'),('¿Apartment o flat?','Las dos cosas son un departamento. Apartment se usa en Estados Unidos y flat, en el Reino Unido.')])

S['pesebre']=dict(titulo='Sopa de letras de Navidad: el pesebre',slug='sopa-de-letras-de-navidad-el-pesebre',cat=26,fecha='2027-01-23 17:18:00',
seo=('Sopa de letras del pesebre de Navidad para jugar gratis','Sopa de letras de Navidad sobre el pesebre, gratis: Melchor, musgo, portal, Greccio y más, con la historia del belén y tres niveles.','sopa de letras de navidad, navidad sopa de letras, sopa de letras del nacimiento'),
exc='Musgo, corcho y tres camellos: dieciséis palabras del pesebre y la noche de 1223 en que empezó todo.',
json=J('el pesebre','María, José, niño, estrella, burro, buey, oveja, pastor, ángel, Belén','pesebre, nacimiento, Melchor, Gaspar, Baltasar, camello, musgo, portal, corcho, figuras, incienso, mirra, Herodes, Greccio, villancico, Nochebuena','natividad, Francisco, pastorcillo, lavandera, posadas, censo, Nazaret, establo, heno, terracota, aserrín, napolitano, pañales, Epifanía, Oriente, Candelaria, adoración, molino, Murcia, Carlos Tercero'),
intro=['Se baja la caja del armario, se desenvuelven los periódicos viejos y aparece el pastor sin brazo de todos los años. Nadie piensa cambiarlo. Esta <strong>sopa de letras de Navidad</strong> trata de ese momento y de todo lo que cabe sobre una mesa.','Con diez figuras ya hay pesebre. Con dieciséis llegan los Reyes, el paisaje y la música. El nivel difícil es para quien pone río con papel de aluminio y cambia los camellos de lugar cada mañana.'],
h2='Figura por figura',lead='Lo que cuenta la Biblia y lo que agregó la costumbre.',
defs=D('''Pesebre: en origen, el cajón donde comen los animales. Lucas dice que allí acostaron al niño (2:7).
Nacimiento: así se le dice a la escena en México.
Melchor: en la tradición, el anciano que trae el oro.
Gaspar: el del incienso.
Baltasar: el de la mirra. Los tres nombres no están en la Biblia: llegaron siglos después.
Camello: Mateo no lo menciona. Lo pusieron los artistas, y quedó bien.
Musgo: pinta de verde las montañas. En muchos lugares está prohibido arrancarlo del bosque.
Portal: el techito de la escena. Es también el nombre que recibe en Costa Rica.
Corcho: para hacer rocas que no pesen.
Figuras: siempre hay una gallina más grande que la casa.
Incienso: resina que perfuma al quemarse.
Mirra: otra resina, amarga y muy cara en aquel tiempo.
Herodes: el malo, en su castillo y lejos del centro.
Greccio: el pueblo italiano donde se hizo el primero.
Villancico: se canta delante, aunque nadie sepa la segunda estrofa.
Nochebuena: la hora de poner al niño, que hasta entonces espera en un cajón.'''),
cuerpo=[('h','Una cueva, un buey y un burro de verdad'),('p','En la Navidad de 1223, <strong>Francisco</strong> de Asís pidió permiso al papa y preparó una misa distinta en Greccio, en el centro de Italia. Llevó heno y dos animales vivos, para que la gente viera con sus propios ojos lo pobre que había sido aquel lugar. La costumbre se extendió con los franciscanos y cumplió ocho siglos en 2023.'),
('h','El rey que montaba el belén'),('p','En Nápoles, durante el siglo XVIII, los pesebres se volvieron gigantes: mercados enteros, vendedores de pescado y vestidos de seda en miniatura. <strong>Carlos Tercero</strong> reinó allí antes de ocupar el trono de España, y se le atribuye haber puesto de moda en Madrid la afición napolitana.'),
('h','El buey y el burro no están en el evangelio'),('p','Nadie los nombra en el relato del nacimiento. Suelen explicarse por un verso de Isaías que dice que el buey conoce a su dueño y el asno el pesebre de su señor (1:3). Tampoco se dice que los magos fueran tres. Se dedujo por los regalos.'),
('h','¿Hasta cuándo se deja?'),('p','Muchas familias lo guardan después del 6 de enero, día de la <strong>Epifanía</strong>. En México aguanta hasta el 2 de febrero, la <strong>Candelaria</strong>, cuando a quien le salió el muñeco en la rosca le toca invitar los tamales.')],
rel='El árbol, los regalos y la cena están en la sopa de letras de Navidad. Los postres de esas fechas, turrón incluido, en la sopa de letras de postres y dulces. Y si buscas otra celebración con altar, velas y familia, conoce la sopa de letras de Día de Muertos.',
fr='Junto a la cuna, unas preguntas:',tests=['preguntas-biblicas-de-navidad','preguntas-biblicas-sobre-jesus','preguntas-biblicas-del-libro-de-mateo','preguntas-de-la-biblia-con-respuestas'],
faq=[('¿Pesebre, belén o nacimiento?','Los tres son lo mismo. En España se dice belén, en México nacimiento y en buena parte de Sudamérica pesebre.'),('¿Cuándo se arma?','Depende de la casa. Muchos lo hacen el 8 de diciembre o al empezar el Adviento.'),('¿De qué lado van los Reyes?','La tradición los trae del oriente. Lo divertido es ponerlos lejos y acercarlos un poco cada día hasta el 6 de enero.')])

S['medieval']=dict(titulo='Sopa de letras de historia: la Edad Media',slug='sopa-de-letras-de-historia-la-edad-media',cat=27,fecha='2027-01-24 06:36:00',
seo=('Sopa de letras de la Edad Media para jugar gratis','Sopa de letras de la Edad Media gratis: vasallo, juglar, ballesta, almena y más, con mitos desmentidos y tres niveles.','sopa de letras de la edad media, sopa de letra de historia, sopa de letras de historia'),
exc='Castillos, juglares y gremios: dieciséis palabras de la Edad Media y tres mentiras que nos contó el cine.',
json=J('la Edad Media','castillo, caballero, espada, torre, reina, escudo, foso, monje, corona, peste','feudalismo, vasallo, juglar, catedral, cruzada, armadura, ballesta, siervo, monasterio, torneo, gremio, Carlomagno, vikingo, trovador, pergamino, almena','Saladino, Constantinopla, Gutenberg, Reconquista, gótico, románico, copista, escribano, catapulta, puente levadizo, estandarte, heráldica, escudero, mazmorra, alquimista, Juana de Arco, diezmo, Marco Polo, Alhambra, yelmo'),
intro=['Mil años dan para mucho. Para levantar catedrales, inventar los anteojos y organizar banquetes sin tenedor. A esa época la llamaron «media», como si fuera un pasillo entre dos salones. Esta <strong>sopa de letras de historia</strong> se queda a vivir en el pasillo.','La entrada al castillo cuesta diez palabras. En el patio de armas esperan dieciséis. Y en la torre más alta hay veinte más, con reyes, viajeros y un puente que quizá no baje.'],
h2='Glosario del castillo',lead='Quién era quién y para qué servía cada cosa.',
defs=D('''Feudalismo: tierra a cambio de lealtad y soldados. Una cadena de favores con espada.
Vasallo: quien juraba fidelidad a un señor, de rodillas y con las manos juntas.
Juglar: cantaba, contaba noticias y hacía malabares por unas monedas.
Catedral: se tardaba tanto en construirla que quien ponía la primera piedra casi nunca veía la última.
Cruzada: expedición militar y religiosa hacia Jerusalén. La primera salió en 1096.
Armadura: la completa pesaba entre 20 y 25 kilos. Con ella se podía correr y montar.
Ballesta: disparaba con mucha fuerza y se aprendía a usar en poco tiempo.
Siervo: trabajaba la tierra de otro y no podía marcharse.
Monasterio: huerto, oración, biblioteca y, a menudo, muy buena cerveza.
Torneo: deporte de riesgo para nobles aburridos.
Gremio: asociación de artesanos. Decidía precios, calidad y quién podía abrir taller.
Carlomagno: lo coronaron emperador en Roma el día de Navidad del año 800.
Vikingo: navegante escandinavo, comerciante o saqueador según el día.
Trovador: poeta que componía sus propias canciones, casi siempre a una dama imposible.
Pergamino: piel de cordero o cabra preparada para escribir. Un libro grande costaba un rebaño.
Almena: cada diente de la muralla, para asomarse y volver a esconderse.'''),
cuerpo=[('h','Tres mentiras muy repetidas'),('p','La primera es que creían que la Tierra era plana: la gente instruida sabía que era redonda desde los griegos. La segunda, que los vikingos llevaban cuernos en el casco. Ese disfraz se lo puso la ópera del siglo XIX. La tercera, que nadie se bañaba. En las ciudades había baños públicos, y se usaban.'),
('h','La enfermedad que lo cambió todo'),('p','Entre 1347 y 1351, la <strong>peste</strong> negra mató, según los cálculos más citados, a entre un tercio y la mitad de los europeos. Faltaron brazos en los campos, y los que quedaron pudieron pedir mejores condiciones. Muchos historiadores ven ahí una de las grietas del feudalismo.'),
('h','Mientras tanto, en Córdoba'),('p','En el siglo X, Córdoba era una de las ciudades más grandes de Europa, con bibliotecas, alumbrado y agua corriente en muchas casas. La <strong>Alhambra</strong> de Granada es posterior, y también medieval. No todo eran castillos fríos.'),
('h','El escudo de la familia'),('p','Dibujen un escudo dividido en cuatro. En cada parte va algo de la casa: una comida, un animal, una manía y un sueño. La <strong>heráldica</strong> tenía reglas muy serias. Aquí basta con que nadie se ofenda.')],
rel='Lo que había antes, con legiones y acueductos, está en la sopa de letras del Imperio romano. Los oficios de aquellos talleres se conservan en la sopa de letras de oficios tradicionales. Y las historias que se contaban junto al fuego, con reyes y bosques, en la sopa de letras de cuentos clásicos.',
fr='Baja el puente, que vienen con preguntas:',tests=['preguntas-de-historia-universal','paises-de-europa','rios-de-europa','provincias-de-espana'],
faq=[('¿Cuándo empezó y cuándo terminó la Edad Media?','Se suele contar desde la caída del Imperio romano de Occidente, en 476, hasta la toma de Constantinopla, en 1453, o la llegada de Colón a América, en 1492.'),('¿Cuál es la diferencia entre románico y gótico?','El románico tiene muros gruesos, arcos redondos y poca luz. El gótico es más alto, con arcos apuntados y grandes vitrales.'),('¿Quién fue Juana de Arco?','Una campesina francesa que, con unos diecisiete años, acompañó al ejército contra los ingleses. La quemaron en 1431, y la Iglesia católica la declaró santa en 1920.')])

S['especias']=dict(titulo='Sopa de letras de cocina: especias y condimentos',slug='sopa-de-letras-de-cocina-especias-y-condimentos',cat=24,fecha='2027-01-24 10:04:00',
seo=('Sopa de letras de especias y condimentos, gratis','Sopa de letras de especias y condimentos gratis: cardamomo, achiote, cúrcuma, vainilla y más, con su origen y tres niveles.','sopa de letras de cocina, sopa de letras de especias, sopa de letras cocina'),
exc='Cardamomo, achiote, vainilla: dieciséis sabores del especiero y la isla que se cambió por Manhattan.',
json=J('especias y condimentos','pimienta, canela, clavo, comino, laurel, perejil, mostaza, vinagre, ajonjolí, limón','azafrán, nuez moscada, cardamomo, jengibre, cúrcuma, pimentón, vainilla, orégano, cilantro, albahaca, achiote, estragón, eneldo, romero, curry, salsa de soja','anís estrellado, macis, zumaque, cayena, alcaparras, sésamo, wasabi, garam masala, fenogreco, hinojo, mejorana, epazote, hoja santa, chimichurri, salvia, tomillo, cebollín, mortero, tamarindo, Sriracha'),
intro=['En algún estante hay un frasco sin etiqueta que podría ser comino, o canela, o de 2014. Abrirlo es una aventura. Esta <strong>sopa de letras de cocina</strong> ordena el especiero, al menos sobre la pantalla.','El nivel fácil está en cualquier alacena. El medio cruza mercados de tres continentes. Al difícil conviene llegar con hambre y con un <strong>mortero</strong>.'],
h2='Qué hay en cada frasco',lead='Origen, uso y advertencias de quien ya se pasó con la cantidad.',
defs=D('''Azafrán: los hilos rojos de una flor violeta. Hacen falta unas ciento cincuenta mil flores para un kilo.
Nuez moscada: rallada y poca. En la bechamel se nota si falta. En exceso es tóxica.
Cardamomo: perfuma el café en los países árabes y el pan dulce en Suecia.
Jengibre: pica, refresca y se lleva bien con el limón.
Cúrcuma: el amarillo que no sale de la ropa.
Pimentón: pimiento seco y molido. Dulce, picante o ahumado.
Vainilla: el fruto de una orquídea mexicana.
Orégano: mejor seco que fresco, cosa rara entre las hierbas.
Cilantro: para algunas personas sabe a jabón, y en parte es genético.
Albahaca: con el calor se pone negra. Por eso entra en la olla a último momento.
Achiote: semillas rojas que tiñen la cochinita pibil.
Estragón: recuerda al anís. Los franceses lo ponen en la salsa bearnesa.
Eneldo: el compañero del salmón y de los pepinillos.
Romero: aguanta el horno mejor que nadie.
Curry: no es una especia, sino una mezcla, y cada casa tiene la suya.
Salsa de soja: soja, trigo, sal y mucha paciencia.'''),
cuerpo=[('h','Una isla por otra'),('p','La nuez moscada crecía solo en las islas Banda, en la actual Indonesia, y valía una fortuna. En 1667, por el tratado de Breda, los ingleses renunciaron a una de ellas, la diminuta isla de Run, y los holandeses, a su colonia en Norteamérica. Dentro de esa colonia estaba Manhattan. En su momento, el buen negocio parecía el otro.'),
('h','El niño que cambió los postres'),('p','Fuera de México, la planta de la <strong>vainilla</strong> florecía y no daba fruto, porque faltaban los insectos que la polinizan. En 1841, Edmond Albius, un niño esclavizado de doce años en la isla de Reunión, descubrió cómo hacerlo a mano con un palito y un movimiento del pulgar. Todavía se hace así.'),
('h','¿Hierba o especia?'),('p','Las hierbas son hojas. Las especias vienen de lo demás: semillas como el comino, cortezas como la canela, raíces y tallos como la cúrcuma, y hasta capullos, que es lo que son los clavos de olor. Del árbol de la nuez moscada salen dos: la nuez y su envoltura, el <strong>macis</strong>.'),
('h','Limpieza de estante'),('p','Las molidas pierden fuerza en unos meses, y enteras aguantan bastante más. Frota una pizca entre los dedos: si no huele, no va a dar sabor. Guárdalas lejos de la luz y del calor. O sea, no encima de la hornilla, que es donde las tenemos todos.')],
rel='Las que además se toman en infusión están en la sopa de letras de plantas medicinales. Para lo que de verdad pica tienes la sopa de letras de chiles y salsas. Y donde el azafrán y el pimentón son religión, te espera la sopa de letras de la cocina española.',
fr='Una pizca de ciencia y otra de geografía:',tests=['preguntas-de-quimica-organica','preguntas-de-biologia-sobre-las-plantas','paises-de-asia','islas-y-archipielagos'],
faq=[('¿Por qué es tan caro el azafrán?','Porque se recoge a mano. Cada flor da solo tres hebras y se abre durante pocas semanas al año. Irán produce la mayor parte del mundo.'),('¿El wasabi que comemos es wasabi?','Pocas veces. Fuera de Japón suele ser rábano picante con mostaza y colorante verde.'),('¿Qué se usa si no tengo una especia?','Mejorana por orégano, macis por nuez moscada y un poco de cúrcuma por el color del azafrán. El sabor cambia, pero la cena se salva.')])

S['escultura']=dict(titulo='Sopa de letras de arte: la escultura',slug='sopa-de-letras-de-arte-la-escultura',cat=33,fecha='2027-01-24 13:32:00',
seo=('Sopa de letras de escultura para jugar gratis online','Sopa de letras de escultura gratis: Donatello, Rodin, moái, Coatlicue y más, con la historia de cada obra y tres niveles.','sopa de letras de arte, sopa de letras de escultura, sopa de letras arte'),
exc='Mármol, bronce y barro: dieciséis nombres de la escultura, y la obra que Miguel Ángel firmó a escondidas.',
json=J('la escultura','mármol, bronce, busto, barro, piedra, cincel, molde, yeso, David, museo','Miguel Ángel, Donatello, Rodin, Bernini, pedestal, relieve, estatua, El Pensador, La Piedad, Botero, fundición, moái, esfinge, Venus de Milo, Coatlicue, terracota','Brancusi, Giacometti, Calder, Praxíteles, Fidias, Discóbolo, Laocoonte, ecuestre, torso, cera perdida, modelado, vaciado, cariátide, altorrelieve, maqueta, gárgola, cantera, Camille Claudel, Chillida, Carrara'),
intro=['Un cuadro se mira de frente. A una estatua hay que darle la vuelta, y por detrás suele esconder alguna sorpresa. En esta <strong>sopa de letras de arte</strong> puedes rodear dieciséis obras y autores sin que te llame la atención el guardia de la sala.','Los materiales y las herramientas van en el fácil. En el medio están las piezas que salen en los imanes de nevera. El difícil abre el taller, con técnicas, canteras y escultores del siglo XX.'],
h2='Visita guiada',lead='Autor, obra o técnica, con parada breve en cada una.',
defs=D('''Miguel Ángel: decía que era escultor, y pintó la Capilla Sixtina casi a regañadientes.
Donatello: florentino del siglo XV. Su David de bronce lleva sombrero.
Rodin: una de sus primeras figuras parecía tan real que lo acusaron de sacar el molde de una persona.
Bernini: consiguió que el mármol pareciera piel. En su Proserpina, los dedos se hunden en el muslo.
Pedestal: la base. A veces cuesta más que la estatua.
Relieve: figuras que salen de un fondo sin separarse del todo.
Estatua: representa a una persona o un animal, de cuerpo entero.
El Pensador: iba a ser Dante, en lo alto de una puerta. Luego se independizó.
La Piedad: la Virgen con Jesús muerto en brazos. Está en la basílica de San Pedro.
Botero: colombiano. Sus figuras no son gordas, insistía: tienen volumen.
Fundición: donde el bronce líquido llena el molde.
Moái: gigantes de la isla de Pascua. Tienen cuerpo, enterrado hasta los hombros en muchos casos.
Esfinge: la de Guiza tiene cuerpo de león y le falta la nariz.
Venus de Milo: apareció en 1820 en una isla griega, ya sin brazos en su sitio.
Coatlicue: diosa mexica con falda de serpientes. La hallaron en 1790 en el centro de Ciudad de México.
Terracota: barro cocido. De eso es el ejército del primer emperador de China.'''),
cuerpo=[('h','El bloque que nadie quería'),('p','El David mide algo más de cinco metros y salió de un trozo de mármol de <strong>Carrara</strong> que otros dos escultores habían empezado y abandonado. Llevaba décadas estropeándose al aire libre. Miguel Ángel lo aceptó con veintiséis años y tardó unos tres en terminarlo.'),
('h','Una firma en la banda'),('p','Según contó Vasari, Miguel Ángel oyó a unos visitantes atribuirle La Piedad a otro. Volvió de noche y grabó su nombre en la cinta que cruza el pecho de la Virgen. Es la única obra que firmó.'),
('h','Grecia era de colores'),('p','Imaginamos las estatuas antiguas blanquísimas, pero estaban pintadas: labios, ojos, telas con dibujos. El color se perdió con los siglos, y cuando el Renacimiento las desenterró, copió también la ausencia. Algunos museos exponen réplicas a todo color, y desconciertan bastante.'),
('h','Estatuas vivientes'),('p','Uno posa como la palabra que acaba de encontrar y los demás adivinan. El <strong>Discóbolo</strong> cansa mucho. La esfinge es perfecta para el abuelo.')],
rel='Con pinceles en lugar de cincel se sigue en la sopa de letras de la pintura. Los dioses que posaron para Fidias están en la sopa de letras de la antigua Grecia. Y los constructores de la esfinge, en la sopa de letras del antiguo Egipto.',
fr='No tocar las obras. Las preguntas, sí:',tests=['preguntas-de-historia-universal','preguntas-de-quimica-sobre-los-metales','preguntas-de-anatomia','preguntas-de-matematicas-sobre-la-geometria'],
faq=[('¿Cuál es la estatua más alta del mundo?','La Estatua de la Unidad, en India. Mide 182 metros sin contar la base y se inauguró en 2018.'),('¿Qué es la cera perdida?','Una técnica para fundir metal. Se hace un modelo en cera, se cubre con un molde, se derrite la cera y en el hueco se vierte el bronce.'),('¿Qué es una cariátide?','Una columna con forma de mujer. Las más famosas están en la Acrópolis de Atenas.')])

S['acuaticos']=dict(titulo='Sopa de letras de deportes: los acuáticos',slug='sopa-de-letras-de-deportes-los-acuaticos',cat=28,fecha='2027-01-24 17:09:00',
seo=('Sopa de letras de deportes acuáticos para jugar gratis','Sopa de letras de deportes acuáticos gratis: waterpolo, clavados, piragüismo, regata y más, con reglas, récords y tres niveles.','sopa de letras de deportes, sopa de letras deportes acuaticos, sopa de letra de deporte'),
exc='Del crol al esquí acuático: dieciséis palabras para mojarse, y las medallas que nadie alcanza.',
json=J('los deportes acuáticos','natación, surf, vela, remo, buceo, piscina, gorro, aletas, nadador, tabla','waterpolo, clavados, piragüismo, windsurf, esquí acuático, snorkel, flotador, trampolín, crol, mariposa, espalda, relevos, regata, triatlón, apnea, cronómetro','braza, kitesurf, catamarán, timonel, paddle, rafting, bodyboard, bañador, socorrista, corchera, viraje, neopreno, chapuzón, sincronizada, Phelps, Ledecky, plataforma, aguas abiertas, canoa, oleaje'),
intro=['Hay dos maneras de entrar en la piscina: de golpe, o durante veinte minutos y quejándose. Para el segundo grupo, y mientras el agua llega al ombligo, sirve esta <strong>sopa de letras de deportes</strong>.','La parte baja tiene diez palabras y se hace pie. En la honda hay dieciséis, con estilos, tablas y barcos. Mar adentro quedan veinte, para gente que madruga y huele a cloro.'],
h2='Todo lo que flota y lo que se hunde',lead='Deportes, estilos y objetos, con la toalla a mano.',
defs=D('''Waterpolo: siete por lado y nadie puede apoyarse en el fondo, salvo el portero. Lo peor pasa bajo el agua.
Clavados: diez metros de caída y menos de dos segundos para dar vueltas.
Piragüismo: con pala y mirando hacia delante. En el remo se avanza de espaldas.
Windsurf: una tabla que se enamoró de una vela.
Esquí acuático: una lancha, una cuerda y mucha confianza en quien maneja.
Snorkel: tubo, máscara y la espalda quemada por el sol.
Flotador: no es un salvavidas. Junto a un niño tiene que haber un adulto mirando.
Trampolín: flexible, a uno o tres metros. La plataforma es rígida y está más arriba.
Crol: el estilo más rápido. En las pruebas de «libre» lo eligen casi todos.
Mariposa: la más bonita desde la grada y la más cruel desde adentro.
Espalda: el único estilo en el que se sale desde el agua.
Relevos: cuatro nadadores y un solo grito.
Regata: carrera de barcos, a vela o a remo.
Triatlón: nadar es solo el principio. Faltan la bicicleta y la carrera.
Apnea: bajar sin aire. Nunca se practica a solas, ni siquiera en la piscina.
Cronómetro: decide medallas por centésimas.'''),
cuerpo=[('h','El hombre de las 28 medallas'),('p','Michael <strong>Phelps</strong> ganó 28 medallas olímpicas entre 2004 y 2016, 23 de ellas de oro. Ningún otro deportista se le acerca. En Pekín 2008 consiguió ocho oros en unos solos Juegos. Entre las mujeres, Katie <strong>Ledecky</strong> llegó a nueve oros en París 2024.'),
('h','Un estilo que nació de una trampa legal'),('p','En los años treinta, algunos especialistas en braza notaron que el reglamento no prohibía sacar los brazos por encima del agua. Iban más rápido y enfadaban a los demás. La solución fue separarlos: la mariposa se convirtió en estilo aparte en 1952 y debutó en los Juegos de 1956.'),
('h','Olas con medalla'),('p','El surf entró en el programa olímpico en Tokio 2020, que se disputó en 2021. Es un deporte de origen polinesio, y en Hawái lo practicaban los reyes. En la costa norte del Perú, los pescadores montan las olas desde hace siglos sobre caballitos de totora, embarcaciones hechas de junco.'),
('h','Reglas para bañarse tranquilo'),('p','Nada donde haya <strong>socorrista</strong> y nunca a solas. Comprueba la profundidad antes de tirarte de cabeza. Cuando una corriente te aleje de la orilla, no intentes volver de frente: avanza hacia un costado, siguiendo la línea de la costa, y regresa cuando deje de tirar. Si no puedes, flota y pide ayuda.')],
rel='El resto de las pruebas, con antorcha y ceremonia, está en la sopa de letras de los Juegos Olímpicos. Si solo quieres toalla, sombrilla y castillos de arena, ve a la sopa de letras de un día de playa. Y a los que nadan mejor que todos nosotros los tienes en la sopa de letras de animales del mar.',
fr='Sécate las manos y responde:',tests=['preguntas-de-fisica-sobre-la-flotacion','oceanos-del-mundo','preguntas-de-quimica-sobre-el-agua','preguntas-de-anatomia-sobre-el-corazon'],
faq=[('¿Cuáles son los cuatro estilos de natación?','Crol, espalda, braza y mariposa. En muchos países de América, a la braza se le dice pecho.'),('¿Cuánto mide una piscina olímpica?','Cincuenta metros de largo por veinticinco de ancho, con al menos dos de profundidad.'),('¿Natación sincronizada y artística son lo mismo?','Sí. El nombre oficial cambió a natación artística en 2017.')])

S['tolerancia']=dict(titulo='Sopa de letras de valores: la tolerancia',slug='sopa-de-letras-de-valores-la-tolerancia',cat=29,fecha='2027-01-25 06:42:00',
seo=('Sopa de letras de la tolerancia para jugar gratis','Sopa de letras de la tolerancia gratis: empatía, prejuicio, diversidad, mediador y más, con ejemplos de todos los días y tres niveles.','sopa de letras tolerancia, sopa de letras de valores, sopa de letras valores humanos'),
exc='Dieciséis palabras para convivir con quien piensa distinto, incluido ese cuñado, y una frase que Voltaire no dijo.',
json=J('la tolerancia','respeto, diálogo, escuchar, amistad, ideas, culturas, acuerdo, unión, idioma, calma','tolerancia, diversidad, convivencia, paciencia, empatía, diferencia, opiniones, comprensión, prejuicio, estereotipo, inclusión, mediador, discrepar, curiosidad, reconciliar, costumbres','pluralismo, coexistencia, indulgencia, concordia, consenso, armonía, debate, argumento, aceptar, ceder, convicción, xenofobia, racismo, fanatismo, minoría, equidad, tregua, conflicto, interlocutor, Mandela'),
intro=['Es fácil llevarse bien con quien opina lo mismo. Lo interesante empieza cuando alguien le pone piña a la pizza, reza de otra manera o vota al otro partido. Para esos casos existe esta <strong>sopa de letras de valores</strong>.','Las primeras diez son palabras de patio de escuela. Las siguientes sirven para la oficina, el edificio y la cena familiar. En el difícil aparecen también las contrarias, porque hay que saber reconocerlas.'],
h2='Palabras para no pelearse',lead='Con un ejemplo, que es como mejor se entienden.',
defs=D('''Tolerancia: convivir con lo que no compartes sin intentar borrarlo.
Diversidad: que en una mesa de seis haya siete gustos.
Convivencia: el arte de compartir pared.
Paciencia: contar hasta diez, y a veces hasta cuarenta.
Empatía: preguntarte cómo se ve la escena desde la otra silla.
Diferencia: no es un defecto. Es información.
Opiniones: se pueden criticar sin atacar a quien las tiene.
Comprensión: entender no obliga a estar de acuerdo.
Prejuicio: la sentencia que se dicta antes del juicio.
Estereotipo: la etiqueta que se pega a un grupo entero para no conocer a nadie.
Inclusión: no basta con abrir la puerta. Hay que ofrecer un asiento.
Mediador: ayuda a que dos se escuchen y no decide por ninguno.
Discrepar: decir «yo lo veo distinto» y seguir comiendo.
Curiosidad: la forma más barata de viajar.
Reconciliar: volver a hablarse, que cuesta más que dejar de hacerlo.
Costumbres: las propias parecen normales, y las ajenas, raras. A los demás les pasa igual.'''),
cuerpo=[('h','La frase que Voltaire no dijo'),('p','Seguro la has leído: no estoy de acuerdo con lo que dices, pero defenderé tu derecho a decirlo. La escribió Evelyn Beatrice Hall, una biógrafa inglesa, en 1906, para resumir lo que Voltaire pensaba. Él sí publicó, en 1763, un <em>Tratado sobre la tolerancia</em>, después de que un comerciante protestante fuera ejecutado por un crimen que no había cometido.'),
('h','¿Hay que tolerarlo todo?'),('p','El filósofo Karl Popper se lo preguntó en 1945. Advirtió que una sociedad que tolera sin límite a los intolerantes puede acabar en sus manos. Dónde se pone ese límite se sigue debatiendo. En la vida diaria hay una pista útil: una opinión distinta se conversa, y un maltrato se detiene.'),
('h','También es cosa de ingenieros'),('p','En un taller, la tolerancia es el margen de error que admite una pieza para seguir encajando. Sin ese pequeño espacio, los motores se traban. Con las familias ocurre algo muy parecido.'),
('h','El juego del abogado contrario'),('p','Elijan un tema liviano, como perro o gato. Cada uno defiende durante un minuto la postura que <em>no</em> le gusta. Gana quien encuentre el mejor <strong>argumento</strong> del otro lado. Con dos rondas basta para que cambie el tono de cualquier sobremesa.')],
rel='El primer paso, que es llevarse bien con el vecino, está en la sopa de letras de las normas de convivencia. Lo que se siente cuando alguien no nos entiende tiene nombre en la sopa de letras de las emociones. Y para los que se quedan incluso después de discutir, la sopa de letras de la amistad.',
fr='Pónganse de acuerdo en cuál va primero:',tests=['banderas-del-mundo','fronteras-entre-paises','preguntas-biblicas-sobre-la-familia','preguntas-de-historia-universal'],
faq=[('¿Cuándo es el Día Internacional de la Tolerancia?','El 16 de noviembre. Ese día de 1995, los países de la Unesco aprobaron una declaración de principios sobre el tema.'),('¿Tolerar es lo mismo que respetar?','No del todo. Se puede tolerar algo con los dientes apretados. El respeto va más lejos, porque reconoce el valor de la otra persona.'),('¿Cómo se enseña a los niños?','Con el ejemplo, sobre todo. Escuchan cómo hablamos de los demás cuando no están delante.')])

S['aereos']=dict(titulo='Sopa de letras de medios de transporte: los aéreos',slug='sopa-de-letras-de-medios-de-transporte-los-aereos',cat=34,fecha='2027-01-25 10:08:00',
seo=('Sopa de letras de transportes aéreos para jugar gratis','Sopa de letras de medios de transporte aéreos gratis: helicóptero, dirigible, planeador, parapente y más, con historia y tres niveles.','sopa de letras de medios de transporte, sopa de letras de transportes, sopa de letras de transportes aereos'),
exc='Una oveja, un pato y un gallo volaron antes que nosotros: dieciséis palabras del aire, del dirigible al teleférico.',
json=J('los transportes aéreos','avión, globo, cohete, dron, hélice, piloto, vuelo, alas, pista, torre','helicóptero, avioneta, planeador, parapente, dirigible, hidroavión, paracaídas, ala delta, teleférico, aeropuerto, turbina, cabina, despegue, azafata, equipaje, pasaporte','Concorde, Zeppelin, Montgolfier, hermanos Wright, Santos Dumont, Amelia Earhart, turbulencia, altitud, fuselaje, alerones, aterrizaje, escala, caja negra, copiloto, carguero, biplano, transbordador, autogiro, hangar, reactor'),
intro=['Señores pasajeros, abróchense el cinturón. El asiento de en medio tiene derecho a los dos apoyabrazos, y el capitán informa que la <strong>sopa de letras de medios de transporte</strong> despega sin retraso.','El vuelo corto lleva diez palabras. El de media distancia, dieciséis, con aparatos que tienen motor y otros que se las arreglan sin él. El intercontinental incluye pioneros, piezas del avión y una caja que no es del color que dice.'],
h2='Pantalla de salidas',lead='Qué es cada cosa y quién se sube.',
defs=D('''Helicóptero: despega sin pista y se queda quieto en el aire. Por eso rescata gente.
Avioneta: pequeña, ruidosa y con vista para todos.
Planeador: sin motor. Sube buscando corrientes de aire caliente, igual que los buitres.
Parapente: un ala de tela que se pliega y cabe en una mochila.
Dirigible: globo alargado con motor y timón.
Hidroavión: el que usa un lago como pista.
Paracaídas: conviene revisarlo antes, no durante.
Ala delta: triángulo rígido con una persona colgada debajo.
Teleférico: cabinas por un cable. En La Paz y El Alto, en Bolivia, es transporte público de todos los días.
Aeropuerto: el único lugar donde se desayuna cerveza sin que nadie pregunte.
Turbina: traga aire por delante y lo escupe con fuerza por detrás.
Cabina: la de los pilotos va cerrada con llave.
Despegue: el momento en que todos fingen leer.
Azafata: la palabra nombraba a la criada que ayudaba a vestirse a la reina.
Equipaje: tu maleta es negra. Las otras noventa, también.
Pasaporte: la foto nunca se parece, y esa es la idea.'''),
cuerpo=[('h','La primera tripulación'),('p','El 19 de septiembre de 1783, los hermanos <strong>Montgolfier</strong> hicieron subir un globo en Versalles delante del rey. En la canasta iban una oveja, un pato y un gallo. Volaron unos ocho minutos y aterrizaron vivos. Dos meses más tarde se atrevieron los humanos.'),
('h','Doce segundos'),('p','Eso duró el primer vuelo de los <strong>hermanos Wright</strong>, el 17 de diciembre de 1903, en Carolina del Norte. Recorrieron 36 metros, menos que el largo de muchos aviones actuales. Si preguntas en Brasil, te dirán que el pionero fue Alberto <strong>Santos Dumont</strong>, que voló en París en 1906, ante el público y sin ayuda para despegar. La discusión lleva más de un siglo en el aire.'),
('h','Lo que no es lo que parece'),('p','La <strong>caja negra</strong> es de color naranja, para encontrarla más fácil, y en realidad son dos: una graba los datos del vuelo y la otra, las voces. El <strong>autogiro</strong> parece un helicóptero, pero su hélice grande gira sola con el viento. Lo inventó el español Juan de la Cierva, y voló por primera vez en 1923.'),
('h','Para el que tiene miedo'),('p','La turbulencia incomoda mucho más de lo que amenaza: los aviones están hechos para aguantarla. Lo que sí conviene es llevar el cinturón puesto todo el rato, aunque se apague la señal. Y si nada de eso te calma, busca <strong>Zeppelin</strong> en el tablero. Cuando lo encuentres, ya estarán bajando.')],
rel='Si prefieres tener los pies cerca del suelo, viaja con la sopa de letras de medios de transporte terrestres. Los que vuelan sin comprar boleto están en la sopa de letras de aves. Y para seguir subiendo, más allá de las nubes, existe la sopa de letras del universo.',
fr='Durante el vuelo se servirán preguntas:',tests=['preguntas-de-fisica-sobre-la-flotacion','preguntas-de-fisica-sobre-el-movimiento','preguntas-de-fisica-sobre-la-gravedad','capitales-del-mundo'],
faq=[('¿Por qué vuela un avión?','Porque el motor lo empuja hacia delante y las alas desvían el aire hacia abajo. Esa reacción lo sostiene arriba.'),('¿Qué pasó con el Concorde?','Cruzaba el Atlántico en unas tres horas y media, al doble de la velocidad del sonido. Era carísimo de mantener y dejó de volar en 2003.'),('¿Quién fue Amelia Earhart?','La primera mujer que cruzó el Atlántico en solitario, en 1932. Desapareció en el Pacífico en 1937, cuando intentaba dar la vuelta al mundo.')])
