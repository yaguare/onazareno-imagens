def L(s): return [x.strip() for x in s.split(',')]
def J(t,f,m,d,a=10,b=14,c=16): return {"tema":t,"niveles":{"facil":{"lado":a,"palabras":L(f)},"medio":{"lado":b,"palabras":L(m)},"dificil":{"lado":c,"palabras":L(d)}}}
def D(s): return [tuple(x.strip().split(': ',1)) for x in s.strip().split('\n')]
S={}
S['endocrino']=dict(titulo='Sopa de letras del cuerpo humano: el sistema endocrino',slug='sopa-de-letras-del-cuerpo-humano-el-sistema-endocrino',cat=25,fecha='2027-01-25 13:34:00',
seo=('Sopa de letras del sistema endocrino para jugar gratis','Sopa de letras del sistema endocrino gratis: hipófisis, cortisol, melatonina, tiroxina y más, con lo que hace cada una y tres niveles.','sopa de letras del sistema endocrino, sopa de letras del cuerpo humano, sopa de letras sistema endocrino'),
exc='Glándulas pequeñas y mensajes que viajan por la sangre: dieciséis palabras del sistema endocrino, explicadas sin bata.',
json=J('el sistema endocrino','hormona, glándula, sangre, insulina, tiroides, páncreas, sueño, azúcar, ovario, yodo','hipófisis, hipotálamo, suprarrenales, adrenalina, cortisol, melatonina, estrógeno, testosterona, progesterona, glucagón, tiroxina, paratiroides, pineal, crecimiento, metabolismo, receptor','oxitocina, prolactina, aldosterona, noradrenalina, calcitonina, leptina, grelina, eritropoyetina, islotes, Langerhans, corteza, médula, diabetes, hipotiroidismo, homeostasis, secreción, torrente, bocio, timo, vasopresina'),
intro=['Tu cuerpo tiene dos maneras de avisarse las cosas. Los nervios mandan mensajes urgentes. Las hormonas mandan cartas: tardan más, pero llegan a todas partes. Esta <strong>sopa de letras del cuerpo humano</strong> va de los carteros y de las oficinas de correo.','El nivel fácil usa palabras de consultorio. El medio entra glándula por glándula. En el difícil hay hormonas que se encargan del hambre, de la sed y hasta de fabricar glóbulos rojos.'],
h2='Quién manda qué',lead='Glándulas, hormonas y un par de ideas para entenderlas.',
defs=D('''Hipófisis: del tamaño de un guisante, cuelga debajo del cerebro y da órdenes a casi todas las demás.
Hipotálamo: el jefe de la jefa. Vigila la temperatura, el hambre y la sed.
Suprarrenales: dos gorritos, uno encima de cada riñón.
Adrenalina: la del susto. Acelera el corazón antes de que decidas si corres.
Cortisol: sube por la mañana para ponerte en marcha. Con el estrés largo, sube cuando no hace falta.
Melatonina: le dice al cuerpo que ya es de noche. La pantalla del teléfono le discute.
Estrógeno: interviene en la pubertad y también cuida los huesos.
Testosterona: la producen hombres y mujeres, en cantidades muy distintas.
Progesterona: prepara el útero por si hay embarazo.
Glucagón: hace lo contrario que la insulina: sube el azúcar cuando está baja.
Tiroxina: marca el ritmo al que trabaja todo el cuerpo.
Paratiroides: cuatro granitos detrás de la tiroides que controlan el calcio.
Pineal: glándula diminuta con forma de piña, en el centro del cerebro.
Crecimiento: su hormona trabaja sobre todo mientras duermes.
Metabolismo: la suma de todo lo que tu cuerpo gasta y fabrica.
Receptor: la cerradura. Si la célula no la tiene, el mensaje pasa de largo.'''),
cuerpo=[('h','Leonard, catorce años'),('p','En enero de 1922, un chico llamado Leonard Thompson estaba ingresado en un hospital de Toronto. Tenía <strong>diabetes</strong>, que entonces no tenía tratamiento, y pesaba menos de treinta kilos. Fue la primera persona que recibió insulina. La primera inyección no funcionó bien. La segunda, doce días después y con un extracto más puro, sí. Vivió trece años más.'),
('h','Las islas del páncreas'),('p','El páncreas tiene dos trabajos. Uno es digestivo. El otro lo hacen unos grupitos de células repartidos como un archipiélago, que un estudiante alemán, Paul Langerhans, vio al microscopio en 1869. No supo para qué servían. Hoy se llaman <strong>islotes de Langerhans</strong>, y de ahí sale la insulina.'),
('h','Por qué la sal lleva yodo'),('p','La tiroides necesita yodo para trabajar. Cuando falta, se hincha intentando compensarlo, y aparece un bulto en el cuello: el <strong>bocio</strong>. En zonas de montaña, lejos del mar, era muy común. Se resolvió con una idea barata: ponérselo a la sal de mesa.'),
('h','Un truco para acordarse'),('p','Piensa en el termostato de una casa. Mide, compara y enciende o apaga. Las hormonas funcionan igual: cuando hay bastante, la glándula frena sola. A ese equilibrio los médicos lo llaman <strong>homeostasis</strong>. Si algo te preocupa del tuyo, un análisis de sangre dice más que cualquier página, incluida esta.')],
rel='El páncreas también trabaja en la sopa de letras del sistema digestivo. El viaje del oxígeno por esa misma sangre está en la sopa de letras del sistema respiratorio. Y las cerraduras de las que hablamos arriba viven en la membrana, que sale en la sopa de letras de la célula.',
fr='Mensaje recibido. Ahora, a responder:',tests=['preguntas-de-anatomia','preguntas-de-biologia-sobre-el-cuerpo-humano','preguntas-de-biologia-sobre-la-celula','preguntas-de-quimica-organica'],
faq=[('¿Qué es una hormona?','Una sustancia que fabrica una glándula y que viaja por la sangre para dar una orden a otra parte del cuerpo.'),('¿Cuál es la glándula endocrina más grande?','La tiroides suele citarse como la mayor de las que solo son endocrinas. Tiene forma de mariposa y está en el cuello. El páncreas es más grande, pero también es digestivo.'),('¿Las glándulas del sudor son endocrinas?','No. Son exocrinas, porque sueltan el sudor hacia afuera por un conducto. Las endocrinas vierten en la sangre.')])

S['profetas']=dict(titulo='Sopa de letras de la Biblia: los profetas',slug='sopa-de-letras-de-la-biblia-los-profetas',cat=22,fecha='2027-01-25 17:12:00',
seo=('Sopa de letras de los profetas de la Biblia, gratis','Sopa de letras de los profetas gratis: Jeremías, Ezequiel, Débora, Habacuc y más, con el pasaje donde aparece cada uno y tres niveles.','sopa de letras de los profetas, sopa de letras de la biblia, sopa de letras biblicas'),
exc='Hombres y mujeres que dijeron lo que nadie quería oír: dieciséis profetas de la Biblia, cada uno con su cita.',
json=J('los profetas','Isaías, Jonás, Elías, Eliseo, Samuel, Daniel, Amós, Joel, Oseas, Moisés','Jeremías, Ezequiel, Miqueas, Nahúm, Habacuc, Sofonías, Hageo, Zacarías, Malaquías, Abdías, Débora, Hulda, Balaam, Agabo, María, Ahías','visión, rollo, manto, carbón encendido, valle de huesos, calabacera, Nínive, Anatot, Tecoa, langostas, plomada, alfarero, Gomer, Micaías, Semaías, querubines, destierro, remanente, Carmelo, vara de almendro'),
intro=['Casi ninguno se ofreció. Uno dijo que era un niño, otro que no sabía hablar y un tercero compró un pasaje de barco en la dirección contraria. Esta <strong>sopa de letras de la Biblia</strong> pasa lista a los profetas, con excusas incluidas.','Para calentar, los diez que todo el mundo ha oído nombrar. En el nivel medio entran los de los libros cortitos del final del Antiguo Testamento, y también tres mujeres. El difícil pregunta por lo que vieron, tocaron o rompieron.'],
h2='Uno por uno, con su pasaje',lead='Los números siguen la Reina-Valera 1960.',
defs=D('''Jeremías: alegó que era muy joven y no le sirvió de nada (Jeremías 1:6-7).
Ezequiel: vio ruedas llenas de ojos y un valle de huesos secos (1:18 y 37:1).
Miqueas: señaló a la pequeña Belén (Miqueas 5:2).
Nahúm: tres capítulos contra Nínive.
Habacuc: el que se atrevió a preguntarle a Dios hasta cuándo (1:2).
Sofonías: anuncia días terribles y termina con Dios cantando de alegría (3:17).
Hageo: regañó al pueblo por tener casas lindas y el templo en ruinas (1:4).
Zacarías: vio venir a un rey humilde montado en un asno (9:9).
Malaquías: cierra el Antiguo Testamento en las Biblias cristianas.
Abdías: el libro más corto del Antiguo Testamento: 21 versículos.
Débora: profetisa y jueza. Atendía debajo de una palmera (Jueces 4:4-5).
Hulda: cuando apareció el libro perdido de la ley, fueron a consultarla a ella (2 Reyes 22:14).
Balaam: discutió con su asna, y tenía razón la asna (Números 22:28-33).
Agabo: ya en el Nuevo Testamento, avisó de una gran hambre (Hechos 11:28).
María: la hermana de Aarón, con el pandero en la mano (Éxodo 15:20).
Ahías: rasgó su capa nueva en doce pedazos para explicar un reino roto (1 Reyes 11:30).'''),
cuerpo=[('h','Mayores y menores no es una nota'),('p','A Isaías, Jeremías, Ezequiel y Daniel se los llama profetas mayores. A los otros doce, menores. No es que unos valgan más: es cuestión de tamaño. El libro de Isaías tiene 66 capítulos y el de Abdías, uno. Los doce breves cabían juntos en un solo <strong>rollo</strong>.'),
('h','Profetizar con las manos'),('p','Muchas veces no hablaban: actuaban. Jeremías miró trabajar a un <strong>alfarero</strong> y sacó de ahí su mensaje. Isaías anduvo descalzo tres años. Amós vio una <strong>plomada</strong>, la herramienta del albañil para saber si una pared está torcida, y entendió que la torcida era la gente.'),
('h','El pastor que incomodó a los ricos'),('p','Amós lo dejó claro: no era profeta ni hijo de profeta. Cuidaba bueyes y recogía higos silvestres en <strong>Tecoa</strong> (7:14). De allí lo mandaron al norte, a decirles a los poderosos que sus fiestas religiosas no valían nada mientras aplastaran al pobre. Lo invitaron a irse.'),
('h','Para jugar en grupo'),('p','Uno elige un profeta de la lista y lo representa sin hablar: un pez, una capa rota, un carro de fuego. Los demás adivinan. Con Balaam hacen falta dos voluntarios, y el papel de la asna es el mejor.')],
rel='Uno de los cuatro mayores tiene tablero propio, la sopa de letras del libro de Daniel. Elías y Eliseo aparecen entre reyes en la sopa de letras del libro de Reyes. Y al primero de la lista, con zarza y todo, lo encuentras en la sopa de letras de Moisés.',
fr='El que tenga respuestas, que hable ahora:',tests=['preguntas-biblicas-del-antiguo-testamento','preguntas-de-personajes-biblicos','preguntas-biblicas-para-adultos','preguntas-biblicas-para-mujeres'],
faq=[('¿Cuáles son los doce profetas menores?','Primero Oseas, Joel y Amós. Después Abdías, Jonás y Miqueas. Siguen Nahúm, Habacuc y Sofonías, y cierran Hageo, Zacarías y Malaquías.'),('¿Elías escribió algún libro?','No hay ninguno con su nombre. Su historia y la de Eliseo se cuentan en los libros de Reyes.'),('¿Hubo mujeres profetas?','Sí. La Biblia llama profetisa a María, a Débora y a Hulda, y en el Nuevo Testamento a Ana, que estaba en el templo cuando llevaron al niño Jesús.')])

S['granja']=dict(titulo='Sopa de letras de animales: los de la granja',slug='sopa-de-letras-de-animales-los-de-la-granja',cat=21,fecha='2027-01-26 06:44:00',
seo=('Sopa de letras de animales de la granja, gratis','Sopa de letras de animales de la granja gratis: yegua, carnero, codorniz, lechón y más, con algo curioso de cada uno y tres niveles.','sopa de letras de animales, sopa de letras de animales de la granja, sopa de letras de la granja'),
exc='Del gallo a la codorniz: dieciséis animales de la granja, con sus amistades, sus manías y su memoria.',
json=J('los animales de la granja','vaca, cerdo, gallina, caballo, oveja, pato, burro, cabra, conejo, perro','ternero, cordero, carnero, lechón, potro, yegua, gallo, pollito, ganso, pavo, codorniz, abeja, chivo, buey, toro, mula','establo, corral, gallinero, granero, pesebre, ordeño, esquila, herradura, abrevadero, rebaño, tractor, forraje, alfalfa, montura, colmena, incubadora, pastoreo, espantapájaros, Holstein, cencerro'),
intro=['El primero que se levanta es el gallo, y se encarga de que se entere todo el mundo. En esta <strong>sopa de letras de animales</strong> ya amaneció, hay olor a pasto mojado y alguien dejó abierta la puerta del corral.','Hay que juntarlos otra vez. Los diez mansos del nivel fácil vienen solos. Los dieciséis del medio incluyen crías y parejas. En el difícil no queda ni un bicho suelto, porque son las cosas y los lugares de la granja.'],
h2='Recuento en el corral',lead='Uno por uno, para que no falte ninguno.',
defs=D('''Ternero: hijo de vaca. A los pocos minutos de nacer ya intenta ponerse de pie.
Cordero: cría de oveja. Reconoce a su madre por el balido entre cientos.
Carnero: el padre. Los cuernos enroscados no son de adorno.
Lechón: cada uno elige una teta el primer día y después la defiende.
Potro: a la hora de nacer camina, y al día siguiente corre.
Yegua: el embarazo le dura unos once meses.
Gallo: canta antes del amanecer porque tiene reloj interno, no porque vea el sol.
Pollito: pía dentro del huevo antes de salir, y la madre le contesta.
Ganso: mejor alarma que muchos perros. Según la leyenda, unos salvaron Roma.
Pavo: se le ponen azules o rojas la cabeza y el cuello según el humor.
Codorniz: pone huevos chiquitos y manchados.
Abeja: trabaja toda la vida para fabricar una doceava parte de una cucharadita de miel.
Chivo: las pupilas horizontales le dejan ver casi todo el campo a la vez.
Buey: fue el tractor de medio mundo durante miles de años.
Toro: el rojo no lo distingue. Lo que lo molesta es el movimiento.
Mula: hija de burro y yegua, terca con motivo y casi siempre estéril.'''),
cuerpo=[('h','Las vacas tienen mejores amigas'),('p','Una investigadora inglesa, Krista McLennan, midió el pulso de varias vacas mientras estaban encerradas media hora. Con una compañera preferida al lado, el corazón les iba más tranquilo que con una desconocida. Lo que en el campo sabía cualquiera, ahora tiene gráficos.'),
('h','No se olvidan de una cara'),('p','En 2001, un equipo de Cambridge enseñó a unas ovejas a distinguir fotos de otras ovejas. Recordaban cincuenta caras, y dos años después todavía reconocían muchas. Conviene tratarlas bien. También a los cerdos, que en otro experimento aprendieron a mover un cursor en la pantalla con el hocico.'),
('h','El ave más numerosa del planeta'),('p','No es el gorrión ni la paloma. Es la gallina: hay más de dos por cada persona. Desciende de un ave salvaje de las selvas del sudeste asiático que todavía existe, y que vuela mejor que ella.'),
('h','Cada cosa en su sitio'),('p','El caballo va al <strong>establo</strong>, la gallina al gallinero, la abeja a la colmena. ¿Y el conejo? Inventen un nombre entre todos: la palabra que existe es conejera, pero «orejódromo» no está mal. Gana el que haga reír al más serio de la mesa.')],
rel='Los que duermen dentro de la casa están en la sopa de letras de animales domésticos. A los del otro extremo, los que nadie ordeña, los reúne la sopa de letras de animales de la sabana. Y lo que crece al lado del corral se cosecha en la sopa de letras de la huerta.',
fr='Cierra bien la tranquera y contesta:',tests=['preguntas-de-biologia-sobre-los-animales','preguntas-de-biologia-sobre-genetica','preguntas-de-biologia','preguntas-de-fisica-sobre-las-maquinas-simples'],
faq=[('¿Cuántos estómagos tiene una vaca?','Uno solo, dividido en cuatro partes: panza, redecilla, libro y cuajar. Por eso puede sacarle provecho al pasto.'),('¿El caballo duerme de pie?','Dormita de pie, porque puede trabar las patas. Para el sueño profundo necesita echarse un rato.'),('¿Qué diferencia hay entre un buey y un toro?','El buey está castrado. Es más manso y por eso se usaba para arar y tirar de carretas.')])

S['comidaen']=dict(titulo='Sopa de letras en inglés: la comida',slug='sopa-de-letras-en-ingles-la-comida',cat=23,fecha='2027-01-26 10:13:00',
seo=('Sopa de letras en inglés de la comida, gratis online','Sopa de letras de la comida en inglés gratis: breakfast, shrimp, noodles, dessert y más, con traducción, trucos y tres niveles.','sopa de letras en ingles, sopa de letras de la comida en ingles, sopa de letras vocabulario en ingles'),
exc='Dieciséis palabras para leer un menú en inglés sin señalar con el dedo, con traducción y algún truco.',
json=J('la comida en inglés','bread, milk, rice, cheese, soup, eggs, meat, fish, salad, butter','breakfast, lunch, dinner, chicken, sandwich, pepper, sugar, cookie, pancake, noodles, beans, shrimp, beef, pork, cereal, dessert','mushroom, garlic, onion, spinach, lettuce, cucumber, meatballs, gravy, mashed potatoes, scrambled, grilled, leftovers, appetizer, tablespoon, ingredients, flour, vinegar, turkey, mustard, biscuit'),
intro=['Llega el mesero, sonríe y pregunta algo muy rápido. Tú dices «yes» y te traen los huevos de una forma que no esperabas. Esta <strong>sopa de letras en inglés</strong> es para que la próxima vez elijas tú.','El primer tablero es la heladera de casa. El segundo, un día entero de comidas. El tercero ya parece un libro de recetas, con cucharadas, salsas y las sobras de ayer.'],
h2='El menú, traducido',lead='Con la traducción y lo que conviene saber antes de pedir.',
defs=D('''Breakfast: desayuno. Es break + fast, romper el ayuno.
Lunch: almuerzo. En Estados Unidos suele ser rápido y al mediodía.
Dinner: cena, y muchas veces a las seis de la tarde.
Chicken: pollo. Decirle «chicken» a alguien es llamarlo cobarde.
Sandwich: igual en los dos idiomas. Viene de un conde inglés.
Pepper: pimienta y también pimiento. Si es de colores, «bell pepper».
Sugar: azúcar. La S suena como «sh».
Cookie: galleta dulce. La salada es «cracker».
Pancake: panqueque. Va con «syrup».
Noodles: fideos.
Beans: frijoles, porotos, habichuelas: todos caben ahí.
Shrimp: camarón. En inglés, uno o veinte se escriben igual.
Beef: carne de res.
Pork: carne de cerdo.
Cereal: el de la caja. Suena parecido a «serial».
Dessert: postre. Con una sola S en el medio es «desert», el desierto.'''),
cuerpo=[('h','El animal tiene un nombre y el plato, otro'),('p','En el campo es «cow» y en la mesa es «beef». El «pig» se vuelve «pork». La explicación tiene casi mil años: cuando los normandos conquistaron Inglaterra en 1066, los que criaban el ganado hablaban inglés antiguo y los que se lo comían, francés. Cada grupo dejó su palabra.'),
('h','Tres preguntas que te van a hacer'),('p','«How would you like your eggs?»: <strong>scrambled</strong> son revueltos, «over easy» es dados vuelta y con la yema blanda. «For here or to go?»: para comer aquí o para llevar. «Soup or salad?»: dicho rápido suena a «super salad», y mucha gente contesta que sí.'),
('h','Galleta que no es galleta'),('p','Si pides un <strong>biscuit</strong> en Texas, te traen un panecillo tibio, para mojar en <strong>gravy</strong>. Si lo pides en Londres, te traen una galletita para el té. La misma palabra y dos desayunos distintos.'),
('h','Practica con lo que ya tienes'),('p','Pega papelitos con el nombre en inglés en cinco cosas de la cocina. A la semana los quitas y pones otros cinco. Las etiquetas de los envases también enseñan: busca «ingredients» y lee los tres primeros.')],
rel='Aquí no pusimos frutas porque ya tienen su sitio en la sopa de letras de frutas en inglés. Para poner la mesa y saber en qué cuarto estás sirve la sopa de letras de la casa en inglés. Y para llamar a comer a los tíos y primos, la sopa de letras de la familia en inglés.',
fr='Con la barriga llena, vuelve al español:',tests=['preguntas-de-quimica-sobre-la-vida-cotidiana','estados-de-estados-unidos','preguntas-de-biologia-sobre-los-hongos','preguntas-de-fisica-sobre-las-unidades-de-medida'],
faq=[('¿Cómo se pide la cuenta en inglés?','«Can I have the check, please?» en Estados Unidos. En el Reino Unido se dice «bill».'),('¿Qué diferencia hay entre «dinner» y «supper»?','Las dos son cena. «Supper» suena más familiar o de campo, según la región.'),('¿Cómo digo que soy alérgico a algo?','«I’m allergic to…» y el alimento: peanuts, shellfish, milk. Dilo antes de pedir y confirma que te entendieron.')])

S['otono']=dict(titulo='Sopa de letras de otoño: las hojas y la cosecha',slug='sopa-de-letras-de-otono-las-hojas-y-la-cosecha',cat=26,fecha='2027-01-26 13:41:00',
seo=('Sopa de letras de otoño para jugar gratis online','Sopa de letras de otoño gratis: hojarasca, vendimia, bellota, equinoccio y más, con el porqué de los colores y tres niveles.','sopa de letras de otoño, sopa de letras otoño, sopa de letras estaciones del año'),
exc='Hojas que crujen, castañas y bufandas: dieciséis palabras de otoño, y la razón por la que los árboles se ponen rojos.',
json=J('el otoño','hojas, viento, calabaza, castaña, lluvia, bosque, abrigo, maíz, nuez, leña','cosecha, equinoccio, vendimia, bellota, ardilla, migración, hongos, manzanas, rastrillo, espantapájaros, bufanda, niebla, granada, arce, mariposa, hojarasca','clorofila, carotenos, antocianina, caducifolio, mazorca, girasol, membrillo, camote, mosto, cornucopia, crisantemo, hibernación, estornino, monarca, canela, sidra, chimenea, roble, avellana, granero'),
intro=['Hay un día en que sales con camiseta y vuelves buscando un suéter. No sale en el calendario, pero todos lo reconocen. Para ese día está hecha esta <strong>sopa de letras de otoño</strong>, que cruje un poco al pisarla.','Primero, lo que se ve por la ventana. Después, lo que pasa en el campo y en el cielo. Al final, los nombres que explican los colores, junto con membrillos, sidra y un pájaro que vuela en manada.'],
h2='Lo que trae la estación',lead='Para leer con algo caliente en la mano.',
defs=D('''Cosecha: el momento de cobrarle a la tierra el trabajo de todo el año.
Equinoccio: el reparto más justo del año, casi doce horas de luz y doce de oscuridad.
Vendimia: la recolección de la uva. Antes se pisaba con los pies; hoy, casi solo en las fiestas.
Bellota: el fruto del roble, con sombrero incluido.
Ardilla: entierra comida para el invierno y no la encuentra toda. Así planta árboles sin querer.
Migración: el cielo se llena de viajeros con rumbo al calor.
Hongos: salen después de las primeras lluvias. Los del bosque, solo con alguien que sepa.
Manzanas: se guardan meses en un lugar fresco y oscuro.
Rastrillo: junta el montón que alguien va a deshacer de un salto.
Espantapájaros: los cuervos tardan muy poco en perderle el respeto.
Bufanda: sale del cajón antes que el abrigo.
Niebla: una nube que se quedó dormida en el suelo.
Granada: tiene cientos de semillas y mancha como ninguna.
Arce: el de la hoja en la bandera de Canadá.
Mariposa: la monarca elige esta época para bajar hasta México.
Hojarasca: alfombra gratis, abono para la primavera.'''),
cuerpo=[('h','El rojo lo fabrican, el amarillo ya estaba'),('p','En verano la hoja es verde porque la <strong>clorofila</strong> lo tapa todo. Cuando los días se acortan, el árbol deja de producirla, y asoman los amarillos y naranjas que estaban debajo: los carotenos, los mismos de la zanahoria. El rojo es distinto. Es un pigmento que el árbol hace en el último momento, la antocianina, y los científicos todavía discuten para qué.'),
('h','Al revés en el sur'),('p','Cuando en Madrid o en Chicago caen las hojas, en Buenos Aires y Santiago brotan. En el hemisferio norte empieza alrededor del 22 de septiembre. En el sur, alrededor del 20 de marzo. Y cerca del ecuador se habla más de lluvias que de estaciones.'),
('h','Cuatro mil kilómetros con alas de papel'),('p','La <strong>monarca</strong> sale de Canadá y del norte de Estados Unidos y llega a los bosques de oyamel de Michoacán y del Estado de México. La que hace el viaje nunca lo ha hecho antes, y tampoco lo hizo su madre. Suele llegar a principios de noviembre, junto con el Día de Muertos.'),
('h','Una idea para el fin de semana'),('p','Junta hojas de cinco árboles, ponlas debajo de una hoja de papel y pasa un crayón acostado por encima. Aparecen los nervios. Escribe al lado el nombre del árbol, y si no lo sabes, invéntalo hasta averiguarlo.')],
rel='Seis meses antes todo esto era brote: está en la sopa de letras de primavera. Lo que viene después, con guantes, es la sopa de letras de invierno. Y si la calabaza ya tiene cara, te toca la sopa de letras de brujas.',
fr='Entre hoja y hoja, algo para pensar:',tests=['preguntas-de-biologia-sobre-las-plantas','preguntas-de-biologia-sobre-los-hongos','preguntas-de-astronomia-sobre-el-sistema-solar','preguntas-de-quimica-sobre-la-vida-cotidiana'],
faq=[('¿Cuándo empieza el otoño?','En el hemisferio norte, el 22 o 23 de septiembre. En el sur, el 20 o 21 de marzo. Cambia un poco de un año a otro.'),('¿Por qué se caen las hojas?','El árbol cierra el paso entre la hoja y la rama para no perder agua ni energía en el invierno. Con el primer viento, se sueltan.'),('¿Todos los árboles las pierden?','No. Los pinos y muchos otros son perennes: las van cambiando de a poco durante todo el año.')])

S['oceania']=dict(titulo='Sopa de letras de países: Oceanía y sus capitales',slug='sopa-de-letras-de-paises-oceania-y-sus-capitales',cat=27,fecha='2027-01-26 17:16:00',
seo=('Sopa de letras de Oceanía: países y capitales, gratis','Sopa de letras de Oceanía y sus capitales gratis: Kiribati, Canberra, Honiara, Palikir y más, con un dato de cada lugar y tres niveles.','sopa de letras de paises, sopa de letras de oceania, sopa de letras de paises y capitales'),
exc='Catorce países y mucho mar en medio: Oceanía y sus capitales, con el país que se saltó un día y el que no tiene capital.',
json=J('Oceanía y sus capitales','Fiyi, Samoa, Tonga, Nauru, Palaos, Vanuatu, Tuvalu, Suva, Apia, Majuro','Australia, Nueva Zelanda, Kiribati, Micronesia, Islas Marshall, Islas Salomón, Canberra, Wellington, Port Moresby, Honiara, Palikir, Funafuti, Port Vila, Tarawa, Ngerulmud, Nukualofa','Melanesia, Polinesia, Sídney, Melbourne, Auckland, Tasmania, Yaren, Nueva Guinea, atolón, coral, maorí, aborígenes, canguro, koala, bumerán, Uluru, Guam, Tahití, Pacífico, laguna'),
intro=['En casi todos los mapas queda partida en dos, una mitad en cada borde. Quizá por eso nadie se acuerda de sus capitales. Esta <strong>sopa de letras de países</strong> pone a Oceanía en el centro, que ya era hora.','Los nombres cortos van primero: la mitad parecen pasos de baile. En el nivel medio está el resto de los países con sus capitales, y ahí Ngerulmud no perdona. El difícil añade regiones, ciudades famosas y algún animal que salta.'],
h2='Isla por isla',lead='Países y capitales, con algo para recordarlos.',
defs=D('''Australia: el único país que ocupa casi un continente entero.
Nueva Zelanda: tiene bastantes más ovejas que personas.
Kiribati: se pronuncia «kíribas» y tiene islas en los cuatro hemisferios.
Micronesia: cuatro estados y más de seiscientas islas, casi todas diminutas.
Islas Marshall: aquí está el atolón Bikini, el que le dio nombre al traje de baño.
Islas Salomón: las bautizó un español, Álvaro de Mendaña, pensando en las minas del rey.
Canberra: la eligieron para que no pelearan Sídney y Melbourne.
Wellington: la capital más al sur de todos los países independientes, y muy ventosa.
Port Moresby: capital de Papúa Nueva Guinea.
Honiara: capital de las Salomón, en la isla de Guadalcanal.
Palikir: capital de Micronesia, en una isla donde llueve casi a diario.
Funafuti: capital de Tuvalu. Entre vuelo y vuelo, en la pista se juega al fútbol.
Port Vila: capital de Vanuatu.
Tarawa: capital de Kiribati, un atolón largo y muy delgado.
Ngerulmud: capital de Palaos. Viven allí unos pocos cientos de personas.
Nukualofa: capital de Tonga. En tongano se escribe con un apóstrofo: Nuku’alofa.'''),
cuerpo=[('h','El viernes que no existió'),('p','En Samoa, después del jueves 29 de diciembre de 2011 vino el sábado 31. El gobierno decidió cambiar de lado en la línea internacional de fecha para tener el mismo calendario que Australia y Nueva Zelanda, sus grandes socios. Quien cumplía años el 30 tuvo que esperar un año más.'),
('h','Un país sin capital'),('p','<strong>Nauru</strong> mide 21 kilómetros cuadrados y se recorre en bicicleta en una mañana. No tiene capital oficial. Las oficinas del gobierno están en el distrito de Yaren, y por eso muchas listas la ponen a ella.'),
('h','Vivir de dos letras'),('p','A Tuvalu le tocó en internet la terminación .tv. A las empresas de televisión y de video les encanta, y pagan por usarla. Para un país de unos diez mil habitantes, ese alquiler es una parte importante del presupuesto.'),
('h','Las tres familias de islas'),('p','<strong>Melanesia</strong>, al oeste, reúne Fiyi, Vanuatu, las Salomón y Papúa Nueva Guinea. Micronesia, al norte, son las islas pequeñas. <strong>Polinesia</strong> forma un triángulo enorme entre Hawái, Nueva Zelanda y la isla de Pascua. Con eso en la cabeza, el mapa deja de ser un puñado de puntos.')],
rel='Subiendo hacia el noroeste empieza la sopa de letras de Asia y sus capitales. Si prefieres cruzar el océano entero, al otro lado está la sopa de letras de América del Sur. Y para ver lo que hay debajo de tanta agua, la sopa de letras de animales del mar.',
fr='De isla en isla, con preguntas:',tests=['paises-de-oceania','islas-y-archipielagos','oceanos-del-mundo','paises-mas-pequenos-del-mundo'],
faq=[('¿Cuántos países tiene Oceanía?','Catorce estados independientes. Además hay territorios que dependen de otros países, como Guam o la Polinesia Francesa.'),('¿La capital de Australia es Sídney?','No, es Canberra. Sídney es la más famosa, pero la capital se construyó aparte, a mitad de camino con Melbourne.'),('¿Se dice Oceanía o Australia?','Australia es el país y la masa de tierra más grande. Oceanía es la región entera, con las islas.')])

S['panaderia']=dict(titulo='Sopa de letras de comidas: la panadería',slug='sopa-de-letras-de-comidas-la-panaderia',cat=24,fecha='2027-01-27 06:31:00',
seo=('Sopa de letras de la panadería para jugar gratis','Sopa de letras de la panadería gratis: bolillo, brioche, hogaza, medialuna y más, con el origen de cada pan y tres niveles.','sopa de letras de comidas, sopa de letras de la panaderia, sopa de letras de panes'),
exc='Bolillos, hogazas y medialunas recién salidos del horno: dieciséis palabras de panadería y de dónde viene cada pan.',
json=J('la panadería','harina, levadura, masa, horno, trigo, agua, bollo, corteza, miga, centeno','baguette, croissant, bolillo, telera, chapata, hogaza, trenza, brioche, focaccia, rosquilla, empanada, panadero, hojaldre, medialuna, bandeja, fermento','gluten, fermentación, masa madre, sarraceno, espelta, salvado, sémola, rodillo, tamiz, greñado, marraqueta, pumpernickel, pandebono, almojábana, chipa, pan de muerto, ajonjolí, amapola, mantecada, cachito'),
intro=['Son las cinco de la mañana y en toda la cuadra hay una sola luz encendida. Huele a pan. En esta <strong>sopa de letras de comidas</strong> se entra por la puerta de atrás, con delantal y sin tocar nada caliente.','El nivel fácil es la lista de la compra del panadero. El medio es el mostrador a las ocho. En el difícil hay panes de Chile, de Colombia, de Paraguay, de Alemania y uno que solo se hornea para los difuntos.'],
h2='En el mostrador',lead='Toma una pinza y una charola, que empezamos.',
defs=D('''Baguette: en francés significa varita. Por fuera cruje, y ahí está la gracia.
Croissant: nació en Austria y se hizo famoso en París.
Bolillo: el pan de las tortas en México. También se lo dan a quien se llevó un susto.
Telera: prima del bolillo, más plana y con dos rayas encima.
Chapata: parece antigua y no lo es. La creó un panadero italiano en 1982.
Hogaza: grande, redonda y para varios días.
Trenza: tres tiras de masa y un poco de paciencia.
Brioche: mantequilla y huevo sin remordimientos.
Focaccia: italiana, plana, con aceite, y con los hoyitos de los dedos.
Rosquilla: el agujero ayuda a que se cocine parejo.
Empanada: cada país jura que la suya es la original.
Panadero: cena cuando los demás desayunan.
Hojaldre: capas y más capas. Entre una y otra, mantequilla.
Medialuna: la del café con leche en Buenos Aires y Montevideo.
Bandeja: sale llena y vuelve con migas.
Fermento: bichitos invisibles que inflan la masa mientras tú duermes.'''),
cuerpo=[('h','Más viejo que la agricultura'),('p','En 2018, unos arqueólogos que excavaban en Jordania anunciaron que habían encontrado migas quemadas de pan sin levadura. Tenían unos catorce mil años. Es decir: la gente ya horneaba con cereales silvestres miles de años antes de aprender a sembrarlos.'),
('h','Un pan con pasaporte cultural'),('p','Desde 2022, el saber hacer de la baguette está en la lista del patrimonio inmaterial de la Unesco. Solo lleva harina, agua, sal y levadura o <strong>masa madre</strong>. Con los mismos cuatro ingredientes, dos panaderías de la misma calle hacen dos panes distintos, y cada vecino tiene su favorita.'),
('h','Por qué huele tan bien'),('p','Cuando la corteza pasa de unos 140 grados, los azúcares y las proteínas de la harina reaccionan entre sí y aparecen cientos de sustancias aromáticas. Es lo mismo que le pasa a la carne en la parrilla y al café al tostarse. Los cortes que se le hacen a la barra antes de entrar, el <strong>greñado</strong>, dejan que se abra por donde uno quiere.'),
('h','Para que dure'),('p','No lo guardes en la nevera: allí se pone duro más rápido. Mejor en bolsa de tela o de papel, o rebanado en el congelador. Y si ya está duro, hay medio recetario esperándolo: migas, torrijas, capirotada, budín.')],
rel='Con lo que sale de aquí se arma buena parte de la sopa de letras del desayuno. Para el que pidió algo con crema está la sopa de letras de postres y dulces. Y la masa, estirada y con tomate, reaparece en la sopa de letras de la cocina italiana.',
fr='Mientras leva la masa, responde:',tests=['preguntas-de-quimica-sobre-la-vida-cotidiana','preguntas-de-fisica-sobre-el-calor','preguntas-de-biologia-sobre-los-hongos','paises-de-europa'],
faq=[('¿Qué es la masa madre?','Harina y agua que fermentan solas gracias a levaduras y bacterias del ambiente. Se alimenta con más harina y puede durar años.'),('¿Qué panes no llevan gluten?','Los de maíz, arroz, yuca o trigo sarraceno puros. El sarraceno, a pesar del nombre, no es trigo. Quien sea celíaco debe mirar que el envase lo certifique.'),('¿Por qué algunos panes llevan una cruz arriba?','Es un corte para que la masa crezca sin romperse. Mucha gente lo hace también por devoción.')])
