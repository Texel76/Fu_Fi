GRAVEDAD = 0.6
SALTO_BASE = -14.0


class Bola:
    def __init__(self, nombre, x, y, radio, color, multiplicador_salto=1.0, velocidad=5):
        self.nombre = nombre
        self.x = x
        self.y = y
        self.radio = radio
        self.color = color
        self.multiplicador_salto = multiplicador_salto
        self.velocidad = velocidad
        self.vy = 0.0
        self.en_suelo = False
        self.item = None

    def mover_horizontal(self, teclas, tecla_izq, tecla_der):
        dx = 0
        if tecla_izq in teclas:
            dx -= 1
        if tecla_der in teclas:
            dx += 1
        self.x += dx * self.velocidad

    def intentar_saltar(self, teclas, teclas_salto):
        salta = any(t in teclas for t in teclas_salto)
        if salta and self.en_suelo:
            self.vy = SALTO_BASE * self.multiplicador_salto
            self.en_suelo = False

    def mover_horizontal_controles(self, teclas, controles):
        dx = controles.mover_x(teclas)
        self.x += dx * self.velocidad

    def intentar_saltar_controles(self, teclas, controles):
        # mover_y devuelve <= -1 cuando se pulsa arriba o el botón de salto asignado
        if controles.mover_y(teclas) < 0 and self.en_suelo:
            self.vy = SALTO_BASE * self.multiplicador_salto
            self.en_suelo = False

    def aplicar_gravedad(self, suelo_y, superficies=None):
        self.vy += GRAVEDAD
        anterior_y = self.y
        self.y += self.vy
        self.en_suelo = False

        if self.y + self.radio >= suelo_y:
            self.y = suelo_y - self.radio
            self.vy = 0.0
            self.en_suelo = True

        if superficies:
            for x1, y1, x2 in superficies:
                dentro_x = self.x + self.radio >= x1 and self.x - self.radio <= x2
                venia_arriba = anterior_y + self.radio <= y1 + 8
                cruzo_techo = self.y + self.radio >= y1
                if dentro_x and venia_arriba and cruzo_techo and self.vy >= 0:
                    self.y = y1 - self.radio
                    self.vy = 0.0
                    self.en_suelo = True

    def dibujar(self, canvas):
        x1 = self.x - self.radio
        y1 = self.y - self.radio
        x2 = self.x + self.radio
        y2 = self.y + self.radio

        if self.item is None:
            self.item = canvas.create_oval(x1, y1, x2, y2, fill=self.color, outline="")
        else:
            canvas.coords(self.item, x1, y1, x2, y2)

    def borrar(self, canvas):
        if self.item is not None:
            canvas.delete(self.item)
            self.item = None


class SistemaJugadores:
    def __init__(self, x, y, controles_fu, controles_fi):
        self.controles_fu = controles_fu
        self.controles_fi = controles_fi
        self.dividido = False

        self.fusion = Bola("fusion", x, y, radio=28, color="orange", multiplicador_salto=0.0, velocidad=3)
        self.fu = Bola("fu", x - 35, y, radio=22, color="yellow", multiplicador_salto=0.5, velocidad=4)
        self.fi = Bola("fi", x + 35, y, radio=10, color="red", multiplicador_salto=1.0, velocidad=6)

    def bolas_activas(self):
        if not self.dividido:
            return [self.fusion]
        return [self.fu, self.fi]

    def reiniciar(self, x, y):
        self.dividido = False
        self.fusion.x = x
        self.fusion.y = y
        self.fusion.vy = 0.0
        self.fusion.en_suelo = False

        self.fu.x = x - 35
        self.fu.y = y
        self.fu.vy = 0.0
        self.fu.en_suelo = False

        self.fi.x = x + 35
        self.fi.y = y
        self.fi.vy = 0.0
        self.fi.en_suelo = False

    def alternar_division(self, canvas):
        # Solo permite dividir cuando están juntos (fusionados)
        if not self.dividido:
            self.fusion.borrar(canvas)
            self.fu.x = self.fusion.x - 35
            self.fu.y = self.fusion.y
            self.fu.vy = self.fusion.vy
            self.fu.en_suelo = self.fusion.en_suelo

            self.fi.x = self.fusion.x + 35
            self.fi.y = self.fusion.y
            self.fi.vy = self.fusion.vy
            self.fi.en_suelo = self.fusion.en_suelo
            self.dividido = True

    def _comprobar_fusion_automatica(self, canvas):
        if not self.dividido:
            return

        dx = self.fi.x - self.fu.x
        dy = self.fi.y - self.fu.y
        distancia = (dx ** 2 + dy ** 2) ** 0.5
        distancia_contacto = self.fu.radio + self.fi.radio

        if distancia <= distancia_contacto:
            self.fu.borrar(canvas)
            self.fi.borrar(canvas)
            self.fusion.x = (self.fu.x + self.fi.x) / 2
            self.fusion.y = min(self.fu.y, self.fi.y)
            self.fusion.vy = min(self.fu.vy, self.fi.vy)
            self.fusion.en_suelo = False
            self.dividido = False

    def actualizar(self, teclas, suelo_y, canvas=None, superficies=None):
        if not self.dividido:
            dx_fu = self.controles_fu.mover_x(teclas)
            dx_fi = self.controles_fi.mover_x(teclas)
            dx = max(-1, min(1, dx_fu + dx_fi))
            self.fusion.x += dx * self.fusion.velocidad

            dy_fu = self.controles_fu.mover_y(teclas)
            dy_fi = self.controles_fi.mover_y(teclas)
            if (dy_fu < 0 or dy_fi < 0) and self.fusion.en_suelo:
                self.fusion.vy = SALTO_BASE * self.fusion.multiplicador_salto
                self.fusion.en_suelo = False

            self.fusion.aplicar_gravedad(suelo_y, superficies)
        else:
            self.fu.mover_horizontal_controles(teclas, self.controles_fu)
            self.fu.intentar_saltar_controles(teclas, self.controles_fu)
            self.fu.aplicar_gravedad(suelo_y, superficies)

            self.fi.mover_horizontal_controles(teclas, self.controles_fi)
            self.fi.intentar_saltar_controles(teclas, self.controles_fi)
            self.fi.aplicar_gravedad(suelo_y, superficies)

            if canvas is not None:
                self._comprobar_fusion_automatica(canvas)

    def dibujar(self, canvas):
        if not self.dividido:
            self.fusion.dibujar(canvas)
        else:
            self.fu.dibujar(canvas)
            self.fi.dibujar(canvas)

    def borrar(self, canvas):
        self.fusion.borrar(canvas)
        self.fu.borrar(canvas)
        self.fi.borrar(canvas)