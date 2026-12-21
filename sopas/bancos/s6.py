def L(s): return [x.strip() for x in s.split(',')]
def J(t,f,m,d,a=10,b=14,c=16): return {"tema":t,"niveles":{"facil":{"lado":a,"palabras":L(f)},"medio":{"lado":b,"palabras":L(m)},"dificil":{"lado":c,"palabras":L(d)}}}
def D(s): return [tuple(x.strip().split(': ',1)) for x in s.strip().split('\n')]
S={}
S['computadora']=dict(titulo='Sopa de letras de tecnología: la computadora',slug='sopa-de-letras-de-tecnologia-la-computadora',cat=25,fecha='2027-01-02 09:38:00',
seo=('Sopa de letras de tecnología: la computadora, gratis','Sopa de letras de tecnología gratis: procesador, navegador, antivirus y más palabras de la computadora, explicadas y en tres niveles.','sopa de letras de tecnología, sopa de letras de informática, sopa de letras de computación'),
exc='Procesador, cursor, contraseña: dieciséis palabras de la computadora escondidas entre las letras, y para qué sirve cada una.',
json=J('la computadora','ratón, teclado, pantalla, cable, botón, correo, foto, archivo, internet, carpeta','procesador, monitor, impresora, programa, navegador, contraseña, disco duro, memoria, ventana, cursor, parlantes, escáner, antivirus, servidor, portátil, webcam','tarjeta madre, algoritmo, hardware, software, firmware, periférico, ventilador, microchip, megabyte, gigabyte, bluetooth, encriptar, descargar, respaldo, código binario, fibra óptica, módem, router, interfaz, formatear'),
intro=['¿Ya probaste apagarla y volverla a encender? Mientras arranca, juega esta <strong>sopa de letras de tecnología</strong>, hecha solo con palabras de la computadora: lo que se toca, lo que se mira y lo que trabaja escondido dentro de la caja.','El nivel fácil lo resuelve quien nunca abrió un manual. El medio trae dieciséis palabras de uso diario. Para el difícil conviene haber peleado alguna vez con un router.'],
h2='Para qué sirve cada cosa',lead='Las dieciséis del nivel medio, sin idioma de técnico.',
defs=D('''Procesador: hace las cuentas, miles de millones por segundo.
Monitor: lo que se enciende y te mira. Sin él, la máquina sigue funcionando a ciegas.
Impresora: falla el día de la entrega. Es casi una tradición.
Programa: una lista de instrucciones que la máquina obedece al pie de la letra.
Navegador: la puerta a las páginas web. Es con lo que estás viendo esta.
Contraseña: larga, distinta en cada sitio y nunca en un papelito pegado a la pantalla.
Disco duro: guarda tus cosas aunque cortes la luz.
Memoria: la RAM es el escritorio donde se trabaja. Al apagar, queda vacía.
Ventana: un rectángulo por tarea. Quien tiene treinta abiertas sabe de qué hablamos.
Cursor: la rayita que parpadea esperando que escribas algo.
Parlantes: en otros países, altavoces o bocinas.
Escáner: convierte un papel en una imagen.
Antivirus: vigila los archivos que entran y aparta los peligrosos.
Servidor: una computadora que atiende pedidos de otras, día y noche.
Portátil: la que se dobla y va en la mochila. También laptop o notebook.
Webcam: la primera apuntaba a una cafetera de la Universidad de Cambridge, para no caminar en vano.'''),
cuerpo=[('h','Una polilla en el cuaderno'),('p','En 1947, los técnicos de una computadora de Harvard buscaban por qué fallaba y encontraron una polilla atrapada en un relé. La pegaron con cinta en el libro de registro. Ya se usaba «bug», bicho, para hablar de fallas de las máquinas, y por eso la anotación tenía gracia: esta vez el bicho era de verdad.'),
('h','Cuando ocupaba una sala entera'),('p','La ENIAC, presentada en 1946 en Estados Unidos, pesaba cerca de 27 toneladas y tenía unas 18.000 válvulas. El teléfono que llevas en el bolsillo calcula muchísimo más rápido. Y no hace falta entrar en él a cambiar bombillas.'),
('h','Palabras raras del nivel difícil'),('p','<strong>Bluetooth</strong> es el apodo de un rey vikingo, Harald «Diente Azul», que unió Dinamarca y Noruega. El símbolo junta sus dos iniciales en letras rúnicas. El <strong>código binario</strong> escribe todo, incluida esta frase, con ceros y unos. Y <strong>encriptar</strong> es revolver un mensaje para que solo lo lea quien tiene la clave.'),('p','¿<strong>Hardware</strong> o <strong>software</strong>? Un truco viejo: lo primero es lo que puedes golpear, y lo segundo, lo que solo puedes insultar.')],
rel='Si la usas más para jugar que para trabajar, sigue con la sopa de letras de videojuegos. Los ceros y los unos tienen parientes en la sopa de letras de números. Y para apagar la pantalla un rato está la sopa de letras de juegos tradicionales.',
fr='Lo que mueve a una máquina por dentro también se pregunta:',tests=['preguntas-de-fisica-sobre-la-electricidad-y-el-magnetismo','preguntas-de-matematicas-sobre-la-logica','preguntas-de-fisica-sobre-la-luz-y-el-sonido','preguntas-de-quimica-sobre-los-metales'],
faq=[('¿Computadora, computador u ordenador?','Las tres están bien. En México y Argentina se dice «computadora», en Chile y Colombia es más común «computador», y en España, «ordenador», que viene del francés.'),('¿Internet y la web son lo mismo?','No. Internet es la red que conecta las máquinas. La web son las páginas que viajan por ella, y la propuso Tim Berners-Lee en 1989. El correo, por ejemplo, usa internet y es anterior a la web.'),('¿Quién inventó el ratón?','Douglas Engelbart, en los años sesenta. El primero era una cajita de madera con ruedas.')])

S['muertos']=dict(titulo='Sopa de letras de Día de Muertos: la ofrenda',slug='sopa-de-letras-de-dia-de-muertos-la-ofrenda',cat=26,fecha='2027-01-02 13:12:00',
seo=('Sopa de letras de Día de Muertos: la ofrenda, gratis','Sopa de letras de Día de Muertos gratis: cempasúchil, copal, papel picado y todo lo que lleva la ofrenda, con su significado.','sopa de letras de día de muertos, sopa de letras día de muertos'),
exc='Cempasúchil, copal, pan de muerto: lo que lleva una ofrenda, escondido entre las letras, y qué quiere decir cada cosa.',
json=J('Día de Muertos: la ofrenda','velas, flores, foto, agua, altar, fruta, papel, dulces, comida, familia','cempasúchil, calavera, copal, papel picado, pan de muerto, catrina, incienso, veladora, camino, panteón, mariposa, recuerdo, retrato, chocolate, tamales, calabaza','sahumerio, petate, xoloitzcuintle, Mictlán, Mixquic, Janitzio, Pátzcuaro, alebrije, amaranto, calaverita, terciopelo, difuntos, Posada, Todos Santos, mezcal, atole, tejocotes, hojaldra, monarca, crisantemo'),
intro=['Una noche al año se pone la mesa para los que ya no están. En esta <strong>sopa de letras de Día de Muertos</strong> armamos la ofrenda palabra por palabra: primero la luz, después las flores, y al final lo que más le gustaba comer.','El nivel fácil es el altar de una casa cualquiera. En el medio hay dieciséis palabras. El difícil viaja hasta Mixquic, a las islas de Michoacán y al Mictlán.'],
h2='Qué significa cada cosa en la ofrenda',lead='Las familias lo cuentan de maneras distintas. Esta es una de las más repetidas.',
defs=D('''Cempasúchil: su color y su aroma guían a las almas hasta la casa. El nombre es náhuatl.
Calavera: de azúcar, de chocolate o de amaranto. A veces lleva un nombre escrito en la frente.
Copal: resina que se quema y perfuma el altar. Ya se usaba antes de la llegada de los españoles.
Papel picado: representa el viento. Si se mueve, alguien llegó.
Pan de muerto: las tiras de arriba son los huesos, y la bolita del centro, el cráneo.
Catrina: la calavera elegante de sombrero ancho.
Incienso: limpia el lugar antes de recibir a las visitas.
Veladora: hay quien enciende una por cada difunto, y una más por los olvidados.
Camino: se hace con pétalos, desde la puerta hasta el altar.
Panteón: así se le dice en México al cementerio. Esa noche se llena de gente.
Mariposa: la monarca llega a los bosques de Michoacán y del Estado de México a comienzos de noviembre.
Recuerdo: lo único que de verdad no puede faltar.
Retrato: va en lo más alto, para que se sepa de quién es la fiesta.
Chocolate: caliente, porque el viaje es largo.
Tamales: los difuntos se llevan el aroma. Los vivos se quedan con lo demás.
Calabaza: en dulce, con piloncillo y canela.'''),
cuerpo=[('h','La dama del sombrero'),('p','La dibujó el grabador José Guadalupe <strong>Posada</strong> hacia 1910, para burlarse de quienes fingían ser europeos y renegaban de su origen. Solo tenía cabeza y sombrero. El vestido se lo puso Diego Rivera en un mural de 1947, donde aparece del brazo del propio Posada.'),
('h','Un perro para cruzar el río'),('p','Los mexicas contaban que el alma tardaba cuatro años en llegar al <strong>Mictlán</strong>, el lugar de los muertos. En el camino había un río, y se cruzaba con ayuda de un perro. Por eso muchas ofrendas llevan un <strong>xoloitzcuintle</strong> de barro. El <strong>petate</strong> también tiene su motivo: después de semejante viaje, hay que descansar.'),
('h','Dos pueblos que no duermen'),('p','En <strong>Mixquic</strong>, al sur de la Ciudad de México, apagan la luz eléctrica del panteón y lo iluminan con miles de velas. En <strong>Janitzio</strong>, una isla del lago de <strong>Pátzcuaro</strong>, las familias pasan la noche junto a las tumbas cubiertas de flores.'),
('h','Escribe una calaverita'),('p','Es una rima en broma donde la muerte viene a buscar a alguien que está muy vivo. Elige a un amigo, usa tres palabras de esta sopa y léesela en voz alta. Si se ríe, quedó bien.')],
rel='Esta fiesta no es de sustos. Para eso está la sopa de letras de Halloween, llena de monstruos. Si te interesa cómo despedían a los suyos otros pueblos antiguos, entra en la sopa de letras del antiguo Egipto. Y los tamales tienen buena compañía en la sopa de letras de tacos y antojitos.',
fr='De las flores al mapa de México, con preguntas:',tests=['estados-de-mexico','preguntas-de-biologia-sobre-las-plantas','preguntas-de-quimica-sobre-el-fuego','preguntas-de-anatomia-sobre-los-huesos'],
faq=[('¿Qué días se celebra?','Son dos días seguidos, 1 y 2 de noviembre. Primero llegan los niños, y al día siguiente, los adultos. Muchas casas empiezan a preparar todo unos días antes.'),('¿Cuántos niveles lleva el altar?','Depende de la región y del espacio. Los de dos niveles representan el cielo y la tierra. Los de siete son los pasos que da el alma hasta descansar.'),('¿Es una fiesta reconocida en el mundo?','Sí. La Unesco inscribió en 2008 la fiesta indígena dedicada a los muertos en su lista del patrimonio cultural inmaterial.')])

S['domesticos']=dict(titulo='Sopa de letras de animales: los domésticos',slug='sopa-de-letras-de-animales-los-domesticos',cat=21,fecha='2027-01-02 16:51:00',
seo=('Sopa de letras de animales domésticos para jugar gratis','Sopa de letras de animales domésticos gratis: caballo, hámster, periquito, cobaya y más, con un dato de cada uno y tres niveles.','sopa de letras de animales domésticos, sopa de letras animales domesticos'),
exc='Los que viven en casa, en el corral y en la pecera: dieciséis animales domésticos y algo que quizá no sabías de cada uno.',
json=J('animales domésticos','perro, gato, vaca, gallina, pato, cerdo, oveja, cabra, burro, conejo','caballo, hámster, canario, periquito, tortuga, gallo, pavo, ganso, yegua, ternero, carnero, cobaya, abeja, llama, paloma, pez dorado','alpaca, dromedario, búfalo, mula, hurón, chinchilla, codorniz, agapornis, lechón, potrillo, pollito, cordero, cabrito, jerbo, gusano de seda, reno, camello, cebú, becerro, borrego'),
intro=['Uno duerme a los pies de tu cama y otro te despierta a las cinco de la mañana sin que se lo pidas. Esta <strong>sopa de letras de animales domésticos</strong> es para los que viven con nosotros, en el sofá, en el establo o en una pecera.','El fácil es la granja de los cuentos. En el medio hay dieciséis, con plumas, lana y escamas. En el difícil se cuelan crías y animales domésticos de otros países, como el reno.'],
h2='Lo que no te cuentan de cada uno',lead='Los del nivel medio, con un dato por cabeza.',
defs=D('''Caballo: puede dormitar de pie, pero para el sueño profundo se acuesta.
Hámster: guarda comida en los cachetes y la descarga en su escondite.
Canario: lleva el nombre de las islas Canarias, y no al revés.
Periquito: es australiano. Algunos aprenden a imitar palabras.
Tortuga: vive décadas, así que puede heredarla un nieto.
Gallo: no espera al sol. Tiene un reloj interno que le avisa antes.
Pavo: se domesticó en México, mucho antes de viajar a Europa.
Ganso: avisa a gritos cuando entra un extraño. Cumple mejor que varias alarmas.
Yegua: su embarazo dura unos once meses.
Ternero: se pone de pie poco después de nacer, aunque le tiemblen las patas.
Carnero: el macho de la oveja. Sus cuernos se enroscan.
Cobaya: también cuy o conejillo de Indias. No es conejo ni viene de la India, sino de los Andes.
Abeja: para hacer un kilo de miel hacen falta millones de visitas a las flores.
Llama: cuando se enoja, escupe. Casi siempre a otra llama.
Paloma: encuentra el camino a casa desde cientos de kilómetros.
Pez dorado: eso de que recuerda tres segundos es un cuento. Aprende y se acuerda durante meses.'''),
cuerpo=[('h','El primero fue el perro'),('p','Desciende de lobos y vive con la gente desde hace unos quince mil años, antes de que existieran las granjas. El gato llegó mucho más tarde, cuando hubo graneros con ratones. Hay quien dice que a él nadie lo domesticó: vio que le convenía y se quedó.'),
('h','Quién es hijo de quién'),('p','El <strong>potrillo</strong> es de la yegua, el <strong>becerro</strong> es de la vaca, el <strong>lechón</strong> es de la cerda y el <strong>cabrito</strong>, de la cabra. La <strong>mula</strong> es un caso aparte: su padre es un burro, y su madre, una yegua. Es fuerte y paciente, pero casi nunca puede tener crías.'),
('h','Domésticos que no esperabas'),('p','El <strong>gusano de seda</strong> lleva tantos siglos con las personas que su mariposa ya no sabe volar. El <strong>reno</strong> tira de trineos en el norte de Europa y de Asia. La <strong>alpaca</strong>, prima de la llama, no carga bultos: se cría por su fibra, que es más suave.'),
('h','¿Una joroba o dos?'),('p','El <strong>dromedario</strong> tiene una, y el <strong>camello</strong>, dos. Para acordarte, acuesta la D de dromedario: le queda una sola curva hacia arriba. Dentro de la joroba no hay agua, sino grasa.')],
rel='Si prefieres a los que nadie puede tener en casa, entra en la sopa de letras de animales de la selva. La sopa de letras de aves trae más plumas. Y para aprender a llamarlos en otro idioma está la sopa de letras de animales en inglés.',
fr='Más patas, más plumas y algunos porqués:',tests=['preguntas-de-biologia-sobre-los-animales','preguntas-de-biologia-sobre-genetica','preguntas-de-biologia-sobre-la-evolucion','cordillera-de-los-andes'],
faq=[('¿Animal doméstico y mascota es lo mismo?','No siempre. La vaca y la abeja son domésticas y casi nadie las tiene de mascota. Un animal salvaje en una jaula puede ser mascota, pero no por eso se vuelve doméstico.'),('¿Cordero, borrego y oveja son distintos?','Son el mismo animal. «Cordero» es la cría de menos de un año, y «oveja», la hembra adulta. «Borrego» cambia según el país: en México se le dice así a cualquiera de ellos.'),('¿Cuál es el más numeroso?','Entre las aves y los mamíferos, la gallina, por muchísima diferencia. Hay varias por cada persona.')])

S['prodigo']=dict(titulo='Sopa de letras de la Biblia: el hijo pródigo',slug='sopa-de-letras-de-la-biblia-el-hijo-prodigo',cat=22,fecha='2027-01-03 06:44:00',
seo=('Sopa de letras de la Biblia: el hijo pródigo, gratis','Sopa de letras del hijo pródigo gratis: herencia, algarrobas, becerro, perdón y más, con el versículo de Lucas 15 y tres niveles.','sopa de letras del hijo pródigo, sopa de letras de la biblia'),
exc='La parábola del hijo pródigo en dieciséis palabras, con el versículo de Lucas 15 donde aparece cada una.',
json=J('el hijo pródigo','hijo, padre, anillo, cerdos, fiesta, hambre, casa, campo, abrazo, música','herencia, pródigo, becerro, sandalias, algarrobas, hermano, vestido, jornaleros, perdón, danzas, cabrito, siervos, hacienda, pecado, compasión, Lucas','parábola, arrepentimiento, misericordia, provincia, despilfarro, ciudadano, banquete, enojo, reconciliación, fariseos, publicanos, escribas, oveja perdida, regreso, abundancia, dracma, humildad, derroche, celos, Rembrandt'),
intro=['Un muchacho pide su parte, se va lejos, lo pierde todo y ensaya un discurso para volver. No llega a terminarlo. Con esa historia hicimos esta <strong>sopa de letras de la Biblia</strong>, dedicada al hijo pródigo.','El nivel fácil sigue el relato de corrido. El medio lleva los detalles, del anillo a las algarrobas. En el difícil también están los que escuchaban a Jesús ese día, y no todos de buena gana.'],
h2='La historia, palabra por palabra',lead='Todo sucede en Lucas 15, del versículo 11 al 32.',
defs=D('''Herencia: el menor la pidió con su padre todavía vivo (v. 12).
Pródigo: quiere decir que gasta sin medida. No significa «el que vuelve».
Becerro: el gordo, el que se guardaba para una gran ocasión (v. 23).
Sandalias: calzado para quien llegaba descalzo, como un hijo y no como un sirviente (v. 22).
Algarrobas: vainas que comían los cerdos. Él habría querido llenarse con ellas (v. 16).
Hermano: el mayor. Estaba en el campo y se enteró por la música (v. 25).
Vestido: el padre mandó traer el mejor (v. 22).
Jornaleros: trabajadores por día. En casa de su padre tenían pan de sobra (v. 17).
Perdón: la palabra no aparece en el relato, pero todo trata de eso.
Danzas: se oían desde afuera (v. 25).
Cabrito: lo que el mayor reclamó que nunca le habían dado (v. 29).
Siervos: los que corrieron a preparar la celebración (v. 22).
Hacienda: así llaman a los bienes de la familia las Biblias más antiguas en español (v. 12).
Pecado: «he pecado contra el cielo y contra ti», empezaba el discurso (v. 21).
Compasión: lo que sintió el padre al verlo cuando aún estaba lejos (v. 20).
Lucas: el único de los cuatro evangelios que la cuenta.'''),
cuerpo=[('h','Por qué los cerdos'),('p','Para un judío de aquella época el cerdo era un animal impuro, según Levítico 11. Cuidarlos ya era caer muy bajo. Envidiarles la comida era tocar fondo. Quien oía la historia entendía enseguida lo mal que estaba el muchacho.'),
('h','Un padre que corre'),('p','Un hombre mayor y respetado no corría en público. Este corre, abraza y besa antes de oír una sola explicación. El hijo pensaba pedir trabajo como <strong>jornalero</strong>, y el padre no lo deja llegar a esa parte.'),
('h','Tres cosas perdidas'),('p','El capítulo tiene tres historias seguidas: una <strong>oveja perdida</strong> entre cien, una <strong>dracma</strong> entre diez y un hijo entre dos. Jesús las contó porque los <strong>fariseos</strong> y los <strong>escribas</strong> murmuraban de él, por sentarse a comer con pecadores.'),
('h','El final que falta'),('p','El hermano mayor se queda afuera, enojado, y el padre sale a rogarle que entre. ¿Entró? Lucas no lo dice. Pregúntalo en la mesa cuando terminen la sopa, porque cada uno suele tener su respuesta.')],
rel='Para seguir con la vida de Jesús está la sopa de letras de los milagros de Jesús. Quien prefiera reyes y profetas tiene la sopa de letras del libro de Reyes. Y si te quedaste pensando en los dos hermanos, juega la sopa de letras de las emociones: ahí aparecen casi todas las de esta historia.',
fr='¿Cuánto recuerdas de los evangelios y de las familias de la Biblia?',tests=['preguntas-biblicas-sobre-jesus','preguntas-biblicas-sobre-la-familia','preguntas-biblicas-del-nuevo-testamento','preguntas-de-personajes-biblicos','preguntas-capciosas-de-la-biblia'],
faq=[('¿Dónde está la parábola del hijo pródigo?','En el evangelio de Lucas, capítulo 15, versículos 11 al 32. No se repite en Mateo, Marcos ni Juan.'),('¿Cómo se llamaban los hijos?','No se sabe. Ninguno de los personajes tiene nombre. Se los conoce como el menor, el mayor y el padre.'),('¿Qué tiene que ver Rembrandt?','Pintó el regreso del hijo en uno de sus últimos cuadros. Está en el museo del Hermitage, en San Petersburgo.')])

S['meses']=dict(titulo='Sopa de letras en inglés: los meses y los días',slug='sopa-de-letras-en-ingles-los-meses-y-los-dias',cat=23,fecha='2027-01-03 10:08:00',
seo=('Sopa de letras de los meses y días en inglés, gratis','Sopa de letras de los meses del año y los días de la semana en inglés, gratis: con traducción, origen del nombre y tres niveles.','sopa de letras de los meses del año en inglés, sopa de letras días de la semana en inglés'),
exc='Los meses, los días y las estaciones en inglés, escondidos entre las letras, con la historia de sus nombres.',
json=J('los meses y los días en inglés','Monday, Friday, Sunday, April, June, July, March, week, month, year','January, February, August, September, October, November, December, Tuesday, Wednesday, Thursday, Saturday, spring, summer, autumn, winter, today','yesterday, tomorrow, weekend, midnight, afternoon, morning, evening, calendar, birthday, holiday, decade, century, hour, minute, second, fortnight, season, daily, leap year, schedule'),
intro=['Tarde o temprano hay que decir una fecha en inglés: en el médico, en el trabajo o en la escuela de los niños. Esta <strong>sopa de letras de los meses y los días en inglés</strong> sirve para que no te tome por sorpresa.','En el fácil están los más cortos. El medio junta los meses largos, cuatro días y las estaciones. El difícil es para hablar del tiempo entero, desde un segundo hasta un siglo.'],
h2='Traducción y origen de cada palabra',lead='Muchos de estos nombres son de dioses, y otros están mal contados.',
defs=D('''January: enero. Por Jano, el dios romano de las puertas.
February: febrero. La primera «r» se escribe, pero mucha gente no la pronuncia.
August: agosto, en honor al emperador Augusto.
September: septiembre. Viene de «siete», aunque es el noveno.
October: octubre. Viene de «ocho», y es el décimo.
November: noviembre. En Estados Unidos, el mes del pavo.
December: diciembre. Viene de «diez», y es el doce.
Tuesday: martes. Es el día de Tiw, un dios germano de la guerra, como Marte.
Wednesday: miércoles, el día de Woden. La primera «d» no suena.
Thursday: jueves. Es el día de Thor, el del martillo.
Saturday: sábado, el día de Saturno.
Spring: primavera. También es un resorte, y un salto.
Summer: verano.
Autumn: otoño. En Estados Unidos se oye más «fall», caída, por las hojas.
Winter: invierno.
Today: hoy. Junta «to» y «day».'''),
cuerpo=[('h','Por qué el nueve se llama siete'),('p','El calendario romano más antiguo empezaba en marzo. Contando desde ahí, septiembre era el séptimo, y diciembre, el décimo. Después el año pasó a comenzar en enero, pero nadie cambió los nombres. El inglés heredó el enredo, igual que el español.'),
('h','«In», «on» y «at» sin dudar'),('p','Piensa de lo grande a lo pequeño. Con meses, años y estaciones va «in»: in July, in 2027, in winter. Con días y fechas va «on»: on Monday, on July 4th. Con horas va «at»: at noon, at 8:30.'),
('h','Cuidado con el orden de la fecha'),('p','En Estados Unidos se escribe primero el mes. Un 03/04 es el 4 de marzo, y no el 3 de abril. Si vas a llenar un formulario y te queda la duda, escribe el mes con letras.'),
('h','Las mayúsculas sí importan'),('p','En español escribimos «lunes» y «enero» con minúscula. En inglés, los días y los meses llevan siempre mayúscula. Las estaciones, en cambio, no: spring, summer, fall.'),
('h','Dos del nivel difícil'),('p','<strong>Fortnight</strong> son dos semanas, y viene de «catorce noches». Se dice en Inglaterra, y casi nada en Estados Unidos. <strong>Leap year</strong> es el año bisiesto. «Leap» es saltar.')],
rel='Ya sabes decir cuándo. Para decir qué haces, sigue con la sopa de letras de verbos en inglés. A cada estación se le puede poner un tono con la sopa de letras de los colores en inglés. Y si buscas la primera de la serie, es la sopa de letras en inglés.',
fr='Fechas, estaciones y vueltas al Sol, ahora en español:',tests=['preguntas-de-matematicas-sobre-el-calendario','preguntas-de-astronomia-sobre-el-sistema-solar','estados-de-estados-unidos','preguntas-de-historia-universal'],
faq=[('¿Dónde está el mes de mayo?','No está. «May» tiene tres letras, y una palabra tan corta se forma sola por casualidad en cualquier rincón del tablero.'),('¿La semana en inglés empieza el lunes o el domingo?','En los calendarios de Estados Unidos, la primera columna suele ser el domingo. En el Reino Unido se acostumbra empezar por el lunes.'),('¿Cómo se lee una fecha?','Con número de orden: «July 4th» se dice «July fourth». Al año se lo parte en dos: 1995 es «nineteen ninety-five».')])

S['europa']=dict(titulo='Sopa de letras de países: Europa y sus capitales',slug='sopa-de-letras-de-paises-europa-y-sus-capitales',cat=27,fecha='2027-01-03 13:37:00',
seo=('Sopa de letras de países: Europa y sus capitales','Sopa de letras de países y capitales de Europa gratis: Viena, Praga, Oslo, Zagreb y más, con su país, un dato y tres niveles.','sopa de letras de países, sopa de letras de países y ciudades'),
exc='Dieciséis capitales de Europa escondidas entre las letras, con el país al que pertenecen y algo para recordar cada una.',
json=J('Europa y sus capitales','España, Francia, Italia, Grecia, París, Roma, Madrid, Lisboa, Londres, Suiza','Atenas, Viena, Berlín, Praga, Varsovia, Budapest, Dublín, Bruselas, Ámsterdam, Copenhague, Estocolmo, Oslo, Helsinki, Sofía, Bucarest, Zagreb','Reikiavik, Liubliana, Bratislava, Luxemburgo, La Valeta, Tallin, Riga, Vilna, Sarajevo, Belgrado, Tirana, Skopie, Podgorica, Chisináu, Minsk, Kiev, Berna, Andorra la Vella, San Marino, Moscú'),
intro=['Con un buen pase de tren podrías desayunar en un país y cenar en otro. Con esta <strong>sopa de letras de países</strong> no hace falta ni la maleta: recorremos Europa de capital en capital.','El fácil mezcla países y ciudades que todos conocen. En el medio hay dieciséis capitales. El difícil separa a quien miró el mapa de quien lo estudió, y ahí te espera Podgorica.'],
h2='De qué país es cada capital',lead='Tápalas con la mano, di el país y mira si acertaste.',
defs=D('''Atenas: Grecia. En 1896 recibió los primeros Juegos Olímpicos modernos.
Viena: Austria. El Danubio la cruza, y el vals también.
Berlín: Alemania. Estuvo partida por un muro hasta 1989.
Praga: República Checa. Su reloj astronómico es de 1410 y todavía da la hora.
Varsovia: Polonia. El centro antiguo se reconstruyó casi piedra por piedra después de la guerra.
Budapest: Hungría. Nació en 1873, al unirse Buda, Óbuda y Pest.
Dublín: Irlanda. Los vikingos tuvieron allí un puerto.
Bruselas: Bélgica. Aquí trabajan las principales instituciones de la Unión Europea.
Ámsterdam: Países Bajos. Es la capital, aunque el gobierno está en La Haya.
Copenhague: Dinamarca. Su Sirenita es mucho más pequeña de lo que uno espera.
Estocolmo: Suecia. Está repartida en catorce islas.
Oslo: Noruega. Hasta 1925 se llamó Kristiania.
Helsinki: Finlandia. Mira al mar Báltico.
Sofía: Bulgaria. Lleva acento en la «i», igual que el nombre de mujer.
Bucarest: Rumania. Su Parlamento es uno de los edificios más pesados del mundo.
Zagreb: Croacia. De «croata» viene la palabra «corbata».'''),
cuerpo=[('h','Las tres bálticas, en orden'),('p','Estonia, Letonia y Lituania se confunden siempre. El truco es el abecedario: de norte a sur van en orden alfabético. Sus capitales, de arriba abajo, son <strong>Tallin</strong>, <strong>Riga</strong> y <strong>Vilna</strong>.'),
('h','Récords de bolsillo'),('p','<strong>Reikiavik</strong>, en Islandia, es la capital más al norte de un país independiente. <strong>Andorra la Vella</strong>, en los Pirineos, es la más alta de Europa, a unos mil metros. <strong>La Valeta</strong>, en Malta, es la más pequeña de la Unión Europea: se cruza a pie en un rato.'),('p','<strong>Bratislava</strong> tiene otra rareza. Está pegada a la frontera, y toca dos países: Austria y Hungría. Viena queda a una hora de camino.'),
('h','Las que nacieron de un mismo país'),('p','<strong>Belgrado</strong> era la capital de Yugoslavia, que se deshizo a partir de 1991. De ahí salieron, entre otros, los países de <strong>Liubliana</strong>, Zagreb, <strong>Sarajevo</strong>, <strong>Skopie</strong> y <strong>Podgorica</strong>. ¿Puedes decir cuál es cuál? Son Eslovenia, Croacia, Bosnia y Herzegovina, Macedonia del Norte y Montenegro.')],
rel='El resto del planeta está en la sopa de letras de países. Para saber quién mandaba en medio continente hace dos mil años, juega la sopa de letras del Imperio romano. Y los ríos, las sierras y los cabos tienen su lugar en la sopa de letras de geografía.',
fr='Cinco maneras de volver a cruzar Europa:',tests=['paises-de-europa','capitales-del-mundo','capitales-a-orillas-de-rios','rios-de-europa','paises-mas-pequenos-del-mundo'],
faq=[('¿Cuántos países hay en Europa?','Entre 44 y 50, según a quién se cuente. La duda está en los que tienen una parte en Asia, como Turquía o Kazajistán, y en los que no todos reconocen, como Kosovo.'),('¿Cuál es la capital de Suiza?','Berna, donde están el gobierno y el Parlamento. Muchos contestan Zúrich o Ginebra, que son más famosas.'),('¿Por qué no está Ankara?','Porque queda en la parte asiática de Turquía. Solo un pedacito del país, con media Estambul, está en Europa.')])

S['edfisica']=dict(titulo='Sopa de letras de educación física: ejercicios y calentamiento',slug='sopa-de-letras-de-educacion-fisica-ejercicios-y-calentamiento',cat=28,fecha='2027-01-03 17:14:00',
seo=('Sopa de letras de educación física para jugar gratis','Sopa de letras de educación física gratis: sentadillas, trote, equilibrio, plancha y más, con lo que trabaja cada ejercicio.','sopa de letras de educación física, sopa de letras educacion fisica'),
exc='Sentadillas, plancha, trote: dieciséis palabras de la clase de educación física, y qué trabaja cada una.',
json=J('educación física','correr, saltar, pelota, cuerda, silbato, cancha, equipo, tenis, agua, sudor','calentamiento, flexiones, sentadillas, abdominales, estiramiento, trote, zancadas, equilibrio, velocidad, resistencia, fuerza, flexibilidad, coordinación, colchoneta, plancha, postura','cuádriceps, gemelos, isquiotibiales, glúteos, bíceps, tríceps, deltoides, pectorales, articulación, pulsaciones, burpee, voltereta, hidratación, relevos, circuito, movilidad, respiración, espaldera, mancuernas, lumbares'),
intro=['Suena el silbato y nadie quiere ser el primero en dar la vuelta a la cancha. En esta <strong>sopa de letras de educación física</strong> el único músculo que se cansa es el ojo, aunque avisamos que da ganas de estirarse.','El nivel fácil es la clase de la escuela. El medio tiene los ejercicios y las capacidades de siempre. En el difícil toca saber cómo se llama lo que duele al día siguiente.'],
h2='Qué es y qué trabaja',lead='Del calentamiento a la colchoneta.',
defs=D('''Calentamiento: unos minutos suaves para que el cuerpo se entere de lo que viene.
Flexiones: pecho, hombros y brazos. En otros países, lagartijas o planchas.
Sentadillas: bajar como si hubiera una silla detrás. Piernas y glúteos.
Abdominales: el centro del cuerpo. El cuello no tiene que hacer la fuerza.
Estiramiento: despacio y sin rebotes.
Trote: correr a un ritmo en el que todavía puedes conversar.
Zancadas: un paso largo, y la rodilla de atrás casi roza el suelo.
Equilibrio: prueba en un solo pie. Ahora cierra los ojos.
Velocidad: hacer lo mismo en menos tiempo.
Resistencia: seguir cuando ya no tienes ganas.
Fuerza: mover, empujar o sostener un peso, aunque sea el tuyo.
Flexibilidad: cuánto se doblan y se estiran las articulaciones sin protestar.
Coordinación: que las manos y los pies se pongan de acuerdo. Saltar la cuerda la entrena.
Colchoneta: la mejor amiga de las volteretas.
Plancha: quieto, boca abajo, apoyado en los antebrazos. Un minuto parece diez.
Postura: cómo te sientas ahora mismo también cuenta.'''),
cuerpo=[('h','Dos, tres y cuatro cabezas'),('p','En latín, «ceps» viene de cabeza. El <strong>bíceps</strong> tiene dos, el <strong>tríceps</strong>, tres, y el <strong>cuádriceps</strong>, cuatro. Son los puntos donde el músculo empieza. El primero dobla el brazo, el segundo lo estira y el último estira la pierna.'),
('h','Un ejercicio con apellido'),('p','El <strong>burpee</strong> se llama así por Royal Huddleston Burpee, un fisiólogo de Nueva York. Lo ideó en los años treinta como una prueba corta para medir el estado físico, con pocas repeticiones. Hacer cincuenta seguidas fue idea de otros.'),
('h','Una pausa sin salir de la silla'),('p','Al terminar esta partida, prueba esto. Sube los hombros hacia las orejas, sostén tres segundos y suelta. Gira la cabeza despacio a un lado y al otro. Levántate, camina hasta la ventana y vuelve. Después pasa al nivel siguiente.'),
('h','Juega en movimiento'),('p','En grupo funciona mejor todavía. Quien encuentra una palabra elige un ejercicio de la lista, y los demás hacen cinco. Con el nivel medio salen dieciséis rondas, y nadie se queda sentado. Eso sí, si algo duele, se para.')],
rel='Las pruebas de pista y los saltos están en la sopa de letras de atletismo. Para jugar en equipo sigue con la sopa de letras de fútbol. Y si quieres saber qué hay debajo de cada músculo, abre la sopa de letras del cuerpo humano.',
fr='Recupera el aire respondiendo esto:',tests=['preguntas-de-anatomia','preguntas-de-anatomia-sobre-el-corazon','preguntas-de-anatomia-sobre-los-huesos','preguntas-de-fisica-sobre-el-movimiento','preguntas-de-fisica-sobre-las-maquinas-simples'],
faq=[('¿Cuáles son las capacidades físicas básicas?','Fuerza, resistencia, velocidad y flexibilidad. Las cuatro están en el nivel medio. El equilibrio y la coordinación suelen ir en un grupo aparte.'),('¿Se estira antes o después?','Antes conviene moverse: trotar, girar los brazos, levantar las rodillas. Los estiramientos quietos y largos quedan mejor para el final.'),('¿Cuál es el músculo más grande del cuerpo?','El glúteo mayor. Trabaja cada vez que subes una escalera o te levantas de una silla.')])

S['autoestima']=dict(titulo='Sopa de letras de emociones: la autoestima',slug='sopa-de-letras-de-emociones-la-autoestima',cat=29,fecha='2027-01-04 06:31:00',
seo=('Sopa de letras de la autoestima para jugar gratis online','Sopa de letras de la autoestima gratis: confianza, límites, talento, valentía y más palabras para tratarse mejor, en tres niveles.','sopa de letras autoestima, sopa de letras de emociones'),
exc='Confianza, límites, descanso: dieciséis palabras que hacen crecer la autoestima, explicadas sin sermones.',
json=J('la autoestima','amor, calma, sonrisa, espejo, valor, mirada, orgullo, logro, meta, fuerza','confianza, respeto, aceptación, seguridad, aprecio, identidad, talento, límites, cuidado, gratitud, valentía, autonomía, esfuerzo, descanso, opinión, dignidad','autoconcepto, autocuidado, asertividad, amabilidad, resiliencia, constancia, superación, crecimiento, ternura, autenticidad, independencia, motivación, optimismo, paciencia, cualidades, imperfección, comparación, aprendizaje, serenidad, compasión'),
intro=['Si le hablaras a un amigo como a veces te hablas a ti, ¿seguiría siendo tu amigo? Esta <strong>sopa de letras de la autoestima</strong> está hecha con palabras que conviene decirse más seguido.','No hay que creérselas todas hoy. En el nivel fácil hay diez, en el medio, dieciséis, y en el difícil, veinte de las largas. Encontrarlas ya es un comienzo.'],
h2='Qué quiere decir cada una',lead='En la vida real, no en un póster.',
defs=D('''Confianza: intentarlo sin tener la garantía de que va a salir.
Respeto: el que pides a los demás empieza por el que te das.
Aceptación: mirar lo que hay sin pelearse con eso. No es resignarse.
Seguridad: poder decir «no sé» y quedarse tranquilo.
Aprecio: notar lo que haces bien, aunque nadie lo aplauda.
Identidad: lo que sigue siendo tuyo cuando cambias de casa, de trabajo o de peinado.
Talento: eso que te sale fácil y crees que le sale fácil a todo el mundo.
Límites: un «no» dicho a tiempo ahorra muchos enojos.
Cuidado: comer, dormir, ir al médico. Lo mismo que harías por alguien que quieres.
Gratitud: también vale dirigirla hacia uno mismo.
Valentía: hablar con la voz temblando.
Autonomía: decidir por tu cuenta, y pedir ayuda cuando hace falta.
Esfuerzo: merece reconocimiento aunque el resultado no llegue.
Descanso: no es un premio. No hay que ganárselo.
Opinión: la tuya cuenta. La ajena es solo eso, una opinión.
Dignidad: no depende de lo que ganas ni de lo que tienes.'''),
cuerpo=[('h','El enemigo se llama comparación'),('p','Uno compara su día completo, con platos sucios y todo, con la mejor foto del día de otro. Así se pierde siempre. Una <strong>comparación</strong> más justa es contigo: ¿qué sabes hacer hoy que hace cinco años no sabías?'),
('h','Autoestima no es creerse más'),('p','Quien se quiere bien no necesita quedar por encima de nadie. Puede admitir un error, felicitar a otro y reírse de sí mismo. La <strong>asertividad</strong> va por ahí: decir lo que piensas sin aplastar y sin dejarte aplastar.'),
('h','Tres minutos con papel y lápiz'),('p','Elige tres palabras de la sopa que ya sean tuyas. Al lado de cada una, escribe una ocasión en que se notó. Tiene que ser algo concreto: «le dije a mi jefe que no podía», y no «soy valiente». Guarda el papel para un día malo.'),
('h','En grupo, al revés'),('p','Cada persona escribe su nombre en una hoja y la hace circular. Los demás ponen una palabra de la lista que la describa. Casi siempre aparece alguna que uno nunca habría escrito.')],
rel='La alegría, el miedo y todas las demás están en la sopa de letras de las emociones. Para lo que se construye con otros sirve la sopa de letras de la amistad. Y si te gustó la palabra «dignidad», sigue por la sopa de letras de valores.',
fr='Aprender algo nuevo también ayuda. Puedes empezar por aquí:',tests=['preguntas-de-biologia-sobre-el-cuerpo-humano','preguntas-biblicas-sobre-la-familia','preguntas-de-matematicas-sobre-la-logica','preguntas-de-anatomia-sobre-el-corazon'],
faq=[('¿Qué es la autoestima?','La valoración que uno hace de sí mismo. No es fija: cambia con los años y con lo que nos va pasando.'),('¿Se puede mejorar de adulto?','Sí. Ayudan las metas pequeñas y cumplidas, la gente que trata bien y hablarse con menos dureza. Si el malestar dura o pesa demasiado, vale la pena contárselo a alguien de confianza y a un profesional.'),('¿Sirve para jugar en clase o en un taller?','Sí. Una buena forma es que cada uno busque una sola palabra y cuente después por qué la eligió.')])

S['desayuno']=dict(titulo='Sopa de letras de comidas: el desayuno',slug='sopa-de-letras-de-comidas-el-desayuno',cat=24,fecha='2027-01-04 10:02:00',
seo=('Sopa de letras de comidas: el desayuno, gratis online','Sopa de letras de comidas del desayuno gratis: arepa, chilaquiles, panqueques, medialuna y más, de cada país, en tres niveles.','sopa de letras de comidas, sopa de letras del desayuno'),
exc='Arepas, chilaquiles, medialunas: el desayuno de media docena de países, escondido entre las letras.',
json=J('el desayuno','café, leche, huevo, jugo, miel, fruta, queso, tostada, avena, jamón','arepa, chilaquiles, panqueques, cereal, mermelada, mantequilla, yogur, granola, croissant, omelet, tocino, empanada, medialuna, waffles, molletes, chocolate','casabe, huevos rancheros, mangú, changua, calentado, baleada, pandebono, machaca, cachapa, marraqueta, salteña, porridge, muesli, pan con tomate, almojábana, bagel, smoothie, pupusa, sopaipilla, bolón de verde'),
intro=['Hay gente que no habla hasta el segundo café. Para esos primeros minutos sirve esta <strong>sopa de letras de comidas</strong>, dedicada entera al desayuno: se juega en silencio y con una sola mano.','El nivel fácil es la mesa de cualquier casa. El medio ya pide sartén. El difícil recorre América, de la baleada de Honduras al bolón de Ecuador, con un par de paradas en Europa.'],
h2='El menú, plato por plato',lead='Qué es cada cosa y dónde se pide.',
defs=D('''Arepa: masa de maíz, redonda y a la plancha. Venezuela y Colombia la reclaman, y las dos tienen razón.
Chilaquiles: tortilla frita bañada en salsa verde o roja, con crema y queso.
Panqueques: en España, tortitas. En México, hot cakes.
Cereal: primero la leche o primero el cereal, y ahí empieza la discusión.
Mermelada: del portugués «marmelo», membrillo, la fruta con que se hacía.
Mantequilla: en Argentina y Uruguay es manteca.
Yogur: la palabra es turca.
Granola: avena horneada con miel y frutos secos.
Croissant: famoso por Francia, pero con un antepasado en Viena.
Omelet: huevos batidos, doblados sobre lo que haya en la nevera.
Tocino: en España lo llaman beicon o panceta, según el corte.
Empanada: al horno o frita. En varios países también es de la mañana.
Medialuna: la prima argentina y uruguaya del croissant, más pequeña y a menudo dulce.
Waffles: los cuadritos no son adorno. Ahí se queda la miel.
Molletes: en México, medio pan con frijoles y queso, y al horno.
Chocolate: caliente. En Oaxaca lo preparan también con agua.'''),
cuerpo=[('h','La palabra lo explica'),('p','Desayunar es dejar el ayuno, el de toda la noche. El inglés dice lo mismo, pieza por pieza: «break» es romper, y «fast», ayuno.'),
('h','Arroz y frijoles a las siete'),('p','El gallo pinto es arroz con frijoles, y Costa Rica y Nicaragua llevan años discutiendo de quién es. En la República Dominicana el día empieza con <strong>mangú</strong>, un puré de plátano verde que se sirve con queso frito, salami y huevo. En Colombia, lo que sobró de la cena se calienta en la sartén y tiene nombre propio: <strong>calentado</strong>.'),
('h','Sopa para despertarse'),('p','La <strong>changua</strong> es de Bogotá y de los pueblos fríos de alrededor. Lleva leche, agua, cebolla larga, cilantro y un huevo entero. A quien no creció con ella le cuesta creerlo. Quien creció con ella la pide cuando se siente mal.'),
('h','Panes con pasaporte'),('p','La <strong>marraqueta</strong> es de todos los días en Chile y en Bolivia. El <strong>pandebono</strong> sale del Valle del Cauca, en Colombia, y lleva queso en la masa. El <strong>pan con tomate</strong> es catalán, y no tiene más secreto que un buen aceite de oliva.'),
('h','Una pregunta para la mesa'),('p','¿Qué se desayunaba en tu casa los domingos? Que cada uno conteste con una palabra. Si no está en la sopa, mejor: ya tienen con qué armar la siguiente.')],
rel='Más tarde toca el almuerzo, y ahí te espera la sopa de letras de comidas. Lo que va en el jugo y en el plato de fruta sale en la sopa de letras de frutas y verduras. Y si eres de los que desayunan torta, la sopa de letras de postres y dulces no te va a juzgar.',
fr='Con el café servido, a pensar un poco:',tests=['preguntas-de-quimica-sobre-la-vida-cotidiana','preguntas-de-fisica-sobre-el-calor','paises-de-america-central-y-el-caribe','paises-y-capitales-de-america-latina'],
faq=[('¿Cuál es el desayuno típico de México?','No hay uno solo. Son muy comunes los chilaquiles, los huevos rancheros, los molletes y los tamales con atole.'),('¿Croissant y medialuna son lo mismo?','Son parientes. El croissant es más grande y hojaldrado. La medialuna es más pequeña, y la de manteca lleva almíbar por encima.'),('¿Qué diferencia hay entre granola y muesli?','La granola se hornea con miel o azúcar, y queda crocante. El muesli es una mezcla sin hornear, y lo popularizó un médico suizo hacia 1900.')])
