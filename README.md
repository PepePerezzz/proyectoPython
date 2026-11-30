# Juego de decisiones

Juego de decisiones en Python 3.10 o posterior con Tkinter y Pillow. Al iniciar puedes elegir entre *Scary Movie 1* y *Scary Movie 2*.

Desde la carpeta del proyecto, ejecuta estos comandos:

```sh
python -m pip install -r requirements.txt
python scaryMovie1y2.py
```

Elige con el ratón o pulsa el número que aparece en el botón. Una opción inválida muestra el rango permitido y te deja en la misma pantalla.

## Mapa de rutas

| Película | Ruta principal | Ruta secreta |
|---|---|---|
| Scary Movie 1 | Llamada de Drew → investigación de Cindy → fiesta → Doofy. La elección final permite presentar pistas, pedir apoyo o seguirlo a solas. | En el cine, entra a la cabina con Brenda → rescata la función → da una función extra o sal con las palomitas. |
| Scary Movie 2 | Prólogo de Megan → invitación a Hell House → investigación → trampa. Al final puedes activar la trampa, evacuar o pulsar el interruptor rojo. | Al llegar, sigue a Hanson por la entrada de servicio → busca la tostadora → sirve al inspector o deja al loro a cargo. |

Cada película contiene 150 decisiones principales y 10 secretas. Son **320 decisiones y 10 finales** en total. Dos cierres principales por película cambian según las elecciones acumuladas. El final malo se activa al seleccionar su opción, sin importar los puntos.

## Demostración reproducible

1. En el menú inicial, pulsa `a` y luego `9`. En ambos casos se muestra un aviso y puedes elegir de nuevo. Pulsa `1` o `2` y, en la introducción, elige **Empezar**.
2. En *Scary Movie 1*, elige siempre la primera opción. En la decisión 150 selecciona **Presentar las pistas**. La policía comprueba que la historia de Doofy no cuadra. En otra partida elige siempre la segunda opción antes del final. Si presentas las pistas con ese recorrido, Doofy escapa.
3. En *Scary Movie 2*, elige siempre la primera opción hasta llegar a Hell House. Cuando Hanson señale la puerta de servicio, elige **Seguir a Hanson por el servicio**. Después de nueve decisiones en esa ruta, elige **Servir el desayuno al inspector**. Pulsa **Repetir ruta secreta** y elige **Dejar al loro a cargo del hotel** en la décima decisión para ver el otro final.

`ESCENAS` es un diccionario. Cada escena guarda su texto, su imagen y los botones con sus destinos. Los ciclos construyen las rutas y crean los botones, `elegir` guarda avances en `self.puntos`, `mostrar` selecciona el texto que corresponde y `elegir_con_tecla` valida la entrada. `construir_ruta` prepara las escenas de la segunda película.
