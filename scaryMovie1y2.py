import tkinter as tk
from tkinter import ttk
from pathlib import Path
from PIL import Image, ImageOps, ImageTk

from ruta_scary_movie_2 import construir_ruta

CARPETA = Path(__file__).parent
TOTAL_CAPTURAS = 36
PUNTOS_PARA_FINAL = {"pruebas": 8, "equipo": 9}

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

    ("¿Cindy acompaña a Brenda o se queda en casa?", "Acompaña a Brenda", "Se queda en casa"),
    ("¿Se sienta junto a Brenda o cerca de la salida?", "Se sienta junto a Brenda", "Se sienta cerca de la salida"),
    ("¿Le pide que deje de hablar o se ríe con ella?", "Le pide que pare", "Se ríe con ella"),
    ("¿Se concentra en la película o vigila el lugar?", "Ve la película", "Vigila el lugar"),
    ("¿Sale a revisar un ruido o busca al encargado?", "Revisa el ruido", "Busca al encargado"),
    ("¿Va a comprar comida o se queda en la sala?", "Va a comprar comida", "Se queda en la sala"),
    ("¿Busca a Brenda si se separan o espera a que vuelva?", "Busca a Brenda", "Espera a que vuelva"),
    ("¿Avisa al personal de seguridad o intenta resolverlo por su cuenta?", "Avisa a seguridad", "Lo resuelve por su cuenta"),
    ("¿Sale por la puerta principal o busca otra salida?", "Sale por la puerta principal", "Busca otra salida"),
    ("¿Vuelve a entrar a la sala o espera afuera?", "Vuelve a entrar", "Espera afuera"),

    ("¿Le enseña la nota a Brenda o se la guarda?", "Se la enseña a Brenda", "Se la guarda"),
    ("¿Le cuenta a Bobby lo que vio o espera?", "Se lo cuenta a Bobby", "Espera"),
    ("¿Mira por la ventana o se aleja de ella?", "Mira por la ventana", "Se aleja de la ventana"),
    ("¿Avisa a un profesor o busca a sus amigos?", "Avisa a un profesor", "Busca a sus amigos"),
    ("¿Llama a la policía o piensa que puede ser una broma?", "Llama a la policía", "Piensa que es una broma"),
    ("¿Sale a revisar el exterior o se queda dentro?", "Revisa el exterior", "Se queda dentro"),
    ("¿Sigue al sospechoso o vuelve con el grupo?", "Sigue al sospechoso", "Vuelve con el grupo"),
    ("¿Guarda la nota como evidencia o la rompe?", "Guarda la nota", "La rompe"),
    ("¿Le pregunta a Gail si sabe algo o la evita?", "Pregunta a Gail", "Evita a Gail"),
    ("¿Se va de la escuela acompañada o sola?", "Se va acompañada", "Se va sola"),

    ("¿Cindy acompaña a Buffy o le pide que no participe?", "Acompaña a Buffy", "Le pide que no participe"),
    ("¿Se sienta cerca del escenario o cerca de la salida?", "Cerca del escenario", "Cerca de la salida"),
    ("¿Mira el espectáculo o vigila al público?", "Mira el espectáculo", "Vigila al público"),
    ("¿Le hace una seña a Buffy o espera a que termine?", "Le hace una seña", "Espera a que termine"),
    ("¿Avisa al organizador si algo le parece raro o no interrumpe?", "Avisa al organizador", "No interrumpe"),
    ("¿Busca a Greg entre el público o se queda con Brenda?", "Busca a Greg", "Se queda con Brenda"),
    ("¿Sube al escenario para ayudar a Buffy o busca ayuda?", "Sube al escenario", "Busca ayuda"),
    ("¿Usa el micrófono para alertar a todos o se lo entrega al organizador?", "Usa el micrófono", "Lo entrega al organizador"),
    ("¿Sale del lugar con Buffy o vuelve a reunirse con el grupo?", "Sale con Buffy", "Vuelve con el grupo"),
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
    ("¿Acepta quedarse en la fiesta o se va temprano?", "Se queda en la fiesta", "Se va temprano"),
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
    ("¿El juego termina con Cindy escapando o con el final cómico de la película?", "Cindy escapa", "Muestra el final cómico"),
]

ESCENAS = {}
for numero, (pregunta, opcion_a, opcion_b) in enumerate(PREGUNTAS, start=1):
    id_escena = f"sm1_{numero:03}"
    id_siguiente = f"sm1_{numero + 1:03}"
    id_alternativa = f"sm1_{numero + 2:03}"

    if numero == 149:
        id_alternativa = "final"
    elif numero == 150:
        id_siguiente = "final"
        id_alternativa = "final"

    numero_captura = (numero - 1) * TOTAL_CAPTURAS // len(PREGUNTAS) + 1
    ESCENAS[id_escena] = {
        "pregunta": pregunta,
        "imagen": f"scaryMovie1/captura_{numero_captura:02}.jpeg",
        "opciones": [
            (opcion_a, id_siguiente),
            (opcion_b, id_alternativa),
        ],
    }

ESCENAS["final"] = {
    "pregunta": "Fin de la ruta de Scary Movie 1. ¿Qué quieres hacer?",
    "imagen": f"scaryMovie1/captura_{TOTAL_CAPTURAS:02}.jpeg",
    "opciones": [("Volver a jugar", "sm1_001"), ("Menú principal", "menu")],
}

ESCENAS.update({
    "menu": {
        "pregunta": "¿Con qué juego quieres empezar?",
        "opciones": [("Scary Movie 1", "sm1_001"), ("Scary Movie 2", "sm2_entrada")],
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

        self.ruta_imagen = None
        self.imagen_original = None
        self.imagen_actual = None
        self.modo_narrativo = False
        self.puntos = dict.fromkeys(PUNTOS_PARA_FINAL, 0)
        self.lienzo.bind("<Configure>", self.redibujar)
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

    def elegir(self, escena, indice, destino):
        if indice == 0:
            for tipo in escena.get("puntos", ()):
                self.puntos[tipo] += 1
        replica = escena.get("replica", "") if indice == 1 else ""
        self.mostrar(destino, replica)

    def mostrar(self, id_escena, replica=""):
        escena = ESCENAS[id_escena]
        if id_escena in {"menu", "sm2_entrada"}:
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
        self.etiqueta_pregunta.config(text=escena["pregunta"])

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
                text=texto_opcion,
                style="Narrativa.TButton" if modo_narrativo else "Opcion.TButton",
                command=lambda eleccion=indice, destino=siguiente_escena: self.elegir(escena, eleccion, destino),
            )
            if modo_narrativo:
                boton.pack(fill="x", padx=5, pady=3)
            else:
                boton.pack(side="left", padx=5)


if __name__ == "__main__":
    ventana = tk.Tk()
    juego = Juego(ventana)
    ventana.mainloop()
