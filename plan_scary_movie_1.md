# Mapa de decisiones — *Scary Movie* (película 1)

> Este documento conserva el borrador inicial. El [mapa actualizado de las dos películas y sus finales](README.md#mapa-de-rutas) está en el README.

Plan inicial de 150 decisiones en orden cronológico. Los identificadores `SM1_001`–`SM1_150` pueden usarse como claves del diccionario `ESCENAS`. Cada bloque propone una captura reutilizable: todas las preguntas del bloque comparten el mismo nombre de imagen. Las opciones representan desvíos inventados para el juego dentro de una situación que sí aparece en pantalla; no son sucesos adicionales de la película.

## Cómo leer los destinos

- Cada pregunta tiene dos botones y cada botón lleva a otro identificador.
- La opción A avanza al siguiente nodo; la opción B salta al nodo posterior para dar una ruta alternativa. En cada fila se indican los destinos explícitos.
- Si una respuesta salta una pregunta, esa pregunta sigue accesible desde otras rutas. Para una partida lineal de prueba, elegir siempre A recorre todos los nodos en orden.
- `SM1_FIN` es un cierre sugerido para conectar al final real del juego. Se puede reemplazar por el identificador de la escena que prepare el equipo de la película 2.
- Los nombres de imagen son sugerencias; guarden una captura propia en `imagenes/` por bloque y reutilícenla. No se asignan marcas de tiempo porque dependen de la edición.

## 1. Drew en casa — `drew_llamada.png`

001. Suena el teléfono y Drew está sola. ¿Cómo responde? A) Contesta con cautela → `SM1_002`; B) Busca primero quién llama → `SM1_003`.
002. La voz intenta averiguar quién es. ¿Qué hace Drew? A) Sigue la conversación → `SM1_003`; B) Corta la llamada → `SM1_004`.
003. El interlocutor pregunta si está sola. ¿Qué contesta? A) Cambia de tema → `SM1_004`; B) Le devuelve una pregunta → `SM1_005`.
004. La llamada se vuelve inquietante. ¿Qué hace con el teléfono? A) Lo mantiene en la línea → `SM1_005`; B) Se aparta para revisar la casa → `SM1_006`.
005. Drew mira alrededor de la sala. ¿Qué revisa primero? A) La puerta principal → `SM1_006`; B) La ventana → `SM1_007`.
006. Unos niños disfrazados aparecen afuera. ¿Qué hace Drew? A) Se acerca a la entrada → `SM1_007`; B) Se queda observándolos desde dentro → `SM1_008`.
007. Drew confunde a los niños con una amenaza. ¿Cómo reacciona? A) Abre la puerta → `SM1_008`; B) Toma el bate antes de acercarse → `SM1_009`.
008. El teléfono vuelve a atraer su atención. ¿Qué prioriza? A) La llamada → `SM1_009`; B) Asegurar la entrada → `SM1_010`.
009. Una figura enmascarada aparece dentro de la casa. ¿Hacia dónde corre? A) Hacia la salida → `SM1_010`; B) Hacia otra habitación → `SM1_011`.
010. El asesino la persigue por la casa. ¿Qué intenta? A) Ganar distancia → `SM1_011`; B) Buscar un objeto para defenderse → `SM1_012`.

## 2. Persecución y muerte de Drew — `drew_persecucion.png`

011. La persecución llega al exterior. ¿Qué ruta toma Drew? A) Hacia el jardín → `SM1_012`; B) Hacia la calle → `SM1_013`.
012. Drew intenta escapar del asesino. ¿Se detiene a mirar atrás? A) Sí, para ubicarlo → `SM1_013`; B) No, sigue corriendo → `SM1_014`.
013. El rociador del jardín se activa durante la huida. ¿Qué hace? A) Lo atraviesa → `SM1_014`; B) Rodea el césped → `SM1_015`.
014. La carrera la deja expuesta al asesino. ¿Qué intenta proteger? A) Mantenerse en movimiento → `SM1_015`; B) Cubrirse y buscar refugio → `SM1_016`.
015. Drew ve acercarse un vehículo. ¿Qué hace? A) Pide ayuda al conductor → `SM1_016`; B) Intenta apartarse de la trayectoria → `SM1_017`.
016. El vehículo no logra detenerse a tiempo. ¿Dónde busca seguridad? A) Junto al auto → `SM1_017`; B) Hacia la casa → `SM1_018`.
017. Tras el atropello, el asesino vuelve a acercarse. ¿Qué hace Drew? A) Intenta alertar al conductor → `SM1_018`; B) Se aparta del asesino → `SM1_019`.
018. El padre de Drew está distraído y no entiende el peligro. ¿Cómo reacciona ella? A) Busca que la vea → `SM1_019`; B) Intenta apartarse de ambos → `SM1_020`.
019. El asesino se acerca para el último ataque. ¿Qué intenta Drew? A) Defenderse → `SM1_020`; B) Escapar una vez más → `SM1_021`.
020. La escena termina con la muerte de Drew. ¿Qué hace el juego después? A) Pasar al día siguiente en la escuela → `SM1_021`; B) Mostrar primero la reacción de la prensa → `SM1_022`.

## 3. Cindy y Bobby — `cindy_bobby_ventana.png`

021. Cindy está en su habitación cuando Bobby aparece en la ventana. ¿Qué hace? A) Lo deja entrar → `SM1_022`; B) Le pregunta qué hace allí → `SM1_023`.
022. Bobby expresa frustración con la relación. ¿Cómo responde Cindy? A) Le pide que hable con calma → `SM1_023`; B) Cambia el tema → `SM1_024`.
023. Bobby quiere avanzar en la relación. ¿Qué decide Cindy? A) Mantener su límite → `SM1_024`; B) Escuchar lo que él propone → `SM1_025`.
024. La conversación se tensa. ¿Qué hace Cindy? A) Le pide espacio → `SM1_025`; B) Intenta tranquilizarlo → `SM1_026`.
025. Bobby se prepara para irse. ¿Qué hace Cindy? A) Lo acompaña a la ventana → `SM1_026`; B) Le pide que espere → `SM1_027`.
026. Antes de separarse, todavía pueden hablar. ¿Qué tema elige Cindy? A) La relación → `SM1_027`; B) Lo ocurrido con Drew → `SM1_028`.
027. Bobby se marcha. ¿Qué hace Cindy al quedarse sola? A) Vuelve a la computadora → `SM1_028`; B) Mira por la ventana → `SM1_029`.
028. Llega la mañana y Cindy va a la escuela. ¿Con quién se reúne primero? A) Con Bobby → `SM1_029`; B) Con sus amistades → `SM1_030`.
029. Sus amistades hablan de la muerte de Drew. ¿Qué hace Cindy? A) Escucha las noticias → `SM1_030`; B) Pregunta qué saben los demás → `SM1_031`.
030. La prensa rodea la escuela. ¿Qué decide hacer Cindy? A) Evitar las cámaras → `SM1_031`; B) Averiguar qué está pasando → `SM1_032`.

## 4. Escuela y nota amenazante — `escuela_nota.png`

031. Gail Hailstorm cubre el caso en la escuela. ¿Cómo reacciona Cindy? A) Se mantiene lejos de la reportera → `SM1_032`; B) Se queda observando la cobertura → `SM1_033`.
032. El grupo se reúne en el campus. ¿Qué cuenta Cindy? A) Que está preocupada por Drew → `SM1_033`; B) Que algo no le cuadra de la fecha → `SM1_034`.
033. Cindy recuerda la noche del accidente del año anterior. ¿Qué propone? A) Hablar con el grupo en privado → `SM1_034`; B) Ir con la policía → `SM1_035`.
034. Sus amistades no reaccionan igual a la noticia. ¿A quién escucha Cindy? A) A quien quiere confesar → `SM1_035`; B) A quien teme meterse en problemas → `SM1_036`.
035. Cindy recibe una nota en la escuela. ¿Qué hace? A) La lee de inmediato → `SM1_036`; B) Se la enseña a una amistad → `SM1_037`.
036. El mensaje da a entender que alguien conoce su secreto. ¿Qué decide Cindy? A) Guardarlo por ahora → `SM1_037`; B) Buscar quién lo dejó → `SM1_038`.
037. Cindy mira hacia el exterior y ve una figura enmascarada. ¿Qué hace? A) Llama la atención de alguien → `SM1_038`; B) Sigue observando para confirmar → `SM1_039`.
038. La figura ya no está a la vista. ¿Qué hace Cindy? A) Se lo cuenta a sus amigos → `SM1_039`; B) Se concentra en llegar a clase → `SM1_040`.
039. En clase, Cindy intenta seguir la lección. ¿Qué la distrae? A) La nota → `SM1_040`; B) La imagen del asesino afuera → `SM1_041`.
040. Sale de clase con más dudas. ¿A quién busca? A) A Bobby → `SM1_041`; B) A Brenda y Shorty → `SM1_042`.

## 5. Greg, Ray y el equipo — `vestidor_futbol.png`

041. Greg encuentra una fotografía comprometedora en su casillero. ¿Qué hace? A) Se la muestra al grupo → `SM1_042`; B) Busca quién pudo dejarla → `SM1_043`.
042. Greg sospecha de Ray. ¿Cómo lo aborda? A) Le pregunta directamente → `SM1_043`; B) Se lo comenta primero a Cindy → `SM1_044`.
043. Ray niega haber puesto la foto. ¿Qué hace Greg? A) Sigue discutiendo → `SM1_044`; B) Se aparta para calmarse → `SM1_045`.
044. La discusión puede convertirse en pelea. ¿Qué hace el grupo? A) Se interpone → `SM1_045`; B) Deja que Greg y Ray se expliquen → `SM1_046`.
045. Greg cree que alguien sabe lo del accidente. ¿Qué le pide a Cindy? A) Que no hable con la policía → `SM1_046`; B) Que ayude a descubrir quién los amenaza → `SM1_047`.
046. Cindy propone contar la verdad. ¿Qué responde Greg? A) Se niega por miedo → `SM1_047`; B) Considera hablar con los demás primero → `SM1_048`.
047. El grupo debe decidir si busca ayuda. ¿Qué ruta toma? A) Consultar a la policía → `SM1_048`; B) Mantener el asunto entre ellos → `SM1_049`.
048. La tensión sigue mientras termina la práctica. ¿Qué hace Cindy? A) Se marcha con Bobby → `SM1_049`; B) Se queda con Brenda → `SM1_050`.
049. Se acerca la competencia de Buffy. ¿Qué decide el grupo? A) Ir a apoyarla → `SM1_050`; B) Llegar por separado → `SM1_051`.
050. Greg también se dirige al evento. ¿Qué hace Cindy antes de ir? A) Revisa que sus amistades estén bien → `SM1_051`; B) Guarda la nota amenazante → `SM1_052`.

## 6. Concurso de Buffy y muerte de Greg — `concurso_buffy.png`

051. Buffy se prepara para salir al escenario. ¿Qué hace Cindy? A) La anima desde el público → `SM1_052`; B) Se queda pendiente de Greg → `SM1_053`.
052. Empieza la presentación de Buffy. ¿Qué observa Cindy? A) La actuación → `SM1_053`; B) El movimiento entre bastidores → `SM1_054`.
053. Greg está entre el público y el asesino aparece. ¿Qué hace Cindy? A) Intenta avisar a los demás → `SM1_054`; B) Busca una salida segura → `SM1_055`.
054. Buffy interpreta las señales como parte de su actuación. ¿Cómo reacciona Cindy? A) Le pide que baje del escenario → `SM1_055`; B) Llama la atención del público → `SM1_056`.
055. Greg queda fuera de la vista de Cindy. ¿Qué intenta hacer? A) Localizarlo → `SM1_056`; B) Mantenerse cerca de sus amigos → `SM1_057`.
056. La presentación continúa pese al peligro. ¿Qué hace el público? A) Sigue mirando a Buffy → `SM1_057`; B) Empieza a notar la confusión → `SM1_058`.
057. Buffy gana el concurso. ¿Qué hace Cindy? A) Busca a Greg entre el público → `SM1_058`; B) Se acerca a Buffy → `SM1_059`.
058. La desaparición de Greg empieza a notarse. ¿Qué hace el grupo? A) Busca ayuda en el lugar → `SM1_059`; B) Se retira con Buffy → `SM1_060`.
059. Cindy vuelve a casa después del concurso. ¿Qué prepara? A) Tener el teléfono a mano → `SM1_060`; B) Asegurar puertas y ventanas → `SM1_061`.
060. La casa queda en silencio. ¿Qué hace Cindy? A) Espera a Bobby → `SM1_061`; B) Revisa si alguien está afuera → `SM1_062`.

## 7. Ataque en casa y arresto de Bobby — `cindy_casa.png`

061. Cindy está sola cuando nota algo extraño. ¿Qué revisa? A) La entrada → `SM1_062`; B) Las habitaciones → `SM1_063`.
062. El asesino aparece dentro de la casa. ¿Qué hace Cindy? A) Intenta salir → `SM1_063`; B) Se esconde y busca el teléfono → `SM1_064`.
063. Cindy llama a la policía durante el ataque. ¿Qué hace mientras espera? A) Se mantiene en movimiento → `SM1_064`; B) Busca un lugar donde resguardarse → `SM1_065`.
064. La presencia del asesino desaparece antes de que llegue ayuda. ¿Qué hace Cindy? A) Espera a la policía → `SM1_065`; B) Sale a pedir ayuda → `SM1_066`.
065. Bobby llega a la casa. ¿Cómo lo recibe Cindy? A) Le cuenta que la atacaron → `SM1_066`; B) Le pregunta dónde estuvo → `SM1_067`.
066. La policía registra a Bobby y encuentra objetos sospechosos. ¿Qué hace Cindy? A) Explica lo que pasó → `SM1_067`; B) Pide que revisen también la casa → `SM1_068`.
067. Bobby es detenido. ¿Qué hace Cindy? A) Coopera con los agentes → `SM1_068`; B) Trata de entender qué encontraron → `SM1_069`.
068. Cindy queda bajo protección de Buffy y Doofy. ¿Qué decide? A) Aceptar ir con ellos → `SM1_069`; B) Pedir que la acompañen a revisar su casa → `SM1_070`.
069. En casa de Buffy, Cindy intenta descansar. ¿Qué hace al sonar el teléfono? A) Contesta → `SM1_070`; B) Pide a Buffy que lo haga → `SM1_071`.
070. La llamada vuelve a inquietar a Cindy. ¿Qué hace después? A) Se queda cerca de Doofy y Buffy → `SM1_071`; B) Intenta averiguar quién llamó → `SM1_072`.

## 8. Salida de Bobby y Buffy en los vestidores — `buffy_vestidor.png`

071. Llega el día siguiente y Bobby sale de la cárcel. ¿Cómo lo recibe Cindy? A) Le pregunta por el arresto → `SM1_072`; B) Se alegra de verlo → `SM1_073`.
072. Bobby intenta explicar su situación. ¿Qué hace Cindy? A) Escucha su versión → `SM1_073`; B) Mantiene distancia → `SM1_074`.
073. Buffy se queda sola en el vestidor. ¿Qué hace? A) Termina de arreglarse → `SM1_074`; B) Revisa si queda alguien en el lugar → `SM1_075`.
074. El asesino entra al vestidor. ¿Cómo reacciona Buffy? A) Le habla como si fuera una broma → `SM1_075`; B) Busca una salida → `SM1_076`.
075. Buffy intenta ganar tiempo conversando. ¿Qué hace el asesino? A) Se acerca → `SM1_076`; B) La observa desde lejos → `SM1_077`.
076. Buffy busca un teléfono o ayuda. ¿Qué hace primero? A) Sale del vestidor → `SM1_077`; B) Llama la atención de alguien → `SM1_078`.
077. El ataque continúa fuera de la vista de Cindy. ¿Qué hace el juego? A) Regresa a Cindy y Bobby → `SM1_078`; B) Sigue la búsqueda de Buffy → `SM1_079`.
078. Cindy nota que Buffy no aparece. ¿Qué hace? A) Le pregunta a Doofy → `SM1_079`; B) Va a buscarla → `SM1_080`.
079. El grupo comprende que Buffy está en peligro. ¿A quién busca Cindy? A) A las autoridades → `SM1_080`; B) A Bobby para que la acompañe → `SM1_081`.
080. La búsqueda no resuelve el peligro. ¿A qué sigue la historia? A) A la investigación de Gail → `SM1_081`; B) A la salida de Cindy y Bobby → `SM1_082`.

## 9. Gail, Kenny y Heather — `gail_kenny_noche.png`

081. Gail y Kenny preparan una cobertura nocturna. ¿Qué prioriza Gail? A) Conseguir imágenes del asesino → `SM1_082`; B) Mantenerse cerca de Kenny → `SM1_083`.
082. Llegan a un lugar apartado donde hay adolescentes. ¿Qué hace Gail? A) Busca un punto para grabar → `SM1_083`; B) Pregunta quién está allí → `SM1_084`.
083. Heather aparece en el lugar. ¿Qué hace Gail? A) La incluye en la grabación → `SM1_084`; B) Advierte que alguien podría estar cerca → `SM1_085`.
084. El asesino se acerca a Heather. ¿Qué hace el equipo? A) Sigue grabando → `SM1_085`; B) Intenta ponerse a salvo → `SM1_086`.
085. Kenny filma el ataque. ¿Qué hace Gail? A) Se queda con él → `SM1_086`; B) Busca una salida → `SM1_087`.
086. El asesino persigue a Gail y Kenny. ¿Qué ruta toman? A) Hacia los árboles → `SM1_087`; B) Hacia el vehículo → `SM1_088`.
087. La cámara registra el miedo de Gail. ¿Qué hace ella? A) Continúa hablando a la cámara → `SM1_088`; B) La baja para correr → `SM1_089`.
088. Kenny queda atrás durante la huida. ¿Qué hace Gail? A) Regresa por él → `SM1_089`; B) Busca ayuda → `SM1_090`.
089. Gail graba un mensaje dirigido a la familia de Kenny. ¿Qué hace con la cámara? A) Mantiene la grabación → `SM1_090`; B) La aparta y busca dónde esconderse → `SM1_091`.
090. La secuencia de la reportera termina. ¿A dónde pasa el juego? A) Al cine con Ray y Brenda → `SM1_091`; B) A la fiesta de Cindy → `SM1_092`.

## 10. Ray y Brenda en el cine — `cine_brenda.png`

091. Ray y Brenda llegan al cine. ¿Qué hacen primero? A) Entran a la sala → `SM1_092`; B) Se quedan comentando la película → `SM1_093`.
092. Brenda habla durante la función. ¿Qué hace Ray? A) Le pide que baje la voz → `SM1_093`; B) Sigue viendo la pantalla → `SM1_094`.
093. Otros espectadores se molestan. ¿Qué hace Brenda? A) Sigue comentando → `SM1_094`; B) Se concentra en la película → `SM1_095`.
094. Ray va al baño. ¿Qué hace Brenda? A) Se queda en la sala → `SM1_095`; B) Sale un momento también → `SM1_096`.
095. Ray nota a alguien en el cubículo. ¿Qué hace? A) Se acerca para averiguar → `SM1_096`; B) Se aleja del cubículo → `SM1_097`.
096. Ray resulta herido en el baño. ¿Qué hace el juego? A) Vuelve con Brenda → `SM1_097`; B) Sigue la escena desde el pasillo → `SM1_098`.
097. Brenda sigue interrumpiendo la película. ¿Qué hace el público? A) Le pide que pare → `SM1_098`; B) Se cambia de asiento → `SM1_099`.
098. El asesino entra a la sala. ¿Qué hace Brenda? A) Intenta salir → `SM1_099`; B) Cree que la situación es parte de la función → `SM1_100`.
099. Los espectadores se vuelven contra Brenda. ¿Qué hace ella? A) Trata de negociar → `SM1_100`; B) Busca otra salida → `SM1_101`.
100. La secuencia del cine termina con la muerte de Brenda. ¿A dónde continúa el juego? A) A la fiesta de Cindy → `SM1_101`; B) A la casa de Shorty → `SM1_102`.

## 11. Fiesta en casa de Cindy — `fiesta_cindy.png`

101. Cindy organiza una fiesta para no quedarse sola. ¿A quién invita primero? A) A sus amigos → `SM1_102`; B) A sus compañeros de escuela → `SM1_103`.
102. La casa se llena de invitados. ¿Qué hace Cindy? A) Se mantiene cerca de la entrada → `SM1_103`; B) Recorre la casa para revisar que todo esté bien → `SM1_104`.
103. Tina va al garaje por cerveza. ¿Qué hace Cindy? A) Le ofrece acompañarla → `SM1_104`; B) Se queda con los invitados → `SM1_105`.
104. Tina tarda en volver. ¿Qué hace el grupo? A) Alguien va a buscarla → `SM1_105`; B) Esperan un poco más → `SM1_106`.
105. La fiesta continúa mientras Cindy intenta relajarse. ¿Qué hace? A) Busca a Bobby → `SM1_106`; B) Pregunta por Tina → `SM1_107`.
106. El ruido tapa sonidos de otras habitaciones. ¿Qué hace Cindy? A) Baja la música → `SM1_107`; B) Le pide a alguien que revise la casa → `SM1_108`.
107. Bobby propone subir a solas con Cindy. ¿Qué decide ella? A) Aceptar → `SM1_108`; B) Quedarse un poco más con sus amigos → `SM1_109`.
108. Cindy y Bobby suben las escaleras. ¿Qué hace Cindy? A) Habla primero con él → `SM1_109`; B) Revisa que la puerta quede cerrada → `SM1_110`.
109. Abajo, la fiesta sigue. ¿Qué quiere hacer el juego? A) Volver con Cindy y Bobby → `SM1_110`; B) Seguir a Shorty en el sótano → `SM1_111`.
110. Cindy intenta decidir si puede confiar en Bobby. ¿Qué hace? A) Le pregunta por el arresto → `SM1_111`; B) Le pide que deje de presionarla → `SM1_112`.

## 12. Cindy y Bobby arriba — `cindy_bobby_arriba.png`

111. Cindy y Bobby están a solas. ¿Qué propone Cindy? A) Hablar antes de cualquier otra cosa → `SM1_112`; B) Dejarse llevar por el momento → `SM1_113`.
112. Bobby insiste en acercarse. ¿Qué hace Cindy? A) Marca un límite → `SM1_113`; B) Cambia el tono de la conversación → `SM1_114`.
113. Cindy se siente más segura por un momento. ¿Qué hace? A) Continúa la cita → `SM1_114`; B) Se detiene al oír algo abajo → `SM1_115`.
114. La escena cambia a la amenaza que ronda la casa. ¿Qué hace el juego? A) Baja al sótano → `SM1_115`; B) Se queda con Cindy → `SM1_116`.
115. Un ruido interrumpe la intimidad. ¿Qué hace Cindy? A) Pregunta quién está abajo → `SM1_116`; B) Busca la salida de la habitación → `SM1_117`.
116. Bobby dice que está herido más tarde en la noche. ¿Qué hace Cindy? A) Trata de ayudarlo → `SM1_117`; B) Busca primero un teléfono → `SM1_118`.
117. Cindy encuentra un arma en un cajón. ¿Qué hace? A) La toma para protegerse → `SM1_118`; B) Busca a otra persona antes de usarla → `SM1_119`.
118. Shorty aparece desde abajo para advertir del asesino. ¿Qué hace Cindy? A) Le pide que se acerque → `SM1_119`; B) Le advierte que no entre → `SM1_120`.
119. Bobby apunta a Shorty. ¿Qué intenta Cindy? A) Interponerse → `SM1_120`; B) Pedirle a Bobby que baje el arma → `SM1_121`.
120. Cindy y Shorty deben reaccionar al disparo. ¿Qué hace Cindy después? A) Mantiene el arma a mano → `SM1_121`; B) Busca a los demás invitados → `SM1_122`.

## 13. Shorty y el sótano — `shorty_sotano.png`

121. Shorty está con sus amigos en el sótano. ¿Qué hacen al oír el teléfono? A) Contestan → `SM1_122`; B) Ignoran la llamada → `SM1_123`.
122. Una voz responde desde el otro lado. ¿Qué hace Shorty? A) Sigue la conversación → `SM1_123`; B) Pregunta quién está llamando → `SM1_124`.
123. El asesino aparece en el sótano. ¿Qué hacen los amigos? A) Se quedan conversando con él → `SM1_124`; B) Intentan salir → `SM1_125`.
124. La situación parece una reunión absurda. ¿Qué hace Shorty? A) Se sienta con el visitante → `SM1_125`; B) Vigila la puerta → `SM1_126`.
125. El asesino pasa de bromear a atacar. ¿Qué hace Shorty? A) Se esconde → `SM1_126`; B) Corre hacia las escaleras → `SM1_127`.
126. Shorty queda solo entre sus amigos. ¿Qué hace? A) Busca si alguien sobrevivió → `SM1_127`; B) Sube para avisar a Cindy → `SM1_128`.
127. Shorty llega arriba y advierte que el asesino está en la casa. ¿A quién busca primero? A) A Cindy → `SM1_128`; B) A Bobby → `SM1_129`.
128. La advertencia de Shorty coincide con el disparo de Bobby. ¿Qué hace Cindy? A) Revisa a Shorty → `SM1_129`; B) Se enfoca en Bobby → `SM1_130`.
129. Cindy sospecha que algo no cuadra con Bobby. ¿Qué hace? A) Le exige una explicación → `SM1_130`; B) Se aleja y busca ayuda → `SM1_131`.
130. Ray llega a la casa y revela que sigue vivo. ¿Qué hace Cindy? A) Le pide que explique su aparición → `SM1_131`; B) Mantiene distancia de ambos → `SM1_132`.

## 14. Confrontación y revelación — `cocina_revelacion.png`

131. Bobby y Ray admiten que tienen un plan contra Cindy. ¿Qué hace ella? A) Gana tiempo hablando → `SM1_132`; B) Busca un camino para escapar → `SM1_133`.
132. Bobby explica su resentimiento por la relación. ¿Qué hace Cindy? A) Lo confronta → `SM1_133`; B) Pregunta por qué Ray está involucrado → `SM1_134`.
133. Ray contradice a Bobby sobre su relación. ¿Qué hace Cindy? A) Usa la discusión para apartarse → `SM1_134`; B) Se mantiene alerta → `SM1_135`.
134. Ray se vuelve contra Bobby. ¿Qué hace Cindy? A) Se protege detrás de un mueble → `SM1_135`; B) Busca alcanzar la puerta → `SM1_136`.
135. El asesino aparece durante el enfrentamiento. ¿Qué hace Cindy? A) Se enfrenta a la figura enmascarada → `SM1_136`; B) Intenta escapar de la habitación → `SM1_137`.
136. Cindy pelea con el asesino en la casa. ¿Cómo responde? A) Esquiva sus ataques → `SM1_137`; B) Busca cualquier objeto cercano → `SM1_138`.
137. La pelea continúa entre muebles y pasillos. ¿Qué hace Cindy? A) Mantiene la distancia → `SM1_138`; B) Aprovecha un descuido para contraatacar → `SM1_139`.
138. Cindy consigue sacar al asesino por una ventana. ¿Qué hace después? A) Comprueba si sigue afuera → `SM1_139`; B) Busca a Ray y Bobby → `SM1_140`.
139. La policía llega, pero el asesino ya no está. ¿Qué hace Cindy? A) Cuenta lo que ocurrió → `SM1_140`; B) Revisa que no haya alguien más en la casa → `SM1_141`.
140. En la estación, Cindy habla con el sheriff. ¿Qué dato ayuda a reconsiderar el caso? A) La identidad del hombre atropellado → `SM1_141`; B) Las pistas relacionadas con Doofy → `SM1_142`.

## 15. Estación, Doofy y cierre — `estacion_final.png`

141. Cindy y el sheriff repasan quién podría ser el asesino. ¿Qué sospecha Cindy? A) Que Doofy oculta algo → `SM1_142`; B) Que el hombre del accidente sigue involucrado → `SM1_143`.
142. La evidencia apunta a Doofy. ¿Qué hace Cindy? A) Busca al oficial → `SM1_143`; B) Se queda con el sheriff → `SM1_144`.
143. Doofy ya no está en la estación. ¿Qué hace el sheriff? A) Sale a buscarlo → `SM1_144`; B) Revisa las pistas que dejó → `SM1_145`.
144. Gail aparece relacionada con la huida de Doofy. ¿Qué hace Cindy? A) Intenta advertir al sheriff → `SM1_145`; B) Sale a seguirlos → `SM1_146`.
145. Cindy encuentra pertenencias del asesino en la calle. ¿Qué revisa? A) La máscara → `SM1_146`; B) El contenido de la mochila → `SM1_147`.
146. Cindy comprende que el asesino escapó. ¿Qué hace? A) Llama al sheriff → `SM1_147`; B) Mira hacia la calle para localizarlo → `SM1_148`.
147. Cindy queda sola en la vía. ¿Qué hace al ver un vehículo acercarse? A) Se aparta → `SM1_148`; B) Intenta llamar la atención del conductor → `SM1_149`.
148. El vehículo no reduce la velocidad. ¿Qué hace Cindy? A) Corre hacia la acera → `SM1_149`; B) Se queda junto a la mochila → `SM1_150`.
149. La escena final de Cindy cierra su ruta. ¿Qué muestra el juego después? A) Cierre de la película 1 → `SM1_FIN`; B) Continuación compartida con la película 2 → `SM1_FIN`.
150. Última decisión de esta ruta. ¿Cómo termina el capítulo? A) Mostrar el cierre → `SM1_FIN`; B) Regresar al menú de películas → `SM1_FIN`.

## Nota de implementación

Cada fila se puede convertir a la forma del ejemplo:

```python
"SM1_001": {
    "pregunta": "Suena el teléfono y Drew está sola. ¿Cómo responde?",
    "imagen": "drew_llamada.png",
    "opciones": [
        ("Contesta con cautela", "SM1_002"),
        ("Busca primero quién llama", "SM1_003"),
    ],
},
```

Las 15 capturas sugeridas corresponden a los 15 encabezados. Verifiquen el orden y la disponibilidad de cada momento con la edición de película que usarán antes de capturar; el plan no fija tiempos ni presupone que los cortes de todas las ediciones coincidan.
