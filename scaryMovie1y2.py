import tkinter as tk
from tkinter import ttk
from pathlib import Path
from PIL import Image, ImageOps, ImageTk

from ruta_scary_movie_2 import construir_ruta

CARPETA = Path(__file__).parent
PUNTOS_PARA_FINAL = {"pruebas": 8, "equipo": 9, "pistas_sm1": 4, "apoyo_sm1": 4}

# Cada elemento contiene la pregunta y el texto de sus dos botones.
PREGUNTAS = [
    ("¿Responde la llamada o cuelga?", "Responde", "Cuelga"),
    ("¿Pregunta quién llama o le sigue la conversación?", "Pregunta quién llama", "Le sigue la conversación"),
    ("¿Enciende las luces o deja la casa a oscuras?", "Enciende las luces", "Deja la casa a oscuras"),
    ("¿Busca a sus padres o se queda sola?", "Busca a sus padres", "Se queda sola"),
    ("¿Se acerca a la ventana o se aleja?", "Se acerca a la ventana", "Se aleja"),
    ("¿Agarra un objeto para defenderse o busca el teléfono?", "Agarra un objeto", "Busca el teléfono"),
    ("¿Llama a la policía o a una amiga?", "Llama a la policía", "Llama a una amiga"),
    ("¿Va hacia la puerta o se esconde?", "Va hacia la puerta", "Se esconde"),
    ("¿Contesta con una broma o habla en serio?", "Contesta con una broma", "Habla en serio"),
    ("¿Sigue hablando con el desconocido o termina la llamada?", "Sigue hablando", "Termina la llamada"),

    ("¿Corre hacia la puerta principal o busca otra salida?", "Corre a la puerta principal", "Busca otra salida"),
    ("¿Se enfrenta al asesino o intenta distraerlo?", "Se enfrenta al asesino", "Intenta distraerlo"),
    ("¿Sale al patio o se encierra en una habitación?", "Sale al patio", "Se encierra en una habitación"),
    ("¿Pide ayuda a gritos o intenta escapar en silencio?", "Pide ayuda a gritos", "Escapa en silencio"),
    ("¿Se esconde o sigue corriendo?", "Se esconde", "Sigue corriendo"),
    ("¿Cruza hacia la calle o busca refugio en la casa?", "Cruza hacia la calle", "Busca refugio en la casa"),
    ("¿Se lleva el teléfono o lo deja atrás?", "Se lleva el teléfono", "Lo deja atrás"),
    ("¿Busca a un vecino o intenta escapar sola?", "Busca a un vecino", "Intenta escapar sola"),
    ("¿Se detiene al ver que se acerca un coche o sigue corriendo?", "Se detiene", "Sigue corriendo"),
    ("¿Intenta esquivar el coche o pedirle ayuda al conductor?", "Esquiva el coche", "Pide ayuda al conductor"),

    ("¿Cindy deja entrar a Bobby o habla con él desde la ventana?", "Lo deja entrar", "Habla desde la ventana"),
    ("¿Le pregunta por qué vino o escucha lo que quiere decir?", "Le pregunta por qué vino", "Escucha lo que quiere decir"),
    ("¿Le cuenta que está preocupada o finge estar tranquila?", "Le cuenta que está preocupada", "Finge estar tranquila"),
    ("¿Habla de su relación o cambia el tema?", "Habla de su relación", "Cambia el tema"),
    ("¿Le pregunta qué piensa de lo ocurrido con Drew o evita el tema?", "Pregunta por Drew", "Evita el tema"),
    ("¿Le pide que se quede o que se vaya?", "Le pide que se quede", "Le pide que se vaya"),
    ("¿Acepta salir con él o propone verse con el grupo?", "Acepta salir con él", "Propone verse con el grupo"),
    ("¿Le cree cuando dice que todo está bien o empieza a sospechar?", "Le cree", "Empieza a sospechar"),
    ("¿Le cuenta un secreto o se lo guarda?", "Le cuenta un secreto", "Se lo guarda"),
    ("¿Se despide con calma o termina la conversación rápidamente?", "Se despide con calma", "Termina rápido la conversación"),

    ("¿Cindy habla con Gail o evita las cámaras?", "Habla con Gail", "Evita las cámaras"),
    ("¿Le cuenta a Gail lo que sabe o le da una respuesta breve?", "Le cuenta lo que sabe", "Da una respuesta breve"),
    ("¿Pide privacidad o acepta la entrevista?", "Pide privacidad", "Acepta la entrevista"),
    ("¿Busca a Brenda o se queda con sus compañeros?", "Busca a Brenda", "Se queda con sus compañeros"),
    ("¿Le pregunta a Ray qué opina de la noticia o cambia de tema?", "Pregunta a Ray", "Cambia de tema"),
    ("¿Lee el periódico o lo deja a un lado?", "Lee el periódico", "Lo deja a un lado"),
    ("¿Le pregunta a un profesor qué está pasando o no se involucra?", "Pregunta al profesor", "No se involucra"),
    ("¿Se queda cerca de la prensa o se aleja?", "Se queda cerca", "Se aleja"),
    ("¿Le cuenta al grupo que está asustada o lo oculta?", "Lo cuenta al grupo", "Lo oculta"),
    ("¿Acepta que Gail la siga o se marcha por otro lado?", "Acepta que Gail la siga", "Se marcha por otro lado"),

    ("¿Cindy les cuenta que teme que el grupo esté en peligro o se queda callada?", "Les cuenta su temor", "Se queda callada"),
    ("¿Pregunta quién más recuerda el accidente o evita hablar del pasado?", "Pregunta por el accidente", "Evita el pasado"),
    ("¿Le pregunta a Bobby dónde estuvo o confía en él?", "Pregunta dónde estuvo", "Confía en él"),
    ("¿Le pide a Ray que la acompañe o busca a Brenda?", "Pide a Ray que la acompañe", "Busca a Brenda"),
    ("¿Propone que permanezcan juntos o que cada quien siga su camino?", "Permanecen juntos", "Cada quien sigue su camino"),
    ("¿Busca información en la escuela o llama a alguien?", "Busca información", "Llama a alguien"),
    ("¿Le cuenta a Shorty lo que está pasando o lo deja fuera?", "Se lo cuenta a Shorty", "Lo deja fuera"),
    ("¿Le pide ayuda a Greg o no confía en él?", "Pide ayuda a Greg", "No confía en él"),
    ("¿Avisa a Buffy de sus sospechas o espera a verla?", "Avisa a Buffy", "Espera a verla"),
    ("¿Guarda una nota amenazante o la muestra al grupo?", "Guarda la nota", "La muestra al grupo"),

    ("¿Cindy entra al cine con Brenda o se detiene a mirar la cartelera?", "Entra con Brenda", "Mira la cartelera"),
    ("¿Se sienta junto a Brenda o cerca de la salida?", "Se sienta junto a Brenda", "Se sienta cerca de la salida"),
    ("¿Le pide que deje de hablar o se ríe con ella?", "Le pide que pare", "Se ríe con ella"),
    ("¿Se concentra en la película o vigila el lugar?", "Ve la película", "Vigila el lugar"),
    ("¿Sale a revisar un ruido o busca al encargado?", "Revisa el ruido", "Busca al encargado"),
    ("¿Va a comprar comida o se queda en la sala?", "Va a comprar comida", "Se queda en la sala"),
    ("¿Busca a Brenda si se separan o espera a que vuelva?", "Busca a Brenda", "Espera a que vuelva"),
    ("¿Avisa al personal de seguridad o intenta resolverlo por su cuenta?", "Avisa a seguridad", "Lo resuelve por su cuenta"),
    ("¿Sale por la puerta principal o busca otra salida?", "Sale por la puerta principal", "Busca otra salida"),
    ("¿Espera a Brenda dentro de la sala o en el vestíbulo?", "Espera en la sala", "Espera en el vestíbulo"),

    ("¿Le enseña la nota a Brenda o se la guarda?", "Se la enseña a Brenda", "Se la guarda"),
    ("¿Le cuenta a Bobby lo que vio o espera?", "Se lo cuenta a Bobby", "Espera"),
    ("¿Mira por la ventana o se aleja de ella?", "Mira por la ventana", "Se aleja de la ventana"),
    ("¿Avisa a un profesor o busca a sus amigos?", "Avisa a un profesor", "Busca a sus amigos"),
    ("¿Llama a la policía o piensa que puede ser una broma?", "Llama a la policía", "Piensa que es una broma"),
    ("¿Sale a revisar el exterior o se queda dentro?", "Revisa el exterior", "Se queda dentro"),
    ("¿Sigue al sospechoso o vuelve con el grupo?", "Sigue al sospechoso", "Vuelve con el grupo"),
    ("¿Guarda la nota como evidencia o la deja en el pupitre?", "Guarda la nota", "La deja en el pupitre"),
    ("¿Le pregunta a Gail si sabe algo o la evita?", "Pregunta a Gail", "Evita a Gail"),
    ("¿Se va de la escuela acompañada o sola?", "Se va acompañada", "Se va sola"),

    ("¿Cindy acompaña a Buffy antes del concurso o la saluda desde el público?", "Acompaña a Buffy", "La saluda desde el público"),
    ("¿Se sienta cerca del escenario o cerca de la salida?", "Cerca del escenario", "Cerca de la salida"),
    ("¿Mira el espectáculo o vigila al público?", "Mira el espectáculo", "Vigila al público"),
    ("¿Le hace una seña a Buffy o espera a que termine?", "Le hace una seña", "Espera a que termine"),
    ("¿Avisa al organizador si algo le parece raro o no interrumpe?", "Avisa al organizador", "No interrumpe"),
    ("¿Busca a Greg entre el público o se queda con Brenda?", "Busca a Greg", "Se queda con Brenda"),
    ("¿Sube al escenario para ayudar a Buffy o busca ayuda?", "Sube al escenario", "Busca ayuda"),
    ("¿Usa el micrófono para alertar a todos o se lo entrega al organizador?", "Usa el micrófono", "Lo entrega al organizador"),
    ("¿Espera noticias de Buffy o vuelve a reunirse con el grupo?", "Espera noticias", "Vuelve con el grupo"),
    ("¿Espera a que el lugar se vacíe o se marcha de inmediato?", "Espera a que se vacíe", "Se marcha de inmediato"),

    ("¿Cindy llama a la policía o a sus amigos?", "Llama a la policía", "Llama a sus amigos"),
    ("¿Se esconde o intenta salir de la casa?", "Se esconde", "Intenta salir"),
    ("¿Revisa el pasillo o se queda en una habitación?", "Revisa el pasillo", "Se queda en una habitación"),
    ("¿Enciende las luces o usa una linterna?", "Enciende las luces", "Usa una linterna"),
    ("¿Abre la puerta al oír un ruido o espera?", "Abre la puerta", "Espera"),
    ("¿Busca a Bobby o llama a Brenda?", "Busca a Bobby", "Llama a Brenda"),
    ("¿Se lleva el teléfono o busca algo para defenderse?", "Se lleva el teléfono", "Busca algo para defenderse"),
    ("¿Sale por la puerta principal o busca una ventana?", "Sale por la puerta", "Busca una ventana"),
    ("¿Grita para pedir ayuda o trata de no hacer ruido?", "Grita pidiendo ayuda", "No hace ruido"),
    ("¿Permanece en casa o huye a la calle?", "Permanece en casa", "Huye a la calle"),

    ("¿Cindy cree que Bobby es culpable o duda de la acusación?", "Cree que es culpable", "Duda de la acusación"),
    ("¿Le pregunta a Bobby qué pasó o espera a hablar con la policía?", "Pregunta a Bobby", "Espera a la policía"),
    ("¿Avisa a Brenda del arresto o va sola a la comisaría?", "Avisa a Brenda", "Va sola a la comisaría"),
    ("¿Pide que lo dejen hablar o se mantiene al margen?", "Pide que lo dejen hablar", "Se mantiene al margen"),
    ("¿Pregunta a la policía por las pruebas o guarda silencio?", "Pregunta por las pruebas", "Guarda silencio"),
    ("¿Se queda esperando noticias o vuelve a casa?", "Espera noticias", "Vuelve a casa"),
    ("¿Confía en la llamada que cambia la situación o sospecha que es una trampa?", "Confía en la llamada", "Sospecha una trampa"),
    ("¿Habla con Bobby cuando lo liberan o se aleja de él?", "Habla con Bobby", "Se aleja de él"),
    ("¿Le pregunta por el cuchillo o por dónde estuvo?", "Pregunta por el cuchillo", "Pregunta dónde estuvo"),
    ("¿Se marcha con Bobby o llama a uno de sus amigos?", "Se marcha con Bobby", "Llama a un amigo"),

    ("¿Buffy revisa el vestidor o sale al pasillo?", "Revisa el vestidor", "Sale al pasillo"),
    ("¿Pide ayuda a Cindy o intenta resolverlo sola?", "Pide ayuda a Cindy", "Lo resuelve sola"),
    ("¿Se enfrenta a quien aparece o intenta escapar?", "Se enfrenta", "Intenta escapar"),
    ("¿Busca una salida o se esconde?", "Busca una salida", "Se esconde"),
    ("¿Avisa a un profesor o a una amiga?", "Avisa a un profesor", "Avisa a una amiga"),
    ("¿Enciende la luz o avanza con cuidado?", "Enciende la luz", "Avanza con cuidado"),
    ("¿Regresa por sus cosas o sale de inmediato?", "Regresa por sus cosas", "Sale de inmediato"),
    ("¿Busca a Cindy o a Greg?", "Busca a Cindy", "Busca a Greg"),
    ("¿Cierra la puerta o la deja abierta para escapar?", "Cierra la puerta", "La deja abierta"),
    ("¿Se queda en la escuela o intenta salir?", "Se queda en la escuela", "Intenta salir"),

    ("¿Cindy espera afuera o entra a buscar a Ray?", "Espera afuera", "Entra a buscar a Ray"),
    ("¿Le pregunta si está bien o le pide que salga?", "Pregunta si está bien", "Le pide que salga"),
    ("¿Avisa a los demás o guarda silencio?", "Avisa a los demás", "Guarda silencio"),
    ("¿Revisa si hay alguien más en el baño o se aleja?", "Revisa el baño", "Se aleja"),
    ("¿Llama a la policía o al personal de la escuela?", "Llama a la policía", "Llama al personal"),
    ("¿Busca a Shorty o a Brenda?", "Busca a Shorty", "Busca a Brenda"),
    ("¿Golpea la puerta o espera una respuesta?", "Golpea la puerta", "Espera una respuesta"),
    ("¿Entra sola o pide que alguien la acompañe?", "Entra sola", "Pide compañía"),
    ("¿Se queda vigilando el pasillo o va por ayuda?", "Vigila el pasillo", "Va por ayuda"),
    ("¿Vuelve con el grupo o espera a Ray?", "Vuelve con el grupo", "Espera a Ray"),

    ("¿Cindy se queda con el grupo o se aparta con Bobby?", "Se queda con el grupo", "Se aparta con Bobby"),
    ("¿Habla con Brenda o busca a Ray?", "Habla con Brenda", "Busca a Ray"),
    ("¿Le pregunta a Bobby por sus sospechas o intenta relajarse?", "Pregunta a Bobby", "Intenta relajarse"),
    ("¿Se queda en el centro de la fiesta o va a un lugar más tranquilo de la casa?", "Se queda en la fiesta", "Busca un lugar tranquilo"),
    ("¿Busca a Shorty o deja que siga con sus amigos?", "Busca a Shorty", "Lo deja con sus amigos"),
    ("¿Se queda en una habitación iluminada o revisa el ruido de la casa?", "Se queda en una habitación iluminada", "Revisa el ruido"),
    ("¿Cierra la puerta o deja una salida libre?", "Cierra la puerta", "Deja una salida libre"),
    ("¿Llama a alguien si se siente en peligro o espera?", "Llama a alguien", "Espera"),
    ("¿Se lleva el teléfono o lo deja con sus cosas?", "Se lleva el teléfono", "Lo deja con sus cosas"),
    ("¿Avisa al grupo de que se va a apartar o no dice nada?", "Avisa al grupo", "No dice nada"),

    ("¿Cindy escucha la explicación completa o los interrumpe?", "Escucha la explicación", "Los interrumpe"),
    ("¿Les pregunta por qué fingieron ser sospechosos o busca la salida?", "Pregunta por qué fingieron", "Busca la salida"),
    ("¿Les cree o piensa que todavía ocultan algo?", "Les cree", "Piensa que ocultan algo"),
    ("¿Se queda con Bobby y Ray o se aparta de ellos?", "Se queda con ellos", "Se aparta de ellos"),
    ("¿Avisa a los demás o intenta salir sin hacer ruido?", "Avisa a los demás", "Sale sin hacer ruido"),
    ("¿Se enfrenta al asesino o corre?", "Se enfrenta al asesino", "Corre"),
    ("¿Busca una puerta o se esconde?", "Busca una puerta", "Se esconde"),
    ("¿Pide ayuda a Bobby o a Ray?", "Pide ayuda a Bobby", "Pide ayuda a Ray"),
    ("¿Vuelve por Brenda o sigue hacia la salida?", "Vuelve por Brenda", "Sigue hacia la salida"),
    ("¿Se lleva alguna evidencia o escapa sin nada?", "Se lleva evidencia", "Escapa sin nada"),

    ("¿Cindy confronta a Doofy o trata de huir?", "Confronta a Doofy", "Trata de huir"),
    ("¿Busca a Gail o se dirige a la salida?", "Busca a Gail", "Va a la salida"),
    ("¿Avisa a la policía o intenta llamar a sus amigos?", "Avisa a la policía", "Llama a sus amigos"),
    ("¿Se queda para explicar lo ocurrido o corre?", "Se queda a explicarlo", "Corre"),
    ("¿Toma la carretera o busca refugio en una casa cercana?", "Toma la carretera", "Busca refugio"),
    ("¿Corre por la calle o intenta detener un coche?", "Corre por la calle", "Intenta detener un coche"),
    ("¿Se fija en el vehículo que se aproxima o sigue corriendo?", "Mira el vehículo", "Sigue corriendo"),
    ("¿Intenta pedir ayuda al conductor o se aparta?", "Pide ayuda al conductor", "Se aparta"),
    ("¿Mira hacia atrás o se concentra en escapar?", "Mira hacia atrás", "Se concentra en escapar"),
    ("Cindy ve a Doofy alejarse. Puede presentar sus pistas o pedir apoyo para salir. También puede seguirlo sola.", "Presentar las pistas", "Pedir apoyo"),
]

# Una captura por pregunta, seleccionada según la situación de cada bloque.
CAPTURAS_SM1 = (
    (1, 2, 1, 1, 2, 3, 2, 1, 2, 2),
    (4, 4, 5, 5, 5, 6, 4, 5, 6, 6),
    (7,) * 10,
    (8, 8, 8, 8, 10, 8, 8, 8, 8, 8),
    (8, 8, 9, 10, 8, 8, 8, 8, 8, 15),
    (11, 12, 13, 13, 12, 11, 13, 13, 11, 11),
    (15, 16, 17, 16, 16, 17, 17, 15, 16, 16),
    (18, 18, 19, 19, 20, 18, 20, 19, 18, 19),
    (22, 21, 21, 21, 21, 22, 22, 21, 23, 21),
    (24, 24, 24, 25, 25, 24, 25, 24, 25, 24),
    (26, 26, 27, 28, 28, 26, 28, 26, 26, 28),
    (26, 26, 26, 28, 28, 28, 26, 26, 28, 28),
    (29, 29, 31, 30, 30, 32, 32, 32, 32, 31),
    (32, 32, 33, 33, 34, 34, 34, 33, 34, 34),
    (35, 36, 35, 35, 35, 35, 35, 35, 35, 35),
)

CONTEXTOS_SM1 = (
    "Drew está sola en casa cuando un desconocido llama.",
    "La llamada termina y Drew se da cuenta de que alguien está dentro de la casa.",
    "Tras el ataque a Drew, la historia sigue a su compañera Cindy. Esa noche, Bobby aparece en su ventana.",
    "Al día siguiente, Gail cubre el caso de Drew afuera de la escuela.",
    "Cindy se reúne con su grupo cerca de la fuente. La noticia les recuerda un accidente del año pasado.",
    "Esa noche, Cindy y Brenda llegan al cine. Queda poco para que empiece la función.",
    "De vuelta en la escuela, Cindy recibe una nota que parece aludir al accidente.",
    "Más tarde se celebra el concurso de Buffy. Cindy llega a tiempo para verla subir al escenario.",
    "Al volver a casa, Cindy oye un ruido y sospecha que alguien entró.",
    "La policía detiene a Bobby. Cindy llega a la comisaría para entender qué pasó.",
    "En la escuela, Buffy se queda sola en el vestidor y oye pasos cerca.",
    "Cindy busca a Ray en el pasillo, junto a los baños de la escuela.",
    "Horas después, Cindy se reúne con sus amigos en la fiesta.",
    "La fiesta se dispersa. Bobby y Ray se quedan con Cindy y empiezan a explicar lo ocurrido.",
    "Tras salir de la casa, Cindy llega a la comisaría y empieza a sospechar de Doofy.",
)

# Número de pregunta, opción que cuenta y tipo de avance.
DECISIONES_SM1 = {
    28: (1, "pistas_sm1"), 32: (0, "pistas_sm1"), 34: (0, "apoyo_sm1"),
    39: (0, "apoyo_sm1"), 42: (0, "pistas_sm1"), 45: (0, "apoyo_sm1"),
    57: (0, "apoyo_sm1"), 58: (0, "apoyo_sm1"), 61: (0, "apoyo_sm1"),
    68: (0, "pistas_sm1"), 70: (0, "apoyo_sm1"), 75: (0, "apoyo_sm1"),
    87: (0, "pistas_sm1"), 93: (0, "apoyo_sm1"), 95: (0, "pistas_sm1"),
    97: (1, "pistas_sm1"), 99: (0, "pistas_sm1"), 113: (0, "apoyo_sm1"),
    118: (1, "apoyo_sm1"), 121: (0, "apoyo_sm1"), 128: (0, "apoyo_sm1"),
    133: (1, "pistas_sm1"), 139: (0, "apoyo_sm1"), 140: (0, "pistas_sm1"),
}

REPLICAS_SM1 = {
    9: "Al otro lado hay un silencio incómodo. Drew acaba de decir «buenas noches» a alguien que claramente no piensa dormir.",
    24: "Cindy cambia de tema y descubre que Bobby tampoco se preparó para el tema nuevo.",
    36: "Cindy deja el periódico. Por una vez, las malas noticias pueden esperar a que termine el recreo.",
    53: "Brenda baja la voz para reírse. Es exactamente el mismo volumen, pero ahora tiene la mano en la boca.",
    65: "Si era una broma, a quien la escribió le sobraban ganas y le hacía falta un remate.",
    73: "Cindy mira al público. Un señor está aplaudiendo antes de que empiece el número y ya se cansó.",
    125: "Shorty levanta su vaso desde el otro extremo de la fiesta. Al menos alguien sabe dónde está.",
}

RUTA_SECRETA_SM1 = (
    ("Brenda entra con Cindy a la cabina del cine. Alguien dejó una caja marcada «Premios para el público».", "Abrir la caja", "Leer la letra pequeña", "Los premios son para quien devuelva la caja.", 11),
    ("Dentro hay un control con dos botones y una nota que dice «El de la izquierda funciona a veces».", "Probar el control", "Preguntar cuándo funciona", "Brenda dice que a veces los jueves.", 12),
    ("Se enciende el micrófono de la cabina. La sala entera oye a Cindy decir que el micrófono seguro no funciona.", "Bajar el volumen", "Saludar al público", "Desde la sala, alguien pide que empiece la función.", 13),
    ("La pantalla muestra el vestíbulo en vez de la película.", "Buscar el interruptor", "Presentar el vestíbulo", "Brenda anuncia que la caja de palomitas hace su debut.", 14),
    ("Una fila entera se pone de pie. Cindy tarda un segundo en darse cuenta de que solo quieren ver la pantalla.", "Restablecer la proyección", "Agradecer la ovación", "Nadie aplaude, pero una persona vuelve a sentarse.", 13),
    ("El encargado llama a la puerta. Quiere saber quién pidió una función especial.", "Abrir la puerta", "Decir que fue el control", "El encargado pide ver la entrada del control.", 11),
    ("Brenda encuentra un cartel de objetos perdidos. Alguien anotó «una película, aproximadamente dos horas».", "Buscar la copia correcta", "Anotar el control", "Brenda dice que antes tienen que perderlo oficialmente.", 12),
    ("Cindy consigue dejar la película lista. El público lleva tanto tiempo esperando que aplaude hasta el aviso de apagar los teléfonos.", "Dejar correr la película", "Apagar tu teléfono", "El encargado pregunta si puede dejar el suyo en vibración.", 14),
    ("Al terminar la función, el encargado ofrece agradecerles la ayuda por el micrófono.", "Escuchar el anuncio", "Pedir que diga sus nombres", "El encargado apunta «Cindy y la del control».", 13),
    ("El público está de buen humor. Brenda propone aprovecharlo antes de que el encargado vuelva a poner los anuncios.", "Dar una función extra", "Salir con las palomitas", "", 12),
)

ESCENAS = {}
capturas_principales_sm1 = [captura for bloque in CAPTURAS_SM1 for captura in bloque]
for numero, (pregunta, opcion_a, opcion_b) in enumerate(PREGUNTAS, start=1):
    id_escena = f"sm1_{numero:03}"
    id_siguiente = f"sm1_{numero + 1:03}"
    id_alternativa = f"sm1_{numero + 2:03}"

    numero_captura = capturas_principales_sm1[numero - 1]
    opciones = [(opcion_a, id_siguiente), (opcion_b, id_alternativa)]
    if numero % 10 == 9:
        opciones[1] = (opcion_b, id_siguiente)
    if numero == 49:
        opciones.append(("Ir a la cabina con Brenda", "sm1_secreta_01"))
    elif numero % 10 == 0:
        opciones[1] = (opcion_b, id_siguiente)
    if numero == 150:
        opciones = [
            (opcion_a, "sm1_final_pistas"),
            (opcion_b, "sm1_final_apoyo"),
            ("Seguir a Doofy a solas", "sm1_final_malo"),
        ]
    escena = {
        "pregunta": pregunta,
        "imagen": f"scaryMovie1/captura_{numero_captura:02}.jpeg",
        "opciones": opciones,
    }
    if numero % 10 == 1:
        escena["pregunta"] = f"{CONTEXTOS_SM1[numero // 10]}\n\n{pregunta}"
    if numero in DECISIONES_SM1:
        opcion_puntuada, tipo = DECISIONES_SM1[numero]
        escena["puntos"] = (tipo,)
        escena["opcion_puntuada"] = opcion_puntuada
    if numero in REPLICAS_SM1:
        escena["replica"] = REPLICAS_SM1[numero]
    ESCENAS[id_escena] = escena

for numero, (pregunta, opcion_a, opcion_b, replica, captura) in enumerate(RUTA_SECRETA_SM1, start=1):
    siguiente = f"sm1_secreta_{numero + 1:02}"
    destinos = ("sm1_final_funcion", "sm1_final_palomitas") if numero == len(RUTA_SECRETA_SM1) else (siguiente, siguiente)
    ESCENAS[f"sm1_secreta_{numero:02}"] = {
        "pregunta": pregunta, "replica": replica,
        "imagen": f"scaryMovie1/captura_{captura:02}.jpeg",
        "opciones": [(opcion_a, destinos[0]), (opcion_b, destinos[1])],
    }

FINALES_SM1 = (
    ("pistas", 36,
     "Cindy presenta sus pistas. La policía comprueba que la historia de Doofy no cuadra y Gail da la noticia antes de que él pueda inventarse otra coartada.",
     ("pistas_sm1", "Cindy presenta sus pistas. La policía abre un informe, pero sin pruebas suficientes Doofy desaparece antes de que puedan localizarlo.")),
    ("apoyo", 35,
     "Cindy pide apoyo y sus amigos llegan porque ya sabían dónde buscarla. Salen juntos mientras Gail y la policía se ocupan del caso.",
     ("apoyo_sm1", "Cindy pide apoyo, pero sus amigos no saben dónde encontrarla. Gail la recoge y Cindy sale a salvo. El grupo se entera de lo ocurrido por el noticiero.")),
    ("malo", 35,
     "Cindy sigue a Doofy sola. Antes de alcanzarlo, pierde de vista el coche y queda en medio de la calle. Suena un claxon y la escena corta a negro.", None),
    ("funcion", 14,
     "Brenda anuncia una segunda función. Cuando llegan los créditos, el público pide otra vez el número del vestíbulo. El encargado empieza a cobrar entrada por las dos cosas.", None),
    ("palomitas", 11,
     "Cindy y Brenda salen con las palomitas. Al día siguiente, el encargado anuncia que no sabe quién salvó la función, pero que sí sabe quién se llevó el balde familiar.", None),
)

for clave, captura, narracion, variante in FINALES_SM1:
    inicio = "sm1_secreta_01" if clave in {"funcion", "palomitas"} else "sm1_intro"
    escena = {
        "pregunta": narracion,
        "imagen": f"scaryMovie1/captura_{captura:02}.jpeg",
        "opciones": [("Volver a jugar", inicio), ("Menú principal", "menu")],
    }
    if variante:
        escena["variante_final"] = variante
    ESCENAS[f"sm1_final_{clave}"] = escena

ESCENAS.update({
    "menu": {
        "pregunta": "¿Con qué juego quieres empezar?\nElige con el ratón o pulsa el número de la opción.",
        "opciones": [("Scary Movie 1", "sm1_intro"), ("Scary Movie 2", "sm2_intro")],
    },
    "sm1_intro": {
        "pregunta": "Scary Movie 1\nDrew recibe una llamada inquietante en su casa. Al día siguiente, Cindy y sus amigos tendrán que descubrir quién los amenaza y qué relación tiene con un accidente del año anterior.",
        "imagen": "scaryMovie1/captura_02.jpeg",
        "opciones": [("Empezar", "sm1_001")],
    },
    "sm2_intro": {
        "pregunta": "Scary Movie 2\nCindy llega a la universidad y acepta participar con sus amigos en un estudio sobre el sueño en Hell House. La mansión guarda un secreto que empezó años antes, con Megan.",
        "imagen": "scaryMovie2/Captura de pantalla 2026-11-30 003221.png",
        "opciones": [("Empezar", "sm2_entrada")],
    },
})

ESCENAS.update(construir_ruta())


class Juego:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Juego de decisiones")
        self.ventana.geometry("1040x660")
        self.ventana.minsize(640, 440)
        self.ventana.configure(bg="#080808")

        estilo = ttk.Style(ventana)
        estilo.theme_use("clam")
        estilo.configure(
            "Opcion.TButton",
            background="#631e27",
            foreground="#ffffff",
            bordercolor="#a74551",
            font=("Arial", 13, "bold"),
            padding=(18, 10),
        )
        estilo.map(
            "Opcion.TButton",
            background=[("pressed", "#6e202b"), ("active", "#923240")],
        )

        estilo.configure("Narrativa.TButton", background="#17323d", foreground="#f5f5f5",
                         font=("Consolas", 12), padding=(12, 8))
        estilo.map("Narrativa.TButton", background=[("active", "#355968")])

        self.lienzo = tk.Canvas(ventana, bg="#080808", highlightthickness=0)
        self.lienzo.pack(fill="both", expand=True, padx=14, pady=14)
        self.fondo = self.lienzo.create_image(0, 0, anchor="nw")
        self.sombra = self.lienzo.create_text(0, 0, anchor="nw", fill="#061017", state="hidden")
        self.narracion = self.lienzo.create_text(0, 0, anchor="nw", fill="#f6f4f1", state="hidden")

        panel = tk.Frame(self.lienzo, bg="#101010")
        self.panel = self.lienzo.create_window(0, 0, anchor="s", window=panel)
        self.etiqueta_pregunta = tk.Label(
            panel,
            bg="#101010",
            fg="#f5f5f5",
            justify="center",
            font=("Arial", 19, "bold"),
        )
        self.etiqueta_pregunta.pack(padx=18, pady=(14, 8))
        self.marco_opciones = tk.Frame(panel, bg="#101010")
        self.marco_opciones.pack(padx=12, pady=(0, 12))
        self.aviso = tk.Label(panel, bg="#101010", fg="#ffd09a", font=("Arial", 11))

        self.ruta_imagen = None
        self.imagen_original = None
        self.imagen_actual = None
        self.modo_narrativo = False
        self.puntos = dict.fromkeys(PUNTOS_PARA_FINAL, 0)
        self.lienzo.bind("<Configure>", self.redibujar)
        self.ventana.bind("<KeyPress>", self.elegir_con_tecla)
        self.mostrar("menu")

    def redibujar(self, evento=None):
        ancho = self.lienzo.winfo_width()
        alto = self.lienzo.winfo_height()
        if ancho < 2 or alto < 2:
            return

        if self.imagen_original is not None:
            fondo = ImageOps.fit(self.imagen_original, (ancho, alto), Image.Resampling.LANCZOS)
            if self.modo_narrativo:
                fondo = Image.blend(fondo, Image.new("RGB", fondo.size, "#071d28"), 0.62)
            self.imagen_actual = ImageTk.PhotoImage(fondo, master=self.ventana)
            self.lienzo.itemconfigure(self.fondo, image=self.imagen_actual)
        else:
            self.lienzo.itemconfigure(self.fondo, image="")
            self.imagen_actual = None

        if self.modo_narrativo:
            ancho_texto = min(int(ancho * 0.64), 960)
            izquierda = (ancho - ancho_texto) // 2
            arriba = max(22, int(alto * 0.04))
            fuente = ("Consolas", -max(16, min(25, ancho // 56)))
            for elemento, desplazamiento in ((self.sombra, 2), (self.narracion, 0)):
                self.lienzo.coords(elemento, izquierda + desplazamiento, arriba + desplazamiento)
                self.lienzo.itemconfigure(elemento, width=ancho_texto, font=fuente)
            self.lienzo.itemconfigure(self.panel, width=0)
            self.lienzo.coords(self.panel, ancho // 2, alto - 24)
            return

        ancho_panel = min(ancho - 32, 780)
        self.etiqueta_pregunta.configure(wraplength=ancho_panel - 36)
        self.lienzo.itemconfigure(self.panel, width=ancho_panel)
        self.lienzo.coords(self.panel, ancho // 2, alto - 16)
        self.acomodar_opciones(ancho_panel)

    def acomodar_opciones(self, ancho_panel):
        botones = self.marco_opciones.winfo_children()
        ancho_botones = sum(boton.winfo_reqwidth() + 10 for boton in botones)
        apilar = self.modo_narrativo or len(botones) > 2 or ancho_botones > ancho_panel - 24
        for boton in botones:
            boton.pack(
                side="top" if apilar else "left",
                fill="x" if apilar else "none",
                padx=5,
                pady=3 if apilar else 0,
            )

    def elegir_con_tecla(self, evento):
        tecla = evento.char
        if not tecla or tecla.isspace() or not tecla.isprintable():
            return
        botones = self.marco_opciones.winfo_children()
        if tecla in "123456789" and int(tecla) <= len(botones):
            botones[int(tecla) - 1].invoke()
        else:
            rango = "1" if len(botones) == 1 else f"un número del 1 al {len(botones)}"
            self.aviso.configure(text=f"Opción inválida. Elige {rango} o usa un botón.")
            self.aviso.pack(padx=8, pady=(0, 8))
        return "break"

    def elegir(self, escena, indice, destino):
        if indice == escena.get("opcion_puntuada", 0):
            for tipo in escena.get("puntos", ()):
                self.puntos[tipo] += 1
        replica = escena.get("replica", "") if indice == 1 else ""
        self.mostrar(destino, replica)

    def mostrar(self, id_escena, replica=""):
        escena = ESCENAS[id_escena]
        self.aviso.pack_forget()
        if id_escena in {"menu", "sm1_001", "sm2_entrada"}:
            self.puntos = dict.fromkeys(PUNTOS_PARA_FINAL, 0)
        modo_narrativo = id_escena.startswith("sm2_")
        cambio_de_modo = modo_narrativo != self.modo_narrativo
        self.modo_narrativo = modo_narrativo
        if cambio_de_modo:
            margen = 0 if modo_narrativo else 14
            self.lienzo.pack_configure(padx=margen, pady=margen)
            if modo_narrativo:
                self.etiqueta_pregunta.pack_forget()
            else:
                self.etiqueta_pregunta.pack(before=self.marco_opciones, padx=18, pady=(14, 8))
        estado = "normal" if modo_narrativo else "hidden"
        narracion = escena["pregunta"]
        if variante := escena.get("variante_final"):
            tipo, texto_alternativo = variante
            if self.puntos[tipo] < PUNTOS_PARA_FINAL[tipo]:
                narracion = texto_alternativo
        if replica:
            narracion = f"{replica}\n\n{narracion}"
        for elemento in (self.sombra, self.narracion):
            self.lienzo.itemconfigure(elemento, text=narracion, state=estado)
        self.etiqueta_pregunta.config(text=narracion if not modo_narrativo else escena["pregunta"])

        nombre_imagen = escena.get("imagen")
        ruta_imagen = CARPETA / "imagenes" / nombre_imagen if nombre_imagen else None
        cambio_de_imagen = ruta_imagen != self.ruta_imagen
        if cambio_de_imagen:
            if ruta_imagen is None:
                self.imagen_original = None
            else:
                with Image.open(ruta_imagen) as imagen:
                    self.imagen_original = ImageOps.exif_transpose(imagen).convert("RGB")
            self.ruta_imagen = ruta_imagen
        if cambio_de_imagen or cambio_de_modo:
            self.redibujar()

        # Quita los botones de la escena anterior.
        for widget in self.marco_opciones.winfo_children():
            widget.destroy()

        # Crea un botón por cada opción.
        opciones = escena["opciones"]
        for indice, (texto_opcion, siguiente_escena) in enumerate(opciones):
            boton = ttk.Button(
                self.marco_opciones,
                text=f"{indice + 1}. {texto_opcion}",
                style="Narrativa.TButton" if modo_narrativo else "Opcion.TButton",
                command=lambda eleccion=indice, destino=siguiente_escena: self.elegir(escena, eleccion, destino),
            )
            boton.pack()
        ancho_panel = min(self.lienzo.winfo_width() - 32, 780)
        self.acomodar_opciones(ancho_panel)


if __name__ == "__main__":
    ventana = tk.Tk()
    juego = Juego(ventana)
    ventana.mainloop()
