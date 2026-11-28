import math
import random
import tkinter as tk


class Menu:
    FONDO = "#0d0e1e"          # amarillo muy oscuro
    AMARILLO = "#ffd60a"
    AMARILLO_CLARO = "#0aff58"
    NARANJA = "#ff8c00"        # solo el centro del núcleo
    ROSA = "#ff4d6d"
    PANEL = "#0c0c31"

    def __init__(self, app):
        self.app = app
        self.animacion = None
        self.tags_botones = []
        self.estrellas = []
        self.electrones = []
        self.halos = []
        self.orbitas = []
        self.nucleo = []
        self.tiempo = 0

    # ---------- Mostrar / ocultar ----------
    def mostrar(self):
        self.ocultar()
        c = self.app.canvas
        w = self.app.ancho
        h = self.app.alto

        # Fondo
        c.create_rectangle(0, 0, w, h, fill=self.FONDO, outline="", tags="menu")
        self._crear_estrellas(w, h)

        # Átomo
        self._crear_atomo(w / 2, h * 0.27, min(w, h) * 0.17)

        # Título con efecto de brillo
        self._crear_titulo(w / 2, h * 0.52, max(20, min(38, w // 20)))

        c.create_text(
            w / 2, h * 0.52 + 42,
            text="Dos cabezas piensan peor que una",
            fill=self.AMARILLO_CLARO, font=("Arial", 12, "italic"), tags="menu",
        )

        # Botones
        self._crear_boton(w / 2, h * 0.69, "▶  JUGAR", self.AMARILLO,
                          self.app.ir_a_seleccion_niveles, "btn_jugar")
        self._crear_boton(w / 2, h * 0.82, "✕  SALIR", self.ROSA,
                          self.app.salir_juego, "btn_salir")

        self._animar()

    def ocultar(self):
        c = self.app.canvas
        if self.animacion is not None:
            c.after_cancel(self.animacion)
            self.animacion = None

        for tag in self.tags_botones:
            for evento in ("<Enter>", "<Leave>", "<Button-1>"):
                c.tag_unbind(tag, evento)

        c.delete("menu")
        c.config(cursor="")
        self.tags_botones = []
        self.estrellas = []
        self.electrones = []
        self.halos = []
        self.orbitas = []
        self.nucleo = []

    def actualizar(self):
        pass

    # ---------- Decoración ----------
    def _crear_estrellas(self, w, h):
        for _ in range(90):
            x = random.uniform(0, w)
            y = random.uniform(0, h)
            r = random.choice([1, 1, 1, 2])
            color = "#ffffff"
            item = self.app.canvas.create_oval(
                x - r, y - r, x + r, y + r,
                fill=color, outline="", tags="menu",
            )
            velocidad = random.uniform(0.15, 0.6)
            fase = random.uniform(0, 2 * math.pi)
            ritmo = random.uniform(0.12, 0.35)
            self.estrellas.append((item, velocidad, r, fase, ritmo))

    def _punto_orbita(self, cx, cy, a, b, giro, angulo):
        x = a * math.cos(angulo)
        y = b * math.sin(angulo)
        return (
            cx + x * math.cos(giro) - y * math.sin(giro),
            cy + x * math.sin(giro) + y * math.cos(giro),
        )

    def _crear_atomo(self, cx, cy, radio):
        c = self.app.canvas
        a, b = radio, radio * 0.35
        self.centro_atomo = (cx, cy)

        # Órbitas y electrones (sus posiciones se calculan en _mover_atomo)
        colores = [self.AMARILLO, self.AMARILLO, self.ROSA]
        for i, color in enumerate(colores):
            giro = math.radians(i * 60)
            orbita = c.create_polygon(0, 0, 0, 0, 0, 0, fill="",
                                      outline="#8a7300", width=2, tags="menu")
            self.orbitas.append((orbita, a, b, giro))

            electron = c.create_oval(0, 0, 0, 0, fill=color,
                                     outline="white", tags="menu")
            self.electrones.append(
                (electron, a, b, giro, i * 2.1, 0.11 + i * 0.025)
            )

        # Halos pulsantes del núcleo
        for base, color in ((radio * 0.27, "#6b5900"), (radio * 0.21, "#b89600")):
            halo = c.create_oval(0, 0, 0, 0, outline=color, width=2, tags="menu")
            self.halos.append((halo, base))

        # Núcleo: protones y neutrones (el último es el centro, naranja)
        r = radio * 0.075
        posiciones = [(-1, -0.6), (1, -0.6), (0, -1.1), (-1.1, 0.6),
                      (1.1, 0.6), (0, 1.1), (0, 0)]
        for i, (dx, dy) in enumerate(posiciones):
            if (dx, dy) == (0, 0):
                color = self.NARANJA
            else:
                color = self.AMARILLO if i % 2 == 0 else self.ROSA
            item = c.create_oval(0, 0, 0, 0, fill=color,
                                 outline="white", tags="menu")
            self.nucleo.append((item, dx * r, dy * r, r))

        self._mover_atomo()

    def _mover_atomo(self):
        c = self.app.canvas
        t = self.tiempo
        cx, cy = self.centro_atomo
        cy += 8 * math.sin(t * 0.06)      # el átomo flota
        rotacion = t * 0.012              # las órbitas giran

        for item, a, b, giro in self.orbitas:
            puntos = []
            for paso in range(72):
                puntos.extend(self._punto_orbita(
                    cx, cy, a, b, giro + rotacion, math.radians(paso * 5)))
            c.coords(item, *puntos)

        for item, a, b, giro, fase, vel in self.electrones:
            x, y = self._punto_orbita(cx, cy, a, b, giro + rotacion,
                                      fase + t * vel)
            c.coords(item, x - 7, y - 7, x + 7, y + 7)

        for i, (item, base) in enumerate(self.halos):
            radio = base + 3 * math.sin(t * 0.12 + i)
            c.coords(item, cx - radio, cy - radio, cx + radio, cy + radio)

        # Las partículas del núcleo vibran
        for i, (item, dx, dy, r) in enumerate(self.nucleo):
            x = cx + dx + 1.5 * math.sin(t * 0.35 + i * 1.7)
            y = cy + dy + 1.5 * math.cos(t * 0.30 + i * 2.3)
            c.coords(item, x - r, y - r, x + r, y + r)

    def _crear_titulo(self, x, y, tamano):
        c = self.app.canvas
        fuente = ("Arial", tamano, "bold")
        texto = "FU Y FI"

        for distancia, color in ((4, "#4d4000"), (2, "#997f00")):
            for dx in (-distancia, 0, distancia):
                for dy in (-distancia, 0, distancia):
                    c.create_text(x + dx, y + dy, text=texto, fill=color,
                                  font=fuente, tags="menu")

        c.create_text(x, y, text=texto, fill=self.AMARILLO,
                      font=fuente, tags="menu")

    # ---------- Botones ----------
    def _rectangulo_redondeado(self, x1, y1, x2, y2, r, **opciones):
        puntos = [
            x1 + r, y1, x1 + r, y1, x2 - r, y1, x2 - r, y1,
            x2, y1, x2, y1 + r, x2, y1 + r, x2, y2 - r,
            x2, y2 - r, x2, y2, x2 - r, y2, x2 - r, y2,
            x1 + r, y2, x1 + r, y2, x1, y2, x1, y2 - r,
            x1, y2 - r, x1, y1 + r, x1, y1 + r, x1, y1,
        ]
        return self.app.canvas.create_polygon(puntos, smooth=True, **opciones)

    def _crear_boton(self, x, y, texto, color, comando, tag):
        c = self.app.canvas
        fondo = self._rectangulo_redondeado(
            x - 110, y - 25, x + 110, y + 25, 22,
            fill=self.PANEL, outline=color, width=2, tags=("menu", tag),
        )
        etiqueta = c.create_text(
            x, y, text=texto, fill=color,
            font=("Arial", 15, "bold"), tags=("menu", tag),
        )

        def entrar(_evento):
            c.itemconfig(fondo, fill=color, width=4)
            c.itemconfig(etiqueta, fill=self.FONDO)
            c.config(cursor="hand2")

        def salir(_evento):
            c.itemconfig(fondo, fill=self.PANEL, width=2)
            c.itemconfig(etiqueta, fill=color)
            c.config(cursor="")

        c.tag_bind(tag, "<Enter>", entrar)
        c.tag_bind(tag, "<Leave>", salir)
        c.tag_bind(tag, "<Button-1>", lambda _evento: comando())
        self.tags_botones.append(tag)

    # ---------- Animación ----------
    def _animar(self):
        c = self.app.canvas
        w = self.app.ancho
        h = self.app.alto
        self.tiempo += 1

        # Estrellas: caen lentamente y parpadean
        for item, velocidad, r, fase, ritmo in self.estrellas:
            x1, y1, x2, y2 = c.coords(item)
            x, y = (x1 + x2) / 2, (y1 + y2) / 2 + velocidad
            if y > h:
                x, y = random.uniform(0, w), 0

            brillo = (math.sin(self.tiempo * ritmo + fase) + 1) / 2
            if brillo > 0.8:
                color, tam = "#ffffff", r + 0.8
            elif brillo > 0.5:
                color, tam = self.AMARILLO, r
            elif brillo > 0.2:
                color, tam = "#8f8450", r
            else:
                color, tam = self.FONDO, r      # apagada
            c.coords(item, x - tam, y - tam, x + tam, y + tam)
            c.itemconfig(item, fill=color)

        self._mover_atomo()

        self.animacion = c.after(30, self._animar)
