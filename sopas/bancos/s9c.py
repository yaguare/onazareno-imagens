def L(s): return [x.strip() for x in s.split(',')]
def J(t,f,m,d,a=10,b=14,c=16): return {"tema":t,"niveles":{"facil":{"lado":a,"palabras":L(f)},"medio":{"lado":b,"palabras":L(m)},"dificil":{"lado":c,"palabras":L(d)}}}
def D(s): return [tuple(x.strip().split(': ',1)) for x in s.strip().split('\n')]
S={}
S['saludos']=dict(titulo='Sopa de letras en inglés: los saludos',slug='sopa-de-letras-en-ingles-los-saludos',cat=23,fecha='2027-01-18 06:44:00',
seo=('Sopa de letras de saludos en inglés para jugar gratis','Sopa de letras de saludos en inglés gratis: good evening, take care, what’s up y más, con traducción, cuándo se usan y tres niveles.','sopa de letras saludos en ingles, sopa de letras en ingles'),
exc='Cómo saludar y despedirse en inglés sin sonar a libro: dieciséis frases, con su traducción y su momento.',
json=J('los saludos en inglés','hello, thanks, please, sorry, morning, night, welcome, friend, smile, name','good morning, goodbye, how are you, see you later, good night, good evening, nice to meet you, take care, excuse me, good luck, long time no see, what’s up, have a nice day, cheers, likewise, handshake','greetings, farewell, how is it going, pleased, stranger, introduce, mister, sincerely, regards, afternoon, howdy, hey there, so far so good, catch you later, same here, not bad, my pleasure, you bet, no worries, bless you'),
intro=['Los primeros diez segundos de una conversación son siempre iguales, y por eso vale la pena tenerlos listos. Esta <strong>sopa de letras en inglés</strong> esconde frases completas, sin espacios, para saludar en la puerta, en el ascensor y en la entrevista.','Comienza con palabras sueltas. Continúa con dieciséis fórmulas de todos los días. En la última parada están las que dice la gente cuando ya tiene confianza.'],
h2='Qué quiere decir y cuándo se dice',lead='En el tablero van pegadas. Al hablar, casi también.',
defs=D('''Good morning: buenos días, hasta el mediodía.
Goodbye: adiós. Suena un poco definitivo. Entre amigos basta con <em>bye</em>.
How are you: cómo estás. La respuesta esperada es corta: <em>good, and you?</em>
See you later: nos vemos, aunque no haya ningún plan de verse.
Good night: solo para irse a dormir o despedirse. Nunca para llegar.
Good evening: este es el «buenas noches» de cuando llegas.
Nice to meet you: mucho gusto. Se usa la primera vez. Después es <em>nice to see you</em>.
Take care: cuídate. Cierra una llamada con cariño.
Excuse me: con permiso, o disculpe para llamar la atención de alguien.
Good luck: suerte.
Long time no see: ¡tanto tiempo! La gramática no cierra, y a nadie le importa.
What’s up: qué hay. Se contesta <em>not much</em>.
Have a nice day: que tengas un buen día. Lo oirás en cada caja del supermercado.
Cheers: salud, al brindar. En Inglaterra también es «gracias».
Likewise: igualmente. Sirve para devolver casi cualquier cortesía.
Handshake: el apretón de manos. Firme, breve y sin sacudir.'''),
cuerpo=[('h','La trampa de how are you'),('p','En muchos países hispanos, esa pregunta abre una charla de diez minutos. En Estados Unidos suele ser un saludo y nada más. Hay quien la hace sin dejar de caminar. No es mala educación: funciona como nuestro «¿qué tal?» de pasillo. Si alguien quiere saber de verdad, dirá <em>how have you been?</em> y se detendrá.'),
('h','Adiós escondía una oración'),('p','<em>Goodbye</em> es lo que quedó de <em>God be with ye</em>, Dios sea contigo, después de siglos de decirlo rápido. Nuestro «adiós» hizo el mismo recorrido desde «a Dios seas». Dos idiomas, la misma despedida.'),
('h','Beso, abrazo o mano'),('p','Lo más difícil no son las palabras. En Estados Unidos, en un encuentro de trabajo se da la mano, y entre amigos, un abrazo corto. El beso en la mejilla desconcierta a más de uno. Ante la duda, espera medio segundo y copia lo que haga la otra persona.'),
('h','Ensayo general'),('p','Dos jugadores y tres escenas: una fiesta, una entrevista y un reencuentro en el aeropuerto. Solo se pueden usar frases ya encontradas. El que diga <em>good night</em> al entrar a la fiesta vuelve a empezar.')],
rel='Una vez que te presentaste, te preguntarán por los tuyos: practica con la sopa de letras de la familia en inglés. Para dar tu teléfono está la sopa de letras de los números en inglés. Y si prefieres repasar desde el principio, la sopa de letras en inglés tiene las palabras básicas.',
fr='Nice to meet you. Ahora, preguntas en español:',tests=['estados-de-estados-unidos','california','nueva-york','ciudades-mas-pobladas-del-mundo'],
faq=[('¿Cómo se responde a thank you?','You’re welcome es la forma clásica. No problem, my pleasure y you bet son más relajadas.'),('¿Good evening o good night?','Good evening para llegar y good night para irse. Las dos se traducen como buenas noches.'),('¿Howdy se usa de verdad?','Sí, sobre todo en Texas y en el sur. Es una forma corta de how do ye.')])

S['campamento']=dict(titulo='Sopa de letras de verano: el campamento',slug='sopa-de-letras-de-verano-el-campamento',cat=26,fecha='2027-01-18 10:13:00',
seo=('Sopa de letras de verano: el campamento, gratis','Sopa de letras de verano sobre el campamento, gratis: cantimplora, brújula, luciérnaga y más, con consejos y tres niveles.','sopa de letras de verano, sopa de letras de campamento, sopa de letras vacaciones'),
exc='Carpa, brújula y malvaviscos: dieciséis palabras de campamento, cómo apagar bien la fogata y qué hacer si te pierdes.',
json=J('el campamento','carpa, fogata, mochila, bosque, linterna, lago, cuerda, mapa, leña, noche','malvavisco, cantimplora, estacas, brújula, saco de dormir, luciérnaga, excursión, repelente, hamaca, guitarra, estrellas, sendero, nevera, navaja, guardabosques, silbato','botiquín, impermeable, senderismo, campista, toldo, parrilla, canoa, binoculares, mosquitero, pedernal, colchoneta, hornillo, rocío, huellas, mirador, cascada, ceniza, brasas, constelación, refugio'),
intro=['Dos horas para armar la carpa, una para encender el fuego y un segundo para descubrir que nadie trajo el abrelatas. La <strong>sopa de letras de verano</strong> se muda al bosque, donde no hay señal y tampoco hace falta.','En el fácil está lo que entra en una mochila escolar. En el medio, lo que separa una buena noche de una mala. El difícil lo resuelve el que siempre lleva una bolsa de más, por si acaso.'],
h2='La lista antes de salir',lead='Táchalas en el tablero y, de paso, en el equipaje.',
defs=D('''Malvavisco: dorado por fuera y líquido por dentro. O en llamas, según el cocinero.
Cantimplora: llénala antes de tener sed.
Estacas: siempre falta una.
Brújula: la aguja apunta al norte magnético, que está cerca del otro norte, pero no es el mismo.
Saco de dormir: mira para qué temperatura sirve. En la montaña refresca hasta en julio.
Luciérnaga: su luz casi no produce calor. Con ella se buscan pareja.
Excursión: volver también cuenta, así que guarda la mitad de las fuerzas.
Repelente: primero el protector solar y después este.
Hamaca: entre dos árboles gruesos y a la altura de una silla.
Guitarra: alguien sabrá tres acordes. Con eso alcanza para la noche entera.
Estrellas: lejos de la ciudad aparecen miles que habías olvidado.
Sendero: no salirse protege las plantas, y también a ti.
Nevera: lo último que vas a comer, abajo. Lo primero, arriba.
Navaja: la usan los adultos, y se guarda cerrada.
Guardabosques: conoce el pronóstico, los animales y el mejor lugar para acampar. Pregúntale.
Silbato: tres pitidos seguidos piden auxilio en casi cualquier parte.'''),
cuerpo=[('h','Cómo se apaga una fogata'),('p','Agua, remover con un palo, más agua. Después acerca el dorso de la mano, sin tocar. Si todavía sientes calor, no está apagada. La tierra sola no sirve, porque las <strong>brasas</strong> aguantan horas debajo. Y antes de encenderla, averigua si está permitido: en días secos o con viento, la mejor fogata es la que no se hace.'),
('h','Dentro de la carpa, solo gente'),('p','Ni <strong>hornillo</strong>, ni parrilla, ni calentador a gas, aunque llueva o haga frío. Producen monóxido de carbono, que no huele y puede matar a quien duerme. La comida tampoco se queda adentro, donde llama a los animales: va en el auto o en un recipiente cerrado.'),
('h','Si te pierdes, abraza un árbol'),('p','Es lo que se les enseña a los niños en muchos parques, y a los adultos nos vendría igual de bien. Quien se queda quieto aparece antes que quien camina sin rumbo. Haz ruido, ponte algo de color y espera. Conviene que alguien en la ciudad sepa adónde fuiste y qué día vuelves.'),
('h','Un clásico con receta impresa'),('p','Galleta, chocolate y malvavisco tostado: en Estados Unidos se llama <em>s’more</em>, de <em>some more</em>, «un poco más». Las Girl Scouts publicaron la receta en 1927, y desde entonces nadie ha comido uno solo.')],
rel='Si prefieres arena en los zapatos en vez de hojas, juega la sopa de letras de un día de playa. Los vecinos de la carpa que zumban están en la sopa de letras de los insectos del jardín, y los que miran desde lejos, en la sopa de letras de mamíferos.',
fr='Alrededor del fuego siempre hay quien pregunta:',tests=['preguntas-de-astronomia-sobre-el-sistema-solar','preguntas-de-quimica-sobre-el-fuego','lagos-y-lagunas','montanas-de-america'],
faq=[('¿Qué se lleva a un primer campamento?','Carpa, saco de dormir, linterna con pilas de repuesto, agua, abrigo, impermeable y botiquín. Prueba a armar la carpa en casa antes de irte.'),('¿Dónde conviene poner la carpa?','En un terreno plano y algo elevado, lejos de la orilla de ríos y de ramas secas que puedan caer.'),('¿Cuándo hay lluvia de estrellas en verano?','Las Perseidas se ven cada año alrededor del 12 de agosto, y son las favoritas de los campistas del hemisferio norte.')])

S['colonial']=dict(titulo='Sopa de letras de historia: la época colonial',slug='sopa-de-letras-de-historia-la-epoca-colonial',cat=27,fecha='2027-01-18 13:41:00',
seo=('Sopa de letras de la época colonial para jugar gratis','Sopa de letras de la época colonial gratis: virreinato, encomienda, galeón, Potosí y más, explicadas en una línea y con tres niveles.','sopa de letras epoca colonial, sopa de letra de historia, sopa de letras de historia'),
exc='Virreyes, galeones y minas de plata: la América española en dieciséis palabras, con lo que se construyó y a costa de quién.',
json=J('la época colonial','virrey, barco, iglesia, plaza, plata, hacienda, mina, cabildo, colonia, campana','virreinato, audiencia, encomienda, criollo, mestizo, galeón, Potosí, mita, misiones, convento, añil, tributo, esclavitud, Inquisición, pirata, gobernador','Nueva España, Nueva Granada, Río de la Plata, Zacatecas, Cartagena, Manila, contrabando, corregidor, peninsular, barroco, alcabala, aduana, quinto real, trapiche, cimarrón, palenque, pulpería, escribano, carabela, Acapulco'),
intro=['Tres siglos caben mal en una clase de cuarenta minutos. Tampoco caben en un tablero, pero esta <strong>sopa de letras de historia</strong> sirve para ordenar las palabras que quedaron sueltas: quién mandaba, quién pagaba y qué viajaba en los barcos.','El primer nivel dibuja la plaza de cualquier ciudad de entonces. El segundo explica cómo funcionaba el sistema. El tercero está lleno de lugares y de impuestos.'],
h2='Glosario de tres siglos',lead='Breve, y sin adornar lo que no lo merece.',
defs=D('''Virreinato: un territorio inmenso gobernado en nombre del rey.
Audiencia: el tribunal, que de paso vigilaba al virrey.
Encomienda: se entregaba un grupo de indígenas a un español, que cobraba su trabajo o sus bienes a cambio de «protegerlos». El abuso fue la norma.
Criollo: hijo de españoles nacido en América. Rico muchas veces, y casi siempre lejos de los cargos altos.
Mestizo: de familia indígena y europea.
Galeón: carga, cañones y tres meses de galleta dura.
Potosí: el cerro de plata, en la actual Bolivia.
Mita: turnos de trabajo forzado en las minas. El nombre era quechua y venía de antes, pero los incas no la usaban así.
Misiones: pueblos organizados por religiosos. Las jesuitas del Paraguay son las más recordadas.
Convento: también escuela, hospital y repostería.
Añil: tinte azul de Centroamérica que en Europa valía una fortuna.
Tributo: lo que cada comunidad indígena debía pagar a la Corona.
Esclavitud: millones de africanos fueron traídos a América a la fuerza. Sostuvo haciendas, minas y casas enteras.
Inquisición: perseguía lo que consideraba herejía. Tuvo sedes en Lima, México y Cartagena.
Pirata: atacaba por su cuenta. El corsario hacía lo mismo, con permiso de su rey.
Gobernador: mandaba en una provincia y rendía cuentas, en teoría.'''),
cuerpo=[('h','Vale un Potosí'),('p','A comienzos del siglo XVII vivían allí unas 160.000 personas, a cuatro mil metros de altura. Pocas ciudades del mundo eran más grandes. De ese cerro y de las minas mexicanas, como <strong>Zacatecas</strong>, salía la plata del real de a ocho, una moneda que se aceptaba de Sevilla a China. Fue tan común que circuló legalmente en Estados Unidos hasta 1857. Los que bajaban al socavón no vieron casi nada de esa riqueza.'),
('h','El barco que unía tres continentes'),('p','Durante dos siglos y medio, el galeón de <strong>Manila</strong> cruzó el Pacífico hasta <strong>Acapulco</strong>. Llevaba plata y traía seda, porcelana y especias. Las mercancías seguían a lomo de mula hasta Veracruz y, de ahí, a España.'),
('h','Los que se fueron libres'),('p','Al esclavizado que escapaba se le decía <strong>cimarrón</strong>. Muchos fundaron pueblos fortificados, los <strong>palenques</strong>. Uno de ellos, San Basilio, cerca de <strong>Cartagena</strong>, logró que la Corona reconociera su libertad. Sigue habitado y conserva una lengua propia, el palenquero.'),
('h','Busca lo que quedó'),('p','Piensa en tu ciudad, o en la de tus padres: una plaza cuadrada, una iglesia en un costado, calles en cuadrícula. Señálalo en un mapa. Es probable que alguien lo haya trazado con una cuerda hace cuatrocientos años.')],
rel='Cómo terminó esta historia, con campanas y curas rebeldes, está en la sopa de letras de la independencia de México. La chispa que llegó de París, en la sopa de letras de la Revolución francesa. Y el imperio que dejó el latín y el derecho, en la sopa de letras del Imperio romano.',
fr='Levanten anclas, que hay más preguntas a bordo:',tests=['preguntas-de-historia-universal','cordillera-de-los-andes','estrechos-y-canales','provincias-de-espana'],
faq=[('¿Cuántos virreinatos hubo en la América española?','Cuatro. Nueva España y Perú, en el siglo XVI, y Nueva Granada y Río de la Plata, en el XVIII.'),('¿Cuánto duró la época colonial?','Unos trescientos años en la mayor parte del continente. Cuba y Puerto Rico siguieron bajo España hasta 1898.'),('¿Cuál fue la primera universidad de América?','Santo Domingo reclama ese título, con fecha de 1538. Lima y México tienen las suyas desde 1551.')])

S['italiana']=dict(titulo='Sopa de letras de comidas: la cocina italiana',slug='sopa-de-letras-de-comidas-la-cocina-italiana',cat=24,fecha='2027-01-18 17:18:00',
seo=('Sopa de letras de comida italiana para jugar gratis','Sopa de letras de comida italiana gratis: ñoquis, carbonara, tiramisú, focaccia y más, con su historia y tres niveles.','sopa de letras de comidas, sopa de letras de comida italiana'),
exc='Ñoquis, carbonara y tiramisú: dieciséis palabras de la cocina italiana y las reglas que una nonna no perdona.',
json=J('la cocina italiana','pizza, pasta, queso, tomate, aceite, lasaña, pesto, vino, helado, risotto','espagueti, ravioles, ñoquis, tiramisú, mozzarella, parmesano, albahaca, carbonara, boloñesa, focaccia, capuchino, prosciutto, antipasto, bruschetta, canelones, panettone','minestrone, ricotta, gorgonzola, mascarpone, ossobuco, polenta, calzone, farfalle, fettuccine, rigatoni, tagliatelle, caprese, cannoli, stracciatella, mortadela, amatriciana, orégano, balsámico, al dente, espresso'),
intro=['El agua hierve, alguien grita desde la cocina que en ocho minutos se come y nadie está sentado todavía. Bienvenido a una <strong>sopa de letras de comidas</strong> con mantel a cuadros.','Con el nivel fácil se arma un almuerzo. El medio es el menú completo, del antipasto al postre. En el difícil hay formas de pasta suficientes para discutir hasta la cena.'],
h2='El menú, plato por plato',lead='Las reglas son de allá. En tu casa, manda quien cocina.',
defs=D('''Espagueti: no se corta con cuchillo. Se enrolla, y el que salpica paga.
Ravioles: sobrecitos con sorpresa.
Ñoquis: de papa. En Argentina, Uruguay y Paraguay se comen el día 29, con un billete debajo del plato.
Tiramisú: «levántame». El café y el huevo hacen lo suyo.
Mozzarella: la original se hace con leche de búfala, cerca de Nápoles.
Parmesano: madura un año como mínimo. La cáscara le da sabor a la sopa.
Albahaca: se rompe con los dedos y se agrega al final.
Carbonara: huevo, queso, pimienta y carne de cerdo curada. Crema, jamás.
Boloñesa: en Bolonia la sirven con tagliatelle y miran raro al que pide espagueti.
Focaccia: pan plano con aceite, sal y huellas de dedos.
Capuchino: por la mañana. Después del almuerzo te delata como turista.
Prosciutto: jamón curado, en lonjas que dejan pasar la luz.
Antipasto: lo que va antes de la comida, y a menudo la reemplaza.
Bruschetta: se dice «brusketa». Pan tostado, ajo y tomate.
Canelones: tubos rellenos, gratinados y peligrosamente calientes.
Panettone: de Milán para todas las Navidades del mundo.'''),
cuerpo=[('h','Patrimonio de la humanidad, con pan incluido'),('p','En diciembre de 2025, la Unesco incorporó la cocina italiana a su lista de patrimonio inmaterial. No premió una receta: reconoció la costumbre de cocinar juntos, aprovechar las sobras y sentarse a la mesa sin apuro. El arte de los pizzeros napolitanos ya estaba allí desde 2017.'),
('h','El tomate llegó tarde'),('p','Es americano. Cruzó el océano en el siglo XVI, y en Italia lo miraron con desconfianza durante mucho tiempo, como planta de adorno. La salsa roja que hoy parece eterna se hizo popular siglos después. Tampoco la papa de los <strong>ñoquis</strong> ni el maíz de la <strong>polenta</strong> existían allí en tiempos de los romanos.'),
('h','¿Una pizza para la reina?'),('p','Se cuenta que en 1889 un pizzero de Nápoles le sirvió a la reina Margarita una con los colores de la bandera: tomate, mozzarella y albahaca. La historia es preciosa, y los historiadores no están nada convencidos. La pizza, mientras tanto, sigue llamándose así.'),
('h','Al dente, en la práctica'),('p','Prueba la pasta dos minutos antes de lo que dice el paquete. Debe ofrecer una resistencia mínima en el centro. Guarda una taza del agua de cocción: tiene almidón y une la salsa mejor que cualquier crema.')],
rel='Para el cierre hay carrito de dulces en la sopa de letras de postres y dulces. Ollas, cuchillos y verbos de receta te esperan en la sopa de letras de cocina. Y qué servir en las copas lo decides en la sopa de letras de bebidas.',
fr='Mientras se enfría la lasaña, contesta:',tests=['paises-de-europa','preguntas-de-quimica-sobre-la-vida-cotidiana','volcanes','capitales-a-orillas-de-rios'],
faq=[('¿Por qué se comen ñoquis los 29?','Era fin de mes y quedaba poco dinero, y la papa y la harina son baratas. También se habla de un santo, Pantaleón. El billete bajo el plato es para llamar a la prosperidad.'),('¿Los espaguetis los trajo Marco Polo de China?','No. En Sicilia ya se hacía pasta seca más de un siglo antes de su viaje.'),('¿Qué diferencia hay entre fettuccine y tagliatelle?','Muy poca. Las dos son cintas al huevo. Fettuccine es el nombre de Roma, y tagliatelle, el de Bolonia.')])

S['cuentos']=dict(titulo='Sopa de letras de literatura: los cuentos clásicos',slug='sopa-de-letras-de-literatura-los-cuentos-clasicos',cat=33,fecha='2027-01-19 06:31:00',
seo=('Sopa de letras de cuentos clásicos para jugar gratis','Sopa de letras de cuentos clásicos gratis: Cenicienta, Rapunzel, Pinocho y más, con quién escribió cada uno y tres niveles.','sopa de letras de cuentos clasicos, sopa de letras de literatura'),
exc='Cenicienta, Pulgarcito, la Sirenita: dieciséis palabras de cuento, quién los escribió y los finales que nadie te contó.',
json=J('los cuentos clásicos','lobo, princesa, castillo, hada, bosque, reina, ogro, rana, zapato, gigante','Cenicienta, Caperucita, Pulgarcito, Rapunzel, Blancanieves, Hansel, Gretel, Pinocho, Sirenita, Aladino, madrastra, calabaza, hechizo, guisante, habichuelas, moraleja','Perrault, Grimm, Andersen, Collodi, Sherezade, Barba Azul, Rumpelstiltskin, Gato con Botas, flautista, Hamelín, Ricitos, ruiseñor, cerillera, soldadito, rueca, manzana, espejo, Simbad, Alí Babá, patito feo'),
intro=['Había una vez un tablero lleno de letras, y nadie en el reino sabía dónde estaba escondida la princesa. Esta <strong>sopa de letras de literatura</strong> tiene lobos, zapatos perdidos y por lo menos una abuela en peligro.','El nivel fácil se puede resolver en pijama. En el medio están los personajes con nombre. El difícil es para el que se queda leyendo cuando el niño ya se durmió, y sabe quién era Collodi.'],
h2='Lo que quizá no recuerdas de cada cuento',lead='Las versiones originales tenían menos canciones.',
defs=D('''Cenicienta: hay relatos parecidos en todo el mundo. Uno chino, del siglo IX, ya incluía el zapato.
Caperucita: en la versión de Perrault, el lobo gana y ahí se termina.
Pulgarcito: el menor de siete hermanos y el único con un plan.
Rapunzel: se llama como una planta. Su madre tenía antojo de comerla.
Blancanieves: en la primera edición de los Grimm, la malvada era su propia madre.
Hansel: el de las migas de pan. Las piedritas habían funcionado mejor.
Gretel: la que de verdad salva a los dos.
Pinocho: al principio, el autor pensaba dejarlo colgado de un árbol. Los lectores protestaron.
Sirenita: no hay boda. Se convierte en espuma, y luego en una hija del aire.
Aladino: transcurre en China, aunque nadie lo recuerde.
Madrastra: el peor papel del reparto, y casi siempre injusto con las de verdad.
Calabaza: carroza hasta las doce en punto.
Hechizo: tiene letra chica. Léela antes de aceptar.
Guisante: uno solo, debajo de veinte colchones y veinte edredones.
Habichuelas: Jack cambió una vaca por ellas, y en su casa no lo felicitaron.
Moraleja: la parte que se dice levantando un dedo.'''),
cuerpo=[('h','Los que los pusieron por escrito'),('p','Charles <strong>Perrault</strong> publicó los suyos en 1697, para la corte francesa: Cenicienta, Caperucita, Pulgarcito, el Gato con Botas. Más de un siglo después, en 1812, los hermanos <strong>Grimm</strong> juntaron relatos que se contaban en Alemania. <strong>Andersen</strong>, danés, inventó casi todos los de él, como la Sirenita y el Patito Feo.'),
('h','El verdadero padre de Aladino'),('p','No estaba en los manuscritos antiguos de «Las mil y una noches». El traductor francés Antoine Galland lo oyó en París, en 1709, de boca de un joven viajero sirio llamado Hanna Diyab, y lo incluyó en su libro. Diyab tardó siglos en recibir el crédito.'),
('h','¿Demasiado oscuros?'),('p','Abandonos, hornos, dedos cortados para que entre un zapato. Los cuentos no nacieron para niños, sino para las noches largas de los adultos. Se fueron suavizando de edición en edición. Vale la pena leer una versión vieja y preguntar en casa qué final prefiere cada uno.'),
('h','Cuento en cadena'),('p','El primero que encuentra una palabra inventa la frase inicial. El segundo sigue con la suya, y así hasta terminar el tablero. Hay una sola regla: el <strong>lobo</strong> tiene derecho a contar su versión.')],
rel='Estos mismos relatos suben al escenario en la sopa de letras de teatro y se proyectan en la sopa de letras de cine. Para vestirse de personaje, busca ideas en la sopa de letras de los disfraces.',
fr='Y colorín, colorado, las preguntas han empezado:',tests=['preguntas-de-historia-universal','preguntas-de-matematicas-sobre-la-logica','paises-de-europa','preguntas-de-personajes-biblicos'],
faq=[('¿Quién escribió Caperucita Roja?','Es un cuento popular. Perrault lo publicó en 1697, sin rescate. El cazador que salva a la abuela lo agregaron los Grimm en su versión.'),('¿Quién es el autor de Pinocho?','Carlo Collodi, un periodista de Florencia. Salió por entregas en una revista infantil y como libro en 1883.'),('¿El zapato de Cenicienta era de cristal?','En Perrault, sí. En la versión de los Grimm es de oro, y en otras, de seda o de piel.')])

S['gimnasia']=dict(titulo='Sopa de letras de deportes: la gimnasia',slug='sopa-de-letras-de-deportes-la-gimnasia',cat=28,fecha='2027-01-19 09:58:00',
seo=('Sopa de letras de gimnasia para jugar gratis online','Sopa de letras de gimnasia gratis: voltereta, paralelas, magnesia, Comaneci y más, con la explicación de cada palabra y tres niveles.','sopa de letras de gimnasia, sopa de letras de deportes'),
exc='Viga, potro y magnesia: dieciséis palabras de la gimnasia, y el día en que el marcador no supo escribir un diez.',
json=J('la gimnasia','salto, viga, aros, suelo, barra, cinta, pelota, mazas, colchón, medalla','equilibrio, trampolín, voltereta, paralelas, asimétricas, potro, magnesia, maillot, mortal, flexibilidad, Comaneci, Biles, rítmica, artística, jueces, aterrizaje','Nadia, Yurchenko, caballo con arcos, barra fija, acrobacia, rondada, flic flac, entrenadora, puntuación, dificultad, ejecución, Montreal, plancha, espagat, giros, concentración, coreografía, colchoneta, elástico, Uchimura'),
intro=['Noventa segundos de suelo, tres vueltas en el aire y al final hay que caer como si nada. Desde el sillón todos somos jueces. Con esta <strong>sopa de letras de deportes</strong>, además, sabrás cómo se llama lo que acabas de criticar.','El calentamiento reúne los aparatos. La rutina obligatoria tiene dieciséis palabras, con dos campeonas incluidas. La final exige los nombres técnicos, los que repite el comentarista.'],
h2='Para entender lo que dice el comentarista',lead='Se recomienda leer con las puntas de los pies estiradas.',
defs=D('''Equilibrio: lo que se entrena todos los días y se pierde en un pestañeo.
Trampolín: con cama elástica es disciplina olímpica desde Sídney 2000.
Voltereta: el rollo hacia adelante. Por ahí empezamos todos.
Paralelas: dos barras a la misma altura, para los hombres.
Asimétricas: una alta y una baja, para las mujeres. El cambio de barra es el momento de contener el aire.
Potro: el aparato sobre el que se apoyan las manos en el salto. Desde 2001 es una mesa más ancha y segura.
Magnesia: el polvo blanco. Seca el sudor y mejora el agarre.
Maillot: la malla. Algunas llevan miles de cristales.
Mortal: giro completo en el aire, sin manos. El doble ya da vértigo de solo verlo.
Flexibilidad: llega despacio y se va rápido.
Comaneci: rumana, catorce años y un diez perfecto.
Biles: estadounidense, con once medallas olímpicas y treinta mundiales hasta París 2024.
Rítmica: música, tapiz y aparatos de mano.
Artística: la de los saltos y las barras.
Jueces: unos suman la dificultad y otros restan los errores.
Aterrizaje: clavarlo es no mover los pies ni un centímetro.'''),
cuerpo=[('h','El marcador que decía 1.00'),('p','Montreal, 18 de julio de 1976. <strong>Nadia</strong> Comaneci termina su ejercicio en las barras asimétricas, y el tablero muestra un uno. El público no entiende. Los fabricantes habían previsto tres cifras, porque nadie pensaba que alguien pudiera sacar un diez. Lo repitió seis veces más en esos mismos Juegos.'),
('h','Por qué ya no hay dieces'),('p','En 2006 cambió el reglamento. Ahora se suman dos notas: la <strong>dificultad</strong>, que no tiene tope, y la <strong>ejecución</strong>, que parte de diez y va bajando con cada error. Por eso los totales de hoy rondan los catorce o quince puntos. Es más justo, aunque un diez se explicaba solo.'),
('h','Diez centímetros'),('p','Ese es el ancho de la <strong>viga</strong>, menos que tu mano abierta. Mide cinco metros de largo y está a un metro veinticinco del piso. Encima se salta, se gira y se hacen mortales. Prueba a caminar sobre una línea recta dibujada en el suelo, mirando al frente, y luego imagina el resto.'),
('h','Olimpiada de pasillo'),('p','Un pie apoyado, los ojos cerrados y alguien con cronómetro. Diez segundos es bronce, veinte es plata y treinta es oro. Hazlo lejos de la mesa de vidrio. Las volteretas y los saltos se aprenden en un gimnasio, con colchoneta y <strong>entrenadora</strong>.')],
rel='El desfile completo de disciplinas está en la sopa de letras de los Juegos Olímpicos. Para correr, saltar y lanzar, la sopa de letras de atletismo. Y antes de imitar a nadie, estira con la sopa de letras de educación física.',
fr='Saluda a los jueces y empieza la rutina:',tests=['preguntas-de-fisica-sobre-la-gravedad','preguntas-de-fisica-sobre-el-movimiento','preguntas-de-anatomia-sobre-los-huesos','preguntas-de-biologia-sobre-el-cuerpo-humano'],
faq=[('¿Cuáles son los aparatos de la gimnasia artística?','Los hombres tienen seis: suelo, caballo con arcos, anillas, salto, paralelas y barra fija. Las mujeres, cuatro: salto, asimétricas, viga y suelo.'),('¿Qué aparatos usa la rítmica?','Aro, pelota, mazas y cinta. La cuerda quedó fuera de las competencias de adultas.'),('¿Qué es un Yurchenko?','Un salto que empieza con una rondada sobre el trampolín, para llegar de espaldas a la mesa. Lleva el nombre de Natalia Yurchenko, la gimnasta soviética que lo hizo famoso.')])

S['responsabilidad']=dict(titulo='Sopa de letras de valores: la responsabilidad',slug='sopa-de-letras-de-valores-la-responsabilidad',cat=29,fecha='2027-01-19 13:27:00',
seo=('Sopa de letras de la responsabilidad, gratis y online','Sopa de letras de valores sobre la responsabilidad, gratis: compromiso, puntualidad, constancia y más, con ejemplos y tres niveles.','sopa de letras responsabilidad, sopa de letras de valores'),
exc='Compromiso, puntualidad, constancia: dieciséis palabras sobre hacerse cargo, con ejemplos de la vida real.',
json=J('la responsabilidad','deber, tarea, horario, cumplir, orden, ayuda, palabra, casa, error, trabajo','compromiso, puntualidad, disciplina, consecuencia, promesa, constancia, confianza, esfuerzo, organización, decisión, iniciativa, cuidado, respeto, honestidad, autonomía, prioridad','perseverancia, autocontrol, previsión, diligencia, rendir cuentas, reparar, disculpa, agenda, recordatorio, planificar, presupuesto, reciclar, votar, delegar, madurez, seriedad, cooperación, límites, hábito, coherencia'),
intro=['Alguien dejó un vaso en la mesa. Todos lo vieron, y cada uno pensó que era de otro. De ese vaso trata esta <strong>sopa de letras de valores</strong>, y también de las cosas grandes que empiezan igual de pequeñas.','El fácil habla de la casa y la escuela. El medio nombra lo que hay detrás de una persona en la que se puede confiar. El difícil sirve para adultos con agenda, cuentas por pagar y buenas intenciones.'],
h2='Cada palabra, puesta a prueba',lead='Sin discursos: solo situaciones.',
defs=D('''Compromiso: decir que sí y acordarte el jueves.
Puntualidad: respetar el tiempo de los demás, que no se devuelve.
Disciplina: hacerlo también los días en que no apetece.
Consecuencia: lo que viene después, te guste o no.
Promesa: si dudas, di «voy a intentarlo». Es más honrado.
Constancia: diez minutos diarios le ganan a cinco horas un domingo.
Confianza: tarda años en construirse y una tarde en caerse.
Esfuerzo: lo que no sale en la foto del resultado.
Organización: saber dónde están las llaves.
Decisión: no elegir también es una, y suele ser la peor.
Iniciativa: lavar el vaso aunque no sea tuyo.
Cuidado: una mascota no entiende de «mañana le doy de comer».
Respeto: devolver el libro, y sin manchas.
Honestidad: «fui yo», antes de que pregunten.
Autonomía: poder solo, y saber cuándo pedir ayuda.
Prioridad: si todo es urgente, nada lo es.'''),
cuerpo=[('h','Culpa y responsabilidad no son sinónimos'),('p','La culpa mira hacia atrás y busca a alguien. La responsabilidad mira hacia adelante y pregunta qué se hace ahora. No tienes la culpa de que lloviera sobre la ropa tendida, y aun así puedes ser quien la vuelva a lavar. La palabra viene del latín <em>respondere</em>: responsable es el que responde.'),
('h','Cómo se pide perdón de verdad'),('p','Una buena <strong>disculpa</strong> tiene tres partes. Decir qué hiciste, sin «pero». Reconocer a quién afectó. Y <strong>reparar</strong>, que es lo que casi siempre se olvida. «Perdón si te molestó» no cumple ninguna de las tres.'),
('h','¿Veintiún días para un hábito?'),('p','Ese número circula mucho y no tiene buen respaldo. Un estudio del University College de Londres siguió a casi cien voluntarios, y el promedio fue de sesenta y seis días. A unos les alcanzó con dieciocho, y para otros se calcularon más de ocho meses. La buena noticia: saltarse un día no arruinaba el proceso.'),
('h','El frasco de los encargos'),('p','Escriban en papelitos las tareas de la semana y métanlas en un frasco. Cada persona saca dos, la grande y la chica por igual. El que encuentre <strong>delegar</strong> en el nivel difícil puede cambiar una. Solo una.')],
rel='Cumplir lo pactado con los demás es el tema de la sopa de letras de las normas de convivencia. Hacer algo más de lo que te toca, el de la sopa de letras de la solidaridad. Y para tratarte bien cuando fallas existe la sopa de letras de la autoestima.',
fr='Una tarea más, y esta es voluntaria:',tests=['preguntas-biblicas-sobre-la-familia','preguntas-de-matematicas-sobre-el-calendario','preguntas-de-matematicas-sobre-fracciones-y-porcentajes','preguntas-de-fisica-sobre-las-energias-renovables'],
faq=[('¿Cómo se enseña responsabilidad a los niños?','Con encargos pequeños, fijos y a su medida, y dejando que los terminen aunque quede imperfecto. Si un adulto los rehace delante de ellos, el mensaje se pierde.'),('¿Qué es la responsabilidad social?','Hacerse cargo de cómo lo que uno hace afecta a los demás: cuidar lo público, reciclar, votar, pagar lo que corresponde.'),('¿Se puede ser demasiado responsable?','Se puede cargar con lo que les toca a otros. Poner límites y delegar también es cumplir bien.')])

S['transportes']=dict(titulo='Sopa de letras de medios de transporte: los terrestres',slug='sopa-de-letras-de-medios-de-transporte-los-terrestres',cat=34,fecha='2027-01-19 17:16:00',
seo=('Sopa de letras de medios de transporte terrestres','Sopa de letras de medios de transporte gratis: tranvía, diligencia, limusina, trineo y más, con su origen y tres niveles.','sopa de letras medios de transporte, sopa de letras de transportes'),
exc='Del trineo al tren que flota: dieciséis transportes terrestres, su historia y los mil nombres del autobús.',
json=J('los medios de transporte terrestres','carro, tren, moto, taxi, camión, bicicleta, metro, patineta, burro, tractor','autobús, tranvía, furgoneta, ambulancia, motocicleta, monopatín, limusina, carreta, trineo, carruaje, locomotora, diligencia, camioneta, grúa, triciclo, remolque','ferrocarril, funicular, rickshaw, trolebús, cuatrimoto, excavadora, hormigonera, patrulla, casa rodante, maglev, vagón, palanquín, caravana, camello, llama, minibús, tándem, mototaxi, colectivo, guagua'),
intro=['Llevamos miles de años buscando la forma de no ir a pie. Esta <strong>sopa de letras de medios de transporte</strong> se queda en tierra firme: con ruedas, con rieles, con patas o con esquíes.','Los diez primeros pasan por tu calle, con la posible excepción del burro. Los dieciséis del medio van de la época de los caballos a la de las sirenas. Los veinte del final incluyen un tren que no toca la vía.'],
h2='Suban, que hay lugar',lead='Cada uno con su curiosidad en la guantera.',
defs=D('''Autobús: viene del latín <em>omnibus</em>, «para todos». A la hora pico se nota.
Tranvía: el de Lisboa sube cuestas que cansan a un turista en zapatillas.
Furgoneta: la que te prestan cuando te mudas.
Ambulancia: lleva el nombre escrito al revés, para que se lea bien en el espejo retrovisor.
Motocicleta: dos ruedas, un motor y un casco para cada persona.
Monopatín: volvió, ahora con batería.
Limusina: el nombre sale de Limousin, una región de Francia.
Carreta: la de bueyes pintada a mano es un símbolo de Costa Rica.
Trineo: el transporte terrestre que no necesita ruedas.
Carruaje: antes de los taxis había que saber de caballos.
Locomotora: la que tira. Los vagones solo se dejan llevar.
Diligencia: lenta, incómoda y con riesgo de asalto. El nombre quería decir rapidez.
Camioneta: carga la compra, el perro y el sillón de la tía.
Grúa: la que nadie quiere ver frente a su auto.
Triciclo: imposible caerse, o eso dicen los folletos.
Remolque: hay que acordarse de que viene detrás al doblar.'''),
cuerpo=[('h','Un vehículo con demasiados nombres'),('p','En México te subes a un camión. En Canarias y en el Caribe hispano, a una <strong>guagua</strong>. En Argentina es un <strong>colectivo</strong>, y en Chile, una micro. El resultado es que «tomé el camión con mi abuela» suena normal en Puebla y rarísimo en Madrid.'),
('h','Cuba tuvo tren antes que España'),('p','La primera línea de América Latina se inauguró en noviembre de 1837, entre La Habana y Bejucal, para sacar el azúcar. La primera de la península ibérica, de Barcelona a Mataró, tuvo que esperar hasta 1848. En el metro, el pionero de la región fue Buenos Aires, en 1913.'),
('h','El tren que flota'),('p','El <strong>maglev</strong> usa imanes para levantarse unos centímetros y avanzar sin rozar la vía. En 2015, uno japonés alcanzó los 603 kilómetros por hora en una prueba con pasajeros a bordo. A esa velocidad, en lo que dura un partido de fútbol se recorren unos novecientos kilómetros.'),
('h','Veo, veo, sobre ruedas'),('p','Para el próximo viaje largo: cada uno elige cinco palabras del tablero, y gana quien primero las vea por la ventana. La <strong>hormigonera</strong> aparece más de lo que crees. El <strong>palanquín</strong>, no tanto.')],
rel='Las insignias del estacionamiento están en la sopa de letras de marcas de autos. Las reglas para moverse sin multas, en la sopa de letras de autos y señales de tránsito. Y los que solo dan vueltas a toda velocidad, en la sopa de letras de circuitos de carreras.',
fr='Próxima estación, preguntas. Cuidado al bajar:',tests=['preguntas-de-fisica-sobre-las-maquinas-simples','preguntas-de-fisica-sobre-el-movimiento','ciudades-mas-pobladas-del-mundo','california'],
faq=[('¿Cuáles son los medios de transporte terrestres?','Los que circulan por el suelo: autos, motos, bicicletas, autobuses, trenes y también los animales de carga. Aparte están los acuáticos y los aéreos.'),('¿Cuándo se inventó la bicicleta?','Su antepasada es de 1817. La hizo el alemán Karl Drais, y no tenía pedales: se empujaba con los pies.'),('¿Cuál fue el primer metro del mundo?','El de Londres, abierto en enero de 1863 con trenes de vapor.')])
