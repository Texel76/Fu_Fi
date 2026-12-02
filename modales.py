import tkinter as tk


class _PanelModal:
    """Base visual compartida por la pausa y el aviso de nivel completado."""

    FONDO_PANEL = "#0b0d22"
    FONDO_BOTON = "#0d0d2b"
    FONDO_BOTON_HOVER = "#1b1a42"
    AMARILLO = "#ffd400"
    AMARILLO_OSCURO = "#7a6400"
    VERDE = "#0aff58"
    ROSA = "#ff4d6d"
    TEXTO_SUAVE = "#8f93b8"

    TAG_UI = "modal_ui"
    TAGS_BOTONES = ()

    def __init__(self, app):
        self.app = app
        self.visible = False

    # ---------- Dibujo ----------
    def _rect_redondeado(self, canvas, x1, y1, x2, y2, r, **kwargs):
        pts = [
            x1 + r, y1,
            x2 - r, y1,
            x2, y1,
            x2, y1 + r,
            x2, y2 - r,
            x2, y2,
            x2 - r, y2,
            x1 + r, y2,
            x1, y2,
            x1, y2 - r,
            x1, y1 + r,
            x1, y1,
        ]
        kwargs.setdefault("tags", (self.TAG_UI,))
        return canvas.create_polygon(pts, smooth=True, splinesteps=20, **kwargs)

    def _icono_casa(self, canvas, x, y, color, tag):
        tags = (tag, self.TAG_UI)
        canvas.create_line(
            x - 17, y - 3, x, y - 19, x + 17, y - 3,
            fill=color, width=3, capstyle="round", joinstyle="round", tags=tags,
        )
        canvas.create_rectangle(
            x - 12, y - 3, x + 12, y + 17,
            fill="", outline=color, width=3, tags=tags,
        )
        canvas.create_rectangle(
            x - 3, y + 6, x + 3, y + 17,
            fill="", outline=color, width=2, tags=tags,
        )

    def _icono_play(self, canvas, x, y, color, tag):
        canvas.create_polygon(
            x - 10, y - 16, x + 15, y, x - 10, y + 16,
            fill=color, outline=color, width=2, joinstyle="round",
            tags=(tag, self.TAG_UI),
        )

    def _icono_flecha(self, canvas, x, y, color, tag):
        # Solo la cabeza de la flecha: un chevron ">"
        canvas.create_line(
            x - 7, y - 16, x + 9, y, x - 7, y + 16,
            fill=color, width=4, capstyle="round", joinstyle="round",
            tags=(tag, self.TAG_UI),
        )

    def _boton(self, canvas, cx, cy, w, h, color, texto, tag, icono, accion):
        bg = self._rect_redondeado(
            canvas, cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2, 22,
            fill=self.FONDO_BOTON, outline=color, width=2, tags=(tag, self.TAG_UI),
        )
        icono(canvas, cx - w // 2 + 46, cy, color, tag)
        label = canvas.create_text(
            cx + 22, cy, text=texto, fill=color,
            font=("Arial", 15, "bold"), tags=(tag, self.TAG_UI),
        )

        def _entrar(_e):
            canvas.config(cursor="hand2")
            canvas.itemconfig(bg, fill=self.FONDO_BOTON_HOVER, width=3)
            canvas.itemconfig(label, fill="#ffffff")

        def _salir(_e):
            canvas.config(cursor="")
            canvas.itemconfig(bg, fill=self.FONDO_BOTON, width=2)
            canvas.itemconfig(label, fill=color)

        def _clic(_e):
            canvas.config(cursor="")
            accion()

        canvas.tag_bind(tag, "<Enter>", _entrar)
        canvas.tag_bind(tag, "<Leave>", _salir)
        canvas.tag_bind(tag, "<Button-1>", _clic)

    def _dibujar_panel(self, panel_w, panel_h, titulo, tam_titulo,
                       subtitulo=None, pista=None):
        """Dibuja velo, resplandor, panel, título y pista. Devuelve (cx, cy)."""
        canvas = self.app.canvas
        ancho, alto = self.app.ancho, self.app.alto
        cx, cy = ancho // 2, alto // 2

        # Velo que oscurece el nivel
        canvas.create_rectangle(
            0, 0, ancho, alto,
            fill="#02030c", stipple="gray50", outline="",
            tags=(self.TAG_UI,),
        )

        x1, y1 = cx - panel_w // 2, cy - panel_h // 2
        x2, y2 = cx + panel_w // 2, cy + panel_h // 2

        # Resplandor: contornos concéntricos que se desvanecen hacia el fondo
        for grosor, color in ((14, "#17140a"), (10, "#2b2409"), (6, "#4d3f06")):
            pad = grosor // 2
            self._rect_redondeado(
                canvas, x1 - pad, y1 - pad, x2 + pad, y2 + pad, 38 + pad,
                fill="", outline=color, width=grosor,
            )

        # Panel sólido y marco interior
        self._rect_redondeado(
            canvas, x1, y1, x2, y2, 38,
            fill=self.FONDO_PANEL, outline=self.AMARILLO, width=3,
        )
        self._rect_redondeado(
            canvas, x1 + 10, y1 + 10, x2 - 10, y2 - 10, 30,
            fill="", outline="#2a2a52", width=1,
        )

        # Título con sombra, igual que el del menú
        ty = y1 + 62
        fuente = ("Arial", tam_titulo, "bold")
        canvas.create_text(
            cx + 3, ty + 3, text=titulo, fill=self.AMARILLO_OSCURO,
            font=fuente, tags=(self.TAG_UI,),
        )
        canvas.create_text(
            cx, ty, text=titulo, fill=self.AMARILLO,
            font=fuente, tags=(self.TAG_UI,),
        )

        linea_y = ty + 36
        if subtitulo:
            canvas.create_text(
                cx, ty + 36, text=subtitulo, fill=self.VERDE,
                font=("Arial", 12, "italic"), tags=(self.TAG_UI,),
            )
            linea_y = ty + 58
        canvas.create_line(
            cx - 70, linea_y, cx + 70, linea_y,
            fill=self.AMARILLO_OSCURO, width=2, capstyle="round",
            tags=(self.TAG_UI,),
        )

        if pista:
            canvas.create_text(
                cx, y2 - 26, text=pista,
                fill=self.TEXTO_SUAVE, font=("Arial", 10, "italic"),
                tags=(self.TAG_UI,),
            )
        return cx, cy

    # ---------- Ocultar ----------
    def ocultar(self):
        canvas = self.app.canvas
        for tag in self.TAGS_BOTONES:
            for ev in ("<Enter>", "<Leave>", "<Button-1>"):
                canvas.tag_unbind(tag, ev)
        canvas.delete(self.TAG_UI)
        canvas.config(cursor="")
        self.visible = False


class Pausa(_PanelModal):
    TAG_UI = "pausa_ui"
    TAGS_BOTONES = ("pausa_btn_casa", "pausa_btn_play")

    def mostrar(self):
        if self.visible:
            return
        self.visible = True
        self.app.teclas.clear()

        canvas = self.app.canvas
        cx, cy = self._dibujar_panel(
            560, 300, "PAUSA", 38, pista="ESC para continuar",
        )
        by = cy + 38
        self._boton(
            canvas, cx - 128, by, 230, 78, self.ROSA, "MENÚ",
            "pausa_btn_casa", self._icono_casa, self.app.ir_a_menu,
        )
        self._boton(
            canvas, cx + 128, by, 230, 78, self.AMARILLO, "SEGUIR",
            "pausa_btn_play", self._icono_play, self.ocultar,
        )

    def alternar(self):
        if self.app.modo != "nivel" or self.app.nivel_actual is None or self.app.nivel_completado:
            return
        if self.visible:
            self.ocultar()
        else:
            self.mostrar()


class NivelCompletado(_PanelModal):
    TAG_UI = "completado_ui"
    TAGS_BOTONES = ("completado_btn_casa", "completado_btn_sig")

    def mostrar(self, hay_siguiente=True):
        if self.visible:
            return
        self.visible = True
        self.app.teclas.clear()

        canvas = self.app.canvas
        cx, cy = self._dibujar_panel(
            640, 300, "¡NIVEL COMPLETADO!", 32,
            subtitulo="Fu y Fi, fusionados",
            pista="ESC para volver al menú",
        )
        by = cy + 46
        self._boton(
            canvas, cx - 140, by, 250, 78, self.ROSA, "MENÚ",
            "completado_btn_casa", self._icono_casa, self.app.ir_a_menu,
        )
        self._boton(
            canvas, cx + 140, by, 250, 78, self.AMARILLO,
            "SIGUIENTE" if hay_siguiente else "NIVELES",
            "completado_btn_sig", self._icono_flecha,
            self.app.ir_a_siguiente_nivel,
        )