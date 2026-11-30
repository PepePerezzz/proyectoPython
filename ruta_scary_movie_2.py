from capturas_scary_movie_2 import (
    CAPTURA_ELECCION_FINAL,
    CAPTURAS_FINALES,
    CAPTURAS_PRINCIPALES,
    CAPTURAS_SECRETAS,
)


# Una línea por decisión: narración | acción A | acción B | réplica al elegir B.
BLOQUES = (
    ("Prólogo", """
En Hell House, Megan interrumpe la reunión con una voz que hace vibrar los vasos. Su madre busca el teléfono.|Llamar a Harris|Preguntar si quiere cantar|Megan pide un micrófono y todos esconden los suyos.
Los sacerdotes llegan a la casa. Uno de ellos trajo un manual prestado. En la portada alguien escribió «Devolver el lunes».|Abrir el manual|Revisar el sello|La biblioteca ya le está cobrando recargo.
Desde la entrada se oye crujir la escalera cada vez que alguien dice «demonio».|Subir en silencio|Decirlo otra vez|El tercer escalón cruje antes de que termines.
Desde la entrada se ve una luz en el piso de arriba. Nadie quiere admitir que esperaba usar la visita como excusa para quedarse abajo.|Subir a ver a Megan|Preguntar si la luz se encendió sola|El otro sacerdote dice que por esta noche prefiere creer que no.
En el cuarto de Megan todo está bañado de luz azul. Harris se toma un segundo antes de acercarse a la cama.|Saludar a Megan|Preguntar si puede acercarse|El silencio dura justo lo suficiente para que Harris desee haber preguntado desde abajo.
Harris descubre que trajo un frasco sin etiqueta.|Dejarlo en la mesa|Leer la letra pequeña|Pone «no quitar la etiqueta».
Megan hace levitar una silla justo cuando Harris iba a sentarse.|Seguir de pie|Pedir la silla|Baja un centímetro. Es lo más cerca que están de un acuerdo.
El manual pide que todos mantengan la calma. La casa acaba de cerrar las ventanas.|Continuar la lectura|Leer esa parte en voz alta|La casa cierra también las cortinas.
En la pausa, alguien encuentra un vaso de agua intacto.|Ofrecérselo a Megan|Consultar el manual|El manual se toma tan en serio que tiene índice para el agua.
Termina la visita. Al salir, Harris se lleva accidentalmente un folleto de la mansión.|Devolver el folleto|Guardarlo de recuerdo|Lo usa para marcar la página que debió leer primero.
"""),
    ("La invitación", """
Tiempo después, en la universidad, un profesor ofrece créditos extra por dormir una noche en Hell House.|Leer la invitación|Preguntar por qué tan pocos créditos|El profesor dice que el resto depende de cuánto sobreviva el presupuesto.
Brenda quiere saber si el fantasma puede firmar como compañero de equipo.|Revisar el formulario|Reservarle una casilla|Brenda pone «presente» a lápiz, por si acaso.
El folleto promete una experiencia inolvidable. La foto de la casa está movida.|Mirar la dirección|Girar el folleto|La casa se ve un poco mejor de cabeza.
Dwight reparte una lista de materiales con diez pilas y una almohada.|Preguntar por las pilas|Preguntar por la almohada|Es el único material que el laboratorio no piensa reembolsar.
Cindy ve una nota sobre las grabaciones del estudio.|Pedir acceso a los registros|Dejar pasar la nota|La casilla de acceso queda vacía. El formulario sí pide talla de calcetines.
El profesor pregunta quién necesita transporte.|Apuntarse al viaje|Pedir asiento junto a la ventana|El profesor anota «ventana, si el coche tiene».
Theo pregunta cómo se avisarán si se separan en la casa.|Acordar una señal con Theo|Proponer un grito improvisado|Theo hace una demostración. Ya nadie en el pasillo quiere apuntarse.
Ray ve que la hoja de inscripción tiene una línea para alergias.|Completar la hoja|Escribir «trabajo académico»|Le entregan otra hoja, esta vez de justificantes.
Buddy encuentra dos mapas impresos. En uno hay un lago en medio de la carretera.|Llevar el más reciente|Preguntar por el lago|Era una mancha de café. El otro mapa tiene dos.
Cindy cierra su mochila y el profesor anuncia que salen en cinco minutos.|Ir al punto de encuentro|Llevar otra almohada|Brenda pide que le cuides el equipaje mientras busca una tercera.
"""),
    ("Llegada", """
El coche llega a Hell House. El letrero de bienvenida está boca abajo.|Avisar a Hanson|Leerlo al revés|Resulta que por el reverso pone «no tocar».
Hanson abre la puerta principal y señala una puerta de servicio con el pie. De ahí sale vapor.|Entrar con el grupo|Seguir a Hanson por el servicio|El vapor huele a pan tostado y a un problema de administración.
El vestíbulo tiene un reloj que se atrasa cada vez que lo miran.|Ajustar tu reloj|Volver a mirar|El reloj retrocede otros cinco minutos. Ojalá sirviera para entregar tareas.
Cindy encuentra un plano viejo debajo de una bandeja.|Guardar el plano|Dejarlo bajo la bandeja|La bandeja cojea menos. El equipo pierde el plano.
Hanson entrega llaves de habitaciones con nombres como «corriente de aire».|Aceptar la llave|Pedir una con mejor nombre|La única que queda se llama «corriente de aire, segunda parte».
Brenda ve un timbre de recepción que ya está sonando sin ayuda.|Esperar a Hanson|Tocar encima del sonido|Desde la cocina alguien grita que ya van. Nadie había contestado al primer timbrazo.
Ray intenta cargar todas las maletas de una vez.|Repartir las maletas|Contar cuántas logra cargar|Lleva cuatro, incluida una que nadie reconoce.
En la escalera aparece una marca de barro que termina en un escalón limpio.|Mirar arriba|Mirar debajo|Debajo hay un cartel de mantenimiento que dice «escalón limpio».
El dormitorio tiene una cama enorme y una silla diminuta.|Dejar la mochila en la cama|Probar la silla|Funciona perfectamente como sombrero para la mochila.
Se oye a Hanson avisar que la cena está lista.|Bajar al comedor|Preguntar qué hay|Hanson contesta «platos». Habrá que bajar para enterarse del resto.
"""),
    ("Cena", """
En la mesa han puesto una silla extra y nadie quiere preguntar para quién.|Sentarse con Brenda|Dejarle servilleta al invitado|La servilleta se dobla sola. Al menos alguien conoce el protocolo.
Hanson trae una sopera que tintinea al acercarse a Dwight.|Pasar los platos|Preguntar si es sopa de cascabel|Era la cuchara. Hanson dice que los cascabeles se terminaron ayer.
Hanson trae el pavo con tanta ceremonia que Brenda se endereza en la silla. Luego ve cómo lo sirve y se vuelve a sentar despacito.|Pasar la bandeja a Ray|Preguntar si hay menú infantil|Hanson ofrece medio pavo. Brenda se refería a algo que viniera envuelto.
Dwight deja su cuaderno abierto. Una lectura se repite a intervalos exactos.|Anotar el intervalo|Mirar el menú|El menú también se repite: sopa delante y sopa detrás.
Brenda ve que un vaso se mueve apenas sobre el mantel.|Retirar el vaso|Apostar a qué lado va|Brenda gana. El vaso reclama la revancha con otro movimiento.
Theo nota que nadie ha visto al profesor desde que sirvieron la sopa.|Ir a buscarlo juntos|Dejarle un plato|El plato desaparece antes de que consigan encontrar al profesor.
El profesor vuelve y atribuye el apagón de la lámpara al ahorro de energía.|Escuchar la explicación|Preguntar si apagará también el reloj|El reloj se apaga antes de que pueda contestar.
Buddy apunta que hay un interruptor suelto al lado del comedor.|Dejarlo en paz|Ponerle una etiqueta|La etiqueta dice «definitivamente interruptor».
En la mesa quedan dos postres y tres personas interesadas.|Partir el último|Proponer que cuenten al fantasma|El postre desaparece. El fantasma cuenta como dos.
Hanson recoge los platos y pide que nadie se quede en el comedor después de medianoche.|Subir al dormitorio|Preguntar qué pasa a medianoche|Hanson dice que termina su turno. No aclara de quién empieza el siguiente.
"""),
    ("Primera noche", """
Las luces del dormitorio se apagan. El interruptor hace el ruido de un interruptor perfectamente inútil.|Abrir la puerta|Probar otra vez|Hace el mismo ruido con más confianza.
Algo arrastra los pies por el pasillo.|Avisar al cuarto de al lado|Preguntar si busca pantuflas|Se oye arrastrar un pie menos.
Un gato negro sale de la oscuridad y mira a Cindy como si ella hubiera entrado en su cuarto. A juzgar por la cara del gato, tal vez sí.|Retroceder a la puerta|Hacerle «pspsps»|El gato se queda quieto. Cindy acaba de perder una discusión en la que solo habló ella.
El comunicador de Dwight recoge una voz entre pitidos.|Guardar la grabación|Cambiar de canal|El otro canal transmite el mismo pitido con música de espera.
Theo pregunta si alguien vio a Buddy bajar por la escalera.|Ir a buscarlo juntos|Mandarle un mensaje|Buddy responde «ya bajo», desde el piso de abajo.
Ray encuentra un payaso de juguete junto a la cama. Lo deja en una silla mirando hacia la pared.|Dejarlo en la silla|Preguntarle si está castigado|Cuando Ray se da la vuelta, el payaso ya está mirando hacia la cama.
Algo se mueve debajo de la cama. Ray se agacha lo justo para ver que la silla está vacía.|Llamar al grupo|Dejar una nota al payaso|La nota dice «si vas a dormir aquí, te toca hacer la cama».
Ray vuelve a ver la sonrisa del payaso. Le parece una falta de respeto que sea el único que se esté divirtiendo.|Salir al corredor|Devolverle la sonrisa|Ray aguanta dos segundos y decide que acaba de perder por goleada.
Cindy oye dos golpes. Theo responde al primero desde el otro extremo.|Reunir al grupo antes de bajar|Ir a ver qué suena|Era Theo golpeando la barandilla para que dejen de dispersarse.
Bajo la escalera de piedra hay una puerta que lleva al sótano.|Abrir la puerta|Tocar primero|Dwight pide un minuto. Luego recuerda que la puerta es suya.
"""),
    ("El laboratorio", """
Debajo de Hell House hay un laboratorio. Cindy cuenta más aparatos que participantes en el supuesto estudio del sueño.|Pedir explicaciones|Buscar las camas|Dwight señala una silla plegable con la palabra «cama».
El profesor admite que usó el estudio como excusa para buscar fantasmas.|Escuchar a Dwight|Pedir los créditos por adelantado|El profesor anota la solicitud en un papel que se lleva la corriente.
Un monitor muestra picos que coinciden con los ruidos de arriba.|Copiar el registro|Medir un bostezo|El monitor registra un bostezo sospechosamente interesado en irse.
Dwight deja apagado otro monitor para reservar batería.|Preguntar qué muestra|Encenderlo un segundo|Muestra «batería baja». Consiguió su objetivo.
En el cajón hay un comunicador por persona y uno extra.|Repartirlos y probar la señal|Dejar el reparto para después|El aparato sobrante recibe una llamada de sí mismo.
Cindy ve el motivo del siguiente pitido. Alguien dejó una taza sobre un sensor.|Apartar la taza|Preguntar si mide café|Dwight dice que, por el precio, debería medir también el desayuno.
Buddy se asoma por la puerta con una bolsa de pilas.|Separar las pilas llenas|Preguntar de dónde salieron|Del reloj. Por eso ahora acierta la hora dos veces al día.
La cámara apunta al techo. Dwight dice que grabó algo cruzando el pasillo.|Revisar dónde ocurrió|Poner el video en pausa|En pausa, el fantasma parece más paciente que el profesor.
Desde arriba, Brenda pregunta si el estudio incluía servicio de despertador.|Contarle lo que encontraron|Decirle que es hora de levantarse|Responde que primero tendría que haber conseguido dormir.
El profesor quiere otra lectura. Cindy quiere comprobar antes si pueden salir.|Volver a la reja|Pedir una copia del consentimiento|El profesor promete que se imprime en cuanto vuelva la corriente.
"""),
    ("La reja", """
La reja de Hell House está cerrada y el cartel de salida apunta precisamente a la reja.|Buscar a Dwight|Buscar letras pequeñas|El cartel dice «salida», sin comprometerse a que funcione.
Brenda encuentra una caja marcada «Llaves». Dentro hay etiquetas para llaves.|Preguntar dónde van las etiquetas|Etiquetar la caja como vacía|La etiqueta es la primera cosa correctamente etiquetada de la noche.
Buddy localiza un mando que parece abrir la reja.|Comprobar qué controla|Pulsar una vez|Suena un timbre en el comedor. El postre sigue sin aparecer.
Junto a la reja hay huellas que giran hacia una puerta lateral.|Dibujar el recorrido en el plano|Dejar las huellas para luego|Al mirar atrás, las huellas ya tienen compañía.
Theo se ofrece a quedarse junto a la entrada para avisar si algo cambia.|Acordar cuándo volver por ella|Pedirle que improvise|Improvisa un saludo tan bueno que nadie sabe si significa algo.
Ray encuentra un manojo de llaves colgado de otra llave.|Desenredarlas|Contar las llaves|Cuenta la de fuera dos veces y aun así sobra una.
Una llave entra en la cerradura y gira sin mover nada.|Probar otra llave|Felicitar a la cerradura|La cerradura gira otra vez. Por lo menos alguien acepta elogios.
Un ruido en el portón hace que todos retrocedan.|Mirar por la ventana|Pedir que se identifique|Oyen otro ruido, esta vez con una pausa de presentación.
Dwight avisa que la señal cambió de dirección.|Volver con el grupo|Pedir coordenadas|Da unas tan precisas que pertenecen a la cocina del vecino.
Cindy propone investigar de quién es la señal para encontrar otra salida.|Ir al archivo de la casa|Dejar una nota en la reja|La nota acaba del lado de afuera. Qué fácil salió ella.
"""),
    ("El dueño anterior", """
El archivo tiene retratos de antiguos dueños. Uno parece seguir con la mirada a quien lleva la linterna.|Examinar el retrato|Pasarle la linterna a Buddy|El retrato cambia de público. Buddy no aplaude.
La placa identifica al dueño como Hugh Kane. Debajo hay una fecha casi borrada.|Revisar el álbum|Intentar leer la fecha|Por un momento, Cindy cree que pone «ayer».
El álbum incluye una foto de Kane junto a una puerta que hoy está tapiada.|Buscar la puerta en el plano|Comparar el papel tapiz|La casa cambió el papel por humedad con el mismo estampado.
Una página suelta muestra el recorrido entre la puerta y el laboratorio.|Guardar la página con los registros|Dejar la página en el álbum|Cindy tendrá que explicar luego que la flecha azul no era la turquesa.
Theo encuentra cartas de vecinos que se quejaban del ruido de la mansión.|Ordenar las cartas por fecha|Leer al azar|La que dice «último aviso» es la primera de doce.
Buddy oye un paso detrás de él. Se mueve a la izquierda y el paso hace lo mismo.|Avisar al grupo|Probar un paso de baile|El paso detrás de él tiene mejor ritmo.
Brenda propone preguntarle a la casa por qué no deja salir a nadie.|Escuchar cerca de la puerta|Preguntar por escrito|Alguien desliza un papel en blanco. Es una respuesta muy de administración.
El medidor vuelve a sonar junto al retrato.|Llamar a Dwight|Separar el retrato de la pared|Detrás hay otra marca del mismo retrato, peor colgada.
Dwight dice que puede improvisar una trampa si consiguen atraer a Kane.|Pedir una demostración|Preguntar si viene con garantía|Solo cubre fantasmas que conserven el recibo.
Del corredor llega el sonido de una puerta abriéndose.|Ir hacia el laboratorio|Avisar que no reciben visitas|La puerta se cierra y vuelve a abrirse, ahora con una llamada previa.
"""),
    ("El plan", """
Dwight coloca el equipo en el suelo del laboratorio. Cada cable tiene un color distinto, menos los que hay que distinguir.|Ordenar el cableado|Comprobar la caja|Las instrucciones están impresas en blanco y negro.
Cindy propone un punto de encuentro por si el equipo falla.|Marcar y comunicar el punto|Confiar en encontrarse después|Cada persona señala un sitio distinto y todas dicen «ahí».
El profesor sugiere atraer al fantasma con una prueba controlada.|Pedirle que aclare el plan|Preguntar quién es el control|Todos fingen revisar cables para no contestar.
Dwight muestra cómo reconocer una lectura falsa en la pantalla.|Practicar con una lectura de prueba|Dejarlo para cuando haga falta|La pantalla de prueba acaba de decir «suerte».
Brenda pregunta qué gana por quedarse cerca de la máquina.|Contar con ella para la salida|Ofrecerle créditos imaginarios|Exige que al menos los escriban en un diploma imaginario.
En la mesa hay una radio portátil que aún tiene batería.|Probar la radio|Buscar una estación|Suena una receta de sopa. Hanson pide que la dejen puesta.
Theo descubre que una puerta del laboratorio da al pasillo principal.|Comprobar que abre desde ambos lados|Contar las bisagras|Tres. La de en medio parece estar de adorno.
Ray propone ensayar cómo avisarán si Kane se acerca.|Probar la señal con Ray|Usar un silbido improvisado|Ray silba y el aparato lo clasifica como pájaro asustado.
La máquina necesita tiempo para arrancar. Cindy mira la aguja subir lentamente.|Esperar a que se estabilice|Animar a la aguja|Sube un pelo y parece arrepentirse.
Todo está listo, salvo un detalle: nadie ve a Kane.|Salir a buscar la señal|Invitarlo por el comunicador|Responde la recepción. Pregunta si es una llamada de larga distancia.
"""),
    ("Separación", """
Cindy sale al corredor con Brenda. Las dos oyen pasos en direcciones opuestas.|Seguir juntas|Hacer que cada una asome por un lado|Las dos vuelven convencidas de que la otra vio algo.
La señal sube junto a un armario vacío.|Mirar alrededor|Abrirlo y saludar|El armario tiene eco de ropero con complejo de catedral.
Desde el otro piso, Theo dice que perdió de vista a Buddy.|Ayudar a Theo a encontrarlo|Pedirle que llame más fuerte|Buddy contesta que estaba escuchando para saber a quién buscaban.
Un grifo se abre solo detrás de una puerta.|Cerrar el grifo|Ponerle un vaso|El vaso se llena justo por fuera. Con puntería cuesta hacerlo peor.
Brenda cuenta una sombra de más junto a sus pies.|Retroceder al pasillo iluminado|Contar otra vez|Ahora sobran dos. Cuenta más rápido para ver si le sale gratis la siguiente.
Las luces del pasillo parpadean frente a un cuarto vacío.|Comparar el patrón con el registro|Ignorar el patrón|Cindy sabe que se repite, pero ya perdió la cuenta en el tercer destello.
Un comunicador olvidado empieza a llamar desde una mesa.|Recogerlo|Responderle desde el tuyo|La mesa tiene peor cobertura que el sótano.
Alguien empuja la puerta del rellano desde el otro lado.|Preguntar quién está ahí|Sostenerla y esperar|Del otro lado también esperan. Es el duelo más educado de la noche.
La voz del profesor se oye a lo lejos, seguida por un golpe.|Reagruparse antes de seguir|Tomar un atajo|El atajo devuelve a Cindy a la misma esquina, con más recorrido.
Dwight confirma que Kane se acerca al laboratorio.|Regresar con Brenda|Pedir que mantenga libre el pasillo|Dwight aparta la silla que llevaba toda la noche bloqueándolo.
"""),
    ("El encuentro", """
Hugh Kane aparece al final del corredor. Tiene pinta de llevar décadas esperando una explicación por el papel tapiz.|Mantener la distancia|Preguntar de qué color lo quería|Mira el papel y vuelve a mirar a Cindy. La respuesta es evidente.
Dwight pide identificar de qué lado viene la señal.|Compararla con los registros|Señalar donde se siente más frío|Brenda señala tres sitios, incluida su propia mano.
Kane pasa de largo frente a la primera puerta.|Dejar libre la segunda|Abrir la primera de par en par|La primera puerta da a un armario. Hasta un fantasma tiene preferencias.
Theo señala que todavía faltan dos personas junto a la salida.|Esperar y reunirlas|Dar por hecho que vienen detrás|Una de esas dos personas creía exactamente lo mismo sobre Theo.
Ray sostiene una linterna que empieza a apagarse.|Cambiarle las pilas|Sacudir la linterna|Da un último destello, como quien sí quiso cooperar.
Cindy descubre que el reflejo de Kane llega un segundo tarde.|Usar el reflejo para ubicarlo|Saludar al reflejo|El reflejo devuelve el saludo cuando Cindy ya bajó la mano.
El fantasma se detiene ante una placa torcida en la pared.|Aprovechar la pausa|Enderezar la placa|Kane la endereza un poco más. Parece que ya tiene una lista.
Buddy anuncia por radio que llegó al laboratorio.|Confirmar que la puerta sigue libre|Pedirle que prepare un saludo|Ensaya «bienvenido» y se da cuenta de que no es la palabra adecuada.
Brenda oye que el motor de la trampa cambia de tono.|Avisar a Dwight|Imitar el ruido|Dwight reconoce la imitación, pero dice que la máquina suena más afinada.
Kane gira hacia la luz del laboratorio. Cindy tiene una oportunidad para adelantarse.|Ir con la señal|Despedirse del corredor|El eco dice adiós con ganas de que sea definitivo.
"""),
    ("Preparar la salida", """
El laboratorio quedó a oscuras por un instante. Al volver la luz, la máquina está lista y todos se miran para saber quién lo confirma.|Confirmarlo con Dwight|Preguntar si alguien tomó lista|Brenda responde «presente» por tres personas y una sombra.
La ruta hacia la salida lateral pasa por un tramo sin señal.|Marcar el tramo en el plano|Confiar en la cobertura|El comunicador pierde señal antes de que termine la frase.
Theo pregunta quién sigue arriba.|Comprobar el grupo con Theo|Contar las voces que responden|Una voz responde dos veces. Tiene eco o demasiado entusiasmo.
Una mesa estrecha bloquea un poco la puerta lateral.|Despejar el paso|Probar pasar de lado|Cindy pasa. La mochila presenta sus objeciones.
Buddy encuentra una nota con un plano de evacuación y un dibujo de una carita triste.|Comparar los caminos|Interpretar la carita|Buddy concluye que la flecha es opcional y la tristeza obligatoria.
El motor se estabiliza. Dwight propone que alguien se quede junto al equipo mientras se prepara la salida.|Coordinar quién vigila la salida|Confiar en que se organizarán solos|Todos contestan «yo vigilo aquí» sin moverse del mismo sitio.
Hanson aparece con un llavero casi del tamaño de la puerta.|Preguntar cuál es la llave correcta|Preguntar cuántas puertas tiene la casa|Dice que una menos que llaves.
Cindy ve que una ventana permite saber si hay alguien en el camino de salida.|Comprobar el camino|Limpiar el vidrio con la manga|Ahora hay una raya limpia exactamente a la altura equivocada.
Ray acerca una silla para sostener la puerta.|Probar que funcione|Probar la silla antes|La silla funciona mejor como puerta que como silla.
Del laboratorio llega un aviso. La señal está a punto de entrar.|Volver con Dwight|Pedir que les espere el fantasma|Dwight dice que eso no venía en el estudio.
"""),
    ("La trampa", """
El aparato zumba. Kane se acerca y Cindy señala una toma de corriente moderna para distraerlo.|Señalar otra reforma|Decir cuánto costó|Kane mira el enchufe con una indignación muy de propietario.
Hay dos indicadores iguales en el tablero. Solo uno señala la posición real de Kane.|Usar las lecturas guardadas|Elegir el que parece más seguro|Los dos tienen la misma cara de saber lo que hacen.
Brenda le pregunta a Kane si quiere quejarse con la persona que autorizó las obras.|Dejarla seguir|Ofrecerle un formulario|Kane lo mira con el horror de quien ya conoce el trámite.
Un cable queda atravesado frente al corredor.|Apartarlo del paso|Dejar que todos lo esquiven|Ray lo esquiva tanto que termina del mismo lado.
Theo se acerca al comunicador y pregunta si Cindy está lista.|Confirmarlo con la señal acordada|Responder «creo que sí»|Theo pregunta si eso significa «sí» o «sigue preguntando».
Dwight ve que la lectura ya no sube. Necesita unos segundos más para estar seguro.|Esperar su confirmación|Hacer la cuenta en voz alta|Cindy empieza en cinco. El aparato tarda hasta menos tres.
La lámpara se sacude cuando Kane mira al tablero.|Mantener la atención de Kane|Preguntar por el seguro de la casa|Hasta la lámpara deja de moverse para escuchar.
Brenda pide que le avisen antes de tocar cualquier cosa brillante.|Avisarle qué botones importan|Tapar el botón menos importante|Era la luz que permitía ver el importante.
El profesor se aproxima con un manual que nadie le pidió.|Pedirle que lea el indicador|Preguntar si el manual está actualizado|El manual todavía recomienda enviar los registros por fax.
Kane se queda inmóvil frente a Cindy. El aparato tiene la lectura más clara de la noche.|Esperar la señal del grupo|Toser discretamente|Todos se giran hacia Cindy. Kane también.
"""),
    ("El apagón", """
Justo cuando todos se colocan en sus puestos, se corta la corriente. Dwight dice que su máquina tiene respaldo. La luz de respaldo también se apaga.|Buscar la batería auxiliar|Preguntar si el respaldo tiene respaldo|Dwight admite que lo tenía hasta que alguien pidió pilas para el reloj.
El cuarto de mantenimiento queda al otro lado de la escalera.|Llevar la linterna|Llevar la lámpara del laboratorio|La lámpara funciona muy bien si alguien lleva también el enchufe.
Brenda encuentra una caja con fusibles y un paquete de velas de cumpleaños.|Buscar el interruptor de emergencia|Contar las velas|Hay suficientes para celebrar que falta corriente otra vez.
Ray oye que alguien baja las escaleras con mucho cuidado.|Preguntar si es Theo|Avisarle del escalón flojo|Lo pisa igual. A juzgar por el crujido, es un visitante habitual.
Dwight pide que anoten la última lectura por si el tablero se reinicia.|Copiarla con la hora|Confiar en la memoria de Dwight|Dwight recuerda hasta la marca del monitor, pero duda de la hora.
En el cuarto hay dos cables junto a un dibujo que debería aclarar cuál usar.|Pedirle ayuda a Dwight|Intentar descifrar el dibujo|Según Brenda puede ser un cable o una persona durmiendo de lado.
Theo propone comprobar que todos tengan una linterna antes de volver.|Prestarle una a quien le falte|Repartir velas de cumpleaños|Ray pide un deseo y se guarda una en el bolsillo sin encenderla.
La corriente vuelve y un reloj decide anunciar la medianoche con muchísimo retraso.|Volver al laboratorio|Esperar a que termine de sonar|Hanson le da una palmada al reloj. Le quedaban siete campanadas.
Kane está en el mismo sitio, mirando la toma de corriente.|Recuperar tu puesto|Preguntar si vio lo mismo|Kane señala el enchufe. Los dos están de acuerdo en algo.
El tablero vuelve a responder. Dwight pide que alguien le confirme por radio que la salida sigue abierta.|Hacer la comprobación con Theo|Probar si la radio aún sintoniza la receta|La sopa todavía tiene que hervir. La salida acaba de volverse más urgente.
"""),
    ("La cuenta regresiva", """
La luz del tablero cambia. Dwight cree que todavía pueden elegir cómo salir de esta.|Pedir los informes|Preguntar si también admite una sugerencia|Dwight dice que sí, siempre y cuando no empiece con «y si toco esto».
Cindy ve que el aparato muestra la señal justo donde decía el plano.|Repasar los datos con Dwight|Confiar en el dibujo de la pantalla|El dibujo se parece más a una tostadora que a la mansión.
Desde la salida, Theo confirma que hay espacio para sacar al grupo.|Reunir al equipo en la salida|Pedirles que esperen donde están|Cuatro personas se dan por aludidas desde cuatro lugares distintos.
Brenda hace una última cuenta para comprobar que están todos.|Comparar nombres|Contar la sombra otra vez|La sombra se mueve para que la cuenta dé correcta. Todo un detalle.
Kane parece dispuesto a acercarse otro paso.|Retroceder hacia el tablero|Pedirle que espere su turno|Kane espera medio segundo, que parece lo máximo que ofrece.
El profesor dice que le gustaría conservar los datos aunque pierdan la máquina.|Guardar el último registro|Recordarle que hay cosas más urgentes|El profesor guarda primero la taza. Así entienden sus prioridades.
Ray avisa que la puerta lateral empieza a cerrarse.|Mantener el paso despejado|Preguntar por la silla de antes|La silla se tomó el día libre justo al final de su turno.
Dwight señala el mando y la salida. Entre ambos hay un interruptor rojo con una etiqueta del tamaño de una mano.|Leer la etiqueta|Mirar el color|Es tan rojo que hasta el fantasma se aparta un poco.
Dwight se queda junto al tablero mientras todos esperan que Cindy tome una decisión.|Repasar el plan|Pedir un segundo para respirar|Brenda también se toma un segundo. Era el primero de toda la noche.
"""),
)

RUTA_SECRETA = """
Hanson te lleva al sótano de servicio. Dice que la casa va a perder su licencia de hotel si no aparece la tostadora del desayuno.|Buscar la tostadora|Preguntar por qué tienen licencia|Hasta los portazos figuran como servicio a la habitación.
En la lavandería hay una sábana con dos agujeros haciendo fila.|Revisar detrás de las lavadoras|Preguntarle a la sábana|La sábana lleva media hora esperando a que termine su propio lavado.
Un carrito de limpieza tiene un mapa con migas pegadas.|Seguir las migas|Preguntar si el mapa es comestible|Hanson dice que solo los fines de semana.
La despensa está vigilada por un loro que no deja de pedir número de habitación.|Dar un número cualquiera|Pedirle su número a él|El loro dice «recepción» y te pone en espera sin teléfono.
En la cocina, un cajón contiene diez pinzas y ninguna cuchara.|Buscar en el otro cajón|Ordenar las pinzas|Se abren todas al mismo tiempo. Acabas de empeorar la organización.
Un montacargas trae un plato vacío desde el comedor.|Mandar el plato de vuelta|Ponerle una nota|La nota vuelve firmada con mermelada.
Del cuarto de máquinas sale olor a pan. Hanson se coloca unos guantes de cocina como si fuera a dar un discurso.|Abrir la puerta|Pedirle que diga unas palabras|Agradece a su familia y a la mermelada que hizo esto posible.
Encuentras la tostadora en una silla, conectada a un enchufe que dice «reservado».|Recoger la tostadora|Preguntar quién reservó|El loro grita «recepción» desde demasiado cerca.
Regresas a la cocina. La máquina expulsa una tostada en la que se lee «NO MOLESTAR». Alguien llama a la puerta.|Preparar el desayuno|Dejar la tostada como aviso|La siguiente tostada dice «GRACIAS». Por algo cobran el desayuno aparte.
Hanson te ofrece dos salidas para el problema. El inspector espera en el comedor y el loro ya está repartiendo números de mesa.|Servir el desayuno al inspector|Dejar al loro a cargo del hotel|
"""

# Las posiciones empiezan en 1 dentro de cada capítulo. La primera opción suma.
DECISIONES_RELEVANTES = {
    "La invitación": {"pruebas": (5,), "equipo": (7,)},
    "Llegada": {"pruebas": (4,)},
    "Cena": {"pruebas": (4,), "equipo": (6,)},
    "Primera noche": {"pruebas": (4,), "equipo": (5, 9)},
    "El laboratorio": {"pruebas": (3,), "equipo": (5,)},
    "La reja": {"pruebas": (4,), "equipo": (5,)},
    "El dueño anterior": {"pruebas": (4,)},
    "El plan": {"pruebas": (4,), "equipo": (2, 5, 8)},
    "Separación": {"pruebas": (6,), "equipo": (3, 9)},
    "El encuentro": {"pruebas": (2,), "equipo": (4,)},
    "Preparar la salida": {"pruebas": (2,), "equipo": (3, 6)},
    "La trampa": {"pruebas": (2,), "equipo": (5,)},
    "El apagón": {"pruebas": (5,), "equipo": (7, 10)},
    "La cuenta regresiva": {"pruebas": (2, 6), "equipo": (3,)},
}

FINALES = {
    "evidencia": (
        "Cindy activa la trampa y el grupo sale. Los registros muestran que el fenómeno era real y que el profesor ocultó el propósito del estudio. La universidad publica la investigación bajo el nombre del grupo. Brenda exige que también consten sus horas extra.",
        "La trampa funciona y el grupo sale, pero el comité no consigue verificar las grabaciones incompletas. Les archiva el caso como «ruidos en una propiedad antigua». Brenda pide que por lo menos le den créditos por redactar la queja.",
    ),
    "rescate": (
        "Cindy corta la prueba y usa las señales acordadas para guiar al grupo hasta la salida lateral. Ya afuera, Theo cuenta a todos. El fantasma se queda con el estudio y Brenda, por fin, se queda con la almohada.",
        "Cindy abre la salida lateral, pero faltan Ray y Buddy. Kane acepta guiarlos hasta la reja a cambio de quedarse con el equipo del laboratorio. Al amanecer salen todos. Desde la carretera, oyen al fantasma usar el altavoz para anunciar su propio estudio del sueño.",
    ),
    "malo": (
        "Cindy pulsa el interruptor rojo. Se cierran la reja y la salida lateral. Kane abre la puerta desde dentro, con un libro de registro bajo el brazo. La mansión los acaba de inscribir como parte del personal. Brenda pregunta si al menos pagan bien los turnos de noche.",
    ),
    "desayuno": (
        "El inspector prueba una tostada y renueva la licencia. En el informe escribe que el desayuno llega tan rápido que parece que vuela. Hanson decide no aclararle que sí voló.",
    ),
    "loro": (
        "El loro se hace cargo del hotel. A la mañana siguiente hay lista de espera, la tostadora exige propinas y Hanson se toma sus primeras vacaciones. A ti te llega una factura por haber tenido la idea.",
    ),
}


def ruta_captura(marca):
    return f"scaryMovie2/Captura de pantalla {marca}.png"


def construir_ruta():
    escenas = {}
    decisiones = [
        (capitulo, posicion, linea.split("|"), captura)
        for (capitulo, bloque), capturas in zip(BLOQUES, CAPTURAS_PRINCIPALES, strict=True)
        for posicion, (linea, captura) in enumerate(
            zip(bloque.strip().splitlines(), capturas, strict=True), start=1
        )
    ]
    for numero, (capitulo, posicion, datos, captura) in enumerate(decisiones, start=1):
        narracion, opcion_a, opcion_b, replica = datos
        clave = "sm2_entrada" if numero == 1 else f"sm2_{numero:03}"
        siguiente = f"sm2_{numero + 1:03}" if numero < len(decisiones) else "sm2_eleccion_final"
        desvio = "sm2_secreta_01" if (capitulo, posicion) == ("Llegada", 2) else siguiente
        escenas[clave] = {
            "pregunta": narracion,
            "imagen": ruta_captura(captura),
            "opciones": [(opcion_a, siguiente), (opcion_b, desvio)],
            "replica": replica,
            "puntos": tuple(
                tipo for tipo, posiciones in DECISIONES_RELEVANTES.get(capitulo, {}).items()
                if posicion in posiciones
            ),
        }

    escenas["sm2_eleccion_final"] = {
        "pregunta": "Cindy tiene que decidir. Puede activar la trampa y confiar en las pruebas reunidas, o dejar el experimento y confiar en cómo se organizó el grupo. También está el interruptor rojo. Su etiqueta dice «NO PULSAR».",
        "imagen": ruta_captura(CAPTURA_ELECCION_FINAL),
        "opciones": [
            ("Activar la trampa", "sm2_final_evidencia"),
            ("Evacuar al grupo", "sm2_final_rescate"),
            ("Pulsar el interruptor rojo", "sm2_final_malo"),
        ],
    }

    lineas_secretas = RUTA_SECRETA.strip().splitlines()
    for numero, (linea, captura) in enumerate(
        zip(lineas_secretas, CAPTURAS_SECRETAS, strict=True), start=1
    ):
        narracion, opcion_a, opcion_b, replica = linea.split("|")
        siguiente = f"sm2_secreta_{numero + 1:02}"
        opciones = [(opcion_a, siguiente), (opcion_b, siguiente)]
        if numero == len(lineas_secretas):
            opciones = [(opcion_a, "sm2_final_desayuno"), (opcion_b, "sm2_final_loro")]
        escenas[f"sm2_secreta_{numero:02}"] = {
            "pregunta": narracion,
            "imagen": ruta_captura(captura),
            "opciones": opciones,
            "replica": replica,
        }

    for nombre, (narracion, *variantes) in FINALES.items():
        secreta = nombre in {"desayuno", "loro"}
        escena = {
            "pregunta": narracion,
            "imagen": ruta_captura(CAPTURAS_FINALES[nombre]),
            "opciones": [
                ("Repetir ruta secreta" if secreta else "Volver a jugar",
                 "sm2_secreta_01" if secreta else "sm2_entrada"),
                ("Menú principal", "menu"),
            ],
        }
        if variantes:
            tipo = "pruebas" if nombre == "evidencia" else "equipo"
            escena["variante_final"] = (tipo, variantes[0])
        escenas[f"sm2_final_{nombre}"] = escena

    return escenas
