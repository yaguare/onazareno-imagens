def L(s): return [x.strip() for x in s.split(',')]
def J(t,f,m,d,a=10,b=14,c=16): return {"tema":t,"niveles":{"facil":{"lado":a,"palabras":L(f)},"medio":{"lado":b,"palabras":L(m)},"dificil":{"lado":c,"palabras":L(d)}}}
def D(s): return [tuple(x.strip().split(': ',1)) for x in s.strip().split('\n')]
S={}
S['generos']=dict(titulo='Sopa de letras de música: los géneros',slug='sopa-de-letras-de-musica-los-generos',cat=33,fecha='2027-01-21 17:16:00',
seo=('Sopa de letras de géneros musicales para jugar gratis','Sopa de letras de géneros musicales gratis: vallenato, bossa nova, góspel, reguetón y más, con el origen de cada uno y tres niveles.','sopa de letras de musica, sopa de letras de generos musicales, sopa de letras de arte'),
exc='Del vallenato al heavy metal: dieciséis estilos, dónde nacieron y qué música protege la Unesco.',
json=J('los géneros musicales','rock, jazz, salsa, tango, ópera, bolero, reggae, blues, disco, mambo','reguetón, ranchera, flamenco, vallenato, corrido, norteña, country, góspel, soul, heavy metal, electrónica, balada, bossa nova, hip hop, trap, trova','son jarocho, huapango, mariachi, banda, charanga, guaracha, timba, soca, calipso, punk, grunge, tecno, zarzuela, villancico, barroco, folclore, klezmer, chacarera, champeta, dancehall'),
intro=['En todas las casas hay alguien que sube el volumen y alguien que grita «¡eso no es música!». Suelen intercambiar los papeles cada treinta años. Esta <strong>sopa de letras de música</strong> no toma partido y les hace lugar a todos.','El nivel fácil es la radio de siempre. El medio cruza cantinas, iglesias y estadios. El difícil es una tienda de discos con las etiquetas mezcladas.'],
h2='De qué barrio es cada sonido',lead='Origen y seña de identidad, en una línea.',
defs=D('''Reguetón: raíces en Panamá, crecimiento en Puerto Rico y dominio mundial.
Ranchera: México a pleno pulmón. El grito en mitad de la canción no es opcional.
Flamenco: de Andalucía. Además de bailarse, se escucha en silencio, y eso cuesta más.
Vallenato: del Caribe colombiano, con acordeón, caja y guacharaca.
Corrido: noticia cantada. Durante la Revolución mexicana corría más que los periódicos.
Norteña: acordeón y bajo sexto, a los dos lados de la frontera.
Country: historias del sur de Estados Unidos, con guitarra y sombrero.
Góspel: nació en las iglesias afroamericanas. La palabra quiere decir evangelio.
Soul: el góspel salió un sábado por la noche y volvió cambiado.
Heavy metal: muchos lo hacen empezar en 1970, en Birmingham, con el primer disco de Black Sabbath.
Electrónica: el instrumento se enchufa, o directamente es el enchufe.
Balada: lenta, sentimental y con final a gritos.
Bossa nova: Río de Janeiro, finales de los años cincuenta. Se canta casi en secreto.
Hip hop: el Bronx, Nueva York, años setenta.
Trap: sale del rap del sur de Estados Unidos, con bajos que mueven las ventanas.
Trova: una guitarra, una voz y mucho que decir. Santiago de Cuba es su cuna.'''),
cuerpo=[('h','Una fiesta para comprar ropa'),('p','El 11 de agosto de 1973, Cindy Campbell organizó un baile en su edificio del Bronx para juntar dinero antes de la vuelta a clases. Su hermano, DJ Kool Herc, puso los discos y alargó los pedazos que más hacían bailar. Esa fecha se festeja como el cumpleaños del hip hop.'),
('h','Música en la lista de la Unesco'),('p','El <strong>mariachi</strong> está inscrito desde 2011, el reggae de Jamaica desde 2018 y el bolero, presentado por Cuba y México, desde 2023. El vallenato tradicional figura desde 2015 en otra lista, la de lo que necesita protección urgente.'),
('h','¿Quién decide los nombres?'),('p','Casi nunca los músicos. «Salsa» lo popularizaron los sellos de Nueva York para vender en un solo estante el son, la guaracha y el mambo. Tito Puente bromeaba con que la única salsa que conocía era la de la comida. Y <strong>barroco</strong> empezó siendo un insulto: significaba algo recargado y extraño.'),
('h','Adivina el estilo'),('p','Uno tararea y los demás señalan la palabra en el tablero. Se prohíbe cantar la letra. Con la <strong>zarzuela</strong> se ríe todo el mundo, y con el klezmer nadie acierta.')],
rel='Las trompetas y los acordeones que hacen falta están en la sopa de letras de instrumentos musicales. Si los pies ya se mueven solos, sigue con la sopa de letras de danza. Y para la banda sonora con palomitas existe la sopa de letras de cine.',
fr='Cambio de disco. Ahora suenan preguntas:',tests=['preguntas-de-fisica-sobre-la-luz-y-el-sonido','paises-y-capitales-de-america-latina','estados-de-brasil','estados-de-estados-unidos'],
faq=[('¿Rap y hip hop son lo mismo?','El rap es cantar rimando sobre un ritmo. El hip hop es la cultura completa: también incluye al DJ, el break dance y el grafiti.'),('¿Cuál es el género más antiguo de la lista?','Entre los del nivel difícil, el barroco es del siglo XVII y el villancico ya se cantaba en el XV.'),('¿Qué diferencia hay entre una ranchera y un corrido?','La ranchera expresa un sentimiento, casi siempre de amor o despecho. El corrido cuenta una historia con nombres y fechas.')])

S['equipos']=dict(titulo='Sopa de letras de fútbol: los equipos de América Latina',slug='sopa-de-letras-de-futbol-los-equipos-de-america-latina',cat=28,fecha='2027-01-22 06:31:00',
seo=('Sopa de letras de equipos de fútbol latinoamericanos','Sopa de letras de equipos de fútbol de América Latina, gratis: Colo Colo, Palmeiras, Millonarios, Pumas y más, con historia y tres niveles.','sopa de letras de equipos de futbol, sopa de letras de futbol, sopa de letras equipos de futbol'),
exc='Dieciséis clubes de América Latina, de dónde salió su nombre y quién manda en la Copa Libertadores.',
json=J('los equipos de América Latina','Boca, River, Santos, América, Peñarol, Nacional, Flamengo, Racing, Cruz Azul, Olimpia','Independiente, San Lorenzo, Estudiantes, Palmeiras, Corinthians, Fluminense, Botafogo, Guadalajara, Pumas, Colo Colo, Millonarios, Alianza Lima, Universitario, Barcelona, Cerro Porteño, Junior','Tigres, Monterrey, Necaxa, Atlas, Vélez, Rosario Central, Newells, Huracán, Banfield, Gremio, Vasco da Gama, Bolívar, The Strongest, Saprissa, Alajuelense, Emelec, Caracas, Once Caldas, Deportivo Cali, Audax'),
intro=['Hay quien cambió de ciudad, de trabajo y hasta de religión, pero nunca de equipo. La <strong>sopa de letras de fútbol</strong> de hoy junta en el mismo tablero a hinchas que no se sentarían en la misma mesa.','Los diez del nivel fácil llenan estadios en todo el continente. El medio reparte dieciséis clubes de ocho países. En el difícil hay equipos de los Andes, de Centroamérica y uno con nombre en inglés que juega a más de 3.600 metros de altura.'],
h2='Los clubes, uno por uno',lead='País, apodo y alguna historia de vestuario.',
defs=D('''Independiente: de Avellaneda, Argentina. Nadie ganó más Copas Libertadores: siete.
San Lorenzo: de Buenos Aires. Su hincha más famoso fue el papa Francisco, socio con carné.
Estudiantes: de La Plata. Lo fundaron estudiantes, y de ahí el nombre.
Palmeiras: de São Paulo, creado por inmigrantes italianos. Ganó la Libertadores de 2026.
Corinthians: también paulista. Copió el nombre de un club inglés que estaba de gira.
Fluminense: de Río de Janeiro. Así se llama a la gente de ese estado.
Botafogo: el nombre es el de un barrio con playa y vista al Pan de Azúcar.
Guadalajara: las Chivas. Solo alinea futbolistas mexicanos.
Pumas: el equipo de la Universidad Nacional Autónoma de México.
Colo Colo: chileno, con el nombre de un jefe mapuche y su perfil en el escudo.
Millonarios: de Bogotá. A mediados del siglo XX tuvo a Alfredo Di Stéfano.
Alianza Lima: blanquiazul, del barrio de La Victoria.
Universitario: el rival de Alianza en el clásico peruano. Viste de crema.
Barcelona: el de Guayaquil, Ecuador, con un escudo inspirado en el de la otra Barcelona.
Cerro Porteño: de Asunción. Su clásico es contra Olimpia.
Junior: de Barranquilla, Colombia. Le dicen el Tiburón.'''),
cuerpo=[('h','Quién manda en la Libertadores'),('p','La copa se juega desde 1960. Independiente sigue arriba con siete títulos, seguido por <strong>Boca</strong>, con seis, y <strong>Peñarol</strong>, con cinco. El 28 de noviembre de 2026, Palmeiras le ganó 1 a 0 a Estudiantes en Montevideo y llegó a cuatro. Con ese triunfo, los clubes brasileños sumaron 26 copas y pasaron por primera vez a los argentinos, que tienen 25.'),
('h','Los colores que trajo un barco'),('p','Cuentan en <strong>Boca</strong> que los fundadores no se ponían de acuerdo con la camiseta. Decidieron copiar la bandera del primer barco que entrara al puerto. Era sueco, y desde entonces visten de azul y amarillo.'),
('h','Un equipo con nombre de batalla'),('p','<strong>The Strongest</strong>, de La Paz, se fundó en 1908 y se puso «el más fuerte» sin falsa modestia. En la guerra del Chaco, en 1934, muchos de sus jugadores y socios combatieron en un lugar que hoy se conoce como Cañada Strongest. Pocos clubes en el mundo pueden contar algo parecido.'),
('h','Torneo de sobremesa'),('p','Cada persona elige cuatro equipos antes de empezar. Punto si aparece uno propio, dos si lo encuentra el rival. El 0 a 0 no existe, y eso ya lo hace mejor que algunos clásicos.')],
rel='Cuando estos hinchas se juntan bajo una sola bandera, toca la sopa de letras del Mundial. Para llamar a cada jugada por su nombre está la sopa de letras de posiciones de fútbol. Y si prefieres ubicarlos en el mapa, abre la sopa de letras de América del Sur.',
fr='Tiempo de descuento. Pregunta el cuarto árbitro:',tests=['paises-y-capitales-de-america-latina','provincias-de-argentina','estados-de-brasil','estados-de-mexico'],
faq=[('¿Quién ganó la primera Copa Libertadores?','Peñarol, de Uruguay, en 1960. En la final venció a Olimpia, de Paraguay.'),('¿Qué clubes mexicanos ganaron la Libertadores?','Ninguno. Tres llegaron a la final como invitados: Cruz Azul, Guadalajara y Tigres.'),('¿Cuál fue la gran sorpresa del torneo?','Muchos responden Once Caldas, de Manizales. En 2004 le ganó la final a Boca en la tanda de penales.')])

S['declaracion']=dict(titulo='Sopa de letras de derechos humanos: la Declaración Universal',slug='sopa-de-letras-de-derechos-humanos-la-declaracion-universal',cat=29,fecha='2027-01-22 09:58:00',
seo=('Sopa de letras de los derechos humanos, gratis y online','Sopa de letras de la Declaración Universal de Derechos Humanos gratis: asilo, vivienda, preámbulo y más, con su artículo y tres niveles.','sopa de letras de derechos humanos, sopa de letra de los derechos humanos, sopa de letras derechos humanos'),
exc='Treinta artículos en dieciséis palabras: quién escribió la Declaración Universal y qué dice de tus vacaciones.',
json=J('la Declaración Universal','derechos, libertad, igualdad, dignidad, justicia, opinión, salud, voto, vida, París','declaración, borrador, Naciones Unidas, asamblea, Eleanor, Roosevelt, Cassin, preámbulo, nacionalidad, educación, trabajo, vivienda, descanso, asilo, intimidad, conciencia','fraternidad, inocencia, esclavitud, tortura, propiedad, matrimonio, reunión, asociación, sindicato, sufragio, seguridad, salario, circulación, inalienable, universal, tribunal, refugiados, Chaillot, Humphrey, Santa Cruz'),
intro=['Tres años después de la peor guerra de la historia, gente de países que apenas se hablaban se sentó a escribir lo que nadie debería quitarle a nadie. Lo resumieron en treinta artículos. Esta <strong>sopa de letras de derechos humanos</strong> los recorre.','Las diez palabras del comienzo caben en una conversación con niños. Las dieciséis del nivel medio llevan su número de artículo. Las veinte últimas entran en la letra chica, que aquí es la más importante.'],
h2='Cada palabra, en su artículo',lead='Lo que está entre paréntesis es el número, por si quieres leerlo entero.',
defs=D('''Declaración: no es una ley, pero inspiró decenas de tratados y constituciones.
Borrador: hubo varios. El primero, de John Humphrey, pasaba de cuatrocientas páginas con sus notas.
Naciones Unidas: la organización se había fundado apenas tres años antes, en 1945.
Asamblea: la que votó el texto, el 10 de diciembre de 1948.
Eleanor: presidió la comisión que lo redactó, con jornadas larguísimas y mucha paciencia.
Roosevelt: su apellido. Había sido primera dama de Estados Unidos.
Cassin: René, jurista francés que ordenó los borradores. Recibió el Nobel de la Paz en 1968.
Preámbulo: la introducción, donde se explica el porqué.
Nacionalidad: toda persona tiene derecho a una (15).
Educación: gratuita al menos en la enseñanza elemental (26).
Trabajo: con salario igual por trabajo igual (23).
Vivienda: aparece junto a la alimentación, el vestido y la asistencia médica (25).
Descanso: y tiempo libre, y vacaciones pagadas (24).
Asilo: buscar refugio en otro país en caso de persecución (14).
Intimidad: nadie puede meterse sin motivo en tu vida privada, tu familia o tu correspondencia (12).
Conciencia: pensar, creer y cambiar de creencia (18).'''),
cuerpo=[('h','Dos palabras que cambió una mujer'),('p','El primer artículo iba a decir que todos los hombres nacen libres e iguales. Hansa Mehta, delegada de la India, señaló que en muchos países eso se leería al pie de la letra. Gracias a ella, el texto en inglés dice «todos los seres humanos».'),
('h','Ni un voto en contra'),('p','Se aprobó en el palacio de <strong>Chaillot</strong>, en París, cerca de la medianoche. Hubo 48 votos a favor, ocho abstenciones y ninguno en contra. Entre los redactores estaba el chileno Hernán <strong>Santa Cruz</strong>, que insistió en incluir los derechos sociales y económicos. La delegación latinoamericana era entonces el grupo más numeroso de la sala.'),
('h','El texto más viajero'),('p','Está traducido a más de quinientos idiomas y dialectos, del quechua al esperanto. Es uno de los documentos más traducidos que existen.'),
('h','Para conversar después'),('p','Pregunta a cada uno qué artículo agregaría hoy. Suelen salir internet, el aire limpio y el derecho a que no te escriban del trabajo los domingos. El último tiene muchos partidarios, y el artículo 24 les da algo de razón.')],
rel='Los más pequeños tienen un documento propio, y está en la sopa de letras de los derechos de los niños. La fraternidad del primer artículo venía de lejos: búscala en la sopa de letras de la Revolución francesa. Y para llevar todo esto a la escalera del edificio, sirve la sopa de letras de las normas de convivencia.',
fr='Tienes derecho a seguir jugando:',tests=['preguntas-de-historia-universal','preguntas-sobre-la-revolucion-francesa','banderas-del-mundo','fronteras-entre-paises'],
faq=[('¿Cuándo es el Día de los Derechos Humanos?','El 10 de diciembre, por la fecha en que se aprobó la Declaración.'),('¿Los países están obligados a cumplirla?','La Declaración no es un tratado. La obligación viene de acuerdos posteriores, como los dos pactos internacionales de 1966, y de las leyes de cada país.'),('¿Qué dice el artículo 1?','Que todas las personas nacen libres e iguales en dignidad y derechos, y que deben tratarse como hermanos.')])

S['herramientas']=dict(titulo='Sopa de letras de herramientas: las del taller',slug='sopa-de-letras-de-herramientas-las-del-taller',cat=34,fecha='2027-01-22 13:27:00',
seo=('Sopa de letras de herramientas del taller, gratis','Sopa de letras de herramientas gratis: serrucho, llave inglesa, formón, escofina y más, con el uso de cada una y tres niveles.','sopa de letras de herramientas, sopa de letras herramientas, sopa de letras de herramientas del taller'),
exc='Serrucho, formón, escofina: para qué sirve cada una de las dieciséis, y por qué la llave inglesa es sueca para los daneses.',
json=J('las herramientas del taller','martillo, sierra, clavo, tornillo, taladro, lima, alicate, cincel, hacha, metro','destornillador, serrucho, llave inglesa, escuadra, nivel, cinta métrica, lijadora, remachadora, formón, prensa, tenaza, cepillo, broca, escofina, arandela, tuerca','berbiquí, mazo, yunque, gubia, plomada, calibrador, garlopa, amoladora, soldador, sargento, punzón, llave Allen, caladora, esmeril, torno, guantes, grapadora, espátula, mordaza, trinquete'),
intro=['Toda casa tiene un cajón con un tornillo misterioso que nadie se atreve a tirar. Si además hay un garaje, la cosa se pone seria. Esta <strong>sopa de letras de herramientas</strong> huele a madera, a aceite y a «eso lo arreglo yo en un minuto».','Con diez herramientas se cuelga un cuadro. Con dieciséis se monta un mueble sin llorar. Con las veinte del nivel difícil ya puedes poner un cartel en la puerta y cobrar.'],
h2='Para qué sirve cada una',lead='Colgadas en la pared y con su silueta dibujada, como debe ser.',
defs=D('''Destornillador: sirve para tornillos. Para abrir latas de pintura también, aunque nadie lo reconozca.
Serrucho: sierra de mano con hoja ancha y mango en un solo extremo.
Llave inglesa: ajusta la boca al tamaño de la tuerca con una ruedita.
Escuadra: comprueba que la esquina tenga noventa grados. La de tu casa no los tiene.
Nivel: una burbuja que nunca miente.
Cinta métrica: mide dos veces y corta una.
Lijadora: deja la madera suave y el taller lleno de polvo.
Remachadora: une dos chapas para siempre.
Formón: como un cincel, pero para madera y con filo.
Prensa: la mano extra que sostiene mientras seca el pegamento.
Tenaza: arranca clavos haciendo palanca.
Cepillo: saca virutas finas y rizadas, que son lo mejor del oficio.
Broca: la punta del taladro. Hay una para madera, otra para metal y otra para pared.
Escofina: lima de dientes gruesos, para quitar mucho en poco tiempo.
Arandela: el disquito que reparte la presión, y el primero en perderse.
Tuerca: la pareja del tornillo de rosca.'''),
cuerpo=[('h','Una llave con tres pasaportes'),('p','En español es inglesa y en francés también, <em>clé anglaise</em>. En Dinamarca, en cambio, la llaman llave sueca, y tienen argumentos: el modelo moderno lo patentó el sueco Johan Petter Johansson a finales del siglo XIX. En Estados Unidos evitaron la discusión y le dicen <em>adjustable</em>, ajustable.'),
('h','El tornillo de la cruz'),('p','La ranura en cruz se popularizó en los años treinta gracias al estadounidense Henry Phillips. Las fábricas de autos la adoptaron porque la punta se centra sola y el trabajo va más rápido. La de seis lados, la <strong>llave Allen</strong>, es la que viene en la bolsita de los muebles para armar.'),
('h','¿Para qué lado se aprieta?'),('p','A la derecha aprieta y a la izquierda afloja. Hay excepciones famosas, como el pedal izquierdo de la bicicleta, que lleva la rosca al revés para no soltarse al pedalear.'),
('h','Antes de encender nada'),('p','Gafas siempre, aunque sea un solo agujero. Pelo recogido, mangas ajustadas y la pieza sujeta con una <strong>mordaza</strong>, no con la mano. Con taladros y sierras de mesa los <strong>guantes</strong> sueltos son un peligro, porque se enganchan. Y desenchufa la máquina antes de cambiar la broca.')],
rel='Quienes las usan de lunes a viernes están en la sopa de letras de la construcción. Los que trabajaban con algunas que ya nadie fabrica, en la sopa de letras de oficios tradicionales. Y si lo que se rompió tiene ruedas, date una vuelta por la sopa de letras de medios de transporte.',
fr='Deja el martillo y prueba con esto:',tests=['preguntas-de-fisica-sobre-las-maquinas-simples','preguntas-de-quimica-sobre-los-metales','preguntas-de-fisica-sobre-las-unidades-de-medida','preguntas-de-matematicas-sobre-la-geometria'],
faq=[('¿Qué herramientas básicas conviene tener en casa?','Martillo, destornilladores plano y de cruz, cinta métrica, alicate, llave ajustable, nivel y un juego de llaves Allen. Con eso se resuelve la mayoría de los arreglos.'),('¿Qué diferencia hay entre un formón y una gubia?','El formón tiene el filo recto. El de la gubia es curvo y sirve para tallar.'),('¿Tuerca y arandela son lo mismo?','No. La tuerca tiene rosca y aprieta. La arandela es lisa y va debajo.')])

S['electricidad']=dict(titulo='Sopa de letras de física: la electricidad',slug='sopa-de-letras-de-fisica-la-electricidad',cat=25,fecha='2027-01-22 17:04:00',
seo=('Sopa de letras de electricidad para jugar gratis','Sopa de letras de electricidad gratis: circuito, electrón, fusible, amperio y más, explicadas sin fórmulas y en tres niveles.','sopa de letras de fisica, sopa de letras de electricidad, sopa de letras electricidad'),
exc='Electrones, fusibles y un rayo de 829 kilómetros: dieciséis palabras de electricidad explicadas sin fórmulas.',
json=J('la electricidad','enchufe, cable, pila, foco, rayo, imán, voltio, motor, polo, chispa','corriente, circuito, batería, interruptor, bombilla, electrón, conductor, aislante, resistencia, generador, transformador, amperio, vatio, fusible, tormenta, pararrayos','Edison, Tesla, Faraday, Volta, Franklin, Galvani, alternador, condensador, semiconductor, dinamo, turbina, frecuencia, hercio, inducción, polaridad, kilovatio, estática, cortocircuito, anguila, relámpago'),
intro=['Nadie piensa en ella hasta que se corta. Entonces descubrimos que sin electricidad no hay luz, ni internet, ni café, y que las velas están en algún lugar. Aprovecha que hoy sí hay para jugar esta <strong>sopa de letras de física</strong>.','El fácil se resuelve mirando las paredes de tu casa. El medio abre la caja de fusibles, aunque solo de palabra. El difícil está lleno de apellidos, porque aquí hasta las unidades son personas.'],
h2='Qué hace cada pieza',lead='Con comparaciones de andar por casa y ninguna ecuación.',
defs=D('''Corriente: electrones que avanzan por un cable, como agua por una manguera.
Circuito: el camino completo, de ida y de vuelta. Si se abre, todo se apaga.
Batería: guarda energía química y la entrega en forma eléctrica.
Interruptor: el puente levadizo del circuito.
Bombilla: foco, bombillo, ampolleta o lamparita. Cada país le puso un nombre.
Electrón: diminuto y con carga negativa. Es el que se mueve.
Conductor: deja pasar la corriente. El cobre es el más usado en las casas.
Aislante: no la deja pasar. Por eso los cables llevan plástico.
Resistencia: frena la corriente y se calienta. Una tostadora es eso, con pan.
Generador: convierte movimiento en electricidad.
Transformador: sube o baja el voltaje. El del poste zumba.
Amperio: mide cuánta corriente pasa.
Vatio: mide la potencia. Lo que pagas son kilovatios por hora de uso.
Fusible: se quema él para que no se queme la casa.
Tormenta: una central eléctrica sin permiso.
Pararrayos: le ofrece al rayo un camino seguro hasta la tierra.'''),
cuerpo=[('h','Un relámpago más largo que un país'),('p','El 22 de octubre de 2017, un solo destello recorrió 829 kilómetros, del este de Texas hasta cerca de Kansas City. La Organización Meteorológica Mundial lo reconoció como récord en 2025, al revisar datos de satélite. Un auto tardaría unas ocho horas en hacer el mismo trayecto.'),
('h','Unidades con apellido'),('p','El voltio recuerda a Alessandro <strong>Volta</strong>, que inventó la pila en 1800. El amperio, al francés Ampère. El vatio, a James Watt. El hercio, al alemán Hertz. Y la palabra electricidad viene del griego <em>élektron</em>, que significa ámbar: los griegos ya habían notado que, al frotarlo, atraía plumas y pelusas.'),
('h','El pez que da calambre'),('p','La <strong>anguila</strong> eléctrica no es una anguila, sino pariente de los bagres. En 2019 se describió una especie amazónica capaz de soltar descargas de 860 voltios. Duran muy poco, pero nadie pide repetir.'),
('h','Con esto no se juega'),('p','No toques aparatos ni enchufes con las manos mojadas. Si alguien recibe una descarga, no lo agarres: corta primero la corriente y llama a emergencias. En una tormenta, entra en un edificio o en un auto cerrado y aléjate de los árboles. Y si se incendia algo enchufado, nunca le eches agua.')],
rel='La máquina que mejor aprovecha esos electrones está en la sopa de letras de la computadora. Quien arregla la instalación sin sustos aparece en la sopa de letras de la construcción. Y para conocer el cobre y el silicio por dentro, mira la sopa de letras de los elementos químicos.',
fr='Conecta con cuatro cuestionarios:',tests=['preguntas-de-fisica-sobre-la-electricidad-y-el-magnetismo','preguntas-de-fisica','preguntas-de-fisica-sobre-las-energias-renovables','preguntas-de-quimica-sobre-los-metales'],
faq=[('¿Qué es la electricidad estática?','Carga que se acumula en un objeto sin circular. Es la que te da un chispazo al tocar una manija después de caminar por una alfombra.'),('¿Por qué los pájaros no se electrocutan en los cables?','Porque tocan un solo cable y la corriente no tiene por dónde salir a través de ellos. Si tocaran dos a la vez, o el cable y el poste, sí recibirían la descarga.'),('¿Cómo sé a qué distancia cayó un rayo?','Cuenta los segundos entre la luz y el trueno y divide entre tres: te da los kilómetros, más o menos. Si oyes el trueno, ya estás lo bastante cerca como para ponerte a cubierto.')])

S['nuevotestamento']=dict(titulo='Sopa de letras de la Biblia: los libros del Nuevo Testamento',slug='sopa-de-letras-de-la-biblia-los-libros-del-nuevo-testamento',cat=22,fecha='2027-01-23 06:47:00',
seo=('Sopa de letras de los libros del Nuevo Testamento','Sopa de letras de los libros del Nuevo Testamento gratis: de Hechos a Apocalipsis, con el tema de cada uno y tres niveles.','sopa de letras de los libros del nuevo testamento, sopa de letras de libros de la biblia, sopa de letras del nuevo testamento'),
exc='Veintisiete libros, casi todos cartas: de qué trata cada uno y un truco para aprender el orden.',
json=J('los libros del Nuevo Testamento','Mateo, Marcos, Lucas, Juan, Pedro, Tito, Judas, Pablo, carta, iglesia','Hechos, Romanos, Corintios, Gálatas, Efesios, Filipenses, Colosenses, Tesalonicenses, Timoteo, Filemón, Hebreos, Santiago, Apocalipsis, evangelio, epístola, capítulos','Onésimo, Teófilo, Patmos, Éfeso, Laodicea, Esmirna, Pérgamo, Tiatira, Sardis, Filadelfia, Febe, Tíquico, Epafrodito, Silas, Bernabé, Damasco, pergaminos, canon, griego, Creta'),
intro=['El predicador anuncia «Filemón» y empieza el ruido de hojas. Unos van al principio, otros al final y alguien mira de reojo el índice. Con esta <strong>sopa de letras de la Biblia</strong> llegarás antes que ellos.','El nivel fácil presenta a los cuatro evangelistas y a sus vecinos. El medio reúne las cartas, con nombres de ciudades y de personas. El difícil busca a los carteros, los destinatarios y las siete iglesias.'],
h2='De qué trata cada libro',lead='Una línea por libro, para saber dónde buscar.',
defs=D('''Hechos: la segunda parte de Lucas. Viajes, naufragio incluido, y los primeros años de la iglesia.
Romanos: la carta más larga de Pablo, escrita antes de conocer la ciudad.
Corintios: son dos. En la primera está el capítulo del amor, el 13, que se lee en las bodas.
Gálatas: Pablo está enojado y no lo disimula. Se salta los elogios del saludo.
Efesios: trae la lista de la armadura, con casco y escudo (6:13-17).
Filipenses: la carta alegre, y la escribió preso.
Colosenses: al final manda saludos Lucas, el médico (4:14).
Tesalonicenses: dos cartas a una iglesia muy joven y con muchas preguntas sobre el futuro.
Timoteo: consejos para un pastor al que le decían que era demasiado joven (1 Timoteo 4:12).
Filemón: un solo capítulo, sobre un esclavo que vuelve a casa como hermano.
Hebreos: nadie sabe con certeza quién la escribió.
Santiago: práctica y directa. Compara la lengua con el timón de un barco (3:4-5).
Apocalipsis: el último. La palabra quiere decir revelación, no catástrofe.
Evangelio: buena noticia, en griego. Hay cuatro.
Epístola: carta, dicho con corbata. Veintiuno de los veintisiete libros lo son.
Capítulos: 260 en total. No venían en el original: se añadieron en la Edad Media.'''),
cuerpo=[('h','El orden tiene truco'),('p','Primero los cuatro <strong>evangelios</strong>, después Hechos y luego las cartas de Pablo. Esas no están por fecha, sino más o menos por tamaño: empiezan en Romanos, la más larga, y acaban en Filemón, la más breve. Siguen Hebreos, Santiago, Pedro, Juan, Judas y el Apocalipsis. Con esa idea ya casi no hace falta memorizar.'),
('h','¿Quién llevaba el correo?'),('p','No había buzones. <strong>Tíquico</strong> viajó con las cartas a los efesios y a los colosenses. <strong>Febe</strong>, de Cencrea, aparece recomendada en Romanos 16, y muchos creen que fue ella quien la entregó. En esa misma carta, el secretario se cuela en el texto y saluda por su cuenta: «Yo Tercio». Está en el versículo 22.'),
('h','Siete iglesias en un paseo'),('p','Éfeso, <strong>Esmirna</strong>, Pérgamo, Tiatira, Sardis, Filadelfia y Laodicea recibieron cada una su mensaje en los capítulos 2 y 3 del Apocalipsis. Todas quedaban en lo que hoy es Turquía, y en ese orden forman un recorrido casi circular.'),
('h','El juego de las hojas'),('p','Uno dice un libro y los demás lo buscan en papel. Gana el primero que ponga el dedo. Para subir la dificultad, pide 2 Juan: tiene trece versículos y suele esconderse entre dos páginas pegadas.')],
rel='Lo que cuentan los cuatro primeros libros está en la sopa de letras de los milagros de Jesús. Una de las historias que solo escribió Lucas tiene tablero propio: la sopa de letras del hijo pródigo. Y para la mañana en que cambió todo, la sopa de letras de la resurrección.',
fr='Abre por la mitad y sigue leyendo:',tests=['preguntas-biblicas-del-nuevo-testamento','preguntas-biblicas-del-libro-de-hechos','preguntas-biblicas-del-libro-de-mateo','preguntas-biblicas-del-apocalipsis'],
faq=[('¿Cuántos libros tiene el Nuevo Testamento?','Veintisiete, tanto en las Biblias católicas como en las protestantes. La diferencia entre ellas está en el Antiguo.'),('¿Cuáles son los evangelios sinópticos?','Mateo, Marcos y Lucas. Se llaman así porque cuentan la historia de forma parecida y se pueden leer en paralelo.'),('¿En qué idioma se escribió?','En griego, pero no el de los filósofos, sino el que se hablaba en los mercados y los puertos.')])

S['polares']=dict(titulo='Sopa de letras de animales: los polares',slug='sopa-de-letras-de-animales-los-polares',cat=21,fecha='2027-01-23 10:16:00',
seo=('Sopa de letras de animales polares para jugar gratis','Sopa de letras de animales polares gratis: narval, beluga, charrán, buey almizclero y más, con su truco contra el frío y tres niveles.','sopa de letras de animales, sopa de letras de animales polares, sopa de letras de animales del polo'),
exc='Quién vive en el Ártico, quién en la Antártida y cómo aguantan: dieciséis animales polares y su truco.',
json=J('los animales polares','pingüino, foca, ballena, morsa, reno, orca, lobo, nieve, hielo, búho','oso polar, emperador, narval, beluga, zorro ártico, buey almizclero, krill, foca leopardo, elefante marino, charrán, albatros, petrel, lemming, búho nival, frailecillo, rorcual','Antártida, Groenlandia, Svalbard, banquisa, témpano, iceberg, aurora, colonia, plumón, Adelia, barbijo, págalo, tundra, glaciar, permafrost, camuflaje, inuit, plancton, glotón, caribú'),
intro=['El oso polar nunca se ha comido un pingüino. No por falta de ganas: viven en extremos opuestos del planeta. Aclarado el asunto que arruina tantas películas, empieza esta <strong>sopa de letras de animales</strong> a muchos grados bajo cero.','En el primer nivel están los que se conocen por los dibujos animados. En el segundo, los que de verdad mandan en el hielo. En el tercero cambian los animales por paisajes, y conviene llevar guantes.'],
h2='Cómo aguanta cada uno',lead='Norte es el Ártico y sur es la Antártida. No se mezclan casi nunca.',
defs=D('''Oso polar: norte. Debajo del pelaje, que parece blanco, la piel es negra.
Emperador: sur. El pingüino más grande. El macho pasa unos dos meses sin comer, con el huevo sobre las patas.
Narval: norte. Lo que parece un cuerno de unicornio es un colmillo retorcido, de más de dos metros en algunos machos.
Beluga: norte. Ballena blanca y charlatana. Los marineros la llamaban el canario del mar.
Zorro ártico: norte. Blanco en invierno y pardo en verano.
Buey almizclero: norte. Ante los lobos, la manada forma un círculo con las crías en el centro.
Krill: camaroncitos de unos seis centímetros. Medio océano Austral come de ellos.
Foca leopardo: sur. Tiene sonrisa simpática y dientes de otra opinión.
Elefante marino: sur, y también costas del Pacífico norte. Baja a más de dos kilómetros de profundidad.
Charrán: el ártico vive dos veranos al año, porque vuela de un polo al otro.
Albatros: sur. El viajero tiene la mayor envergadura de todas las aves, más de tres metros.
Petrel: hay especies en los dos extremos. Alguna escupe un aceite apestoso a quien se acerca.
Lemming: norte. Roedor regordete. Lo del suicidio en masa es un mito.
Búho nival: norte. Caza de día, porque en verano allí no anochece.
Frailecillo: norte. Pico de colores y aire de payaso serio.
Rorcual: el azul es el animal más grande que ha existido. En verano visita los dos océanos polares.'''),
cuerpo=[('h','El abrigo no basta'),('p','La mayoría lleva una capa gruesa de grasa bajo la piel. Las aves añaden <strong>plumón</strong>, que atrapa aire tibio. Y los pingüinos emperador suman una tercera defensa, la compañía: se aprietan por cientos y se van turnando, para que nadie pase demasiado tiempo del lado del viento.'),
('h','Noticia de abril de 2026'),('p','El pingüino emperador entró en la categoría «en peligro» de la Lista Roja, el gran inventario mundial de especies amenazadas. Cría sobre el hielo marino, y ese hielo se rompe cada vez más pronto. En la misma revisión subió de riesgo el lobo marino antártico, que en 25 años perdió más de la mitad de su población.'),
('h','Arriba hay gente, abajo hay científicos'),('p','En el Ártico viven pueblos enteros desde hace miles de años, entre ellos los <strong>inuit</strong>. En la <strong>Antártida</strong> no hay habitantes permanentes, solo bases con personal que se turna. Un tratado firmado en 1959 la reserva para la paz y la ciencia.'),
('h','¿Norte o sur?'),('p','Por cada palabra que encuentres, di en voz alta de qué polo es. Si fallas, te toca caminar como pingüino hasta la cocina. El glaciar, el iceberg y la <strong>aurora</strong> valen para los dos.')],
rel='El abrigo, el trineo y la chimenea están en la sopa de letras de invierno. Donde el agua es más tibia nadan los de la sopa de letras de animales del mar. Y las parientes voladoras de clima templado esperan en la sopa de letras de aves.',
fr='Entra en calor pensando:',tests=['glaciares-del-mundo','preguntas-de-biologia-sobre-los-animales','oceanos-del-mundo','desiertos-del-mundo'],
faq=[('¿Hay pingüinos en el polo norte?','No. Todas las especies viven en el hemisferio sur, aunque la de las Galápagos pisa la línea del ecuador.'),('¿Qué polo es más frío?','El sur. La Antártida es un continente alto y cubierto de hielo. El polo norte está sobre un océano, que suaviza la temperatura.'),('¿Reno y caribú son lo mismo?','Son la misma especie. En Europa y Asia se dice reno, y en Norteamérica, caribú.')])
