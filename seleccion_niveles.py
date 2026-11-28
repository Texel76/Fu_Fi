from menu import Menu


class SeleccionNiveles(Menu):
    """Pantalla de selección de niveles. Hereda de Menu para reutilizar
    las estrellas, los botones redondeados y la animación."""

    CIAN = "#2ee6d6"  # color propio: no depende de menu.py
    COLORES_TARJETAS = ["#2ee6d6", "#ff9f1c", "#ff4d6d", "#ffe600"]

    def mostrar(self):
        self.ocultar()
        c = self.app.canvas
        w = self.app.ancho
        h = self.app.alto

        # Fondo
        c.create_rectangle(0, 0, w, h, fill=self.FONDO, outline="", tags="menu")
        self._crear_estrellas(w, h)
        self._crear_planetas(w, h)

        # Encabezado
        self._crear_encabezado(w / 2, h * 0.15, max(20, min(36, w // 28)))

        # Una tarjeta por cada nivel del diccionario
        self._crear_tarjetas(list(self.app.niveles), w, h)

        self._crear_boton(w / 2, h - 90, "◀  VOLVER", self.ROSA,
                          self.app.ir_a_menu, "btn_volver")
        c.create_text(
            w / 2, h - 42, text="Presiona ESC para regresar al menú",
            fill="#7b83ad", font=("Arial", 11), tags="menu",
        )

        self._animar()

    # ---------- Fondo ----------
    def _crear_planetas(self, w, h):
        c = self.app.canvas
        radio = min(w, h) * 0.22

        # Planetas que asoman por dos esquinas: (x, y, radio, colores)
        planetas = [
            (0, h, radio, ["#141a3a", "#1b2450", "#232f66"]),
            (w, 0, radio * 0.7, ["#241333", "#321a47", "#40215a"]),
        ]
        for x, y, r, colores in planetas:
            for i, color in enumerate(colores):
                actual = r * (1 - i * 0.2)
                c.create_oval(x - actual, y - actual, x + actual, y + actual,
                              fill=color, outline="", tags="menu")

    # ---------- Encabezado ----------
    def _crear_encabezado(self, x, y, tamano):
        c = self.app.canvas
        fuente = ("Arial", tamano, "bold")
        texto = "SELECCIÓN DE NIVELES"

        for dx, dy in ((-3, 0), (3, 0), (0, -3), (0, 3), (3, 3)):
            c.create_text(x + dx, y + dy, text=texto, fill="#8a4b0b",
                          font=fuente, tags="menu")
        c.create_text(x, y, text=texto, fill="#ffd166",
                      font=fuente, tags="menu")

        c.create_text(
            x, y + tamano + 18, text="Elige tu próximo desafío",
            fill=self.CIAN, font=("Arial", 13, "italic"), tags="menu",
        )
        c.create_line(x - 150, y + tamano + 42, x + 150, y + tamano + 42,
                      fill="#3a4275", width=2, tags="menu")

    # ---------- Animación ----------
    def _mover_atomo(self):
        """Reemplaza el método de Menu: mueve los electrones de las tarjetas.
        Menu._animar lo llama en cada cuadro."""
        for item, cx, cy, a, b, giro, fase, vel in self.electrones:
            x, y = self._punto_orbita(cx, cy, a, b, giro,
                                      fase + self.tiempo * vel)
            self.app.canvas.coords(item, x - 6, y - 6, x + 6, y + 6)

    # ---------- Tarjetas ----------
    def _crear_tarjetas(self, numeros, w, h):
        if not numeros:
            return

        columnas = min(4, len(numeros))
        filas = (len(numeros) + columnas - 1) // columnas
        separacion = 30

        arriba, abajo = h * 0.32, h - 140
        ancho = min(220, (w - 60 - separacion * (columnas - 1)) / columnas)
        alto = min(260, (abajo - arriba - separacion * (filas - 1)) / filas)
        alto_total = filas * alto + (filas - 1) * separacion
        inicio_y = arriba + (abajo - arriba - alto_total) / 2

        for i, numero in enumerate(numeros):
            fila, columna = divmod(i, columnas)
            en_fila = min(columnas, len(numeros) - fila * columnas)
            ancho_fila = en_fila * ancho + (en_fila - 1) * separacion
            x = (w - ancho_fila) / 2 + columna * (ancho + separacion)
            y = inicio_y + fila * (alto + separacion)
            color = self.COLORES_TARJETAS[i % len(self.COLORES_TARJETAS)]
            self._crear_tarjeta(x, y, ancho, alto, numero, color)

    def _crear_tarjeta(self, x, y, ancho, alto, numero, color):
        c = self.app.canvas
        tag = f"tarjeta_{numero}"
        tags = ("menu", tag)
        cx = x + ancho / 2

        fondo = self._rectangulo_redondeado(
            x, y, x + ancho, y + alto, 28,
            fill=self.PANEL, outline=color, width=2, tags=tags,
        )

        # Mini átomo con un electrón en órbita
        cy = y + alto * 0.27
        a = min(ancho * 0.28, alto * 0.22)
        b = a * 0.4
        c.create_oval(cx - a, cy - b, cx + a, cy + b,
                      outline="#5a6399", width=2, tags=tags)
        c.create_oval(cx - 9, cy - 9, cx + 9, cy + 9,
                      fill=self.NARANJA, outline="#ffe0b3", tags=tags)
        electron = c.create_oval(0, 0, 0, 0, fill=self.AMARILLO,
                                 outline="white", tags=tags)
        # Datos que usa _mover_atomo para animarlo
        self.electrones.append(
            (electron, cx, cy, a, b, 0, numero * 1.5, 0.08)
        )

        etiqueta = c.create_text(
            cx, y + alto * 0.55, text="NIVEL", fill="#c3c9e8",
            font=("Arial", 13, "bold"), tags=tags,
        )
        cifra = c.create_text(
            cx, y + alto * 0.71, text=str(numero), fill=color,
            font=("Arial", max(18, int(alto * 0.14)), "bold"), tags=tags,
        )
        jugar = c.create_text(
            cx, y + alto * 0.89, text="▶ Jugar", fill=color,
            font=("Arial", 12, "bold"), tags=tags,
        )

        def entrar(_evento):
            c.itemconfig(fondo, fill="#262d57", width=5)
            c.itemconfig(etiqueta, fill="white")
            c.itemconfig(cifra, fill="white")
            c.itemconfig(jugar, fill="white")
            c.config(cursor="hand2")

        def salir(_evento):
            c.itemconfig(fondo, fill=self.PANEL, width=2)
            c.itemconfig(etiqueta, fill="#c3c9e8")
            c.itemconfig(cifra, fill=color)
            c.itemconfig(jugar, fill=color)
            c.config(cursor="")

        c.tag_bind(tag, "<Enter>", entrar)
        c.tag_bind(tag, "<Leave>", salir)
        c.tag_bind(tag, "<Button-1>",
                   lambda _evento, n=numero: self.app.ir_a_nivel(n))
        self.tags_botones.append(tag)