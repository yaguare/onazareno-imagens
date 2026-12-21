def L(s): return [x.strip() for x in s.split(',')]
def J(t,f,m,d,a=10,b=14,c=16): return {"tema":t,"niveles":{"facil":{"lado":a,"palabras":L(f)},"medio":{"lado":b,"palabras":L(m)},"dificil":{"lado":c,"palabras":L(d)}}}
def D(s): return [tuple(x.strip().split(': ',1)) for x in s.strip().split('\n')]
S={}
S['adjetivos']=dict(titulo='Sopa de letras en inglés: los adjetivos',slug='sopa-de-letras-en-ingles-los-adjetivos',cat=23,fecha='2027-01-12 10:16:00',
seo=('Sopa de letras de adjetivos en inglés para jugar gratis','Sopa de letras de adjetivos en inglés gratis: beautiful, expensive, crowded y más, con traducción, falsos amigos y tres niveles.','sopa de letras en ingles adjetivos, sopa de letras adjetivos en inglés, sopa de letras en ingles'),
exc='Beautiful, cheap, crowded: dieciséis adjetivos en inglés, dónde se ponen y cuáles te van a engañar.',
json=J('los adjetivos en inglés','happy, small, good, nice, tall, funny, clean, cold, pretty, young','beautiful, expensive, cheap, heavy, careful, hungry, tired, dangerous, friendly, strong, boring, crowded, easy, quiet, wrong, dirty','actual, sensible, embarrassed, lazy, handsome, stubborn, reliable, brave, awesome, gorgeous, thirsty, annoying, challenging, delicious, old-fashioned, comfortable, weird, broken, worried, curious'),
intro=['Con «good» y «nice» se sobrevive bastante tiempo. Pero un día quieres decir que la película fue un aburrimiento y que el vecino es terco, y ahí se acaba el vocabulario. Para ese día es esta <strong>sopa de letras de adjetivos en inglés</strong>.','El nivel fácil ya lo sabes, aunque creas que no. El medio sirve para quejarse con precisión. El difícil esconde tres falsos amigos que han avergonzado a media humanidad.'],
h2='Traducción y un ejemplo de cada uno',lead='Los ejemplos son de la vida real: compras, trabajo y suegros.',
defs=D('''Beautiful: hermoso. «A beautiful day», un día precioso.
Expensive: caro. La palabra que hay que saber antes de entrar a una tienda.
Cheap: barato. Dicho de una persona, tacaño.
Heavy: pesado. «The box is heavy», y nadie se ofrece.
Careful: cuidadoso. «Be careful!» es «¡ten cuidado!».
Hungry: con hambre. Ojo: «I am hungry», no «I have hungry».
Tired: cansado. Se dice «táierd».
Dangerous: peligroso. Es el que aparece en los carteles amarillos.
Friendly: amable. Termina en «-ly», pero no es un adverbio.
Strong: fuerte, sea una persona, un olor o un café.
Boring: aburrido, de lo que aburre. Si el que se aburre eres tú, es «bored».
Crowded: lleno de gente, como el autobús de las siete.
Easy: fácil. La «s» suena como zumbido.
Quiet: callado. No lo confundas con «quite», que es «bastante».
Wrong: equivocado. La «w» no se pronuncia.
Dirty: sucio, como quedan las botas después de llover.'''),
cuerpo=[('h','Primero el color y después el auto'),('p','El adjetivo va delante: «a red car», no «a car red». Y nunca lleva plural. Se dice «two red cars», con una sola «s», la del sustantivo. Una vez que te acostumbras, es más sencillo que en español, porque tampoco cambia entre masculino y femenino.'),
('h','Los tres que engañan'),('p','<strong>Actual</strong> no es actual, sino real o verdadero. Para lo de ahora se usa «current». <strong>Sensible</strong> quiere decir sensato, y el que llora con los comerciales es «sensitive». Y <strong>embarrassed</strong> significa avergonzado. Si la persona espera un bebé, la palabra es «pregnant». Mejor aprender esa diferencia aquí que en una cena.'),
('h','Bored y boring'),('p','La pareja da muchos problemas. La que termina en «-ed» cuenta cómo te sientes: «I am bored». La que termina en «-ing» describe lo que lo provoca: «The meeting is boring». Si dices «I am boring», acabas de llamarte aburrido a ti mismo. Pasa igual con «tired» y «tiring», y con <strong>worried</strong> y «worrying».'),
('h','Describe la habitación'),('p','Mira a tu alrededor y ponle un adjetivo a diez cosas, en voz alta: «a dirty cup», «a heavy door». Cuando se te acaben, busca otro en el tablero y sigue.')],
rel='Los sustantivos para practicar están en la sopa de letras de útiles escolares en inglés y en la sopa de letras de animales en inglés. Si quieres describir a tus parientes, para bien o para mal, junta esta con la sopa de letras de la familia en inglés.',
fr='Descanso del inglés. Estas van en español:',tests=['estados-de-estados-unidos','preguntas-de-matematicas-sobre-la-logica','preguntas-de-biologia-sobre-los-animales','preguntas-de-fisica-sobre-las-unidades-de-medida'],
faq=[('¿En qué orden van dos adjetivos juntos?','Primero la opinión, luego el tamaño, la edad y el color: «a beautiful old house», «a small red car». Un angloparlante lo hace sin pensar y no sabe explicarlo.'),('¿Cómo se dice «más grande» y «más caro»?','Con los cortos se agrega «-er»: «bigger», «cheaper». Con los largos se usa «more»: «more expensive». Dos irregulares muy usados son «better», mejor, y «worse», peor.'),('¿Beautiful, pretty o handsome?','«Pretty» es bonito, y «beautiful», algo más fuerte. «Handsome» se usa sobre todo para hombres guapos.')])

S['invierno']=dict(titulo='Sopa de letras de invierno: la nieve y el frío',slug='sopa-de-letras-de-invierno-la-nieve-y-el-frio',cat=26,fecha='2027-01-12 13:43:00',
seo=('Sopa de letras de invierno para jugar gratis online','Sopa de letras de invierno gratis: escarcha, ventisca, iglú, solsticio y más, con curiosidades sobre la nieve y el frío y tres niveles.','sopa de letras de invierno, sopa de letras invierno'),
exc='Por qué un iglú abriga, cómo es un copo y otras curiosidades de la nieve, en dieciséis palabras de invierno.',
json=J('la nieve y el frío','nieve, frío, hielo, gorro, bufanda, guantes, abrigo, trineo, sopa, copo','chimenea, calefacción, muñeco de nieve, escarcha, granizo, esquí, patinaje, ventisca, botas, avalancha, termómetro, iglú, solsticio, pingüino, cobija, estufa','Antártida, Groenlandia, hibernación, congelado, aurora boreal, glaciar, témpano, carámbano, pasamontañas, snowboard, raquetas, orejeras, oso polar, pala, anticongelante, nevada, edredón, resbaladizo, diciembre, permafrost'),
intro=['El que creció con palmeras no olvida su primera nevada: treinta segundos de magia y después los calcetines mojados. Esta <strong>sopa de letras de invierno</strong> se juega adentro, con algo caliente al alcance de la mano.','En el nivel fácil está lo que cuelga del perchero. El medio ya pide quitar nieve de la entrada. El difícil viaja a los polos, y no hay calefacción que alcance.'],
h2='Un poco de frío en cada palabra',lead='Se puede leer con guantes.',
defs=D('''Chimenea: calienta la sala y un poco también la calle.
Calefacción: el motivo de discusión de toda pareja entre noviembre y marzo.
Muñeco de nieve: tres bolas, una zanahoria y la bufanda que nadie encuentra después.
Escarcha: el rocío que se congeló durante la noche.
Granizo: también cae en verano, porque nace en las nubes de tormenta.
Esquí: la palabra viene del noruego y nombraba un trozo de madera partida.
Patinaje: se empieza agarrado de la baranda y se termina igual.
Ventisca: nieve con viento. No se ve ni la propia mano.
Botas: hay que ponérselas antes que los guantes. Siempre se aprende tarde.
Avalancha: la nieve que baja toda junta. En otros sitios, alud.
Termómetro: el que decide si hay clases.
Iglú: palabra inuit que significa casa, sea del material que sea.
Solsticio: la noche más larga del año. A partir de ahí, los días crecen.
Pingüino: vive en el hemisferio sur. Nunca se ha cruzado con un oso polar.
Cobija: manta, frazada o frisa, según quién te arrope.
Estufa: en México sirve para cocinar, y en Argentina, para calentar el cuarto.'''),
cuerpo=[('h','El hombre que fotografiaba copos'),('p','Wilson Bentley era un granjero de Vermont. En 1885 logró retratar un <strong>copo</strong> con un microscopio y una cámara, y ya no paró: reunió más de cinco mil imágenes. Todas tienen seis lados o seis puntas, por la forma en que se acomoda el agua al congelarse. Él decía que no había visto dos iguales.'),
('h','Una casa fría que abriga'),('p','La nieve compactada está llena de aire quieto, y el aire quieto aísla. Dentro de un <strong>iglú</strong>, con dos o tres personas y una lamparita, puede hacer cero grados mientras afuera hay treinta bajo cero. No es una playa, pero la diferencia se agradece.'),
('h','El récord nadie lo quiere'),('p','La temperatura más baja medida en una estación fue de 89,2 grados bajo cero. Ocurrió en Vostok, en la <strong>Antártida</strong>, el 21 de julio de 1983. Julio, sí: allá es pleno invierno. Por eso en Argentina y Chile se esquía en agosto y la Navidad se pasa en camiseta.'),
('h','Por qué se echa sal en la calle'),('p','El agua salada necesita más frío para congelarse. Al esparcir sal, el hielo de la acera se derrite aunque el termómetro marque unos grados bajo cero. Con un frío muy fuerte deja de funcionar, y entonces solo queda la <strong>pala</strong>.')],
rel='Si estás leyendo esto con frío y quieres pensar en otra cosa, ve a la sopa de letras de un día de playa. La fiesta grande de la temporada está en la sopa de letras de Navidad. Y para saber qué viene cuando se derrite todo, la sopa de letras de primavera.',
fr='Quédate un rato más junto a la estufa:',tests=['glaciares-del-mundo','preguntas-de-fisica-sobre-el-calor','preguntas-de-quimica-sobre-el-agua','montanas-de-europa','preguntas-de-matematicas-sobre-el-calendario'],
faq=[('¿Cuándo empieza el invierno?','Alrededor del 21 de diciembre en el norte del planeta, y del 21 de junio en el sur.'),('¿Por qué hace frío en invierno si la Tierra está más cerca del Sol?','Porque lo que cuenta es la inclinación del planeta. En enero estamos algo más cerca, pero los rayos llegan muy inclinados al norte y los días son cortos.'),('¿La nieve es blanca?','En realidad es transparente. Sus cristales reflejan la luz en todas direcciones, y la mezcla de todos los colores se ve blanca.')])

S['rapaces']=dict(titulo='Sopa de letras de aves: las rapaces',slug='sopa-de-letras-de-aves-las-rapaces',cat=21,fecha='2027-01-12 17:18:00',
seo=('Sopa de letras de aves rapaces para jugar gratis','Sopa de letras de aves rapaces gratis: gavilán, harpía, cernícalo, zopilote y más, con un dato de cada una y tres niveles.','sopa de letras de aves, sopa de letras aves, sopa de letras de aves rapaces'),
exc='Una patea serpientes, otra se alimenta de huesos y otra vuela sin hacer ruido: las rapaces en dieciséis palabras.',
json=J('las aves rapaces','águila, halcón, búho, lechuza, cóndor, buitre, garras, pico, alas, presa','gavilán, milano, harpía, autillo, mochuelo, cernícalo, aguilucho, zopilote, águila real, águila calva, nido, carroña, cetrería, planear, plumaje, secretario','quebrantahuesos, águila pescadora, halcón peregrino, búho nival, caracara, aguililla, ratonero, alimoche, azor, esmerejón, tecolote, alcotán, egagrópila, polluelo, visión nocturna, caperuza, rapaz, acantilado, migración, depredador'),
intro=['Si fueras ratón, esta página te daría pesadillas. La <strong>sopa de letras de aves rapaces</strong> reúne a las cazadoras del cielo y a las que llegan después, cuando la comida ya no corre.','El nivel fácil lo resuelve cualquiera que haya mirado una bandera. El medio separa al que sabe de pájaros del que solo dice «un halcón» a todo. El difícil es para gente con prismáticos.'],
h2='Dieciséis cazadoras y sus costumbres',lead='Para mirar hacia arriba con más interés.',
defs=D('''Gavilán: pequeño y rapidísimo entre los árboles. Es el terror del comedero de tu jardín.
Milano: se reconoce por la cola en forma de horquilla.
Harpía: el ave nacional de Panamá. Sus garras se comparan con las de un oso.
Autillo: un búho del tamaño de una mano que canta una sola nota, toda la noche.
Mochuelo: chiquito, de ojos amarillos y cara de estar enojado.
Cernícalo: se queda quieto en el aire, batiendo las alas, mientras mira el suelo.
Aguilucho: vuela bajo sobre los campos. También se llama así a la cría del águila.
Zopilote: jote, zamuro, gallinazo o chulo, según el país. Limpia lo que nadie quiere tocar.
Águila real: la del escudo de México, la que está sobre el nopal.
Águila calva: tiene plumas en la cabeza, y son blancas.
Nido: las águilas usan el mismo muchos años y le agregan ramas. Algunos pesan más que un auto.
Carroña: el menú de buitres y cóndores.
Cetrería: el arte de cazar con aves entrenadas. La Unesco lo tiene en su lista.
Planear: avanzar sin aletear, montado en el aire caliente que sube.
Plumaje: el de los búhos tiene bordes suaves, que apagan el sonido.
Secretario: ave africana de patas larguísimas que mata serpientes a pisotones.'''),
cuerpo=[('h','Más rápido que un auto de carreras'),('p','El <strong>halcón peregrino</strong> es el animal más veloz que se conoce. Cuando se lanza en picada pasa de los trescientos kilómetros por hora. Otra sorpresa: los halcones no son parientes cercanos de las águilas. Los estudios genéticos los ponen más cerca de los loros.'),
('h','El que come lo que sobra de lo que sobra'),('p','Al <strong>quebrantahuesos</strong> no le interesa la carne. Vive casi solo de huesos. Los pequeños se los traga enteros, y los grandes los deja caer desde lo alto contra las rocas, hasta que se parten. Su estómago es tan ácido que los deshace en un día.'),
('h','El grito que oyes en las películas no es suyo'),('p','El <strong>águila calva</strong> es el ave nacional de Estados Unidos por ley desde diciembre de 2024. Todos creíamos que ya lo era. Su voz real es un gorjeo agudo, bastante tímido. En el cine suelen cambiarla por la de un ratonero de cola roja, que impone más.'),
('h','Oídos a distinta altura'),('p','La <strong>lechuza</strong> tiene un oído un poco más arriba que el otro. El sonido le llega con una diferencia mínima, y con eso ubica a un ratón en la oscuridad total. Para probarlo, cierra los ojos y pide a alguien que chasquee los dedos. ¿Arriba o abajo? Verás que a ti te cuesta.')],
rel='Los pájaros de todos los días, con sus cantos, están en la sopa de letras de aves. Lo que las rapaces querrían para la cena corre por la sopa de letras de mamíferos. Y unos primos lejanos, ya extinguidos, por la sopa de letras de dinosaurios.',
fr='Sigue volando alto con estos tests:',tests=['preguntas-de-biologia-sobre-los-animales','cordillera-de-los-andes','preguntas-de-biologia-sobre-la-evolucion','banderas-del-mundo'],
faq=[('¿Qué es un ave rapaz?','La que caza o come carne y tiene pico curvo y garras fuertes. Las hay de día, como las águilas, y de noche, como los búhos.'),('¿Qué diferencia hay entre un búho y una lechuza?','El búho suele tener dos penachos que parecen orejas y ojos amarillos o anaranjados. La lechuza no los tiene: su cara parece un corazón blanco, con dos ojos oscuros.'),('¿Cuál es la rapaz más grande?','El cóndor de los Andes, con más de tres metros de punta a punta de las alas. Casi no aletea: aprovecha las corrientes de aire.')])

S['cine']=dict(titulo='Sopa de letras de arte: el cine',slug='sopa-de-letras-de-arte-el-cine',cat=33,fecha='2027-01-13 06:36:00',
seo=('Sopa de letras de cine y películas para jugar gratis','Sopa de letras de cine gratis: claqueta, rodaje, doblaje, tráiler y más, con historias de Hollywood y del cine en español y tres niveles.','sopa de letras peliculas, sopa de letras de peliculas, sopa de letras de cine, sopa de letras de arte'),
exc='Para qué sirve la claqueta, por qué comemos palomitas y otras catorce historias del cine.',
json=J('el cine','película, cámara, actor, escena, guion, pantalla, butaca, estreno, Óscar, palomitas','Hollywood, claqueta, director, rodaje, montaje, banda sonora, subtítulos, doblaje, efectos, tráiler, reparto, productor, comedia, suspenso, alfombra roja, cortometraje','cine mudo, Cantinflas, Chaplin, Hitchcock, Cuarón, Del Toro, Iñárritu, Almodóvar, documental, animación, largometraje, proyector, taquilla, festival, fotograma, primer plano, travelling, cinematógrafo, ciencia ficción, secuela'),
intro=['Silencio, se rueda. Y tú, baja el brillo del teléfono, que molesta al de atrás. Esta <strong>sopa de letras de cine</strong> empieza en la butaca y termina en la sala de montaje, donde se decide de verdad la película.','En el nivel fácil está lo que se ve desde el asiento. El medio son los nombres que pasan al final, cuando ya te estás poniendo el abrigo. El difícil es para los que se quedan a leerlos.'],
h2='Glosario para salir hablando como un experto',lead='Dieciséis términos y ninguna reseña.',
defs=D('''Hollywood: un barrio de Los Ángeles. El cartel de 1923 decía «Hollywoodland» y anunciaba terrenos.
Claqueta: el golpe sirve para juntar después la imagen con el sonido.
Director: decide dónde va la cámara. También recibe la culpa.
Rodaje: muchas horas de espera y unos minutos de acción.
Montaje: elegir, cortar y pegar. Una mala escena puede salvarse ahí, y al revés.
Banda sonora: quítasela a una de miedo y se vuelve cómica.
Subtítulos: dos líneas y poco tiempo para leerlas.
Doblaje: el actor extranjero que en tu cabeza siempre tuvo esa voz.
Efectos: antes maquetas y humo, ahora computadoras. Y todavía mucho humo.
Tráiler: dos minutos con lo mejor, y a veces con el final.
Reparto: la lista de quienes actúan. También se dice elenco.
Productor: el que consigue el dinero y después pregunta en qué se fue.
Comedia: hacer reír es más difícil que hacer llorar, dicen los que hacen las dos.
Suspenso: el público sabe que hay algo debajo de la mesa, y los personajes no.
Alfombra roja: unos metros de tela y cuatro horas de comentarios sobre vestidos.
Cortometraje: una historia de pocos minutos. Casi todos los grandes empezaron por ahí.'''),
cuerpo=[('h','Un franco la entrada'),('p','El 28 de diciembre de 1895, los hermanos Lumière proyectaron diez películas en el sótano de un café de París. Duraban menos de un minuto cada una, y la primera mostraba a obreras y obreros saliendo de una fábrica. Se cuenta que hubo treinta y tres personas que pagaron. De ese <strong>cinematógrafo</strong> sacamos la palabra cine.'),
('h','Tres amigos y una estatuilla'),('p','Alfonso <strong>Cuarón</strong> fue en 2014 el primer latinoamericano en ganar el Óscar a la mejor dirección, por Gravity. Alejandro González <strong>Iñárritu</strong> se llevó los dos siguientes, y Guillermo <strong>del Toro</strong>, el de 2018. Los tres son mexicanos y se conocen desde jóvenes. Cinco premios en seis años, contando otro de Cuarón en 2019.'),
('h','Un cómico en el diccionario'),('p','Mario Moreno, <strong>Cantinflas</strong>, hablaba muchísimo sin decir nada, y a propósito. La Real Academia recogió el verbo «cantinflear», que es exactamente eso. Desde entonces hay una palabra perfecta para ciertos discursos.'),
('h','Las palomitas eran baratas'),('p','Al principio, los cines elegantes no las querían: ensuciaban la alfombra y hacían ruido. Con la crisis de los años treinta, los vendedores se ponían en la puerta. Los dueños vieron que ahí estaba el negocio y las metieron adentro. Hoy a veces cuestan más que la entrada.')],
rel='Antes de las cámaras ya había telón y apuntador: mira la sopa de letras de teatro. Para una noche de sustos, la sopa de letras de Halloween. Los que prefieren mandar ellos mismos sobre el protagonista tienen la sopa de letras de videojuegos.',
fr='Escena después de los créditos:',tests=['preguntas-de-fisica-sobre-la-luz-y-el-sonido','estados-de-mexico','preguntas-de-historia-universal','preguntas-de-quimica-sobre-la-vida-cotidiana'],
faq=[('¿Por qué la estatuilla se llama Óscar?','La historia más repetida es que Margaret Herrick, bibliotecaria de la Academia, dijo que se parecía a su tío Oscar. No está probada, pero nadie ha contado una mejor.'),('¿Cuánto debe durar un largometraje?','Para la Academia de Hollywood, más de cuarenta minutos. Por debajo es un cortometraje.'),('¿Cuántas imágenes por segundo tiene una película?','Lo habitual son veinticuatro. El ojo las une y ve movimiento.')])

S['asia']=dict(titulo='Sopa de letras de países: Asia y sus capitales',slug='sopa-de-letras-de-paises-asia-y-sus-capitales',cat=27,fecha='2027-01-13 10:04:00',
seo=('Sopa de letras de países de Asia y sus capitales','Sopa de letras de países de Asia y sus capitales gratis: Bangkok, Katmandú, Mongolia, Yakarta y más, con un dato de cada uno y tres niveles.','sopa de letras de paises, sopa de letras de paises del mundo, sopa de letras de paises de asia'),
exc='Una capital con un nombre de 168 letras, otra que cambió dos veces en tres años: Asia en dieciséis palabras.',
json=J('Asia y sus capitales','Japón, China, India, Nepal, Corea, Tokio, Pekín, Seúl, Vietnam, Tailandia','Bangkok, Hanói, Yakarta, Manila, Katmandú, Nueva Delhi, Filipinas, Indonesia, Malasia, Mongolia, Singapur, Pakistán, Islamabad, Bagdad, Teherán, Ankara','Astana, Ulán Bator, Taskent, Kuala Lumpur, Riad, Doha, Abu Dabi, Timbu, Bután, Naipyidó, Camboya, Nom Pen, Vientián, Kazajistán, Uzbekistán, Bangladés, Daca, Damasco, Ereván, Sri Lanka'),
intro=['Más de la mitad de la gente del planeta vive en este continente. Aun así, casi todos nos atascamos después de la quinta capital. Esta <strong>sopa de letras de Asia y sus capitales</strong> ayuda a pasar de ahí.','El nivel fácil sale en las noticias a diario. En el medio hay parejas de país y ciudad, mezcladas a propósito. En el difícil están las que nadie acierta en los concursos.'],
h2='Países y ciudades, uno por uno',lead='Con la pareja que le corresponde y algo para recordarla.',
defs=D('''Bangkok: capital de Tailandia. Los tailandeses la llaman Krung Thep.
Hanói: la de Vietnam. Quiere decir algo como «dentro del río».
Yakarta: la de Indonesia, y según la ONU, la ciudad más poblada del mundo.
Manila: la de Filipinas. De ahí tomó el nombre el sobre de papel marrón.
Katmandú: la de Nepal, a unos 1.400 metros. Es la puerta de entrada al Himalaya.
Nueva Delhi: la de India, un distrito planificado dentro de la enorme Delhi.
Filipinas: más de siete mil islas. En su idioma quedan palabras como «mesa» y «kutsara».
Indonesia: unas diecisiete mil islas repartidas entre dos océanos.
Malasia: partida en dos por el mar. Su capital está en el nivel difícil.
Mongolia: una superficie gigante con poquísima gente. Hay más caballos que personas.
Singapur: país, isla y ciudad al mismo tiempo.
Pakistán: antes de 1967 tuvo otras capitales, como Karachi.
Islamabad: la actual de Pakistán, construida desde cero en los años sesenta.
Bagdad: la de Irak, a orillas del Tigris.
Teherán: la de Irán, al pie de unas montañas con nieve.
Ankara: la de Turquía. Mucha gente apuesta por Estambul y pierde.'''),
cuerpo=[('h','Un nombre que no cabe en el sobre'),('p','El nombre ceremonial de <strong>Bangkok</strong> tiene 168 letras en su versión en alfabeto latino, y está en el libro de los récords como el topónimo más largo. Habla de ángeles, joyas y palacios. En las escuelas se aprende cantando. En los taxis se dice Krung Thep y listo.'),
('h','Indonesia se muda, pero despacio'),('p','<strong>Yakarta</strong> se hunde un poco cada año, y el gobierno construye otra ciudad, Nusantara, en la isla de Borneo. La meta anunciada es que funcione como capital política en 2028. Mientras el presidente no firme el decreto del traslado, la capital sigue siendo Yakarta. Así lo confirmó en 2026 el Tribunal Constitucional.'),
('h','La ciudad que cambió de cartel'),('p','La capital de <strong>Kazajistán</strong> se llamaba <strong>Astana</strong>. En 2019 le pusieron Nur-Sultán, por el presidente que dejaba el cargo. En 2022 volvió a ser Astana, que significa justamente «capital». Las imprentas de mapas, encantadas.'),
('h','El dúo de capitales'),('p','Juego para dos: uno dice un país del tablero y el otro tiene cinco segundos para la capital. Si acierta, cambian los papeles. Mongolia y <strong>Bután</strong> suelen decidir la partida. Las respuestas son <strong>Ulán Bator</strong> y <strong>Timbu</strong>.')],
rel='Al oeste, los apellidos cambian y las distancias se achican: sigue con la sopa de letras de Europa y sus capitales. Más cerca de casa tienes la sopa de letras de América del Sur. Para dar la vuelta completa, la sopa de letras de países.',
fr='Ahora sin pistas en el tablero:',tests=['paises-de-asia','capitales-del-mundo','montanas-de-asia','rios-de-asia','ciudades-mas-pobladas-del-mundo'],
faq=[('¿Cuántos países hay en Asia?','La ONU cuenta cuarenta y ocho estados, o algunos menos si Chipre, Georgia, Armenia y otros se ponen en Europa. No hay una lista única.'),('¿Turquía está en Asia o en Europa?','En las dos. La mayor parte del territorio, con Ankara, queda en Asia. Una porción pequeña, con media Estambul, está en Europa.'),('¿Pekín o Beijing?','Es la misma ciudad. Pekín es el nombre tradicional en español, y Beijing, la forma oficial china en letras latinas.')])

S['saludables']=dict(titulo='Sopa de letras de alimentos: los saludables',slug='sopa-de-letras-de-alimentos-los-saludables',cat=24,fecha='2027-01-13 13:32:00',
seo=('Sopa de letras de alimentos saludables para jugar gratis','Sopa de letras de alimentos saludables gratis: lentejas, brócoli, quinua, aguacate y más, con una curiosidad de cada uno y tres niveles.','sopa de letras de alimentos, sopa de letras alimentos saludables, sopa de letras alimentos saludables verduras hortalizas y frutas'),
exc='Una zanahoria espía, un tomate en los tribunales y dieciséis alimentos con su curiosidad.',
json=J('los alimentos saludables','fruta, verdura, agua, pescado, huevo, avena, manzana, nuez, yogur, frijol','lentejas, garbanzos, espinaca, brócoli, zanahoria, aguacate, quinua, almendras, semillas, integral, aceite de oliva, ensalada, tomate, calabaza, arándanos, legumbres','proteína, vitaminas, fibra, minerales, calcio, hierro, antioxidantes, remolacha, berenjena, espárragos, pimiento, alcachofa, champiñones, pistacho, chía, linaza, amaranto, salmón, coliflor, hidratación'),
intro=['Aquí nadie te va a quitar el postre. Esta <strong>sopa de letras de alimentos saludables</strong> va del mercado, no de la báscula: cosas ricas que crecen en la tierra, y las historias que traen pegadas.','En el nivel fácil está la lista de la compra de cualquier semana. El medio se cocina a fuego lento. El difícil mezcla ingredientes con las palabras que aparecen en letra pequeña en los paquetes.'],
h2='Curiosidades del mercado',lead='Una por cada producto.',
defs=D('''Lentejas: no hace falta remojarlas. Son tan antiguas que ya salen en la Biblia, en un guiso muy caro.
Garbanzos: molidos con limón y sésamo se convierten en hummus.
Espinaca: llena la olla cruda y cabe en una cuchara ya cocida.
Brócoli: lo que comes son flores que todavía no se abrieron.
Zanahoria: es la raíz de la planta. Las hojas también se comen, por ejemplo en un pesto.
Aguacate: una fruta, aunque lleve sal. En el sur se llama palta.
Quinua: parece cereal y es pariente de la espinaca. Viene de los Andes.
Almendras: la semilla de un fruto parecido al durazno.
Semillas: de girasol, de calabaza, de sésamo. Tostadas crujen mejor.
Integral: que conserva todas las partes del grano, también la cáscara.
Aceite de oliva: jugo de aceituna, ni más ni menos.
Ensalada: el nombre viene de la sal con que se aliñaba.
Tomate: fruta para la botánica y verdura para el resto del mundo.
Calabaza: zapallo, auyama o ayote, según dónde la compres.
Arándanos: azules por fuera y manchan de violeta. Ojo con la camisa.
Legumbres: las que crecen en vaina. El cacahuete, por sorpresa, es una de ellas.'''),
cuerpo=[('h','El tomate fue a juicio'),('p','En 1893, la Corte Suprema de Estados Unidos tuvo que decidir si era fruta o verdura. Las verduras importadas pagaban impuesto, y las frutas, no. Los jueces reconocieron lo que dice la botánica, pero fallaron por la cocina: se sirve con la cena y no de postre. Verdura, entonces, y a pagar.'),
('h','Ver en la oscuridad'),('p','Que la <strong>zanahoria</strong> da vista de gato es un cuento de guerra. En los años cuarenta, los británicos dijeron que sus pilotos acertaban de noche porque comían muchas. En realidad tenían radar en los aviones y no querían contarlo. Tiene vitamina A, que los ojos necesitan, pero no hace milagros.'),
('h','La pareja que mejor se lleva'),('p','Frijoles con maíz o con arroz: se comen juntos en medio continente. Las abuelas no hablaban de aminoácidos, pero acertaron. A cada uno le falta algo de <strong>proteína</strong> que el otro tiene. Se completan en el mismo plato.'),
('h','Reto para la verdulería'),('p','Lleva a los niños al mercado con tres palabras del tablero y que las encuentren en los puestos. El que descubra una <strong>alcachofa</strong> sin preguntar gana. Es una flor, por cierto, y también se come antes de que abra.')],
rel='Más colores para la canasta hay en la sopa de letras de frutas y verduras. Las que necesitan calor y mucho sol, en la sopa de letras de frutas tropicales. Cuando toque encender el fuego, abre la sopa de letras de cocina.',
fr='De postre, unas preguntas:',tests=['preguntas-de-biologia-sobre-las-plantas','preguntas-de-quimica-sobre-la-vida-cotidiana','preguntas-de-anatomia-sobre-el-corazon','preguntas-de-biologia-sobre-el-cuerpo-humano'],
faq=[('¿Qué son las legumbres?','Las semillas que crecen dentro de una vaina: frijoles, lentejas, garbanzos, arvejas y soya, entre otras.'),('¿La papa es una verdura?','Es un tubérculo, un tallo que engorda bajo la tierra. En la cocina se agrupa muchas veces con el pan y el arroz, porque tiene almidón.'),('¿Las verduras congeladas valen menos que las frescas?','No. Se congelan poco después de la cosecha y conservan casi todo. Además, no se echan a perder en el fondo del cajón.')])

S['salud']=dict(titulo='Sopa de letras de profesiones: las de la salud',slug='sopa-de-letras-de-profesiones-las-de-la-salud',cat=29,fecha='2027-01-13 17:09:00',
seo=('Sopa de letras de profesiones de la salud, gratis','Sopa de letras de profesiones de la salud gratis: pediatra, paramédico, oculista, anestesista y más, con lo que hace cada uno y tres niveles.','sopa de letras de profesiones, sopa de letras de medicina, sopa de letras profesiones'),
exc='Quién hace qué en un hospital, y cómo una broma abrió la puerta a la primera médica de Estados Unidos.',
json=J('las profesiones de la salud','médico, dentista, enfermera, hospital, cirujano, doctora, partera, bata, venda, clínica','pediatra, cardiólogo, farmacéutico, psicóloga, paramédico, nutriólogo, oculista, radiólogo, veterinario, fisioterapeuta, anestesista, camillero, ginecóloga, laboratorio, estetoscopio, guardia','dermatóloga, neurólogo, traumatólogo, psiquiatra, oncóloga, geriatra, epidemióloga, podólogo, optometrista, logopeda, matrona, residente, quirófano, bisturí, diagnóstico, receta, ambulancia, Nightingale, Hipócrates, primeros auxilios'),
intro=['Tres de la mañana en un hospital. Alguien toma café de pie, alguien empuja una camilla y alguien explica lo mismo por quinta vez con la misma paciencia. Esta <strong>sopa de letras de profesiones de la salud</strong> es para ellos, y para quien está en la sala de espera.','El nivel fácil lo contesta un niño con un maletín de juguete. El medio reparte las especialidades. El difícil termina todo en «-ólogo» y pone a prueba a los de bata blanca.'],
h2='A quién hay que llamar',lead='Una pista para cada uno.',
defs=D('''Pediatra: atiende a pacientes que muerden el palito.
Cardiólogo: el del corazón. El de las penas de amor es otro.
Farmacéutico: el único capaz de leer cualquier letra.
Psicóloga: escucha, pregunta y vuelve a preguntar.
Paramédico: llega primero y sabe qué hacer mientras los demás gritan.
Nutriólogo: en otros países, nutricionista o dietista, aunque los títulos no siempre equivalen.
Oculista: pregunta si ves mejor con este o con este otro. Uno nunca está seguro.
Radiólogo: mira por dentro sin abrir.
Veterinario: sus pacientes no pueden contarle qué les duele.
Fisioterapeuta: el que te hace doler hoy para que mañana no te duela.
Anestesista: te pide que cuentes hacia atrás. Nadie llega muy lejos.
Camillero: conoce los pasillos y los ascensores mejor que el arquitecto.
Ginecóloga: la salud de las mujeres, a cualquier edad.
Laboratorio: allí terminan los tubitos con tu nombre.
Estetoscopio: colgado al cuello, el carné de identidad del oficio.
Guardia: veinticuatro horas, a veces más, y un sofá incómodo.'''),
cuerpo=[('h','La admitieron de broma'),('p','En 1847, Elizabeth Blackwell pidió entrar a una escuela de medicina del estado de Nueva York. Ya la habían rechazado muchas. Los profesores dejaron que votaran los alumnos, unos ciento cincuenta hombres, y ellos dijeron que sí creyendo que era un chiste. Se graduó en 1849, primera de su clase. Fue la primera médica titulada del país.'),
('h','La enfermera de los gráficos'),('p','A Florence <strong>Nightingale</strong> la recordamos con una lámpara en la mano. Su mejor arma fueron los números. En la guerra de Crimea demostró que morían más soldados por infecciones que por las heridas. Lo dibujó en un gráfico circular tan claro que hasta los ministros lo entendieron.'),
('h','Peluquero y cirujano, todo en uno'),('p','Durante siglos, el que cortaba el pelo hacía también sangrías y pequeñas operaciones. Al fin y al cabo, ya tenía las navajas. El poste de la barbería, con sus franjas, viene de ahí. Se suele explicar así: rojo por la sangre y blanco por las vendas. El azul se agregó más tarde.'),
('h','¿Quién soy?'),('p','Uno elige una profesión del tablero y los demás preguntan. Solo se contesta sí o no: ¿usas guantes?, ¿ves bebés?, ¿tus pacientes ladran? Con el <strong>podólogo</strong> y la <strong>logopeda</strong> suele haber sorpresas.')],
rel='Los demás trabajos, del panadero al astronauta, están en la sopa de letras de profesiones y oficios. Los que levantan el hospital, ladrillo a ladrillo, aparecen en la sopa de letras de la construcción. Y para entender de qué hablan los médicos, la sopa de letras del cuerpo humano.',
fr='Pase al consultorio, que sigue el examen:',tests=['preguntas-de-anatomia','preguntas-de-anatomia-sobre-el-corazon','preguntas-de-anatomia-sobre-los-huesos','preguntas-de-biologia-sobre-genetica'],
faq=[('¿Qué diferencia hay entre psicólogo y psiquiatra?','El psiquiatra estudió medicina y puede recetar. El psicólogo trabaja sobre todo con la conversación y otras terapias. Muchas veces colaboran.'),('¿Por qué hay una serpiente en el símbolo de la medicina?','Es la vara de Asclepio, el dios griego de la curación, con una sola serpiente. La que tiene dos y unas alas es la de Hermes, dios del comercio, y se usa por confusión.'),('¿Qué hace un logopeda?','Trata los problemas del habla, la voz y la deglución. En muchos países de América Latina se llama fonoaudiólogo o terapeuta del lenguaje.')])

S['marcas']=dict(titulo='Sopa de letras de autos: las marcas',slug='sopa-de-letras-de-autos-las-marcas',cat=34,fecha='2027-01-14 06:42:00',
seo=('Sopa de letras de marcas de autos para jugar gratis','Sopa de letras de marcas de autos gratis: Chevrolet, Subaru, Ferrari, Hyundai y más, con el origen de cada nombre y tres niveles.','sopa de letras de autos, sopa de letras de carros, sopa de letras de marcas de autos'),
exc='Una niña, un piloto suizo y unas estrellas: de dónde sale el nombre de dieciséis marcas de autos.',
json=J('las marcas de autos','Toyota, Ford, Honda, Nissan, Fiat, Audi, Mazda, Jeep, Tesla, Volvo','Chevrolet, Volkswagen, Hyundai, Mercedes, Renault, Peugeot, Citroen, Ferrari, Porsche, Subaru, Suzuki, Mitsubishi, Lamborghini, Cadillac, Dodge, Seat','Rolls Royce, Aston Martin, Maserati, Bugatti, Bentley, Jaguar, Land Rover, Alfa Romeo, Lexus, Infiniti, Acura, Chrysler, Buick, Lincoln, Pontiac, Skoda, Opel, Lancia, Lotus, McLaren'),
intro=['Hay niños que todavía no leen y ya distinguen todos los modelos del estacionamiento. Para ellos, cuando crezcan, y para quien los llevó de paseo es esta <strong>sopa de letras de marcas de autos</strong>, carros o coches, como les digas.','El nivel fácil pasa por tu calle cada mañana. El medio llega de cuatro continentes… bueno, de tres. En el difícil hay garajes con alarma y un par de marcas que ya solo existen en la memoria.'],
h2='De dónde viene cada nombre',lead='Casi siempre es un apellido. Lo divertido está en las excepciones.',
defs=D('''Chevrolet: por Louis Chevrolet, un piloto de carreras nacido en Suiza.
Volkswagen: «auto del pueblo», en alemán.
Hyundai: «modernidad», en coreano.
Mercedes: el nombre de una niña, la hija de un cliente muy insistente.
Renault: el apellido de tres hermanos franceses.
Peugeot: antes de los autos hacía sierras y molinillos de café. El león venía en las sierras.
Citroen: André Citroën fabricaba engranajes, y de sus dientes salen los dos ángulos del emblema.
Ferrari: Enzo Ferrari dirigió un equipo de carreras antes de vender un auto propio.
Porsche: el fundador, Ferdinand, también diseñó el Escarabajo.
Subaru: el nombre japonés de las Pléyades, un grupo de estrellas. Están en el logotipo.
Suzuki: empezó fabricando telares.
Mitsubishi: «tres diamantes», y eso es lo que se ve en la insignia.
Lamborghini: hacía tractores. El fundador era del signo Tauro, de ahí el toro.
Cadillac: por el francés que fundó Detroit en 1701.
Dodge: dos hermanos, John y Horace, que al principio hacían piezas para Ford.
Seat: las iniciales de Sociedad Española de Automóviles de Turismo.'''),
cuerpo=[('h','Un apellido traducido al latín'),('p','August Horch se peleó con sus socios y dejó la empresa que llevaba su nombre. Fundó otra, y no le permitieron usarlo. «Horch» suena en alemán a «¡escucha!». El hijo de un amigo, que estudiaba latín, propuso decirlo en esa lengua: <strong>Audi</strong>. El problema quedó resuelto con la tarea de la escuela.'),
('h','Una letra que trajo suerte'),('p','La familia fundadora de <strong>Toyota</strong> se apellida Toyoda. Cambiaron la «d» por la «t» en los años treinta. Sonaba más limpio y, escrito en japonés, se traza con ocho pinceladas, un número que allá se asocia con la prosperidad.'),
('h','Yo ruedo'),('p','<strong>Volvo</strong> es latín y quiere decir justo eso, «yo ruedo». Se pensó primero para una marca de rodamientos. <strong>Mazda</strong> recuerda a Ahura Mazda, un dios persa de la sabiduría, y de paso se parece al apellido del fundador, Matsuda. Y <strong>Fiat</strong> son las iniciales de la fábrica italiana de automóviles de Turín.'),
('h','Dónde están BMW y Kia'),('p','No se nos olvidaron. Con dos o tres letras, un nombre aparece solo y por casualidad en cualquier tablero, así que quedaron fuera. BMW significa Fábricas Bávaras de Motores. A Kia se la suele traducir como «surgir de Asia». Para compensar, cuenta cuántos ves en tu próximo viaje.')],
rel='Las partes del vehículo y los carteles del camino están en la sopa de letras de autos y señales de tránsito. Para verlos correr de verdad, entra en la sopa de letras de circuitos de carreras. Y si no te decides por el color, la sopa de letras de los colores en inglés.',
fr='Con el motor en marcha, prueba esto:',tests=['california','florida','preguntas-de-fisica-sobre-el-movimiento','preguntas-de-quimica-sobre-los-metales','paises-de-asia'],
faq=[('¿Cuál es la marca de autos más antigua?','Depende de cómo se cuente. Karl Benz patentó su automóvil en 1886, y su empresa es hoy parte de Mercedes-Benz. Peugeot existía desde antes, pero fabricaba otras cosas.'),('¿Qué marcas ya no se fabrican?','De esta sopa, Pontiac. General Motors la cerró, y los últimos salieron hacia 2010.'),('¿Ferrari y Lamborghini son rivales?','Sí, y con leyenda incluida. Se cuenta que Ferruccio Lamborghini le reclamó a Enzo Ferrari por el embrague de su auto, y que la respuesta fue que se dedicara a sus tractores.')])

S['circuitos']=dict(titulo='Sopa de letras de automovilismo: los circuitos',slug='sopa-de-letras-de-automovilismo-los-circuitos',cat=34,fecha='2027-01-14 10:11:00',
seo=('Sopa de letras de circuitos de automovilismo, gratis','Sopa de letras de circuitos de carreras gratis: Monza, Interlagos, Suzuka, Daytona y más, con la historia de cada pista y tres niveles.','sopa de letras de automovilismo, sopa de letras de formula 1, sopa de letras de circuitos'),
exc='Una pista con ladrillos, otra en forma de ocho y otra con túnel: dieciséis circuitos por encontrar.',
json=J('los circuitos de automovilismo','pista, curva, recta, casco, piloto, meta, rueda, vuelta, motor, bandera','Mónaco, Monza, Silverstone, Interlagos, Suzuka, Indianápolis, Daytona, Le Mans, Nürburgring, Ímola, Montmeló, Austin, Las Vegas, Singapur, Zandvoort, Bakú','Spa Francorchamps, Hungaroring, Hockenheim, Laguna Seca, Talladega, Watkins Glen, Sebring, Termas de Río Hondo, Eau Rouge, parabólica, chicana, horquilla, peralte, parrilla, pole position, bandera a cuadros, paddock, neumáticos, podio, escudería',c=17),
intro=['Domingo, café, y alguien que grita «¡a boxes, a boxes!» como si lo oyeran. Esta <strong>sopa de letras de circuitos de automovilismo</strong> da la vuelta al mundo por las pistas donde se ganan y se pierden las carreras.','El nivel fácil es para calentar neumáticos. El medio tiene dieciséis trazados famosos. El difícil se mete en la jerga, con chicanas, peraltes y un par de curvas con nombre propio.'],
h2='Dieciséis pistas y su carácter',lead='Las hay amables, traicioneras y con mar de fondo.',
defs=D('''Mónaco: calles estrechas, un túnel y yates. Adelantar es casi imposible.
Monza: en un parque cerca de Milán, desde 1922. Le dicen el templo de la velocidad.
Silverstone: fue un aeródromo de guerra. Allí empezó el Mundial de Fórmula 1, en 1950.
Interlagos: en São Paulo, entre dos represas. De ahí su apodo.
Suzuka: el circuito japonés que se cruza consigo mismo, en forma de ocho.
Indianápolis: un óvalo de dos millas y media con más de 250.000 asientos.
Daytona: antes de tener esta pista, en Florida se corría sobre la arena de la playa.
Le Mans: veinticuatro horas seguidas, con parte del recorrido por carreteras normales.
Nürburgring: unos veinte kilómetros entre bosques alemanes. Jackie Stewart lo llamó el infierno verde.
Ímola: en Italia. El trazado cambió después de la muerte de Ayrton Senna, en 1994.
Montmeló: cerca de Barcelona. Los equipos lo conocen tan bien que lo usaron años para sus pruebas.
Austin: en Texas. La primera curva está en lo alto de una cuesta.
Las Vegas: de noche, entre casinos y con frío de desierto.
Singapur: la primera carrera nocturna de la Fórmula 1, en 2008. El calor agota más que las curvas.
Zandvoort: entre las dunas de la costa holandesa. El viento echa arena a la pista.
Bakú: junto a las murallas de la ciudad vieja, y luego una recta interminable frente al mar Caspio.'''),
cuerpo=[('h','Tres millones de ladrillos y una botella de leche'),('p','En 1909, <strong>Indianápolis</strong> se pavimentó con 3,2 millones de ladrillos. Hoy es de asfalto, salvo una franja de una yarda en la línea de meta, que los ganadores se agachan a besar. Beben leche desde que Louis Meyer lo hizo en 1936. Nadie ha vuelto a pedir champán.'),
('h','Dos hermanos y mucha altura'),('p','El autódromo de Ciudad de México se llama Hermanos Rodríguez por Ricardo y Pedro, dos pilotos que murieron corriendo. Está a más de 2.200 metros. Con el aire tan fino, a los motores y a los frenos les cuesta más enfriarse, y los alerones empujan menos. Los autos vuelan en la recta y patinan en la curva.'),
('h','Diccionario de la televisión'),('p','La <strong>chicana</strong> es un zigzag puesto para obligar a frenar. El <strong>peralte</strong>, la inclinación de la curva. La <strong>horquilla</strong> gira casi hasta devolverte por donde venías. Y salir desde la <strong>pole position</strong> es arrancar primero, por haber hecho la vuelta más rápida el día anterior.'),
('h','Tu propio gran premio'),('p','Dos personas, dos teléfonos y el mismo nivel. A la de tres, arrancan. Quien termine el medio en menos tiempo sale primero en el difícil, con diez segundos de ventaja. Está permitido hacer el ruido del motor.')],
rel='Los nombres que van pintados en la carrocería están en la sopa de letras de marcas de autos. Para volver a casa respetando el límite, repasa la sopa de letras de autos y señales de tránsito. Otra velocidad, la de las piernas, se mide en la sopa de letras de atletismo.',
fr='Última vuelta, con preguntas:',tests=['preguntas-de-fisica-sobre-el-movimiento','preguntas-de-fisica-sobre-el-calor','paises-mas-pequenos-del-mundo','banderas-del-mundo'],
faq=[('¿Cuál es el circuito más largo?','De los que siguen en uso, el trazado norte de Nürburgring, con unos 20,8 kilómetros, apenas tiene rivales en longitud. En la Fórmula 1 actual, el más largo es Spa, con siete.'),('¿Qué circuitos importantes hay en América Latina?','Interlagos, en Brasil, y el Hermanos Rodríguez, en México, por la Fórmula 1. Termas de Río Hondo, en Argentina, es conocido sobre todo por las motos.'),('¿Qué indica la bandera a cuadros?','El final de la carrera. La amarilla pide precaución, y la roja la detiene.')])
