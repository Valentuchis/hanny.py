import tkinter as tk
import random
import math


# ============================================================
# CONFIGURACIÓN
# ============================================================

ANCHO = 800
ALTO = 600

CANTIDAD_ESTRELLAS = 100
CANTIDAD_PARTICULAS = 20


# ============================================================
# VENTANA
# ============================================================

ventana = tk.Tk()

ventana.title("Para Hanny ❤️")

ventana.geometry(f"{ANCHO}x{ALTO}")

ventana.minsize(600, 450)

ventana.configure(bg="#020817")


# ============================================================
# CANVAS
# ============================================================

canvas = tk.Canvas(
    ventana,
    bg="#020817",
    highlightthickness=0
)

canvas.pack(
    fill="both",
    expand=True
)


# ============================================================
# VARIABLES DEL TAMAÑO
# ============================================================

ancho_actual = ANCHO
alto_actual = ALTO


# ============================================================
# ESTRELLAS
# ============================================================

estrellas = []


for i in range(CANTIDAD_ESTRELLAS):

    estrella = canvas.create_oval(
        0, 0, 2, 2,
        fill="white",
        outline=""
    )

    estrellas.append({

        "id": estrella,

        "x": random.random(),

        "y": random.random(),

        "tamaño": random.choice([
            1, 1, 1, 2, 2, 3
        ]),

        "fase": random.uniform(
            0,
            math.pi * 2
        ),

        "velocidad": random.uniform(
            0.8,
            2.0
        )
    })


# ============================================================
# PARTÍCULAS
# ============================================================

particulas = []


for i in range(CANTIDAD_PARTICULAS):

    particula = canvas.create_oval(
        0, 0, 2, 2,
        fill="white",
        outline=""
    )

    particulas.append({

        "id": particula,

        "x": random.random(),

        "y": random.random(),

        "tamaño": random.choice([
            1, 2, 2, 3
        ]),

        "fase": random.uniform(
            0,
            math.pi * 2
        ),

        "velocidad": random.uniform(
            0.5,
            1.5
        )
    })


# ============================================================
# CORAZÓN MATEMÁTICO
# ============================================================

def puntos_corazon(cx, cy, escala):

    puntos = []

    # Menos puntos = mucho más ligero
    # visualmente sigue viéndose suave.

    for grado in range(0, 361, 4):

        t = math.radians(grado)

        x = 16 * math.sin(t) ** 3

        y = (
            13 * math.cos(t)
            - 5 * math.cos(2 * t)
            - 2 * math.cos(3 * t)
            - math.cos(4 * t)
        )

        x = cx + x * escala

        y = cy - y * escala

        puntos.append((x, y))

    return puntos


# ============================================================
# VARIABLES DEL CORAZÓN
# ============================================================

centro_x = ancho_actual / 2
centro_y = alto_actual / 2 + 10

escala_corazon = 14


# ============================================================
# CREAR CORAZÓN
# ============================================================

puntos = puntos_corazon(
    centro_x,
    centro_y,
    escala_corazon
)


# ============================================================
# GLOW DEL CORAZÓN
# ============================================================

glow1 = canvas.create_line(
    puntos,
    fill="#FFFFFF",
    width=20,
    smooth=True,
    splinesteps=12,
    joinstyle="round"
)


glow2 = canvas.create_line(
    puntos,
    fill="#FFFFFF",
    width=13,
    smooth=True,
    splinesteps=12,
    joinstyle="round"
)


glow3 = canvas.create_line(
    puntos,
    fill="#FFFFFF",
    width=8,
    smooth=True,
    splinesteps=12,
    joinstyle="round"
)


# ============================================================
# CORAZÓN PRINCIPAL
# ============================================================

corazon = canvas.create_line(
    puntos,
    fill="white",
    width=5,
    smooth=True,
    splinesteps=12,
    joinstyle="round"
)


# ============================================================
# TEXTO
# ============================================================

mensaje = (
    "HANNY TE VOY A QUERER\n"
    "HASTA QUE LA ÚLTIMA\n"
    "ESTRELLA DEJE DE\n"
    "ALUMBRAR EL UNIVERSO"
)


texto_glow = canvas.create_text(
    centro_x,
    centro_y + 15,

    text=mensaje,

    fill="#8FA8C9",

    font=(
        "Georgia",
        20,
        "bold"
    ),

    justify="center",

    anchor="center"
)


texto = canvas.create_text(
    centro_x,
    centro_y + 15,

    text=mensaje,

    fill="white",

    font=(
        "Georgia",
        20,
        "bold"
    ),

    justify="center",

    anchor="center"
)


# ============================================================
# ESTRELLAS FUGACES
# ============================================================

estrellas_fugaces = []


def crear_estrella_fugaz():

    x = random.randint(
        int(ancho_actual * 0.55),
        int(ancho_actual)
    )

    y = random.randint(
        0,
        int(alto_actual * 0.35)
    )

    longitud = random.randint(
        60,
        100
    )

    linea = canvas.create_line(
        x,
        y,
        x + longitud,
        y - longitud * 0.45,

        fill="white",

        width=2
    )

    estrellas_fugaces.append({

        "id": linea,

        "x": x,

        "y": y,

        "velocidad": random.uniform(
            7,
            11
        ),

        "vida": 0
    })


# ============================================================
# REDIMENSIONAR
# ============================================================

def redimensionar(event):

    global ancho_actual
    global alto_actual
    global centro_x
    global centro_y
    global escala_corazon

    ancho_actual = event.width

    alto_actual = event.height

    centro_x = ancho_actual / 2

    centro_y = alto_actual / 2 + 10

    # El corazón se adapta a la ventana.

    escala_corazon = min(
        ancho_actual / 58,
        alto_actual / 43
    )

    # Evitamos que sea demasiado grande.

    escala_corazon = min(
        escala_corazon,
        17
    )

    actualizar_corazon()


# ============================================================
# ACTUALIZAR CORAZÓN
# ============================================================

def actualizar_corazon():

    puntos = puntos_corazon(
        centro_x,
        centro_y,
        escala_corazon
    )

    coordenadas = [
        coordenada
        for punto in puntos
        for coordenada in punto
    ]

    canvas.coords(
        corazon,
        *coordenadas
    )

    canvas.coords(
        glow1,
        *coordenadas
    )

    canvas.coords(
        glow2,
        *coordenadas
    )

    canvas.coords(
        glow3,
        *coordenadas
    )

    canvas.coords(
        texto,
        centro_x,
        centro_y + 15
    )

    canvas.coords(
        texto_glow,
        centro_x,
        centro_y + 15
    )


ventana.bind(
    "<Configure>",
    redimensionar
)


# ============================================================
# ANIMACIÓN DE ESTRELLAS
# ============================================================

tiempo = 0


def animar_estrellas():

    global tiempo

    tiempo += 0.08


    # --------------------------------------------------------
    # ESTRELLAS
    # --------------------------------------------------------

    for estrella in estrellas:

        brillo = (
            math.sin(
                tiempo * estrella["velocidad"]
                + estrella["fase"]
            ) + 1
        ) / 2


        x = estrella["x"] * ancho_actual

        y = estrella["y"] * alto_actual

        tamaño = estrella["tamaño"]


        canvas.coords(
            estrella["id"],

            x - tamaño,
            y - tamaño,

            x + tamaño,
            y + tamaño
        )


        if brillo > 0.7:

            canvas.itemconfig(
                estrella["id"],
                fill="white"
            )

        elif brillo > 0.4:

            canvas.itemconfig(
                estrella["id"],
                fill="#AFC8EA"
            )

        else:

            canvas.itemconfig(
                estrella["id"],
                fill="#46536A"
            )


    # --------------------------------------------------------
    # PARTÍCULAS
    # --------------------------------------------------------

    for particula in particulas:

        brillo = (
            math.sin(
                tiempo *
                particula["velocidad"]
                + particula["fase"]
            ) + 1
        ) / 2


        x = particula["x"] * ancho_actual

        y = particula["y"] * alto_actual

        tamaño = particula["tamaño"]


        canvas.coords(
            particula["id"],

            x,
            y,

            x + tamaño,
            y + tamaño
        )


        if brillo > 0.6:

            canvas.itemconfig(
                particula["id"],
                fill="white"
            )

        else:

            canvas.itemconfig(
                particula["id"],
                fill="#3D4C65"
            )


    # --------------------------------------------------------
    # ESTRELLAS FUGACES
    # --------------------------------------------------------

    for fugaz in estrellas_fugaces[:]:

        fugaz["x"] -= fugaz["velocidad"]

        fugaz["y"] += fugaz["velocidad"]

        fugaz["vida"] += 1


        longitud = 80


        canvas.coords(
            fugaz["id"],

            fugaz["x"],
            fugaz["y"],

            fugaz["x"] + longitud,
            fugaz["y"] - longitud * 0.45
        )


        if fugaz["vida"] > 40:

            canvas.delete(
                fugaz["id"]
            )

            estrellas_fugaces.remove(
                fugaz
            )


    # Probabilidad baja para no saturar.

    if random.random() < 0.004:

        crear_estrella_fugaz()


    ventana.after(
        50,
        animar_estrellas
    )


# ============================================================
# ANIMACIÓN DEL PALPITO
# ============================================================

latido = 0


def animar_corazon():

    global latido

    latido += 0.12


    onda = math.sin(latido)


    # Palpito pequeño y elegante.

    if onda > 0:

        aumento = onda * 0.45

    else:

        aumento = 0


    escala = (
        escala_corazon
        + aumento
    )


    puntos = puntos_corazon(
        centro_x,
        centro_y,
        escala
    )


    coordenadas = [
        coordenada
        for punto in puntos
        for coordenada in punto
    ]


    canvas.coords(
        corazon,
        *coordenadas
    )

    canvas.coords(
        glow1,
        *coordenadas
    )

    canvas.coords(
        glow2,
        *coordenadas
    )

    canvas.coords(
        glow3,
        *coordenadas
    )


    canvas.coords(
        texto,
        centro_x,
        centro_y + 15
    )

    canvas.coords(
        texto_glow,
        centro_x,
        centro_y + 15
    )


    ventana.after(
        50,
        animar_corazon
    )


# ============================================================
# ANIMACIÓN DEL BRILLO
# ============================================================

brillo_tiempo = 0


def animar_brillo():

    global brillo_tiempo

    brillo_tiempo += 0.06


    brillo = (
        math.sin(brillo_tiempo)
        + 1
    ) / 2


    # Cambiamos ligeramente el grosor.

    canvas.itemconfig(
        corazon,
        width=5 + brillo * 1.5
    )


    canvas.itemconfig(
        glow1,
        width=18 + brillo * 5
    )


    canvas.itemconfig(
        glow2,
        width=11 + brillo * 3
    )


    canvas.itemconfig(
        glow3,
        width=7 + brillo * 2
    )


    ventana.after(
        70,
        animar_brillo
    )


# ============================================================
# APARICIÓN DEL TEXTO
# ============================================================

contador_texto = 0


def aparecer_texto():

    global contador_texto

    contador_texto += 1


    if contador_texto < 8:

        colores = [
            "#303B4D",
            "#526075",
            "#718199",
            "#91A2B8",
            "#B0BDCE",
            "#CDD7E4",
            "#E8EDF4",
            "white"
        ]

        color = colores[
            contador_texto - 1
        ]

        canvas.itemconfig(
            texto,
            fill=color
        )


        ventana.after(
            100,
            aparecer_texto
        )


# ============================================================
# ESTRELLAS FUGACES INICIALES
# ============================================================

ventana.after(
    4000,
    crear_estrella_fugaz
)

ventana.after(
    9000,
    crear_estrella_fugaz
)


# ============================================================
# INICIAR ANIMACIONES
# ============================================================

ventana.after(
    100,
    animar_estrellas
)

ventana.after(
    100,
    animar_corazon
)

ventana.after(
    100,
    animar_brillo
)

ventana.after(
    500,
    aparecer_texto
)


# ============================================================
# INICIAR PROGRAMA
# ============================================================

ventana.mainloop()