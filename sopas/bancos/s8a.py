def L(s): return [x.strip() for x in s.split(',')]
def J(t,f,m,d,a=10,b=14,c=16): return {"tema":t,"niveles":{"facil":{"lado":a,"palabras":L(f)},"medio":{"lado":b,"palabras":L(m)},"dificil":{"lado":c,"palabras":L(d)}}}
def D(s): return [tuple(x.strip().split(': ',1)) for x in s.strip().split('\n')]
S={}
S['reciclaje']=dict(titulo='Sopa de letras del medio ambiente: el reciclaje',slug='sopa-de-letras-del-medio-ambiente-el-reciclaje',cat=25,fecha='2027-01-09 06:38:00',
seo=('Sopa de letras del reciclaje para jugar gratis online','Sopa de letras del reciclaje gratis: contenedor, envase, compost, vertedero y más, con lo que conviene saber de cada palabra y tres niveles.','sopa de letras reciclaje, sopa de letras del reciclaje, sopa de letras del medio ambiente'),
exc='Dieciséis palabras del reciclaje, qué va en cada bolsa y quién dibujó las tres flechas.',
json=J('el reciclaje','papel, vidrio, lata, botella, cartón, plástico, basura, tapa, verde, bolsa','contenedor, reciclar, reutilizar, reducir, aluminio, compost, pilas, etiqueta, envase, orgánico, residuos, periódico, chatarra, separar, vertedero, símbolo','biodegradable, microplástico, polietileno, desechable, retornable, trituradora, hojalata, poliestireno, lombrices, electrónicos, tóner, colilla, neumáticos, escombros, tetrabrik, descomposición, incineradora, contaminación, sostenible, celulosa'),
intro=['Todos hemos estado ahí: de pie frente a tres botes de colores, con un vaso de café en la mano y cero certezas. Esta <strong>sopa de letras del reciclaje</strong> no va a juzgarte. Solo te pide que encuentres las palabras.','En el fácil está lo que sale cada noche de la cocina. El medio explica qué pasa después. El difícil es para quien lee la letra chica de los envases.'],
h2='Qué significa cada palabra en la práctica',lead='Sin sermones y con algún truco.',
defs=D('''Contenedor: el color cambia según la ciudad. Antes de confiar en la memoria, lee el cartel.
Reciclar: convertir lo viejo en materia prima. De las tres erres, es la última opción.
Reutilizar: el frasco de mermelada que ahora guarda tornillos.
Reducir: la erre más efectiva, porque la basura que no existe no hay que recogerla.
Aluminio: fundir una lata usada gasta cerca de un 95 % menos de energía que fabricar el metal desde el mineral.
Compost: cáscaras, hojas secas y paciencia. El resultado huele a bosque.
Pilas: nunca a la bolsa común. Muchas tiendas tienen una caja para juntarlas.
Etiqueta: casi nunca hace falta despegarla del frasco.
Envase: basta con vaciarlo y darle un enjuague rápido.
Orgánico: lo que alguna vez estuvo vivo, del hueso de pollo a la flor marchita.
Residuos: palabra elegante para lo que tiramos.
Periódico: después de leído envuelve vasos en las mudanzas y limpia ventanas.
Chatarra: metal viejo que alguien va a comprar por peso.
Separar: el paso que hace cada casa. Sin él, el resto del sistema se complica.
Vertedero: a donde va lo que nadie separó. También se dice basural o relleno sanitario.
Símbolo: tres flechas que se persiguen. Lo dibujó un estudiante.'''),
cuerpo=[('h','Tres flechas y un concurso'),('p','En 1970, una empresa de cajas de cartón de Chicago buscaba un emblema para el papel reciclado. Lo ganó Gary Anderson, de 23 años, que estudiaba arquitectura en California. Se inspiró en la cinta de Möbius, esa tira retorcida que tiene una sola cara. La empresa dejó el dibujo libre, y por eso hoy está en medio planeta.'),
('h','El número de adentro engaña'),('p','Las flechas con una cifra en el centro no prometen nada. Solo dicen de qué tipo de plástico es el objeto. El 1 y el 2, los de las botellas de agua y de detergente, se aceptan casi en todas partes. El 6 es <strong>poliestireno</strong>, y a ese le cuesta mucho encontrar quien lo quiera.'),
('h','¿Y la caja de la pizza?'),('p','Durante años se dijo que la grasa la condenaba. Ahora muchos centros la reciben si está vacía, y otros siguen diciendo que no. Una salida que siempre sirve: arranca la tapa limpia, recíclala y deja la base manchada para el <strong>compost</strong>.'),
('h','Un juego para la cocina'),('p','Cada vez que encuentres un objeto en el tablero, búscalo en tu casa y di a qué bote va. Si dos personas contestan distinto, gana la que llame a la municipalidad.')],
rel='La otra mitad del tema, la de cerrar bien la llave, está en la sopa de letras del cuidado del agua. Las <strong>lombrices</strong> del compost tienen vecinos en la sopa de letras de los insectos del jardín. Y lo que todavía no es basura se cocina en la sopa de letras de cocina.',
fr='¿De qué están hechas las cosas que tiras? Averígualo:',tests=['preguntas-de-quimica-sobre-el-plastico','preguntas-de-quimica-sobre-los-metales','preguntas-de-fisica-sobre-las-energias-renovables','preguntas-de-biologia-sobre-los-hongos'],
faq=[('¿Cuáles son las tres erres?','Reducir, reutilizar y reciclar, y el orden importa. Las tres están en el nivel medio.'),('¿El vidrio se puede reciclar siempre?','El de botellas y frascos, sí, una vez tras otra sin perder calidad. Los espejos, las copas y los platos de horno van aparte, porque funden a otra temperatura.'),('¿Qué quiere decir biodegradable?','Que los microbios pueden deshacerlo. No significa que desaparezca rápido ni que se pueda dejar tirado: algunos materiales solo se descomponen en plantas industriales.')])

S['sembrador']=dict(titulo='Sopa de letras de la Biblia: la parábola del sembrador',slug='sopa-de-letras-de-la-biblia-la-parabola-del-sembrador',cat=22,fecha='2027-01-09 10:07:00',
seo=('Sopa de letras de la parábola del sembrador, gratis','Sopa de letras de la parábola del sembrador gratis: semilla, pedregales, espinas y más, con el versículo de cada palabra y tres niveles.','sopa de letras parabola del sembrador, sopa de letras de la biblia'),
exc='Una semilla, cuatro terrenos y tres evangelios: la parábola del sembrador, con el versículo de cada palabra.',
json=J('la parábola del sembrador','semilla, tierra, camino, espinas, piedras, aves, fruto, trigo, raíz, campo','sembrador, parábola, pedregales, profundidad, multitud, barca, discípulos, corazón, ciento, sesenta, treinta, oídos, palabra, maligno, afán, riquezas','mostaza, levadura, cizaña, cosecha, granero, tribulación, persecución, misterios, entendimiento, perseverancia, Galilea, Isaías, brotar, surcos, espigas, labrador, paciencia, enseñanza, tropezar, sequedad'),
intro=['Un hombre sale al campo y tira semillas por todos lados, incluso donde no van a crecer. Parece un mal negocio, y ahí está la gracia. Esta <strong>sopa de letras de la Biblia</strong> sigue la historia tal como la contó Jesús, con sus cuatro terrenos.','Con el nivel fácil alcanza para dibujar la escena. En el medio están los detalles de Mateo 13. El difícil suma otras parábolas del mismo capítulo, como la mostaza y la levadura.'],
h2='Cada palabra y su versículo',lead='Las citas son de Mateo 13, con la numeración de la Reina-Valera 1960.',
defs=D('''Sembrador: salió a sembrar, y nadie le puso nombre (13:3).
Parábola: un relato corto que dice una cosa y apunta a otra. En este capítulo hay varias.
Pedregales: el segundo terreno, con apenas una capa de tierra encima de la roca (13:5).
Profundidad: lo que le faltaba a ese suelo. La planta salió enseguida y el sol la quemó (13:5-6).
Multitud: era tanta que no cabía en la orilla (13:2).
Barca: Jesús se sentó en una y habló desde el agua (13:2).
Discípulos: preguntaron por qué enseñaba de esa manera (13:10).
Corazón: el campo de verdad, según la explicación (13:19).
Ciento: el rendimiento más alto por cada grano (13:8).
Sesenta: el rendimiento de en medio (13:8).
Treinta: el más bajo de los tres, y aun así una buena cosecha (13:8).
Oídos: con ellos cierra el relato: quien los tenga, que oiga (13:9).
Palabra: lo que representa la semilla, la del reino (13:19).
Maligno: en la explicación ocupa el lugar de los pájaros (13:19).
Afán: las preocupaciones de cada día, una de las dos espinas (13:22).
Riquezas: la otra espina, por lo que tienen de engaño (13:22).'''),
cuerpo=[('h','Los cuatro terrenos'),('p','La semilla del <strong>camino</strong> se la comen las aves. La de las <strong>piedras</strong> brota pronto y se seca. La de las <strong>espinas</strong> crece ahogada. Solo la cuarta, en buena tierra, llega a dar <strong>fruto</strong>. El sembrador y el grano son los mismos en los cuatro casos: lo único que cambia es el suelo.'),
('h','Por qué sembraba en el camino'),('p','Hoy suena a descuido, pero entonces se esparcía el grano a mano y muchas veces se araba después, para taparlo. Los senderos cruzaban las parcelas, y la roca quedaba escondida bajo poca tierra. Quien escuchaba en Galilea conocía de memoria ese paisaje.'),
('h','Una parábola con respuesta'),('p','Es de las pocas que el propio Jesús explica. Aparece en tres evangelios: Mateo 13, Marcos 4 y Lucas 8. Hay pequeñas diferencias. Marcos cuenta el rendimiento de menor a mayor, y Lucas menciona solo el ciento por uno.'),
('h','Para conversar en grupo'),('p','Cuando terminen el tablero, cada uno elige un terreno y dice en qué momento de su vida se pareció a él. Después, la pregunta difícil: ¿se puede cambiar de terreno?')],
rel='Otro relato del mismo narrador, con un padre que espera, es la sopa de letras del hijo pródigo. Lo que hizo entre una enseñanza y la siguiente está en la sopa de letras de los milagros de Jesús. Para empezar por el principio tienes la sopa de letras de la creación.',
fr='Quien tenga oídos, que conteste:',tests=['preguntas-biblicas-del-libro-de-mateo','preguntas-biblicas-sobre-jesus','preguntas-biblicas-del-nuevo-testamento','preguntas-de-biologia-sobre-las-plantas'],
faq=[('¿Qué enseña la parábola del sembrador?','Que el mismo mensaje da resultados distintos según cómo se reciba. La explicación completa está en Mateo 13:18-23.'),('¿Qué es la cizaña?','Una hierba muy parecida al trigo mientras crece. Protagoniza la parábola siguiente (Mateo 13:24-30) y de ahí sale la expresión «sembrar cizaña».'),('¿Cuántas parábolas contó Jesús?','Depende de qué se cuente como parábola. Las listas más usadas rondan las cuarenta.')])

S['posiciones']=dict(titulo='Sopa de letras de fútbol: posiciones y jugadas',slug='sopa-de-letras-de-futbol-posiciones-y-jugadas',cat=28,fecha='2027-01-09 13:34:00',
seo=('Sopa de letras de fútbol: posiciones y jugadas, gratis','Sopa de letras de posiciones y jugadas de fútbol gratis: chilena, rabona, panenka, gambeta y más, con su historia y tres niveles.','sopa de letras de futbol, sopa de letras de posiciones de futbol'),
exc='De la chilena a la panenka: dieciséis jugadas de fútbol, cómo se hacen y quién las hizo famosas.',
json=J('posiciones y jugadas de fútbol','portero, defensa, lateral, volante, delantero, extremo, líbero, capitán, suplente, pase','chilena, rabona, panenka, caño, gambeta, sombrero, palomita, taquito, pared, centro, cabezazo, tiro libre, penal, despeje, contragolpe, volea','mediocampista, enganche, carrilero, centrodelantero, guardameta, bicicleta, escorpión, elástica, amague, marcaje, desmarque, achique, triangulación, fuera de juego, gol olímpico, saque de banda, falso nueve, trivela, zaguero, vaselina'),
intro=['Hay jugadas que tienen dueño, fecha y hasta partida de nacimiento. Esta <strong>sopa de letras de fútbol</strong> junta las posiciones del equipo con los lujos que se ensayan en el patio, normalmente cerca de una ventana.','El fácil es la alineación. El medio trae las jugadas que hacen gritar a la tribuna. En el difícil hay palabras de pizarra, de esas que el técnico repite y nadie admite no entender.'],
h2='Cómo se hace cada una',lead='Instrucciones breves. Los resultados no están garantizados.',
defs=D('''Chilena: de espaldas al arco, en el aire y con las piernas en tijera. Lo difícil es caer.
Rabona: la pierna que patea pasa por detrás de la de apoyo. Sirve para no usar el pie malo.
Panenka: un penal suave, picado y al medio, mientras el portero vuela a un costado.
Caño: pasarla entre las piernas del rival. También es túnel, y duele más que un gol.
Gambeta: esquivar a uno, a dos o a los que hagan falta. En otros países es regate o drible.
Sombrero: la pelota pasa por encima del contrario y lo espera del otro lado.
Palomita: cabecear lanzándose hacia adelante, casi a ras del césped.
Taquito: un toque con el talón, para el que viene atrás y ojalá esté atento.
Pared: la doy, corro y me la devuelves. Dos jugadores y ningún muro.
Centro: el envío desde la banda hacia el área.
Cabezazo: con la frente y los ojos abiertos.
Tiro libre: el momento en que cinco hombres se tapan donde pueden.
Penal: once metros. Desde la tribuna parecen tres.
Despeje: sacarla lejos, sin elegancia y con alivio.
Contragolpe: el rival ataca, pierde la pelota y ya está corriendo hacia atrás.
Volea: pegarle antes de que toque el suelo.'''),
cuerpo=[('h','Nació en un puerto'),('p','La historia más contada pone la <strong>chilena</strong> en Talcahuano, hacia 1914. La hacía Ramón Unzaga, un vasco que había llegado de niño a Chile. En Perú se cuenta otra versión, la del Callao, y allí se llama chalaca. La discusión sigue abierta y tiene pinta de no cerrarse nunca.'),
('h','Por qué se llama gol olímpico'),('p','El 2 de octubre de 1924 jugaban Argentina y Uruguay en Buenos Aires. Cesáreo Onzari pateó un córner, y la pelota entró sin que nadie la tocara. Los uruguayos venían de ganar los Juegos de París, así que aquel tanto fue «el gol a los olímpicos». El apodo quedó para todos los que vinieron después.'),
('h','El penal más tranquilo del mundo'),('p','Final de la Eurocopa de 1976. Checoslovaquia necesitaba un gol para ser campeona, y Antonín <strong>Panenka</strong> la picó despacito por el centro. El alemán Sepp Maier ya se había tirado. Desde entonces, cualquiera que lo intenta y falla recibe la misma pregunta: ¿por qué no le pegaste fuerte?'),
('h','Dibuja tu once'),('p','Anota en un papel los puestos del nivel fácil y reparte los nombres de tu familia. La abuela suele ser una gran <strong>líbero</strong>: lo ve todo y no deja pasar nada.')],
rel='Las palabras del partido en general están en la sopa de letras de fútbol, y las copas y los campeones, en la sopa de letras del Mundial. Para llegar en forma al domingo, pasa antes por la sopa de letras de educación física.',
fr='Tiempo agregado, con preguntas de otras canchas:',tests=['preguntas-de-fisica-sobre-el-movimiento','banderas-del-mundo','paises-y-capitales-de-america-latina','preguntas-de-anatomia-sobre-los-huesos'],
faq=[('¿Qué es un falso nueve?','Un delantero centro que se aleja del área para tocar la pelota en el medio. Los defensas no saben si seguirlo o quedarse, y ahí aparece el hueco.'),('¿Qué diferencia hay entre un líbero y un central?','El central marca a un delantero o cuida una zona. El líbero juega suelto, por detrás, y corrige los errores de los demás. Hoy casi no se usa.'),('¿Quién hizo famoso el escorpión?','El portero colombiano René Higuita, en Wembley, en 1995. Se lanzó hacia adelante y despejó con los talones por encima de la espalda.')])

S['utiles']=dict(titulo='Sopa de letras en inglés: los útiles escolares',slug='sopa-de-letras-en-ingles-los-utiles-escolares',cat=23,fecha='2027-01-09 17:12:00',
seo=('Sopa de letras de útiles escolares en inglés, gratis','Sopa de letras de útiles escolares en inglés gratis: backpack, eraser, scissors y más, con traducción, pronunciación y tres niveles.','sopa de letras de utiles escolares en ingles, sopa de letras de utiles escolares, sopa de letras en ingles'),
exc='Backpack, eraser, folder: la lista de útiles en inglés, con traducción y trampas para no comprar otra cosa.',
json=J('los útiles escolares en inglés','pencil, paper, book, desk, ruler, glue, chair, teacher, class, crayon','backpack, notebook, eraser, scissors, marker, folder, stapler, glue stick, calculator, highlighter, lunchbox, whiteboard, binder, homework, schedule, textbook','pencil case, paper clip, index cards, colored pencils, loose leaf, hole punch, rubber band, sticky notes, bulletin board, water bottle, permission slip, report card, hand sanitizer, tissues, locker, hallway, recess, principal, school bus, janitor'),
intro=['Agosto, una tienda llena y una lista de la escuela en inglés. «Two composition notebooks, one pack of index cards…». Con esta <strong>sopa de letras de útiles escolares en inglés</strong> vas a llegar al pasillo correcto.','El nivel fácil es lo que hay encima de cualquier pupitre. El medio llena la mochila. El difícil sale del aula y recorre toda la escuela, del pasillo al autobús.'],
h2='La lista, traducida',lead='Con ayuda para pronunciar lo que más se resiste.',
defs=D('''Backpack: mochila. Se dice «bákpak».
Notebook: cuaderno. No es la computadora, aunque a veces también se use para eso.
Eraser: goma de borrar. En Inglaterra le dicen «rubber».
Scissors: tijeras. La «c» no suena: «sísors». Siempre en plural, como en español.
Marker: marcador o plumón.
Folder: carpeta de cartulina, la que se dobla.
Stapler: engrapadora. Las grapas son «staples».
Glue stick: pegamento en barra. Piden seis, y en octubre no queda ninguno.
Calculator: calculadora, el regalo de esta lista.
Highlighter: resaltador. «High» se pronuncia como «jai».
Lunchbox: lonchera.
Whiteboard: pizarra blanca. La negra de tiza es «blackboard».
Binder: carpeta de argollas, la gruesa. Suena «báinder».
Homework: tarea. No tiene plural: nunca «homeworks».
Schedule: horario de clases. En Estados Unidos, «skéyul».
Textbook: libro de texto, el que pesa.'''),
cuerpo=[('h','Folder no es fólder del todo'),('p','En muchos países decimos fólder para cualquier carpeta. En la lista de la escuela son dos compras distintas. «Folder» es el de cartulina o plástico, con bolsillos. <strong>Binder</strong> es el de argollas, y suele venir con una medida en pulgadas, que es el grosor del lomo.'),
('h','Lo que piden y nadie explica'),('p','<strong>Index cards</strong> son tarjetitas de cartulina para apuntes. <strong>Loose leaf</strong> es papel suelto, ya perforado para el binder. Los «composition notebooks» son esos de tapa jaspeada en blanco y negro. Y «wide ruled» indica renglones anchos, los que usan los más chicos.'),
('h','Palabras del otro lado de la puerta'),('p','<strong>Principal</strong> es el director o la directora. <strong>Recess</strong> es el recreo. Un <strong>permission slip</strong> es el permiso que firman los padres para un paseo, y llega siempre la noche anterior. El <strong>report card</strong> es la boleta de calificaciones, y nada tiene que ver con un reporte de tarjeta.'),
('h','Practica al armar la mochila'),('p','Mientras guardan las cosas, uno pregunta «Do you have your ruler?» y el otro contesta «Yes, I do» o corre a buscarla. En una semana la frase sale sola.')],
rel='Para decir de qué color es cada marcador está la sopa de letras de los colores en inglés. Las clases del horario se completan con la sopa de letras de los meses y los días en inglés. Y qué se hace con todo esto, con «write» y «read», lo cuenta la sopa de letras de verbos en inglés.',
fr='Saca una hoja, que hay examen sorpresa:',tests=['preguntas-de-matematicas','estados-de-estados-unidos','preguntas-de-matematicas-sobre-la-geometria','preguntas-de-matematicas-sobre-el-calendario'],
faq=[('¿Cómo se dice «útiles escolares» en inglés?','School supplies. La lista que manda la escuela es la «school supply list».'),('¿Pen o pencil?','«Pen» es el bolígrafo, y «pencil», el lápiz. Una pista: el lápiz es más largo, y su palabra también.'),('¿Qué grado es «kindergarten»?','El año anterior a primero, más o menos a los cinco años. Después vienen «first grade», «second grade» y así hasta doce.')])

S['cumple']=dict(titulo='Sopa de letras de cumpleaños: la fiesta',slug='sopa-de-letras-de-cumpleanos-la-fiesta',cat=26,fecha='2027-01-10 06:44:00',
seo=('Sopa de letras de cumpleaños para jugar gratis','Sopa de letras de cumpleaños gratis: piñata, serpentina, mañanitas y más, con la historia de cada costumbre y tres niveles para la fiesta.','sopa de letras de cumpleaños, sopa de letras cumpleaños, sopa de letras para cumpleaños'),
exc='Piñata, velas, mañanitas: dieciséis palabras de cumpleaños y de dónde sale cada costumbre.',
json=J('la fiesta de cumpleaños','fiesta, globos, velas, torta, regalo, música, baile, amigos, dulces, deseo','piñata, invitación, serpentina, confeti, guirnalda, payaso, sorpresa, mañanitas, festejar, gorrito, pastel, bocadillos, abrazo, cumpleañero, brindis, padrino','quinceañera, celebración, papel picado, animador, mantel, servilletas, matraca, burbujas, karaoke, fotografía, tarjeta, envoltorio, cinta adhesiva, decoración, refrescos, gelatina, helio, espantasuegras, signo zodiacal, calendario'),
intro=['Alguien va a cantar desafinado, alguien va a decir que no quería nada y un globo va a estallar justo detrás de la abuela. Mientras llega ese momento, aquí tienes una <strong>sopa de letras de cumpleaños</strong>.','El fácil sirve para la mesa de los niños. El medio, para los que llegaron temprano. El difícil entretiene a esa persona que se aburre en todas las fiestas.'],
h2='Lo que no puede faltar',lead='Y lo que hay detrás de cada cosa.',
defs=D('''Piñata: la clásica es una estrella de siete picos. La tradición dice que son los siete pecados capitales, y por eso se les pega.
Invitación: antes en papel, ahora por el teléfono. En las dos hay quien no contesta.
Serpentina: tira de papel que se lanza en dos segundos y se barre en veinte minutos.
Confeti: en italiano, «confetti» son peladillas, las almendras con azúcar que se arrojaban en las fiestas.
Guirnalda: la que dice «feliz cumpleaños» y siempre queda torcida.
Payaso: a unos les encanta, y otros piden que se quede en el patio.
Sorpresa: requiere que veinte personas guarden silencio en un cuarto oscuro.
Mañanitas: la canción que en México despierta al festejado, a veces con mariachis.
Festejar: también se puede sin velas, y hasta sin invitados.
Gorrito: el elástico aprieta, pero la foto lo exige.
Pastel: torta en Argentina, tarta en España, bizcocho en Puerto Rico.
Bocadillos: lo primero que se acaba.
Abrazo: el regalo que siempre es de la talla correcta.
Cumpleañero: la única persona que no sabe qué hacer mientras le cantan.
Brindis: del alemán «bring dir’s», algo como «te lo ofrezco».
Padrino: por el que preguntan primero los ahijados.'''),
cuerpo=[('h','La canción nació en un jardín de infantes'),('p','En 1893, las hermanas Patty y Mildred Hill, de Kentucky, publicaron una melodía para saludar a los alumnos por la mañana. Otros le pusieron la letra del cumpleaños más tarde. Una empresa cobró derechos por ella durante décadas, hasta que en 2016 la justicia de Estados Unidos la declaró de todos. Por eso en muchas películas viejas cantan cualquier otra cosa.'),
('h','Apuesta segura para una reunión'),('p','Con solo veintitrés personas en una sala, lo más probable es que dos cumplan el mismo día. Parece mentira, porque hay 365 fechas. Pero no se compara a una persona con el resto: se comparan todas las parejas posibles, y son 253. Con setenta invitados es casi un hecho.'),
('h','Los que cumplen el 29 de febrero'),('p','Tienen fecha exacta solo en los años bisiestos. El resto del tiempo eligen entre el 28 y el 1 de marzo, según la familia y las ganas. A cambio, a los ochenta pueden presumir de haber soplado las <strong>velas</strong> en su día unas veinte veces.'),
('h','Carrera de tableros'),('p','Pasa el enlace a todos los invitados. El primero que complete el nivel medio elige su pedazo de pastel, y el último ayuda a recoger el <strong>confeti</strong>. Se vuelve muy competitivo.')],
rel='Si falta decidir el menú dulce, abre la sopa de letras de postres y dulces. Para los juegos del patio tienes la sopa de letras de juegos tradicionales. ¿La fiesta es de máscaras? Entonces te sirve la sopa de letras de los disfraces.',
fr='Mientras se enfría el café, una ronda más:',tests=['preguntas-de-matematicas-sobre-el-calendario','preguntas-de-matematicas-sobre-la-probabilidad','preguntas-de-quimica-sobre-los-gases','preguntas-de-quimica-sobre-el-fuego'],
faq=[('¿Por qué se soplan las velas?','No hay un origen seguro. La costumbre de poner una por cada año está documentada en Alemania desde el siglo XVIII. Lo del deseo secreto llegó después.'),('¿Qué se celebra en una quinceañera?','El paso de niña a joven, a los quince años. Suele tener vestido largo, vals y padrinos, y se festeja en casi toda América Latina.'),('¿Los globos comunes también flotan solos?','Solo si llevan helio, que pesa menos que el aire. Los que inflas con la boca caen. Y mejor no soltar ninguno al cielo: terminan en el mar o en un árbol.')])

S['mamiferos']=dict(titulo='Sopa de letras de animales: los mamíferos',slug='sopa-de-letras-de-animales-los-mamiferos',cat=21,fecha='2027-01-10 10:13:00',
seo=('Sopa de letras de animales mamíferos para jugar gratis','Sopa de letras de mamíferos gratis: ornitorrinco, perezoso, murciélago, musaraña y más, con un dato de cada uno y tres niveles.','sopa de letras de animales mamiferos, sopa de letras de mamiferos'),
exc='Uno vuela, dos ponen huevos y otro casi no baja del árbol: dieciséis mamíferos por encontrar.',
json=J('los mamíferos','león, cebra, jirafa, elefante, conejo, ratón, mono, zorro, lobo, ciervo','murciélago, canguro, ornitorrinco, koala, perezoso, armadillo, hipopótamo, rinoceronte, erizo, castor, ardilla, camello, puercoespín, bisonte, mapache, musaraña','equidna, ocelote, wombat, suricata, tapir, chinchilla, oso hormiguero, zarigüeya, antílope, gacela, guepardo, babuino, orangután, pangolín, comadreja, glotón, mandril, lémur, dromedario, marsupial'),
intro=['Tú también estás en este grupo, así que un poco de respeto. En esta <strong>sopa de letras de mamíferos</strong> buscas a la familia: los que tienen pelo, sangre caliente y una madre que da leche.','Los del nivel fácil salen en cualquier cuento. Entre los del medio hay parientes muy raros. Los del difícil te van a hacer abrir otra pestaña para ver qué cara tienen.'],
h2='Dieciséis parientes, cada uno con lo suyo',lead='Un dato por animal.',
defs=D('''Murciélago: es el que vuela en la familia. Hay ardillas que lo intentan, pero solo planean.
Canguro: nace del tamaño de un frijol y termina de crecer en la bolsa.
Ornitorrinco: pico de pato, cola de castor y huevos. Los primeros científicos que lo vieron pensaron que era una broma cosida.
Koala: duerme hasta veinte horas, y sus huellas dactilares se parecen a las nuestras.
Perezoso: hace casi todo colgado. Solo pisa el suelo para ir al baño, cada siete días o así.
Armadillo: el de nueve bandas tiene casi siempre cuatro crías idénticas.
Hipopótamo: parece lento, pero en tierra corre más que tú.
Rinoceronte: su cuerno es de queratina, lo mismo que tus uñas.
Erizo: unas cinco mil púas, que en realidad son pelos endurecidos.
Castor: sus dientes son anaranjados porque el esmalte tiene hierro.
Ardilla: entierra nueces por todas partes y olvida algunas. De esas salen árboles.
Camello: en las jorobas guarda grasa, no agua.
Puercoespín: no dispara las púas. Se sueltan cuando alguien se acerca de más.
Bisonte: el mamífero nacional de Estados Unidos desde 2016.
Mapache: manos hábiles, antifaz y afición a los botes de basura.
Musaraña: cabe en una cuchara, y su corazón puede dar más de mil latidos por minuto.'''),
cuerpo=[('h','Los que ponen huevos'),('p','Solo hay dos clases de mamíferos que lo hacen: el ornitorrinco y la <strong>equidna</strong>. Aun así alimentan con leche a sus crías. Como no tienen pezones, la leche sale por la piel, y los pequeños la lamen del pelaje. Viven en Australia y Nueva Guinea.'),
('h','Una familia de miles'),('p','La lista de especies va por 6.759, según la base de datos que las cuenta, actualizada en 2025. Más de la mitad son roedores y <strong>murciélagos</strong>. Los elefantes, los osos y los leones, que son los que siempre dibujamos, forman una minoría diminuta.'),
('h','Siete huesos para un cuello larguísimo'),('p','La jirafa tiene siete vértebras en el cuello. Tú también, y el ratón igual. En ella cada una puede medir unos veinticinco centímetros. Las excepciones son poquísimas: una vive colgada, el <strong>perezoso</strong>, y otra vive flotando, el manatí.'),
('h','¿Es mamífero o no?'),('p','Para jugar en familia: uno dice un animal y los demás contestan rápido. Conviene empezar con vaca y perro, y soltar de golpe delfín, pingüino y murciélago. Ahí se cae la mitad de la mesa.')],
rel='Las fieras de la jungla tienen su lugar en la sopa de letras de animales de la selva. Los que viven en el agua, ballenas incluidas, están en la sopa de letras de animales del mar. Y los que duermen en tu sofá, en la sopa de letras de perros.',
fr='Hora de comprobar cuánto sabes de la familia:',tests=['preguntas-de-biologia-sobre-los-animales','preguntas-de-biologia-sobre-la-evolucion','preguntas-de-biologia-sobre-genetica','paises-de-africa'],
faq=[('¿Qué tienen en común todos los mamíferos?','Las crías toman leche de la madre. También tienen pelo, aunque sea poco, y tres huesecitos en el oído medio.'),('¿Cuál es el más grande y cuál el más pequeño?','La ballena azul es la mayor de todos los animales. Por el otro extremo compiten la musaraña etrusca, que pesa unos dos gramos, y el murciélago abejorro.'),('¿Qué es un marsupial?','Un mamífero cuya cría nace muy temprano y sigue creciendo pegada a la madre, casi siempre en una bolsa. El canguro, el koala, el wombat y la zarigüeya lo son.')])
