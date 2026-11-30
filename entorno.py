#PLACA
class PlacaPresion:
    def __init__(
        self,
        x1,
        y1,
        x2,
        y2,
        nombre_requerido,
        color_base,
        color_activa,
        barrera_objetivo=None,
        un_solo_uso=False,
        color_usada="#334155",
    ):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.nombre_requerido = nombre_requerido
        self.color_base = color_base
        self.color_activa = color_activa
        self.barrera_objetivo = barrera_objetivo
        self.un_solo_uso = un_solo_uso
        self.color_usada = color_usada
        self.activada = False
        self.usada = False
        self.item = None
        self.texto_item = None

    def comprobar(self, bolas, canvas=None):
        if self.un_solo_uso and self.usada:
            self.activada = True
            return

        if not self.un_solo_uso:
            self.activada = False

        for bola in bolas:
            cerca_x = bola.x + bola.radio >= self.x1 and bola.x - bola.radio <= self.x2
            cerca_y = bola.y + bola.radio >= self.y1 - 6 and bola.y - bola.radio <= self.y2
            if cerca_x and cerca_y and bola.nombre == self.nombre_requerido:
                self.activada = True
                if self.un_solo_uso:
                    self.usada = True
                    if self.barrera_objetivo is not None and canvas is not None:
                        self.barrera_objetivo.destruir(canvas)
                break

    def dibujar(self, canvas):
        if self.un_solo_uso and self.usada:
            color = self.color_usada
        else:
            color = self.color_activa if self.activada else self.color_base

        if self.item is None:
            self.item = canvas.create_rectangle(
                self.x1,
                self.y1,
                self.x2,
                self.y2,
                fill=color,
                outline="white",
                width=1,
            )
        else:
            canvas.itemconfig(self.item, fill=color)

        if self.un_solo_uso and self.usada:
            etiqueta = "USADA"
        elif self.activada:
            etiqueta = self.nombre_requerido
        else:
            etiqueta = ""

        centro_x = (self.x1 + self.x2) // 2
        arriba_y = self.y1 - 18

        if self.texto_item is None:
            self.texto_item = canvas.create_text(
                centro_x,
                arriba_y,
                text=etiqueta,
                fill="white",
                font=("Arial", 11, "bold"),
            )
        else:
            canvas.itemconfig(self.texto_item, text=etiqueta)

    def borrar(self, canvas):
        if self.item is not None:
            canvas.delete(self.item)
            self.item = None
        if self.texto_item is not None:
            canvas.delete(self.texto_item)
            self.texto_item = None

    def reiniciar(self, canvas):
        self.activada = False
        self.usada = False
        self.borrar(canvas)
        self.dibujar(canvas)

#PINCHOS
class Pinchos:
    def __init__(self, x1, y1, x2, y2, cantidad=1, color="#7f1d1d", borde="#fca5a5", rotacion=0):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.cantidad = max(1, int(cantidad))
        self.color = color
        self.borde = borde
        self.rotacion = int(rotacion) % 360
        self.items = []

    def _poligonos(self):
        ang = self.rotacion % 360
        poligonos = []

        if ang in (0, 180):
            ancho_total = self.x2 - self.x1
            paso = ancho_total / self.cantidad
            for i in range(self.cantidad):
                bx1 = self.x1 + i * paso
                bx2 = bx1 + paso
                cx = (bx1 + bx2) / 2
                if ang == 0:
                    # Punta hacia arriba
                    pts = (bx1, self.y2, cx, self.y1, bx2, self.y2)
                else:
                    # Punta hacia abajo
                    pts = (bx1, self.y1, cx, self.y2, bx2, self.y1)
                poligonos.append(pts)
        else:
            alto_total = self.y2 - self.y1
            paso = alto_total / self.cantidad
            for i in range(self.cantidad):
                by1 = self.y1 + i * paso
                by2 = by1 + paso
                cy = (by1 + by2) / 2
                if ang == 90:
                    # Punta hacia la derecha
                    pts = (self.x1, by1, self.x2, cy, self.x1, by2)
                else:
                    # 270: punta hacia la izquierda
                    pts = (self.x2, by1, self.x1, cy, self.x2, by2)
                poligonos.append(pts)

        return poligonos

    def dibujar(self, canvas):
        self.borrar(canvas)
        for pts in self._poligonos():
            item = canvas.create_polygon(*pts, fill=self.color, outline=self.borde, width=1)
            self.items.append(item)

    def borrar(self, canvas):
        for item in self.items:
            canvas.delete(item)
        self.items = []

    def colisiona_con_bolas(self, bolas):
        for bola in bolas:
            for pts in self._poligonos():
                xs = pts[0::2]
                ys = pts[1::2]
                min_x, max_x = min(xs), max(xs)
                min_y, max_y = min(ys), max(ys)
                if (
                    bola.x + bola.radio * 0.75 > min_x
                    and bola.x - bola.radio * 0.75 < max_x
                    and bola.y + bola.radio * 0.75 > min_y
                    and bola.y - bola.radio * 0.75 < max_y
                ):
                    return True
        return False

#PISO
class PisoFragil:
    def __init__(self, x1, y1, x2, y2, nombres_que_rompen=("fu", "fusion"), color="#7dd3fc", borde="#e0f2fe"):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.nombres_que_rompen = set(nombres_que_rompen)
        self.color = color
        self.borde = borde
        self.roto = False
        self.item = None

    def comprobar_y_romper(self, bolas, canvas):
        if self.roto:
            return False

        for bola in bolas:
            encima_x = bola.x + bola.radio >= self.x1 and bola.x - bola.radio <= self.x2
            toca_y = bola.y + bola.radio >= self.y1 - 4 and bola.y - bola.radio <= self.y2
            if encima_x and toca_y and bola.nombre in self.nombres_que_rompen:
                self.roto = True
                self.borrar(canvas)
                return True
        return False

    def dibujar(self, canvas):
        if self.roto or self.item is not None:
            return
        self.item = canvas.create_rectangle(
            self.x1,
            self.y1,
            self.x2,
            self.y2,
            fill=self.color,
            outline=self.borde,
            width=2,
        )

    def borrar(self, canvas):
        if self.item is not None:
            canvas.delete(self.item)
            self.item = None

    def reiniciar(self, canvas):
        self.roto = False
        self.borrar(canvas)
        self.dibujar(canvas)

#PUERTA
class Puerta:
    def __init__(
        self,
        x1,
        y1,
        x2,
        y2,
        color_borde="#78350f",
        color_cerrada="#78350f",
        color_abierta="#ffffff",
        grosor_borde=4,
    ):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.color_borde = color_borde
        self.color_cerrada = color_cerrada
        self.color_abierta = color_abierta
        self.grosor_borde = grosor_borde
        self.abierta = False
        self.item = None

    def actualizar_estado(self, abierta):
        self.abierta = bool(abierta)

    def dibujar(self, canvas):
        relleno = self.color_abierta if self.abierta else self.color_cerrada
        if self.item is None:
            self.item = canvas.create_rectangle(
                self.x1,
                self.y1,
                self.x2,
                self.y2,
                fill=relleno,
                outline=self.color_borde,
                width=self.grosor_borde,
            )
        else:
            canvas.itemconfig(self.item, fill=relleno, outline=self.color_borde)

    def borrar(self, canvas):
        if self.item is not None:
            canvas.delete(self.item)
            self.item = None

#BLOQUES_ACTIVADORES
class Barrera:

    def __init__(self, x1, y1, x2, y2, color_relleno="#eab308", color_borde="#fef08a"):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.color_relleno = color_relleno
        self.color_borde = color_borde
        self.destruida = False
        self.item = None

    def destruir(self, canvas):
        if not self.destruida:
            self.destruida = True
            self.borrar(canvas)

    def dibujar(self, canvas):
        if self.destruida or self.item is not None:
            return
        self.item = canvas.create_rectangle(
            self.x1,
            self.y1,
            self.x2,
            self.y2,
            fill=self.color_relleno,
            outline=self.color_borde,
            width=2,
        )

    def borrar(self, canvas):
        if self.item is not None:
            canvas.delete(self.item)
            self.item = None

    def reiniciar(self, canvas):
        self.destruida = False
        self.borrar(canvas)
        self.dibujar(canvas)

    def resolver_colision(self, bola):
        if self.destruida:
            return False

        r = bola.radio
        prev_x = getattr(bola, "prev_x", bola.x)
        prev_y = getattr(bola, "prev_y", bola.y)

        if (
            bola.x + r <= self.x1
            or bola.x - r >= self.x2
            or bola.y + r <= self.y1
            or bola.y - r >= self.y2
        ):
            return False

        # Misma física de bloque sólido: arriba, abajo y costados
        if bola.vy >= 0 and prev_y + r <= self.y1 + 6:
            bola.y = self.y1 - r
            bola.vy = 0.0
            if hasattr(bola, "en_suelo"):
                bola.en_suelo = True
            return True

        if bola.vy < 0 and prev_y - r >= self.y2 - 6:
            bola.y = self.y2 + r
            bola.vy = 0.0
            return True

        solape_x = min(bola.x + r, self.x2) - max(bola.x - r, self.x1)
        solape_y = min(bola.y + r, self.y2) - max(bola.y - r, self.y1)

        if solape_y < solape_x:
            if bola.y <= (self.y1 + self.y2) / 2:
                bola.y = self.y1 - r
                if hasattr(bola, "en_suelo"):
                    bola.en_suelo = True
            else:
                bola.y = self.y2 + r
            bola.vy = 0.0
        else:
            if prev_x + r <= self.x1 + 6 or (bola.x + r - self.x1) < (self.x2 - (bola.x - r)):
                bola.x = self.x1 - r
            else:
                bola.x = self.x2 + r
            if hasattr(bola, "vx"):
                bola.vx = 0.0

        return True

#TRAMPOLIN
velocidad = 0.8


class Trampolin:
    def __init__(
        self,
        x1,
        y1,
        x2,
        y2,
        impulso_base=-18.0,
        multiplicadores=None,
        color="#22c55e",
        borde="#bbf7d0",
        velocidad=velocidad,
    ):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2
        self.impulso_base = impulso_base
        self.multiplicadores = multiplicadores or {
            "fi": 1.45,
            "fu": 0.75,
            "fusion": 1.0,
        }
        self.color = color
        self.borde = borde
        self.velocidad = velocidad
        self.activado_timer = 0
        self.item = None

    def comprobar_y_impulsar(self, bolas):
        impulso_aplicado = False

        for bola in bolas:
            encima_x = bola.x + bola.radio >= self.x1 and bola.x - bola.radio <= self.x2
            toca_y = bola.y + bola.radio >= self.y1 - 6 and bola.y - bola.radio <= self.y2
            if encima_x and toca_y and bola.vy >= 0:
                mult = self.multiplicadores.get(bola.nombre, 1.0)
                bola.y = self.y1 - bola.radio - 1
                bola.vy = self.impulso_base * mult * self.velocidad
                bola.en_suelo = False
                self.activado_timer = 8
                impulso_aplicado = True

        return impulso_aplicado

    def dibujar(self, canvas):
        if self.activado_timer > 0:
            self.activado_timer -= 1
            alto_visual = 6
            y_arriba = self.y2 - alto_visual
            relleno = "#4ade80"
        else:
            y_arriba = self.y1
            relleno = self.color

        if self.item is None:
            self.item = canvas.create_rectangle(
                self.x1,
                y_arriba,
                self.x2,
                self.y2,
                fill=relleno,
                outline=self.borde,
                width=2,
            )
        else:
            canvas.coords(self.item, self.x1, y_arriba, self.x2, self.y2)
            canvas.itemconfig(self.item, fill=relleno)

    def borrar(self, canvas):
        if self.item is not None:
            canvas.delete(self.item)
            self.item = None

import time


class Timer:
    def __init__(
        self,
        x1,
        y1,
        x2,
        y2=None,
        segundos_limite=30,
        color_relleno="#111827",
        color_borde="#facc15",
        color_texto="#facc15",
        color_alerta="#ef4444",
    ):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2 if y2 is not None else y1 + 32
        self.segundos_limite = max(0, float(segundos_limite))
        self.color_relleno = color_relleno
        self.color_borde = color_borde
        self.color_texto = color_texto
        self.color_alerta = color_alerta

        self.item_rect = None
        self.item_texto = None
        self._inicio = time.monotonic()
        self.restante = self.segundos_limite
        self.agotado = False

    def reiniciar(self, canvas=None):
        self._inicio = time.monotonic()
        self.restante = self.segundos_limite
        self.agotado = False
        if canvas is not None:
            self.dibujar(canvas)

    def actualizar(self):
        if self.segundos_limite <= 0:
            self.restante = 0.0
            self.agotado = False
            return False

        transcurrido = time.monotonic() - self._inicio
        self.restante = max(0.0, self.segundos_limite - transcurrido)
        self.agotado = self.restante <= 0.0
        return self.agotado

    def dibujar(self, canvas):
        if self.segundos_limite <= 0:
            self.borrar(canvas)
            return

        cx = (self.x1 + self.x2) / 2
        cy = (self.y1 + self.y2) / 2
        col_txt = self.color_alerta if self.restante <= 5.0 else self.color_texto
        txt = f"{self.restante:.1f}s"

        if self.item_rect is None:
            self.item_rect = canvas.create_rectangle(
                self.x1,
                self.y1,
                self.x2,
                self.y2,
                fill=self.color_relleno,
                outline=self.color_borde,
                width=2,
            )
        else:
            canvas.coords(self.item_rect, self.x1, self.y1, self.x2, self.y2)
            canvas.itemconfig(self.item_rect, fill=self.color_relleno, outline=self.color_borde)

        if self.item_texto is None:
            self.item_texto = canvas.create_text(
                cx,
                cy,
                text=txt,
                fill=col_txt,
                font=("Arial", 11, "bold"),
            )
        else:
            canvas.coords(self.item_texto, cx, cy)
            canvas.itemconfig(self.item_texto, text=txt, fill=col_txt)

    def borrar(self, canvas):
        if self.item_rect is not None:
            canvas.delete(self.item_rect)
            self.item_rect = None
        if self.item_texto is not None:
            canvas.delete(self.item_texto)
            self.item_texto = None