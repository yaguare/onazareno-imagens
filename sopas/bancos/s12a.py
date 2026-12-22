def L(s): return [x.strip() for x in s.split(',')]
def J(t,f,m,d,a=10,b=14,c=16): return {"tema":t,"niveles":{"facil":{"lado":a,"palabras":L(f)},"medio":{"lado":b,"palabras":L(m)},"dificil":{"lado":c,"palabras":L(d)}}}
def D(s): return [tuple(x.strip().split(': ',1)) for x in s.strip().split('\n')]
S={}
S['recursos']=dict(titulo='Sopa de letras del medio ambiente: los recursos naturales',slug='sopa-de-letras-del-medio-ambiente-los-recursos-naturales',cat=25,fecha='2027-01-31 06:38:00',
seo=('Sopa de letras de los recursos naturales, gratis','Sopa de letras de los recursos naturales gratis: litio, acuífero, geotermia, corcho y más, con un dato de cada uno y tres niveles.','sopa de letras de los recursos naturales, sopa de letras del medio ambiente, sopa de letras recursos naturales'),
exc='De la arena al litio: dieciséis cosas que la Tierra pone sobre la mesa y qué hacemos con cada una.',
json=J('los recursos naturales','agua, bosque, petróleo, viento, carbón, suelo, madera, cobre, peces, arena','litio, aluminio, gas natural, acuífero, mareas, geotermia, biomasa, hierro, caucho, corcho, minerales, luz solar, pesca, uranio, algodón, arcilla','renovable, agotable, sostenible, extracción, reserva, yacimiento, cantera, deforestación, erosión, sobrepesca, hidroeléctrica, eólica, fosfato, níquel, cobalto, bauxita, turba, glaciar, humedal, manglar'),
intro=['Mira la mesa donde estás. La madera fue árbol, el vidrio de la ventana fue arena y dentro del teléfono hay metales de medio planeta. Esta <strong>sopa de letras del medio ambiente</strong> sigue el rastro de las cosas hasta el lugar de donde salieron.','El nivel fácil lleva lo que se ve a simple vista. El medio baja unos metros y encuentra acuíferos y minerales. El difícil añade el vocabulario de quienes discuten cuánto queda.'],
h2='Qué es y para qué lo usamos',lead='Uno por uno, sin tecnicismos.',
defs=D('''Litio: el metal más ligero. Está en la batería de tu teléfono.
Aluminio: reciclar una lata gasta alrededor de un 5 % de la energía que cuesta hacerla nueva.
Gas natural: casi todo es metano. No huele: el olor se lo ponen para que notes un escape.
Acuífero: agua guardada entre las rocas, como en una esponja.
Mareas: las mueve la Luna y se pueden predecir con años de anticipación.
Geotermia: el calor de abajo. Islandia calienta con él casi todas sus casas.
Biomasa: leña, cáscaras, restos de cosecha. La energía más antigua que usamos.
Hierro: con él se hace el acero, y con el acero, casi todo lo demás.
Caucho: la savia lechosa de un árbol amazónico que acabó en las ruedas del mundo.
Corcho: es corteza. Se le quita al alcornoque cada nueve años y el árbol sigue vivo.
Minerales: hay más de cinco mil especies conocidas.
Luz solar: llega gratis y no manda factura. Lo caro es atraparla.
Pesca: el último alimento que mucha gente todavía saca de la naturaleza silvestre.
Uranio: metal pesado que alimenta las centrales nucleares.
Algodón: una planta con sed, que viste a buena parte de la humanidad.
Arcilla: barro fino. Primero fue vasija y después ladrillo.'''),
cuerpo=[('h','Los que vuelven y los que no'),('p','El sol sale mañana otra vez, y el viento tampoco se gasta. A esos recursos se les llama <strong>renovables</strong>. El petróleo tardó millones de años en formarse y lo quemamos en una tarde de autopista: es agotable. En medio hay un grupo delicado. Un bosque o un banco de peces se recuperan solos, pero únicamente si les damos tiempo.'),
('h','La arena también se acaba'),('p','Parece un chiste, y no lo es. La arena es el material sólido que más se extrae en el mundo, porque con ella se hacen el hormigón, el asfalto y el vidrio. La del desierto casi no sirve para construir: el viento la ha redondeado tanto que los granos no se agarran entre sí. Hace falta la de río y la de cantera, que es más áspera.'),
('h','El suelo, que nadie mira'),('p','Un centímetro de tierra fértil puede tardar siglos en formarse. Una lluvia fuerte sobre un terreno pelado se lo lleva en un rato. Por eso las raíces importan tanto: sujetan. Un <strong>manglar</strong> hace lo mismo en la costa, y de paso frena las olas y sirve de guardería a los peces.'),
('h','Juego para la cocina'),('p','Elige cinco objetos y escribe de dónde salió cada uno. La taza, el tenedor, la bolsa, el paño, el tapón. Gana quien encuentre el que viene de más lejos. Suele ser alguno que cuesta muy poco.')],
rel='El que más nos preocupa de todos tiene su propia página, la sopa de letras del cuidado del agua. Lo que se puede hacer con las cosas ya usadas está en la sopa de letras del reciclaje. Y el que respiras sin pensar aparece en la sopa de letras del aire.',
fr='Sigue excavando, ahora con preguntas:',tests=['preguntas-de-fisica-sobre-las-energias-renovables','preguntas-de-quimica-sobre-los-metales','preguntas-de-quimica-sobre-el-agua','preguntas-de-quimica-sobre-el-plastico'],
faq=[('¿Qué es un recurso natural?','Algo que da la naturaleza y que las personas aprovechan: agua, suelo, minerales, bosques, viento o luz.'),('¿Cuáles son renovables?','El sol, el viento, las mareas y el calor de la Tierra no se agotan con el uso. El agua dulce, los bosques y la pesca se renuevan si no se les exige demasiado.'),('¿El agua se puede acabar?','La cantidad total del planeta casi no cambia. Lo que falta es agua dulce, limpia y en el lugar donde vive la gente.')])

S['antiguo']=dict(titulo='Sopa de letras de la Biblia: los libros del Antiguo Testamento',slug='sopa-de-letras-de-la-biblia-los-libros-del-antiguo-testamento',cat=22,fecha='2027-01-31 10:07:00',
seo=('Sopa de letras de los libros del Antiguo Testamento','Sopa de letras de los libros del Antiguo Testamento gratis: Levítico, Esdras, Proverbios y más, con lo que cuenta cada uno y tres niveles.','sopa de letras de los libros del antiguo testamento, sopa de letras de los libros de la biblia, sopa de letras de la biblia'),
exc='Una biblioteca entera escondida entre letras: dieciséis libros del Antiguo Testamento y lo que vas a encontrar en cada uno.',
json=J('los libros del Antiguo Testamento','Génesis, Éxodo, Números, Josué, Jueces, Salmos, Daniel, Jonás, Reyes, Samuel','Levítico, Deuteronomio, Crónicas, Esdras, Nehemías, Ester, Proverbios, Eclesiastés, Cantares, Isaías, Jeremías, Lamentaciones, Ezequiel, Oseas, Miqueas, Habacuc','Joel, Amós, Abdías, Nahúm, Sofonías, Hageo, Zacarías, Malaquías, Tobías, Judit, Macabeos, Sabiduría, Eclesiástico, Baruc, Pentateuco, Torá, Tanaj, Septuaginta, históricos, poéticos'),
intro=['Hay quien se sabe la lista de memoria, con cantito y todo, desde la escuela dominical. Y hay quien abre la Biblia buscando Habacuc y acaba en el índice. Esta <strong>sopa de letras de la Biblia</strong> sirve para los dos.','El nivel fácil reúne los libros más leídos. El medio es para quien pasó de los Salmos. En el difícil están los más breves, los que solo trae la Biblia católica y los nombres que se le dan a la colección entera.'],
h2='El índice, comentado',lead='Qué hay dentro de cada libro del nivel medio.',
defs=D('''Levítico: leyes y sacrificios. También trae «amarás a tu prójimo como a ti mismo» (19:18).
Deuteronomio: los discursos de despedida de Moisés. El nombre quiere decir «segunda ley».
Crónicas: vuelve a contar la historia de los reyes, con larguísimas listas de nombres.
Esdras: el regreso del destierro y el templo levantado otra vez.
Nehemías: un copero que pidió permiso y reconstruyó la muralla en 52 días (6:15).
Ester: una reina, un complot y ni una sola mención de Dios en el texto hebreo.
Proverbios: consejos de una línea para casi cualquier situación.
Eclesiastés: «todo tiene su tiempo» (3:1). El libro más pensativo.
Cantares: un poema de amor de principio a fin.
Isaías: 66 capítulos de advertencia y de consuelo.
Jeremías: el profeta al que nadie quiso escuchar.
Lamentaciones: cinco poemas sobre Jerusalén en ruinas.
Ezequiel: visiones escritas junto a un río de Babilonia.
Oseas: un matrimonio difícil contado como parábola.
Miqueas: pide tres cosas: justicia, misericordia y humildad (6:8).
Habacuc: tres capítulos. Empieza con una queja y termina con un canto.'''),
cuerpo=[('h','¿Son 39 o 46?'),('p','Las dos cuentas están bien. Las Biblias protestantes traen 39 libros y las católicas, 46. La diferencia son siete: <strong>Tobías, Judit, Sabiduría, Eclesiástico, Baruc</strong> y los dos de los <strong>Macabeos</strong>. Los católicos los llaman deuterocanónicos y los protestantes, apócrifos. La Biblia hebrea contiene lo mismo que los 39, pero agrupado de otra forma, y termina en Crónicas en vez de en Malaquías.'),
('h','Cómo está ordenada la estantería'),('p','No van por fecha, sino por tipo. Primero los cinco de la Ley, o <strong>Pentateuco</strong>. Después los históricos, los poéticos y, al final, los profetas. A cuatro profetas los llaman mayores y a doce, menores, y no es una nota de examen: se refiere a lo largos que son.'),
('h','El más largo y el más corto'),('p','Salmos gana en capítulos, con 150. En la otra punta está <strong>Abdías</strong>, que tiene uno solo, de 21 versículos. Se lee en menos tiempo del que lleva encontrarlo. Dos libros no están en el tablero por su nombre: Rut y Job tienen tres letras, y las palabras tan cortas aparecen solas por casualidad.'),
('h','Las cuevas del mar Muerto'),('p','En 1947 un pastor beduino dio con unas vasijas en una cueva de Qumrán. Dentro había rollos de unos dos mil años. En esas cuevas aparecieron fragmentos de casi todos los libros de la Biblia hebrea. El que falta es <strong>Ester</strong>.')],
rel='La otra mitad de la biblioteca está en la sopa de letras de los libros del Nuevo Testamento. Quienes firmaron varios de estos libros salen en la sopa de letras de los profetas. Y uno de los que no caben aquí tiene página propia, la sopa de letras del libro de Rut.',
fr='Cierra el índice y responde sin mirar:',tests=['preguntas-biblicas-del-antiguo-testamento','preguntas-biblicas-del-libro-de-genesis','preguntas-biblicas-del-libro-de-exodo','preguntas-de-personajes-biblicos'],
faq=[('¿Cuál es el primer libro del Antiguo Testamento?','Génesis, en todas las versiones.'),('¿Y el último?','Malaquías en las Biblias cristianas. En la Biblia hebrea el orden cambia y la última es Crónicas.'),('¿En qué idioma se escribió?','En hebreo casi todo. Hay partes de Esdras y de Daniel en arameo, y varios de los libros deuterocanónicos se conservaron en griego.')])

S['bosque']=dict(titulo='Sopa de letras de animales: los del bosque',slug='sopa-de-letras-de-animales-los-del-bosque',cat=21,fecha='2027-01-31 13:34:00',
seo=('Sopa de letras de animales del bosque, gratis online','Sopa de letras de animales del bosque gratis: mapache, castor, lirón, corzo y más, con una costumbre de cada uno y tres niveles.','sopa de letras de animales, sopa de letras de animales del bosque, sopa de letras del bosque'),
exc='Huellas, bellotas y ojos que brillan: dieciséis vecinos del bosque y lo que hacen cuando no los ves.',
json=J('los animales del bosque','ciervo, zorro, lobo, búho, ardilla, conejo, erizo, jabalí, tejón, rana','carpintero, mapache, castor, lince, marmota, venado, alce, corzo, salamandra, murciélago, lechuza, comadreja, nutria, gato montés, lirón, oso pardo','marta, garduña, urogallo, arrendajo, petirrojo, autillo, luciérnaga, ciervo volante, babosa, musgo, hojarasca, madriguera, bellota, hibernar, cornamenta, letargo, guarida, dosel, huella, glotón'),
intro=['Entras al bosque y se hace silencio. No es que esté vacío: es que te oyeron llegar hace rato. En esta <strong>sopa de letras de animales</strong> puedes buscarlos sin pisar una sola rama seca.','Los del nivel fácil salen en todos los cuentos. Los del medio dejan huellas, ruidos o árboles mordidos. En el difícil se mezclan los bichos con las palabras de quien camina mirando al suelo.'],
h2='Quién hizo ese ruido',lead='Una pista para reconocer a cada uno.',
defs=D('''Carpintero: golpea el tronco unas veinte veces por segundo y no le duele la cabeza.
Mapache: lleva antifaz y tiene manos muy hábiles. Los cubos de basura no son problema.
Castor: tala con los dientes, que son de color naranja y no dejan de crecer.
Lince: orejas con pincel y cola corta. Lo normal es no verlo nunca.
Marmota: silba para avisar del peligro y duerme medio año.
Venado: levanta la cola blanca al huir, como quien agita un pañuelo.
Alce: el ciervo más grande del mundo. Nada muy bien.
Corzo: pequeño y elegante, pero ladra como un perro.
Salamandra: negra y amarilla. El color avisa de que sabe mal.
Murciélago: se come cientos de insectos en una noche.
Lechuza: vuela sin hacer ruido gracias al borde suave de sus plumas.
Comadreja: tan delgada que entra por la madriguera de un ratón.
Nutria: juega a deslizarse por el barro hasta el agua, y lo repite.
Gato montés: se parece al de tu casa, pero más robusto y con peor carácter.
Lirón: puede pasar más de la mitad del año dormido. De ahí la frase.
Oso pardo: engorda en otoño y se retira. Su sueño es ligero, así que mejor no comprobarlo.'''),
cuerpo=[('h','Los jardineros distraídos'),('p','Las ardillas entierran <strong>bellotas</strong> y avellanas por todas partes para el invierno. Recuperan muchas, pero no todas. Las olvidadas germinan. El arrendajo hace lo mismo y a mayor distancia, así que hay robles que están donde están por culpa de la mala memoria de un pájaro.'),
('h','Una cornamenta por año'),('p','Los cuernos de una vaca son para siempre. Los del ciervo, no. La <strong>cornamenta</strong> es hueso, se cae al terminar el invierno y vuelve a crecer entera en unos pocos meses, cada vez un poco más ramificada. Es uno de los tejidos que más rápido crecen en el mundo animal.'),
('h','El arquitecto de los ríos'),('p','El castor tumba árboles, levanta un dique y convierte un arroyo en una laguna. Después llegan ranas, patos, peces y libélulas. Los ecólogos lo llaman ingeniero del ecosistema. Los dueños de los terrenos inundados lo llaman de otra manera.'),
('h','Un tercio de la tierra firme'),('p','Según la FAO, los bosques cubren 4.140 millones de hectáreas, el 32 % de la superficie terrestre. Toca a media hectárea por persona, algo menos que un campo de fútbol. En ese pedacito tuyo, si te sientas quieto diez minutos, alguien termina por aparecer.')],
rel='Cambia pinos por lianas en la sopa de letras de animales de la selva. Los que cazan desde el aire esperan en la sopa de letras de aves rapaces. Y los más chicos, los de debajo de la piedra, están en la sopa de letras de los insectos del jardín.',
fr='Sin hacer ruido, pasa a los tests:',tests=['preguntas-de-biologia-sobre-los-animales','preguntas-de-biologia-sobre-las-plantas','preguntas-de-biologia-sobre-los-hongos','preguntas-de-biologia-sobre-la-evolucion'],
faq=[('¿Qué animales hibernan en el bosque?','El lirón, la marmota, el erizo y varios murciélagos. Los osos entran en un letargo menos profundo y se pueden despertar.'),('¿Cuál es la diferencia entre ciervo, venado y corzo?','Venado y ciervo se usan muchas veces para lo mismo, según el país. El corzo es otra especie, bastante más pequeña.'),('¿Qué hago si encuentro una cría sola?','No la toques. La madre suele estar cerca, comiendo. Aléjate y, si al día siguiente sigue ahí, avisa a la autoridad ambiental de tu zona.')])

S['cuerpoen']=dict(titulo='Sopa de letras en inglés: las partes del cuerpo',slug='sopa-de-letras-en-ingles-las-partes-del-cuerpo',cat=23,fecha='2027-01-31 17:12:00',
seo=('Sopa de letras en inglés: partes del cuerpo, gratis','Sopa de letras de las partes del cuerpo en inglés gratis: elbow, eyebrow, ankle y más, con traducción, trucos y tres niveles.','sopa de letras en ingles, sopa de letras de las partes del cuerpo en ingles, sopa de letras cuerpo humano ingles'),
exc='De la frente al talón, en inglés: dieciséis partes del cuerpo con su traducción y algún truco para recordarlas.',
json=J('las partes del cuerpo en inglés','head, hand, foot, nose, mouth, hair, back, neck, face, knee','shoulder, elbow, finger, stomach, tongue, teeth, eyebrow, ankle, wrist, chest, throat, cheek, forehead, thumb, waist, heel','eyelash, eyelid, nostril, jawbone, earlobe, fingernail, knuckle, armpit, forearm, thigh, shin, calf, belly button, backbone, toenail, lung, kidney, liver, skull, muscle'),
intro=['Hay una canción infantil que se baila tocándose la cabeza, los hombros, las rodillas y los pies. Con ella medio planeta aprendió cuatro palabras. Esta <strong>sopa de letras en inglés</strong> sigue donde la canción se detiene.','Las del nivel fácil las necesitas el primer día de clase. Las del medio, el día que te toca explicarle a un médico dónde te duele. Las del difícil son para presumir: poca gente sabe decir «nudillo».'],
h2='De arriba abajo, con traducción',lead='Señálate cada una mientras la lees. Funciona.',
defs=D('''Shoulder: hombro. «To give the cold shoulder» es ignorar a alguien.
Elbow: codo. Tiene una curva, igual que la letra L con la que suena.
Finger: dedo de la mano. Los del pie son «toes».
Stomach: estómago. La «ch» suena como una K.
Tongue: lengua. «Mother tongue» es la lengua materna.
Teeth: dientes. Uno solo es «tooth».
Eyebrow: ceja. Literalmente, la «frente del ojo».
Ankle: tobillo. No confundir con «uncle», que es tío.
Wrist: muñeca. La W no se pronuncia.
Chest: pecho. También es un cofre, y tiene lógica: ahí se guarda el corazón.
Throat: garganta. «Sore throat» es dolor de garganta.
Cheek: mejilla.
Forehead: frente. La parte de adelante de la cabeza, tal como lo dice.
Thumb: pulgar. La B está de adorno.
Waist: cintura. Suena igual que «waste», desperdicio.
Heel: talón, y también el tacón del zapato.'''),
cuerpo=[('h','¿Cuántos dedos tienes?'),('p','En español, veinte. En inglés la cuenta se complica. Los de la mano son «fingers», los del pie son «toes», y el pulgar muchas veces va aparte. Por eso puedes oír a alguien decir que tiene ocho «fingers» y dos «thumbs». No le falta ninguno.'),
('h','Los plurales rebeldes'),('p','Casi todo se resuelve añadiendo una S: hands, knees, elbows. Pero el cuerpo guarda dos excepciones que se usan a diario. Un pie es <strong>foot</strong> y dos son «feet». Un diente es «tooth» y varios son <strong>teeth</strong>. El pelo, <strong>hair</strong>, va en singular aunque tengas mucho.'),
('h','Frases que no hay que traducir'),('p','Si algo cuesta «an arm and a leg», es carísimo. Si alguien te está «pulling your leg», te toma el pelo: ellos tiran de la pierna y nosotros del cabello. «Cold feet» son los nervios de última hora, los de antes de una boda. Y «I’m all ears» se entiende solo.'),
('h','En la consulta'),('p','Una fórmula corta y suficiente: «My … hurts». My knee hurts, my throat hurts. Para la cabeza, la espalda, los dientes y el estómago hay una palabra hecha con «ache»: headache, backache, toothache, stomachache. Apréndete además «allergic to», por si hace falta.')],
rel='Los nombres en español, con lo que hace cada parte, están en la sopa de letras del cuerpo humano. Para vestir lo que acabas de aprender juega la sopa de letras de la ropa en inglés. Y si quieres presentar a los dueños de esas caras, abre la sopa de letras de la familia en inglés.',
fr='El mismo cuerpo, preguntado en español:',tests=['preguntas-de-anatomia','preguntas-de-anatomia-sobre-los-huesos','preguntas-de-anatomia-sobre-el-corazon','preguntas-de-biologia-sobre-el-cuerpo-humano'],
faq=[('¿Cómo se dice «dedo» en inglés?','«Finger» para la mano y «toe» para el pie. El pulgar es «thumb».'),('¿Cómo digo que me duele algo?','«My back hurts», me duele la espalda. Cambia «back» por la parte que sea.'),('¿Qué significa «calf»?','Pantorrilla. También es ternero, así que hay que mirar de qué se está hablando.')])

S['madre']=dict(titulo='Sopa de letras del Día de la Madre: un regalo para mamá',slug='sopa-de-letras-del-dia-de-la-madre-un-regalo-para-mama',cat=26,fecha='2027-02-01 06:44:00',
seo=('Sopa de letras del Día de la Madre, gratis online','Sopa de letras del Día de la Madre gratis: serenata, clavel, sobremesa y más, con las fechas de cada país y tres niveles.','sopa de letras del dia de la madre, sopa de letras dia de las madres, sopa de letras para mama'),
exc='Flores, desayuno en la cama y una sobremesa larga: dieciséis palabras para jugar con mamá, o pensando en ella.',
json=J('el Día de la Madre','madre, beso, flores, abrazo, amor, hija, carta, regalo, abuela, mayo','desayuno, ramo, clavel, gratitud, ternura, serenata, mañanitas, perfume, sorpresa, tarjeta, chocolate, paciencia, familia, cariño, homenaje, sobremesa','maternidad, cuna, arrullo, desvelo, consejo, regazo, madrina, suegra, mimos, orquídea, gladiolo, gerbera, almuerzo, portarretrato, manualidad, dedicatoria, Jarvis, Excélsior, nacimiento, crianza'),
intro=['Dice que no quiere nada, que no gasten. Traducción: quiere que vayan, que se queden y que alguien lave los platos. Esta <strong>sopa de letras del Día de la Madre</strong> se juega de a dos, con el café servido.','El nivel fácil lo resuelve un nieto con ayuda. El medio repasa el día entero, del desayuno a la sobremesa. El difícil tiene nombres propios que explican de dónde salió la fecha.'],
h2='El día, palabra por palabra',lead='Lo que no puede faltar, y lo que se agradece.',
defs=D('''Desayuno: en la cama, con migas y con la cocina hecha un desastre.
Ramo: el del mercado vale lo mismo que el de la floristería.
Clavel: la flor con la que empezó todo, en 1908.
Gratitud: decirlo en voz alta cuenta doble.
Ternura: la mano en la frente para ver si hay fiebre.
Serenata: guitarras bajo la ventana, a una hora en que nadie debería cantar.
Mañanitas: en México, lo primero que suena ese día.
Perfume: el suyo. Lo reconocerías en cualquier parte.
Sorpresa: ella ya lo sabía. Disimula muy bien.
Tarjeta: con letra torcida y un corazón, mejor que comprada.
Chocolate: se regala entero y se devuelve repartido.
Paciencia: la gastó toda contigo y todavía le queda.
Familia: tres generaciones hablando a la vez.
Cariño: a veces viene en forma de «¿ya comiste?».
Homenaje: el acto de la escuela, con poema olvidado a la mitad.
Sobremesa: la mejor parte. Nadie se levanta.'''),
cuerpo=[('h','¿Qué día es, exactamente?'),('p','Depende de dónde viva. En México, Guatemala y El Salvador es siempre el <strong>10 de mayo</strong>, caiga cuando caiga. En Estados Unidos, Colombia, Chile, Perú, Ecuador y Venezuela es el segundo domingo de mayo, que en 2027 será el día 9. En España es el primer domingo de mayo. Argentina la celebra el tercer domingo de octubre. Y Panamá, el 8 de diciembre.'),
('h','La mujer que se arrepintió'),('p','En 1908 la estadounidense Anna <strong>Jarvis</strong> organizó un homenaje a su madre y repartió claveles blancos. Seis años después ya era fiesta oficial. Lo que vino luego no le gustó: tiendas, tarjetas impresas, flores a precio de oro. Pasó el resto de su vida peleando contra la fiesta que había inventado. Decía que una carta escrita a mano valía más.'),
('h','Cómo llegó a México'),('p','El 13 de abril de 1922, el periódico <strong>Excélsior</strong> publicó una propuesta de su director, Rafael Alducin: dedicar el 10 de mayo a las madres. Prendió enseguida. Más de un siglo después, ese día se llenan los restaurantes, los panteones y las líneas de teléfono.'),
('h','Si este año la silla está vacía'),('p','No para todo el mundo es un día fácil. Hay quien la extraña, quien está lejos y quien quiso serlo y no pudo. Vale jugar esta sopa recordando una receta, una frase suya, una manía. También vale saltarse el día y volver mañana.')],
rel='Para acompañar el ramo, mira cuáles se consiguen en la sopa de letras de flores. Lo de decir lo que sentimos se practica en la sopa de letras de las emociones. Y para el almuerzo, que alguien vaya eligiendo en la sopa de letras de postres y dulces.',
fr='Mientras se enfría el café, unas preguntas:',tests=['preguntas-biblicas-sobre-la-familia','preguntas-de-biologia-sobre-genetica','preguntas-de-anatomia-sobre-el-corazon','preguntas-de-matematicas-sobre-el-calendario'],
faq=[('¿Cuándo es el Día de la Madre en 2027?','El 10 de mayo en México, Guatemala y El Salvador. El 9 de mayo en Estados Unidos y en buena parte de Sudamérica. El 2 de mayo en España. En Argentina, el 17 de octubre.'),('¿Por qué se regalan claveles?','Eran las flores favoritas de la madre de Anna Jarvis, que los repartió en la primera celebración.'),('¿Se puede jugar entre dos?','Sí. Una persona busca y la otra lee la lista, o se turnan una palabra cada una. En el celular va bien compartiendo pantalla.')])

S['relieve']=dict(titulo='Sopa de letras de geografía: las formas del relieve',slug='sopa-de-letras-de-geografia-las-formas-del-relieve',cat=27,fecha='2027-02-01 10:13:00',
seo=('Sopa de letras del relieve: montañas, valles y más','Sopa de letras de las formas del relieve gratis: meseta, istmo, fiordo, cañón y más, con un ejemplo de cada una y tres niveles.','sopa de letras del relieve, sopa de letras de geografia, sopa de letras relieve'),
exc='Todo lo que sube, baja o se mete en el mar: dieciséis formas del relieve con un ejemplo que puedes buscar en el mapa.',
json=J('las formas del relieve','montaña, valle, llanura, colina, playa, volcán, isla, cueva, cabo, cerro','cordillera, meseta, altiplano, península, acantilado, cañón, archipiélago, delta, bahía, istmo, golfo, depresión, desfiladero, duna, fiordo, ladera','cráter, caldera, páramo, tómbolo, albufera, marisma, atolón, arrecife, estuario, piedemonte, barranco, cuenca, falla, erosión, sedimento, quebrada, cumbre, collado, tectónica, dorsal'),
intro=['Pasa la mano por un mapa de los que tienen relieve. Los Andes raspan, la Pampa es lisa y en Noruega se te engancha el dedo en la costa. Esta <strong>sopa de letras de geografía</strong> es ese mapa hecho palabras.','En el nivel fácil está lo que dibuja cualquiera: un cerro, una playa, una isla. El medio pone nombre a las formas que has visto desde la ventanilla del autobús. El difícil es de botas y brújula.'],
h2='Cada forma, con su ejemplo',lead='La definición corta y un lugar donde verla.',
defs=D('''Cordillera: montañas en fila. Los Andes ganan en longitud a todas las que se ven desde tierra.
Meseta: una llanura que subió de piso. Madrid está en una.
Altiplano: meseta entre montañas. La de Bolivia y Perú pasa de los 3.500 metros.
Península: tierra con agua por casi todos lados. Yucatán, por ejemplo.
Acantilado: donde el campo termina de golpe y empieza el mar.
Cañón: lo que hace un río con mucha paciencia. El del Colca, en Perú.
Archipiélago: islas en grupo. Las Galápagos, Chiloé, Canarias.
Delta: el abanico de barro que deja un río al llegar. El del Paraná.
Bahía: entrada de mar ancha y tranquila, buena para un puerto.
Istmo: una franja estrecha que une dos tierras. El de Panamá une dos continentes.
Golfo: como la bahía, pero en grande.
Depresión: terreno hundido. La orilla del mar Muerto está a unos 430 metros bajo el nivel del mar.
Desfiladero: paso estrecho entre paredes de roca.
Duna: montaña de arena que camina con el viento.
Fiordo: valle que excavó un glaciar y que después llenó el mar. Los hay en Noruega y en Chile.
Ladera: el costado de la montaña. Por ahí se sube y por ahí se rueda.'''),
cuerpo=[('h','Dos fuerzas que no descansan'),('p','El relieve es un pulso. Desde abajo, las placas <strong>tectónicas</strong> empujan y levantan. Desde arriba, la lluvia, el hielo y el viento liman. A lo segundo se le llama <strong>erosión</strong>. Si una montaña es alta y puntiaguda, suele ser joven. Si es baja y redonda, lleva muchísimo tiempo perdiendo el pulso.'),
('h','El techo sigue subiendo'),('p','La India choca con Asia desde hace unos cincuenta millones de años y todavía empuja. El resultado es el Himalaya. El Everest mide 8.849 metros según la última medición conjunta de Nepal y China, y gana unos milímetros al año. En su cumbre hay rocas con restos de animales marinos, porque aquello fue el fondo de un mar.'),
('h','La cordillera que nadie ve'),('p','La más larga del planeta está bajo el agua. Las <strong>dorsales</strong> oceánicas recorren unos 65.000 kilómetros, como la costura de una pelota. En Islandia una de ellas asoma, y se puede caminar por la grieta que separa dos placas.'),
('h','Para no confundirse'),('p','Un <strong>istmo</strong> es tierra entre dos mares. Un estrecho es justo lo contrario: mar entre dos tierras. En Panamá la gente resolvió el asunto cortando el primero para fabricar algo parecido al segundo.')],
rel='Para ponerles bandera a esos lugares pasa a la sopa de letras de geografía. Si prefieres verlos país por país, en este continente, juega la sopa de letras de América del Sur y sus capitales. Y quienes viven donde ya no crece casi nada llenan la sopa de letras de animales del desierto.',
fr='Carga la mochila, que hay seis rutas:',tests=['cordillera-de-los-andes','volcanes','peninsulas-del-mundo','golfos-y-bahias','islas-y-archipielagos','desiertos-del-mundo'],
faq=[('¿Qué es el relieve?','El conjunto de formas que tiene la superficie de la Tierra, tanto en los continentes como en el fondo del mar.'),('¿Cuáles son las cuatro formas principales?','En la escuela suelen enseñarse montañas, mesetas, llanuras y depresiones. Las demás son variantes o combinaciones.'),('¿Cuál es la diferencia entre valle y cañón?','El valle es amplio y tiene laderas suaves. El cañón es estrecho y de paredes casi verticales.')])

S['quesos']=dict(titulo='Sopa de letras de comidas: los quesos',slug='sopa-de-letras-de-comidas-los-quesos',cat=24,fecha='2027-02-01 13:41:00',
seo=('Sopa de letras de quesos para jugar gratis online','Sopa de letras de quesos gratis: manchego, Oaxaca, gouda, halloumi y más, con la historia de cada uno y tres niveles.','sopa de letras de quesos, sopa de letras de comidas, sopa de letras de alimentos'),
exc='Una tabla con dieciséis quesos, de Cotija a Chipre, y lo que conviene saber antes de cortarlos.',
json=J('los quesos','queso, leche, vaca, cabra, oveja, corteza, brie, fundido, fresco, azul','mozzarella, parmesano, manchego, cheddar, gouda, provolone, camembert, emmental, gruyer, feta, roquefort, ricota, Cotija, Oaxaca, panela, halloumi','cuajo, suero, cuajada, moho, maduración, salmuera, Cabrales, Torta del Casar, Idiazábal, Mahón, burrata, mascarpone, gorgonzola, pecorino, raclette, fondue, quesillo, Chihuahua, reblochon, stilton'),
intro=['Leche, un poco de cuajo, sal y tiempo. Con cuatro cosas la humanidad ha hecho miles de quesos, y todavía discute cuál es el mejor. Esta <strong>sopa de letras de comidas</strong> no toma partido, pero abre el apetito.','El nivel fácil cabe en la puerta de la nevera. El medio, la tabla completa. El difícil huele: hay mohos, cuevas y un par de nombres españoles que se comen con cuchara.'],
h2='La tabla, pieza por pieza',lead='De dónde viene cada uno y a qué sabe la historia.',
defs=D('''Mozzarella: se estira en agua caliente hasta que hace hebras. Nació cerca de Nápoles.
Parmesano: el auténtico madura al menos doce meses. Cada rueda ronda los 40 kilos.
Manchego: solo de leche de oveja de raza manchega.
Cheddar: el naranja lleva achiote. Sin él, sería color crema.
Gouda: se llama así por la ciudad donde se vendía, no por donde se hacía.
Provolone: se cuelga de una cuerda para madurar, y se nota en la forma.
Camembert: blando y francés. Viaja en su cajita redonda de madera.
Emmental: el de los agujeros grandes. Suizo.
Gruyer: también suizo, y casi sin agujeros, por más que digan los dibujos animados.
Feta: griego, blanco y guardado en salmuera.
Roquefort: azul, de oveja, madurado en unas cuevas del sur de Francia.
Ricota: se hace con el suero que sobra. El nombre significa «recocida».
Cotija: mexicano, seco y salado. Se desmorona sobre los elotes.
Oaxaca: una bola de hebras. Se deshilacha con los dedos.
Panela: fresco y blanco, con la marca del canasto.
Halloumi: de Chipre. Va a la plancha y no se derrite.'''),
cuerpo=[('h','El misterio de los agujeros'),('p','Durante un siglo se culpó solo a las bacterias, que sueltan gas dentro de la masa. Pero los agujeros del emmental se estaban haciendo cada vez más pequeños, y nadie sabía por qué. En 2015 un instituto suizo dio con la pieza que faltaba: motitas de heno que caían en el cubo durante el ordeño. El gas se junta alrededor de ellas. Con el ordeño moderno, tan limpio, desaparecía el heno y, con él, el agujero.'),
('h','Una merienda para el otro mundo'),('p','El queso más antiguo que se conserva apareció en el noroeste de China, sobre el cuello de unas momias enterradas hace unos 3.600 años. En 2024 se publicó el análisis de su ADN: era queso de <strong>kéfir</strong>, de leche de vaca y de cabra. Nadie lo ha probado.'),
('h','Por qué unos se derriten y otros no'),('p','Al calentarse, las proteínas se sueltan y la grasa corre. Eso hacen el Oaxaca, el cheddar joven y la mozzarella. El <strong>halloumi</strong> se cuece durante su elaboración y queda tan firme que en la sartén se dora por fuera y aguanta por dentro. Los muy curados, como el parmesano, tienen poca agua y se tuestan antes que fundirse.'),
('h','Un consejo de nevera'),('p','Sácalos media hora antes de comerlos. El frío apaga el sabor. Y guárdalos en papel, no apretados en plástico: necesitan respirar un poco. Si uno blando y fresco tiene un moho que no le corresponde, a la basura entero.')],
rel='Muchos de estos acaban sobre una pizza o dentro de una pasta, en la sopa de letras de la cocina italiana. Los españoles del nivel difícil se sienten en casa en la sopa de letras de la cocina española. Y el pan para acompañar se hornea en la sopa de letras de la panadería.',
fr='Entre bocado y bocado, un poco de ciencia:',tests=['preguntas-de-quimica-sobre-la-vida-cotidiana','preguntas-de-biologia-sobre-los-hongos','preguntas-de-quimica-sobre-los-acidos-y-las-bases','paises-de-europa'],
faq=[('¿Qué es el cuajo?','Una sustancia con enzimas que corta la leche y separa la parte sólida, la cuajada, del suero. Puede ser animal, vegetal o de laboratorio.'),('¿La corteza se come?','La blanca del brie y del camembert, sí. La de cera o parafina, no.'),('¿Por qué huelen tanto algunos?','Por las bacterias que viven en la corteza. Algunas son parientes de las que hacen oler los pies, así que la comparación no es tan injusta.')])
