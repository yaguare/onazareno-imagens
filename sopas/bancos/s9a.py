def L(s): return [x.strip() for x in s.split(',')]
def J(t,f,m,d,a=10,b=14,c=16): return {"tema":t,"niveles":{"facil":{"lado":a,"palabras":L(f)},"medio":{"lado":b,"palabras":L(m)},"dificil":{"lado":c,"palabras":L(d)}}}
def D(s): return [tuple(x.strip().split(': ',1)) for x in s.strip().split('\n')]
S={}
S['elementos']=dict(titulo='Sopa de letras de química: los elementos',slug='sopa-de-letras-de-quimica-los-elementos',cat=25,fecha='2027-01-14 13:38:00',
seo=('Sopa de letras de elementos químicos para jugar gratis','Sopa de letras de los elementos químicos gratis: hidrógeno, mercurio, litio y más, con un dato curioso de cada uno y tres niveles.','sopa de letras elementos quimicos, sopa de letra de química, sopa de letras de quimica'),
exc='Dieciséis elementos de la tabla periódica, dónde se esconden en tu casa y por qué el potasio se escribe con K.',
json=J('los elementos químicos','hierro, plata, cobre, helio, calcio, sodio, plomo, neón, carbono, zinc','hidrógeno, oxígeno, nitrógeno, mercurio, aluminio, fósforo, azufre, yodo, potasio, magnesio, titanio, uranio, platino, silicio, cloro, litio','wolframio, galio, vanadio, cobalto, níquel, manganeso, criptón, xenón, argón, polonio, plutonio, einstenio, oganesón, iterbio, bismuto, antimonio, arsénico, berilio, selenio, tecnecio'),
intro=['Todo lo que ves, incluida la pantalla en la que lees esto, está hecho con un puñado de ingredientes. En esta <strong>sopa de letras de química</strong> están los elementos con nombre completo, sin fórmulas y sin examen el viernes.','El fácil trae metales de toda la vida. En el medio aparecen los gases del aire y los metales de tu teléfono. El difícil baja hasta el último casillero de la tabla.'],
h2='Dónde te cruzas con cada elemento',lead='Ninguno queda tan lejos como parece.',
defs=D('''Hidrógeno: el más liviano y el más abundante del universo. Las estrellas lo usan de combustible.
Oxígeno: lo respiras, sí, pero también está en las rocas. Casi la mitad del peso de la corteza terrestre es suya.
Nitrógeno: 78 de cada 100 partes del aire. Entra a tus pulmones y sale tal como entró.
Mercurio: el único metal líquido a temperatura ambiente. Por eso vivía en los termómetros viejos.
Aluminio: hoy envuelve sándwiches. A mediados del siglo XIX era un lujo de reyes, porque costaba muchísimo separarlo.
Fósforo: lo encontró un alquimista de Hamburgo en 1669, hirviendo orina. Buscaba oro.
Azufre: amarillo y volcánico. El olor a huevo podrido no es suyo, sino de un gas que forma con el hidrógeno.
Yodo: el que le agregan a la sal de mesa.
Potasio: el famoso del plátano, aunque la papa también tiene bastante.
Magnesio: está en el centro de la clorofila, así que sin él no habría hojas verdes.
Titanio: fuerte, ligero y amable con el cuerpo. De ahí las prótesis y los tornillos para huesos.
Uranio: lo bautizaron en honor a Urano, un planeta que se había descubierto ocho años antes.
Platino: los españoles lo hallaron en ríos de la actual Colombia y lo llamaron platina, o sea, platita.
Silicio: arena de playa por un lado y chips de computadora por el otro.
Cloro: el olor de las vacaciones en la piscina.
Litio: el metal más ligero. Hay un poco en la batería de tu celular.'''),
cuerpo=[('h','Tres elementos que hablan español'),('p','El primero es el <strong>platino</strong>, que Antonio de Ulloa describió en 1748. El segundo es el <strong>wolframio</strong>: los hermanos Elhuyar lo aislaron en Bergara, en el País Vasco, en 1783. El tercero tiene una historia triste. Andrés Manuel del Río encontró el <strong>vanadio</strong> en un mineral mexicano en 1801, pero un colega de París le aseguró que solo era cromo, y él le creyó. Tres décadas más tarde, un sueco volvió a descubrirlo y le puso el nombre que lleva ahora.'),
('h','Por qué el sodio es Na'),('p','Los símbolos raros vienen casi todos del latín. El sodio es Na por <em>natrium</em>, el hierro es Fe por <em>ferrum</em> y el plomo es Pb por <em>plumbum</em>, la misma raíz que plomero. La W del wolframio viene del alemán. Y si buscas la J o la Q en los símbolos de la tabla, puedes dejar de buscar: no aparecen en ninguno.'),
('h','Un casillero con dueño'),('p','El último, el 118, se llama <strong>oganesón</strong> por el físico Yuri Oganessian. Cuando se lo dedicaron, en 2016, era apenas la segunda vez que un elemento recibía el nombre de una persona viva. La primera fue el seaborgio.'),
('h','Reto de cocina'),('p','Abre la alacena y busca cinco elementos en las etiquetas. La sal aporta sodio, la leche trae calcio y el cereal suele presumir de hierro. Quien encuentre <strong>selenio</strong> se queda con el postre.')],
rel='Con varios de estos átomos se arma un ser vivo, y las piezas están en la sopa de letras de la célula. Los que brillan en el cielo te esperan en la sopa de letras del universo. Los de las latas y los frascos tienen segunda vida en la sopa de letras del reciclaje.',
fr='¿Te atreves a pasar del nombre a la reacción?',tests=['preguntas-de-quimica-sobre-la-tabla-periodica','preguntas-de-quimica-sobre-los-metales','preguntas-de-quimica','preguntas-de-quimica-sobre-los-gases'],
faq=[('¿Cuántos elementos químicos hay?','En la tabla hay 118. Los más pesados no se encuentran en la naturaleza: se fabrican en laboratorios y duran muy poco.'),('¿Qué diferencia hay entre un elemento y un compuesto?','El elemento tiene una sola clase de átomos, como el oro. El compuesto une varias: el agua junta hidrógeno y oxígeno.'),('¿El wolframio y el tungsteno son lo mismo?','Sí. Es el mismo metal con dos nombres, y el símbolo W sirve para los dos. Con él se hacían los filamentos de los focos antiguos.')])

S['resurreccion']=dict(titulo='Sopa de letras de la Biblia: la resurrección de Jesús',slug='sopa-de-letras-de-la-biblia-la-resurreccion-de-jesus',cat=22,fecha='2027-01-14 17:06:00',
seo=('Sopa de letras de la resurrección de Jesús, gratis','Sopa de letras de la resurrección de Jesús gratis: sepulcro, Magdalena, Emaús y más, con el versículo de cada palabra y tres niveles.','sopa de letras de la resurreccion, sopa de letras de jesus, sopa de letras de la biblia'),
exc='La piedra corrida, el jardín y el camino a Emaús: la mañana de Pascua en dieciséis palabras con su versículo.',
json=J('la resurrección de Jesús','Jesús, piedra, tumba, ángel, cruz, vida, gozo, huerto, lienzo, Pedro','sepulcro, Magdalena, Arimatea, Emaús, Tomás, especias, sudario, hortelano, guardia, terremoto, relámpago, discípulos, tercer día, heridas, Galilea, pescado','resucitado, Cleofas, Nicodemo, Salomé, Getsemaní, Gólgota, centurión, ascensión, testigos, mirra, áloes, estadios, incrédulo, aposento, Raboni, Tiberias, clavos, costado, aleluya, Pentecostés'),
intro=['Unas mujeres salen de casa cuando todavía está oscuro. Van preocupadas por una piedra que no podrán mover solas. Esta <strong>sopa de letras de la Biblia</strong> empieza ahí, en la madrugada del domingo de Pascua.','Para el primer nivel basta con haber oído la historia una vez. En el segundo están las personas y los objetos de cada escena. El tercero mezcla la semana entera, desde Getsemaní hasta Pentecostés.'],
h2='Quién es quién y dónde leerlo',lead='Las referencias siguen la numeración de la Reina-Valera 1960.',
defs=D('''Sepulcro: nuevo y cavado en la roca (Mateo 27:60).
Magdalena: lloraba junto a la entrada, y lo reconoció cuando la llamó por su nombre (Juan 20:11-16).
Arimatea: el pueblo de José, el hombre rico que cedió la tumba (Mateo 27:57-60).
Emaús: la aldea a la que iban dos viajeros desanimados (Lucas 24:13).
Tomás: no estaba esa noche y pidió pruebas (Juan 20:24-25).
Especias: las que habían preparado las mujeres para el cuerpo (Lucas 24:1).
Sudario: estaba enrollado en un lugar aparte, no tirado con lo demás (Juan 20:7).
Hortelano: con él lo confundió María (Juan 20:15).
Guardia: la que pusieron para que nadie se llevara nada (Mateo 27:65-66).
Terremoto: acompañó al ángel que removió la piedra (Mateo 28:2).
Relámpago: así era el aspecto de ese ángel (Mateo 28:3).
Discípulos: encerrados por miedo, con las puertas bien trancadas (Juan 20:19).
Tercer día: el plazo anunciado de antemano (Lucas 24:7).
Heridas: las de las manos y el costado, que ofreció tocar (Juan 20:27).
Galilea: el lugar de la cita con los once (Mateo 28:16).
Pescado: comió un trozo asado delante de todos, para que vieran que no era un espíritu (Lucas 24:42-43).'''),
cuerpo=[('h','Las primeras en enterarse'),('p','Los cuatro evangelios coinciden en algo llamativo: la noticia la reciben mujeres. En aquel tiempo su testimonio pesaba poco ante un tribunal, y Lucas cuenta que a los apóstoles les pareció una locura. Aun así, el relato las deja en primera fila, con nombre propio.'),
('h','El viajero sin nombre de Emaús'),('p','Eran sesenta <strong>estadios</strong> desde Jerusalén, unos once kilómetros. Uno de los caminantes se llamaba <strong>Cleofas</strong>; del otro no se dice nada. Conversaron todo el trayecto con un desconocido y solo cayeron en la cuenta al verlo partir el pan. Volvieron esa misma noche, y es fácil imaginar que tardaron menos.'),
('h','Por qué la Pascua cambia de fecha'),('p','Se celebra el domingo que sigue a la primera luna llena de la primavera del hemisferio norte. Por eso puede caer entre el 22 de marzo y el 25 de abril. En 2027 toca el 28 de marzo.'),
('h','Para leer en voz alta'),('p','Repartan los cuatro relatos: Mateo 28, Marcos 16, Lucas 24 y Juan 20. Cada lector levanta la mano cuando aparezca una palabra del tablero. Al final comparen qué detalle cuenta solo uno de ellos. El desayuno a la orilla del mar de <strong>Tiberias</strong>, por ejemplo, está únicamente en Juan 21.')],
rel='Lo que hizo antes de esa semana está en la sopa de letras de los milagros de Jesús. La otra gran salida de la Biblia, la de Egipto, se juega en la sopa de letras de Moisés. Y si buscas un texto para los días tristes, pasa por la sopa de letras del Salmo 23.',
fr='Corre la piedra y mira qué más recuerdas:',tests=['preguntas-biblicas-sobre-jesus','preguntas-biblicas-del-libro-de-mateo','preguntas-biblicas-del-nuevo-testamento','preguntas-biblicas-del-libro-de-hechos'],
faq=[('¿Quién fue la primera persona que vio a Jesús resucitado?','Según Juan 20 y Marcos 16:9, María Magdalena.'),('¿Cuánto tiempo pasó hasta la ascensión?','Cuarenta días, de acuerdo con Hechos 1:3. Pentecostés llegó poco después.'),('¿Qué quiere decir Raboni?','Maestro. Es lo que respondió María al reconocerlo, y Juan 20:16 trae la traducción en el mismo versículo.')])

S['reptiles']=dict(titulo='Sopa de letras de animales: los reptiles y anfibios',slug='sopa-de-letras-de-animales-los-reptiles-y-anfibios',cat=21,fecha='2027-01-15 06:34:00',
seo=('Sopa de letras de reptiles y anfibios, gratis y online','Sopa de letras de reptiles y anfibios gratis: ajolote, tuátara, basilisco y más, con un dato de cada animal y tres niveles.','sopa de letras de reptiles, sopa de letras de animales, sopa de letras de anfibios'),
exc='Del ajolote al dragón de Komodo: dieciséis reptiles y anfibios, y cómo saber quién es quién.',
json=J('reptiles y anfibios','rana, sapo, iguana, tortuga, serpiente, lagarto, camaleón, cocodrilo, caimán, cobra','salamandra, ajolote, geco, tuátara, basilisco, anaconda, víbora, cascabel, lagartija, renacuajo, tritón, coral, pitón, gavial, dragón de Komodo, galápago','cecilia, escamas, metamorfosis, ectotermo, caparazón, veneno, reticulada, monstruo de Gila, carey, laúd, mamba, eslizón, rana dorada, herpetólogo, anfibio, branquias, crótalo, dendrobates, terciopelo, yacaré'),
intro=['Tienen mala prensa y muy buenos trucos. Uno corre sobre el agua, otro vuelve a fabricar la pata que perdió y hay una tortuga que ya había nacido antes de que existiera el teléfono. En esta <strong>sopa de letras de animales</strong> les toca ser protagonistas a los de sangre fría.','Los diez del comienzo los reconoce cualquiera. Los siguientes obligan a mirar dos veces, y los últimos son para quien se queda pegado al vidrio del terrario.'],
h2='El truco de cada uno',lead='Se pueden admirar todos. Tocar, casi ninguno.',
defs=D('''Salamandra: parece lagartija, pero tiene la piel húmeda y lisa. Es prima de las ranas.
Ajolote: nunca termina de crecer. Conserva las branquias de bebé toda la vida y regenera patas enteras.
Geco: camina por el techo gracias a millones de pelitos microscópicos en los dedos.
Tuátara: vive solo en Nueva Zelanda. No es un lagarto, sino el último de una familia antiquísima.
Basilisco: corre sobre la superficie de los ríos con las patas de atrás. Tiene que ir rápido, eso sí.
Anaconda: la verde es la serpiente más pesada que existe. Prefiere el agua.
Víbora: guarda los colmillos plegados y los despliega al morder.
Cascabel: avisa antes de atacar. Hay que tomárselo como un gesto de cortesía.
Lagartija: suelta la cola para escapar, y la cola se queda moviéndose sola.
Renacuajo: una rana con el trabajo a medio hacer.
Tritón: en primavera, al macho de algunas especies le sale una cresta de fiesta.
Coral: anillos rojos, negros y amarillos o blancos. El versito para distinguirla de la falsa falla en muchos países.
Pitón: no tiene veneno. Aprieta.
Gavial: pariente del cocodrilo, con un hocico finísimo, hecho para pescar.
Dragón de Komodo: el lagarto más grande, de hasta tres metros. Es de Indonesia.
Galápago: tortuga que dio nombre a unas islas famosas.'''),
cuerpo=[('h','¿Reptil o anfibio?'),('p','Mira la piel. El reptil lleva <strong>escamas</strong> secas, respira siempre con pulmones y pone huevos con cáscara, si es que los pone. El <strong>anfibio</strong> tiene la piel desnuda y húmeda, deja los huevos en el agua como gelatina y pasa por una <strong>metamorfosis</strong>. Hay un tercer grupo de anfibios que casi nadie ha visto: la <strong>cecilia</strong>, sin patas y con aspecto de lombriz gigante.'),
('h','El vecino más viejo del planeta'),('p','Se llama Jonathan, es una tortuga gigante y vive en la isla de Santa Elena, en medio del Atlántico. Se calcula que nació hacia 1832. En abril de 2026 circuló la noticia de su muerte, y resultó ser una broma pesada: él seguía comiendo pasto en el jardín del gobernador.'),
('h','Un animal con billete propio'),('p','El ajolote es de los canales de Xochimilco, en Ciudad de México. Allí quedan poquísimos en libertad, mientras que en acuarios y laboratorios hay miles. Desde 2021 sale en el billete de cincuenta pesos.'),
('h','Si te encuentras una serpiente'),('p','Quédate quieto, dale espacio y retrocede despacio. La mayoría de las mordeduras ocurre cuando alguien intenta atraparla o matarla. Si muerde, hay que ir a urgencias de inmediato, sin cortar la herida ni succionar.')],
rel='Sus antepasados más ruidosos están en la sopa de letras de dinosaurios. Varios comparten árbol con los de la sopa de letras de animales de la selva. Y la cena favorita de las ranas zumba en la sopa de letras de los insectos del jardín.',
fr='Ponte al sol un momento y responde:',tests=['preguntas-de-biologia-sobre-los-animales','preguntas-de-biologia-sobre-la-evolucion','islas-y-archipielagos','preguntas-de-biologia-sobre-genetica'],
faq=[('¿Cuántas especies hay?','Más de 12.000 reptiles y más de 9.000 anfibios, según los catálogos científicos. Cada año se suman nuevas.'),('¿En qué se diferencian un cocodrilo y un caimán?','Con la boca cerrada, al cocodrilo se le ven los dientes de abajo, y su hocico es más puntiagudo. El del caimán es ancho y redondeado.'),('¿La rana dorada es venenosa?','La de Colombia es de los animales más tóxicos que se conocen. En cautiverio pierde el veneno, porque lo fabrica a partir de los insectos que come en la selva.')])

S['irregulares']=dict(titulo='Sopa de letras en inglés: los verbos irregulares',slug='sopa-de-letras-en-ingles-los-verbos-irregulares',cat=23,fecha='2027-01-15 10:02:00',
seo=('Sopa de letras de verbos irregulares en inglés, gratis','Sopa de letras de verbos irregulares en inglés gratis: bought, caught, spoke y más, con traducción, truco para recordarlos y tres niveles.','sopa de letras de verbos en inglés, sopa de letras de verbos irregulares en ingles, sopa de letras en ingles'),
exc='Bought, taught, stole: dieciséis pasados irregulares del inglés agrupados por sonido, para que se peguen solos.',
json=J('verbos irregulares en inglés','went, came, made, took, gave, said, knew, found, wrote, slept','bought, brought, thought, caught, taught, broke, spoke, stole, chose, drove, flew, grew, felt, kept, left, lost','understood, forgotten, forgiven, swollen, frozen, hidden, beaten, bitten, shaken, stolen, fallen, woken, torn, worn, sought, fought, dealt, meant, struck, shrunk'),
intro=['Si dijiste <em>I goed</em> alguna vez, tranquilo: los niños de Chicago también pasan por ahí. En esta <strong>sopa de letras en inglés</strong> no buscas el verbo, sino su pasado, que es la parte que nadie recuerda.','Empieza con los diez más usados. Sigue con dieciséis que van en familias. Y cierra con participios, esos que acompañan a <em>have</em>.'],
h2='Del pasado al presente',lead='Primero lo que verás en el tablero. Después, el verbo del que sale.',
defs=D('''Bought: compré. De <em>buy</em>.
Brought: traje. De <em>bring</em>. La R es la única pista para no confundirlo con el anterior.
Thought: pensé. De <em>think</em>. También es el sustantivo «pensamiento».
Caught: atrapé. De <em>catch</em>. <em>I caught a cold</em> quiere decir que te resfriaste.
Taught: enseñé. De <em>teach</em>.
Broke: rompí. De <em>break</em>. Ojo: <em>I’m broke</em> es «no tengo un peso».
Spoke: hablé. De <em>speak</em>.
Stole: robé. De <em>steal</em>.
Chose: elegí. De <em>choose</em>. Pierde una O y cambia el sonido.
Drove: manejé. De <em>drive</em>.
Flew: volé. De <em>fly</em>. No es <em>flu</em>, aunque suena igual.
Grew: crecí. De <em>grow</em>. <em>I grew up in Puebla</em>.
Felt: sentí. De <em>feel</em>. Como sustantivo es una tela, el fieltro.
Kept: guardé o seguí. De <em>keep</em>.
Left: me fui. De <em>leave</em>. Y además significa «izquierda».
Lost: perdí. De <em>lose</em>, con una sola O.'''),
cuerpo=[('h','Cinco familias, cero listas'),('p','Aprenderlos por orden alfabético es la manera más lenta. Por sonido van mucho mejor. Están los de <em>-ought</em> y <em>-aught</em>, que riman todos aunque se escriban distinto. Los de la O larga: broke, spoke, stole, chose, drove. Los de <em>-ew</em>: flew, grew, knew. Los que acortan la vocal: felt, kept, slept, left. Y los que no cambian nada: cut, put, hit.'),
('h','¿De dónde salió went?'),('p','De otro verbo. <em>Go</em> tenía su propio pasado hace siglos, y lo perdió. Entonces tomó prestado el de <em>wend</em>, que significaba ir por un camino. El español hizo algo parecido: «fui» sirve para ir y para ser, y no se parece a ninguno de los dos.'),
('h','Lo que cambia entre países'),('p','En Estados Unidos se dice <em>I’ve gotten used to it</em>. En Inglaterra, <em>I’ve got used to it</em>. Con <em>learn</em> y <em>dream</em> pasa algo similar: los estadounidenses prefieren learned y dreamed, y los británicos usan a menudo learnt y dreamt.'),
('h','El diario de tres líneas'),('p','Esta noche escribe qué hiciste hoy usando solo palabras del tablero. <em>I drove to work. I felt tired. I kept going.</em> No ganará premios, pero mañana las tres saldrán sin pensar.')],
rel='Los infinitivos y los regulares están en la sopa de letras de verbos en inglés. Para contar cómo era la gente de tu historia necesitas la sopa de letras de adjetivos en inglés. Y para decir cuándo pasó, la sopa de letras de los meses y los días en inglés.',
fr='El pasado, pero el de verdad y en español:',tests=['preguntas-de-historia-universal','estados-de-estados-unidos','capitales-del-mundo','preguntas-de-matematicas-sobre-la-logica'],
faq=[('¿Cuántos verbos irregulares hay en inglés?','Unos doscientos, según cómo se cuenten. Con los cincuenta más comunes se sostiene casi cualquier conversación.'),('¿Qué es el participio?','La tercera forma del verbo, la que va con have: I have forgotten. En el nivel difícil casi todas lo son.'),('¿Todos los verbos nuevos son regulares?','Prácticamente sí. Los que el idioma va sumando forman el pasado con -ed: googled, texted, emailed.')])

S['brujas']=dict(titulo='Sopa de letras de Halloween: las brujas',slug='sopa-de-letras-de-halloween-las-brujas',cat=26,fecha='2027-01-15 13:29:00',
seo=('Sopa de letras de brujas para Halloween, gratis','Sopa de letras de Halloween sobre brujas, gratis: aquelarre, pócima, Salem y más, con la historia de cada palabra y tres niveles.','sopa de letras de halloween, sopa de letras de brujas'),
exc='Sombrero, pócima y aquelarre: dieciséis palabras de brujas, y lo que de verdad pasó en Salem.',
json=J('las brujas','bruja, escoba, gato, sapo, luna, noche, caldero, varita, magia, búho','sombrero, hechizo, pócima, conjuro, aquelarre, verruga, telaraña, capa, murciélago, cuervo, amuleto, vela, embrujo, hoguera, Salem, medianoche','Zugarramurdi, hechicera, curandera, Catemaco, Baba Yagá, Circe, Medea, Macbeth, Hécate, Inquisición, superstición, mandrágora, belladona, grimorio, talismán, ungüento, levitar, maleficio, tarot, alquimia'),
intro=['Se abre la puerta con un chirrido y alguien revuelve una olla. Hay una <strong>sopa de letras de Halloween</strong> cocinándose, y lleva un ojo de sapo, dos pizcas de sal y dieciséis palabras.','Con el fácil se decora la entrada. El medio ya permite preparar algo en el caldero. Al difícil se entra después de las doce, y ahí hay brujas con nombre, apellido y obra de teatro.'],
h2='El armario de la bruja',lead='Con las instrucciones que nunca vienen en la caja.',
defs=D('''Sombrero: negro, puntiagudo y de ala ancha. No hay retrato de una bruja medieval que lo lleve: se impuso mucho más tarde, en los libros ilustrados.
Hechizo: palabras mágicas con efecto inmediato. Las de «por favor» todavía funcionan.
Pócima: bebida de resultado incierto. Como el café de la oficina.
Conjuro: el hechizo dicho en voz alta y con cara seria.
Aquelarre: la reunión. La palabra es vasca y significa «prado del macho cabrío».
Verruga: siempre en la nariz, para que se vea desde el fondo del teatro.
Telaraña: ahorra en cortinas.
Capa: abriga, da misterio y se engancha en todas las puertas.
Murciélago: el vecino de arriba. Come mosquitos, así que conviene tratarlo bien.
Cuervo: memoria excelente y opinión sobre todo.
Amuleto: se cuelga al cuello, por si acaso.
Vela: luz suficiente para leer recetas y no tanta como para ver el polvo.
Embrujo: lo que queda en el aire cuando el hechizo salió bien.
Hoguera: la parte de esta historia que no da risa. Más abajo está contada.
Salem: un pueblo de Massachusetts que en 1692 perdió la cabeza.
Medianoche: la hora de salida del último vuelo en escoba.'''),
cuerpo=[('h','Qué pasó en Salem'),('p','Unas niñas empezaron a tener ataques extraños, y el pueblo buscó culpables. Hubo cientos de acusados. Diecinueve personas fueron ahorcadas y un anciano murió aplastado con piedras por negarse a declarar. A nadie lo quemaron, aunque se repita tanto. Años después, las autoridades pidieron perdón a las familias.'),
('h','El caso que se cuenta en español'),('p','En 1610, la Inquisición juzgó en Logroño a vecinos de <strong>Zugarramurdi</strong>, una aldea navarra. Seis murieron en la hoguera, y otros cinco, que habían fallecido en prisión, fueron quemados en efigie. Uno de los jueces, Alonso de Salazar, salió luego a preguntar casa por casa y no encontró una sola prueba. Su conclusión fue que las brujas aparecían donde se hablaba de ellas. Hoy el pueblo tiene un museo y una cueva que se visita.'),
('h','¿Por qué son verdes?'),('p','Culpa del cine. En 1939, una película en colores pintó de verde a la bruja mala, para que luciera en la pantalla, y la idea se quedó en todas las tiendas de disfraces.'),
('h','La pócima de la casa'),('p','Jugo de manzana, un chorrito de limón, menta y hielo. Cada invitado agrega un ingrediente solo si encontró su palabra en el tablero. Se sirve en el vaso más feo que haya.')],
rel='El resto de los invitados a la fiesta está en la sopa de letras de Halloween, con vampiros y momias. Si todavía no decides de qué ir vestido, revisa la sopa de letras de los disfraces. Y para celebrar a los que ya no están, sin sustos, existe la sopa de letras de Día de Muertos.',
fr='Lo que hierve en el caldero también es ciencia:',tests=['preguntas-de-quimica-sobre-la-vida-cotidiana','preguntas-de-quimica-sobre-el-fuego','preguntas-de-biologia-sobre-los-hongos','preguntas-de-historia-universal'],
faq=[('¿Cuándo es Halloween?','El 31 de octubre, la víspera del Día de Todos los Santos.'),('¿Qué se celebra en Catemaco?','El primer viernes de marzo, en ese pueblo de Veracruz, se reúnen brujos y curanderos para hacer limpias. Va mucha gente, y no toda a lo mismo.'),('¿Quién era Baba Yagá?','La bruja de los cuentos rusos. Vive en una casa con patas de gallina y a veces ayuda al que llega con buenos modales.')])

S['africa']=dict(titulo='Sopa de letras de países: África y sus capitales',slug='sopa-de-letras-de-paises-africa-y-sus-capitales',cat=27,fecha='2027-01-15 17:14:00',
seo=('Sopa de letras de África y sus capitales, gratis','Sopa de letras de países y capitales de África gratis: Nairobi, Dakar, Rabat y más, con el país de cada una y tres niveles.','sopa de letras de paises, sopa de letras de africa, sopa de letras de capitales de africa'),
exc='Dieciséis capitales africanas con su país, las que cambiaron de sitio y las dos que se miran desde orillas opuestas.',
json=J('África y sus capitales','Egipto, Kenia, Ghana, Mali, Chad, Libia, Angola, Níger, Togo, Gabón','Cairo, Nairobi, Rabat, Argel, Túnez, Trípoli, Accra, Dakar, Luanda, Abuya, Kampala, Kigali, Harare, Lusaka, Windhoek, Bamako','Antananarivo, Uagadugú, Yamusukro, Addis Abeba, Mogadiscio, Dodoma, Libreville, Brazzaville, Kinsasa, Freetown, Monrovia, Conakri, Nuakchot, Yamena, Gitega, Ciudad de la Paz, Pretoria, Gaborone, Porto Novo, Bangui'),
intro=['Cincuenta y cuatro países, un continente enorme y casi siempre las mismas tres postales. Esta <strong>sopa de letras de países</strong> propone conocerlo por sus capitales, que es donde la gente hace fila, almuerza y pierde el autobús.','Primero, diez países de nombre corto. Después, dieciséis ciudades. Al final está Antananarivo, que conviene leer despacio y sin público.'],
h2='Cada capital con su país',lead='Y algo que contar de ella en la próxima sobremesa.',
defs=D('''Cairo: Egipto. Se dice El Cairo, y las pirámides están casi en las afueras.
Nairobi: Kenia. Tiene un parque nacional pegado a la ciudad, con jirafas y rascacielos en la misma foto.
Rabat: Marruecos. Casablanca es más grande y más famosa, pero no es la capital.
Argel: Argelia. La llaman la Blanca, por el color de sus casas frente al mar.
Túnez: la capital y el país se llaman igual, al menos en español.
Trípoli: Libia. Hay otra Trípoli en el Líbano.
Accra: Ghana. Da al golfo de Guinea.
Dakar: Senegal. Queda en el extremo oeste del continente. El rally conserva su nombre, aunque hace años que no pasa por allí.
Luanda: Angola. Se habla portugués.
Abuya: Nigeria. Reemplazó a Lagos en 1991.
Kampala: Uganda. Nació sobre siete colinas, como Roma.
Kigali: Ruanda. Un sábado al mes los vecinos salen juntos a limpiar y arreglar el barrio.
Harare: Zimbabue. Hasta 1982 se llamó Salisbury.
Lusaka: Zambia. No tiene mar, y el país tampoco.
Windhoek: Namibia. El desierto le queda cerca.
Bamako: Mali. La cruza el río Níger.'''),
cuerpo=[('h','Capitales que se mudaron'),('p','Nigeria pasó de Lagos a Abuya. Costa de Marfil, de Abiyán a <strong>Yamusukro</strong>. Tanzania, de Dar es Salaam a <strong>Dodoma</strong>. Burundi eligió <strong>Gitega</strong> en 2019. La idea suele ser la misma: llevar el gobierno al centro del territorio y repartir un poco el crecimiento.'),
('h','La más nueva habla español'),('p','En enero de 2026, un decreto trasladó la capital de Guinea Ecuatorial. Dejó de ser Malabo, que está en una isla, y pasó a ser <strong>Ciudad de la Paz</strong>, levantada en plena selva del continente. Muchos mapas y libros todavía muestran la anterior. Es el único país africano donde el español es lengua oficial.'),
('h','Dos capitales frente a frente'),('p','<strong>Brazzaville</strong> y <strong>Kinsasa</strong> se ven la una a la otra. Las separa el río Congo, y cada una gobierna un país distinto con un nombre casi igual: República del Congo y República Democrática del Congo.'),
('h','Juego de equipos'),('p','Uno dice la capital y el otro señala el país en un mapa mudo. Tres segundos por turno. Quien acierte <strong>Uagadugú</strong> gana doble, y quien la deletree bien, triple. Es de Burkina Faso.')],
rel='El faraón y las pirámides tienen tablero propio en la sopa de letras del antiguo Egipto. Para dar la vuelta al planeta faltan la sopa de letras de Europa y sus capitales, la sopa de letras de Asia y sus capitales y la sopa de letras de América del Sur.',
fr='Sigue la ruta, con parada en ríos y desiertos:',tests=['paises-de-africa','rios-de-africa','desiertos-del-mundo','capitales-del-mundo'],
faq=[('¿Cuántos países tiene África?','Cincuenta y cuatro reconocidos por la ONU. Es el continente que más tiene.'),('¿Cuál es la capital de Sudáfrica?','Hay tres. Pretoria es la sede del gobierno, Ciudad del Cabo la del parlamento y Bloemfontein la de la justicia.'),('¿Por qué el tablero dice Cairo y no El Cairo?','Porque el artículo lo quitamos para que la palabra fuera más difícil de confundir. En español, el nombre completo de la ciudad lo lleva.')])

S['huerta']=dict(titulo='Sopa de letras de verduras: las de la huerta',slug='sopa-de-letras-de-verduras-las-de-la-huerta',cat=24,fecha='2027-01-16 06:47:00',
seo=('Sopa de letras de verduras de la huerta para jugar','Sopa de letras de verduras gratis: alcachofa, chayote, berenjena y más, con lo que conviene saber de cada una y tres niveles.','sopa de letras de verduras, sopa de letras de frutas y verduras'),
exc='Dieciséis verduras recién cortadas, sus otros nombres y la papa que custodiaban los soldados.',
json=J('las verduras de la huerta','tomate, papa, lechuga, cebolla, zanahoria, pepino, maíz, apio, espinaca, nabo','alcachofa, berenjena, calabacín, espárrago, coliflor, brócoli, remolacha, rábano, chícharo, pimiento, repollo, acelga, camote, puerro, chayote, hinojo','abono, riego, semillero, azadón, regadera, surco, maceta, plantín, cosechar, espantapájaros, rotación, milpa, hortaliza, berro, endibia, nopal, arveja, betabel, escarola, jícama'),
intro=['Botas con barro, sol temprano y una canasta vacía. La <strong>sopa de letras de verduras</strong> de hoy no sale del supermercado: hay que ir a buscarla entre los surcos.','Las del fácil ya están en tu refrigerador, quizá olvidadas en el cajón de abajo. En el medio hay dieciséis que merecen otra oportunidad. El difícil es del que siembra, con herramientas y todo.'],
h2='Lo que hay en la canasta',lead='Con consejo de cocina incluido, cuando lo merece.',
defs=D('''Alcachofa: te comes una flor antes de que se abra. Si la dejas en la planta, sale morada y enorme.
Berenjena: absorbe aceite como una esponja. Al horno se porta mejor.
Calabacín: también zapallito o zucchini. Si te descuidas una semana, crece hasta parecer un bate.
Espárrago: un brote que asoma de la tierra y al que no se le da tiempo de ser planta.
Coliflor: blanca porque las hojas la tapan del sol.
Brócoli: el arbolito. Los niños lo aceptan mejor si alguien hace de dinosaurio.
Remolacha: tiñe las manos, la tabla y la camisa. En México es betabel.
Rábano: de semilla a ensalada en menos de un mes.
Chícharo: guisante en España, arveja en el sur. Recién sacado de la vaina es dulce.
Pimiento: el verde y el rojo suelen ser el mismo, con unas semanas de diferencia.
Repollo: col, para otros. Resiste el frío y casi cualquier guiso.
Acelga: se aprovechan la hoja y la penca, pero no se cocinan al mismo tiempo.
Camote: batata o boniato. No es pariente cercano de la papa, por más que se parezcan.
Puerro: la cebolla con buenos modales.
Chayote: su nombre viene del náhuatl. Se come hasta la semilla.
Hinojo: huele a anís y cruje como el apio.'''),
cuerpo=[('h','La papa que había que robar'),('p','Nació en los Andes, donde todavía se cultivan miles de variedades, moradas, rojas y hasta azules. En Europa, al principio, casi nadie quería probarla. Se cuenta que en Francia el boticario Parmentier plantó un campo y le puso soldados durante el día, para que pareciera un tesoro. De noche retiraba la guardia, y los vecinos se llevaban las plantas a escondidas. Verdad o leyenda, la papa terminó en todas las mesas.'),
('h','Una planta, muchos disfraces'),('p','El <strong>brócoli</strong>, la <strong>coliflor</strong>, el <strong>repollo</strong>, la col rizada y las coles de Bruselas son la misma especie. Los agricultores fueron eligiendo, durante siglos, unas por las hojas y otras por las flores. Es como si un perro y otro perro muy distinto se encontraran en la ensalada.'),
('h','Las tres hermanas'),('p','En la <strong>milpa</strong> mesoamericana, el maíz sostiene al frijol, el frijol alimenta la tierra y la calabaza la cubre para que no se seque. Nadie lo dibujó en una computadora, y sigue funcionando.'),
('h','Empieza con una maceta'),('p','El rábano y la lechuga son los más agradecidos. Necesitan un recipiente con agujeros, tierra con <strong>abono</strong> y unas horas de sol. El <strong>espantapájaros</strong>, en un balcón, es opcional.')],
rel='Para la mitad dulce de la canasta juega la sopa de letras de frutas y verduras. Los que ayudan a la planta, y los que se la comen, están en la sopa de letras de los insectos del jardín. Y cuando llegue la hora del plato, abre la sopa de letras de alimentos saludables.',
fr='Debajo de la tierra también hay preguntas:',tests=['preguntas-de-biologia-sobre-las-plantas','preguntas-de-quimica-sobre-el-agua','preguntas-de-biologia-sobre-los-hongos','preguntas-de-biologia'],
faq=[('¿Verdura y hortaliza son lo mismo?','En la vida diaria se usan igual. En sentido estricto, hortaliza es todo lo que se cultiva en la huerta, y verdura, la parte verde.'),('¿Las zanahorias siempre fueron naranjas?','No. Las primeras que se cultivaron eran moradas y amarillas. La naranja se popularizó en Europa hacia el siglo XVII.'),('¿Qué se puede sembrar sin jardín?','Lechuga, rábano, acelga, cilantro y albahaca crecen bien en maceta, siempre que reciban luz.')])
