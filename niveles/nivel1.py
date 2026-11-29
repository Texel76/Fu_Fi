# Importar con: from niveles.nivel1 import Nivel1
import random

from entorno import Barrera, Pinchos, PisoFragil, PlacaPresion, Puerta, Timer, Trampolin
from personajes import SistemaJugadores


class Nivel1:
    def __init__(self, app):
        self.app = app
        self.w = self.app.ancho
        self.h = self.app.alto
        self.suelo_y = self.h - 40
        self.elementos = []
        self._items_estrellas = []
        self._items_bloques = []

        def rx(px):
            return int(px * self.w)

        def ry(py):
            return int(py * self.h)

        self.inicio_x = rx(0.491)
        self.inicio_y = ry(0.148)
        self.jugadores = SistemaJugadores(
            x=self.inicio_x,
            y=self.inicio_y,
            controles_fu=self.app.controles_fu,
            controles_fi=self.app.controles_fi,
        )

        self.timer = Timer(rx(0.446), ry(0.013), rx(0.545), ry(0.062), segundos_limite=40)

        self.plataformas_solidas = [
            (rx(0.446), ry(0.201), rx(0.536), ry(0.228)),
            (rx(0.536), ry(-0.013), rx(0.545), ry(0.134)),
            (rx(0.223), ry(0.322), rx(0.446), ry(0.336)),
            (rx(0.098), ry(0.201), rx(0.232), ry(0.215)),
            (rx(0.848), ry(0.067), rx(0.857), ry(0.336)),
            (rx(0.804), ry(0.215), rx(0.839), ry(0.228)),
            (rx(0.536), ry(0.148), rx(0.759), ry(0.161)),
            (rx(0.098), ry(0.201), rx(0.107), ry(0.376)),
            (rx(0.054), ry(0.456), rx(0.107), ry(0.47)),
            (rx(0.812), ry(0.067), rx(0.893), ry(0.081)),
            (rx(0.179), ry(0.577), rx(0.357), ry(0.604)),
            (rx(0.357), ry(0.537), rx(0.402), ry(0.604)),
            (rx(0.196), ry(0.389), rx(0.339), ry(0.403)),
            (rx(0.402), ry(0.537), rx(0.67), ry(0.55)),
            (rx(0.92), ry(0.295), rx(0.964), ry(0.309)),
            (rx(0.839), ry(0.537), rx(0.884), ry(0.55)),
            (rx(0.83), ry(0.349), rx(0.839), ry(0.685)),
            (rx(0.045), ry(0.537), rx(0.179), ry(0.604)),
            (rx(0.393), ry(0.617), rx(0.402), ry(0.738)),
            (rx(0.411), ry(0.725), rx(0.446), ry(0.738)),
            (rx(0.527), ry(0.242), rx(0.536), ry(0.336)),
            (rx(0.536), ry(0.322), rx(0.839), ry(0.336)),
            (rx(0.0), ry(0.953), rx(1.0), ry(1.128)),
            (rx(0.286), ry(0.201), rx(0.312), ry(0.215)),
            (rx(0.357), ry(0.201), rx(0.384), ry(0.215)),
            (rx(0.964), ry(-0.054), rx(1.0), ry(0.953)),
            (rx(0.045), ry(0.0), rx(0.964), ry(0.027)),
            (rx(0.0), ry(0.0), rx(0.045), ry(0.953)),
            (rx(0.045), ry(0.738), rx(0.179), ry(0.752)),
            (rx(0.562), ry(0.752), rx(0.964), ry(0.953)),
            (rx(0.536), ry(0.725), rx(0.964), ry(0.738)),
            (rx(0.214), ry(0.564), rx(0.241), ry(0.577)),
            (rx(0.295), ry(0.564), rx(0.321), ry(0.577)),
        ]

        self.trampolines = [
            Trampolin(rx(0.268), ry(0.564), rx(0.277), ry(0.577), impulso_base=-21.0, multiplicadores={'fu': 1.25, 'fi': 1.4, 'fusion': 1.1}),
            Trampolin(rx(0.348), ry(0.564), rx(0.357), ry(0.577), impulso_base=-21.0, multiplicadores={'fu': 1.25, 'fi': 1.4, 'fusion': 1.1}),
        ]

        self.pinchos = [
            Pinchos(rx(0.223), ry(0.295), rx(0.241), ry(0.322), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.241), ry(0.295), rx(0.259), ry(0.322), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.259), ry(0.295), rx(0.277), ry(0.322), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.339), ry(0.295), rx(0.357), ry(0.322), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.357), ry(0.295), rx(0.375), ry(0.322), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.375), ry(0.295), rx(0.393), ry(0.322), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.393), ry(0.295), rx(0.411), ry(0.322), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.411), ry(0.295), rx(0.429), ry(0.322), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.429), ry(0.295), rx(0.446), ry(0.322), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.277), ry(0.295), rx(0.295), ry(0.322), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.295), ry(0.295), rx(0.312), ry(0.322), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.312), ry(0.295), rx(0.33), ry(0.322), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.554), ry(0.295), rx(0.571), ry(0.322), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.643), ry(0.295), rx(0.661), ry(0.322), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.661), ry(0.295), rx(0.679), ry(0.322), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.679), ry(0.295), rx(0.696), ry(0.322), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.696), ry(0.295), rx(0.714), ry(0.322), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.821), ry(0.295), rx(0.839), ry(0.322), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.804), ry(0.295), rx(0.821), ry(0.322), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.634), ry(0.121), rx(0.652), ry(0.148), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.652), ry(0.121), rx(0.67), ry(0.148), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.223), ry(0.403), rx(0.241), ry(0.43), cantidad=1, color='#7f1d1d', rotacion=180),
            Pinchos(rx(0.241), ry(0.403), rx(0.259), ry(0.43), cantidad=1, color='#7f1d1d', rotacion=180),
            Pinchos(rx(0.259), ry(0.403), rx(0.277), ry(0.43), cantidad=1, color='#7f1d1d', rotacion=180),
            Pinchos(rx(0.277), ry(0.403), rx(0.295), ry(0.43), cantidad=1, color='#7f1d1d', rotacion=180),
            Pinchos(rx(0.295), ry(0.403), rx(0.312), ry(0.43), cantidad=1, color='#7f1d1d', rotacion=180),
            Pinchos(rx(0.92), ry(0.268), rx(0.938), ry(0.295), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.946), ry(0.268), rx(0.964), ry(0.295), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.848), ry(0.51), rx(0.866), ry(0.537), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.545), ry(0.886), rx(0.562), ry(0.913), cantidad=1, color='#7f1d1d', rotacion=270),
            Pinchos(rx(0.545), ry(0.913), rx(0.562), ry(0.94), cantidad=1, color='#7f1d1d', rotacion=270),
            Pinchos(rx(0.545), ry(0.859), rx(0.562), ry(0.886), cantidad=1, color='#7f1d1d', rotacion=270),
            Pinchos(rx(0.545), ry(0.832), rx(0.562), ry(0.859), cantidad=1, color='#7f1d1d', rotacion=270),
            Pinchos(rx(0.545), ry(0.805), rx(0.562), ry(0.832), cantidad=1, color='#7f1d1d', rotacion=270),
            Pinchos(rx(0.545), ry(0.779), rx(0.562), ry(0.805), cantidad=1, color='#7f1d1d', rotacion=270),
            Pinchos(rx(0.545), ry(0.752), rx(0.562), ry(0.779), cantidad=1, color='#7f1d1d', rotacion=270),
        ]

        self.pisos_fragiles = [
            PisoFragil(rx(0.223), ry(0.242), rx(0.446), ry(0.255), nombres_que_rompen=('fu', 'fusion'), color='#0ea5e9', borde='#bae6fd'),
            PisoFragil(rx(0.455), ry(0.725), rx(0.527), ry(0.738), nombres_que_rompen=('fu', 'fusion'), color='#0ea5e9', borde='#bae6fd'),
        ]

        self.barreras = [
            # barrera #1 jugador=fu
            Barrera(rx(0.75), ry(-0.013), rx(0.759), ry(0.148), color_relleno='#eab308', color_borde='#fef08a'),
            # barrera #2 jugador=fi
            Barrera(rx(0.098), ry(0.403), rx(0.107), ry(0.456), color_relleno='#ef4444', color_borde='#fecaca'),
            # barrera #3 jugador=fi
            Barrera(rx(0.661), ry(0.349), rx(0.67), ry(0.523), color_relleno='#ef4444', color_borde='#fecaca'),
            # barrera #4 jugador=fufi
            Barrera(rx(0.17), ry(0.765), rx(0.179), ry(0.953), color_relleno='#fb923c', color_borde='#ffedd5'),
        ]

        self.placas = [
            # placa jugador=fu -> barrera #1
            PlacaPresion(rx(0.062), ry(0.443), rx(0.089), ry(0.456), nombre_requerido='fu', color_base='#eab308', color_activa='#eab308', barrera_objetivo=self.barreras[0], un_solo_uso=True),
            # placa jugador=fi -> barrera #2
            PlacaPresion(rx(0.554), ry(0.134), rx(0.58), ry(0.148), nombre_requerido='fi', color_base='#ef4444', color_activa='#ef4444', barrera_objetivo=self.barreras[1], un_solo_uso=True),
            # placa jugador=fi -> barrera #3
            PlacaPresion(rx(0.929), ry(0.711), rx(0.955), ry(0.725), nombre_requerido='fi', color_base='#ef4444', color_activa='#ef4444', barrera_objetivo=self.barreras[2], un_solo_uso=True),
            # placa jugador=fufi -> barrera #4
            PlacaPresion(rx(0.223), ry(0.94), rx(0.25), ry(0.953), nombre_requerido='fusion', color_base='#fb923c', color_activa='#fb923c', barrera_objetivo=self.barreras[3], un_solo_uso=True),
        ]

        self.puerta = Puerta(rx(0.089), ry(0.819), rx(0.134), ry(0.953), color_borde='#78350f', color_cerrada='#a56c43', color_abierta='#ffffff', grosor_borde=3)

        self._generar_estrellas(65)

    def _generar_estrellas(self, cantidad=65):
        self.estrellas = []
        for _ in range(cantidad):
            self.estrellas.append([
                random.uniform(0, max(600, self.w)),
                random.uniform(0, max(400, self.h)),
                random.choice([1.5, 2.0, 2.5]),
                random.uniform(-0.8, -0.2),
                random.uniform(-0.15, 0.15),
            ])

    def _actualizar_estrellas(self, canvas):
        for i, est in enumerate(self.estrellas):
            est[0] += est[3]
            est[1] += est[4]
            if est[0] < 0:
                est[0] = self.w
            elif est[0] > self.w:
                est[0] = 0
            if est[1] < 0:
                est[1] = self.h
            elif est[1] > self.h:
                est[1] = 0
            x, y, r = est[0], est[1], est[2]
            if i < len(self._items_estrellas):
                canvas.coords(self._items_estrellas[i], x - r, y - r, x + r, y + r)

    def _superficies_activas(self):
        superficies = [(x1, y1, x2) for x1, y1, x2, _y2 in self.plataformas_solidas]
        for piso in self.pisos_fragiles:
            if not piso.roto:
                superficies.append((piso.x1, piso.y1, piso.x2))
        return superficies

    def _resolver_colisiones_solidas(self):
        activas = self.jugadores.bolas_activas()
        for bola in activas:
            for x1, y1, x2, y2 in self.plataformas_solidas:
                dentro_x = bola.x + bola.radio > x1 and bola.x - bola.radio < x2
                if dentro_x and bola.vy < 0:
                    cabeza_anterior = bola.y - bola.radio - bola.vy
                    cabeza_actual = bola.y - bola.radio
                    if cabeza_anterior >= y2 - 6 and cabeza_actual <= y2:
                        bola.y = y2 + bola.radio + 1
                        bola.vy = 0.0
                        continue
                cruza_y = bola.y + bola.radio > y1 + 10 and bola.y - bola.radio < y2 - 8
                if cruza_y and dentro_x:
                    dist_izq = abs((bola.x + bola.radio) - x1)
                    dist_der = abs(x2 - (bola.x - bola.radio))
                    if dist_izq < dist_der:
                        bola.x = x1 - bola.radio - 1
                    else:
                        bola.x = x2 + bola.radio + 1

        for bola in activas:
            for b in self.barreras:
                if b.destruida:
                    continue
                cruza_y = bola.y + bola.radio > b.y1 + 4 and bola.y - bola.radio < b.y2 - 2
                if not cruza_y:
                    continue
                toca_x = bola.x + bola.radio > b.x1 and bola.x - bola.radio < b.x2
                if toca_x:
                    dist_izq = abs((bola.x + bola.radio) - b.x1)
                    dist_der = abs(b.x2 - (bola.x - bola.radio))
                    if dist_izq < dist_der:
                        bola.x = b.x1 - bola.radio - 1
                    else:
                        bola.x = b.x2 + bola.radio + 1

        for bola in activas:
            if bola.x - bola.radio < 0:
                bola.x = bola.radio
            elif bola.x + bola.radio > self.w:
                bola.x = self.w - bola.radio
            if bola.y - bola.radio < 0:
                bola.y = bola.radio
                if bola.vy < 0:
                    bola.vy = 0

    def mostrar(self):
        self.ocultar()
        c = self.app.canvas
        fondo = c.create_rectangle(0, 0, self.w, self.h, fill="#000000", outline="")
        self.elementos = [fondo]

        self._items_estrellas = []
        for x, y, r, _vx, _vy in self.estrellas:
            self._items_estrellas.append(c.create_oval(x - r, y - r, x + r, y + r, fill="#ffffff", outline=""))

        self._items_bloques = []
        for x1, y1, x2, y2 in self.plataformas_solidas:
            self._items_bloques.append(c.create_rectangle(x1, y1, x2, y2, fill="#808080", outline="#9ca3af", width=1))

        for barrera in self.barreras:
            barrera.dibujar(c)
        for placa in self.placas:
            placa.dibujar(c)
        for pincho in self.pinchos:
            pincho.dibujar(c)
        for piso in self.pisos_fragiles:
            piso.dibujar(c)
        for trampolin in self.trampolines:
            trampolin.dibujar(c)
        self.puerta.dibujar(c)
        self.timer.reiniciar(c)
        self.jugadores.dibujar(c)

    def ocultar(self):
        for item in self.elementos:
            self.app.canvas.delete(item)
        self.elementos = []
        for item in self._items_estrellas:
            self.app.canvas.delete(item)
        self._items_estrellas = []
        for item in self._items_bloques:
            self.app.canvas.delete(item)
        self._items_bloques = []
        for barrera in self.barreras:
            barrera.borrar(self.app.canvas)
        for placa in self.placas:
            placa.borrar(self.app.canvas)
        for pincho in self.pinchos:
            pincho.borrar(self.app.canvas)
        for piso in self.pisos_fragiles:
            piso.borrar(self.app.canvas)
        for trampolin in self.trampolines:
            trampolin.borrar(self.app.canvas)
        self.puerta.borrar(self.app.canvas)
        self.timer.borrar(self.app.canvas)
        self.jugadores.borrar(self.app.canvas)

    def _reiniciar_nivel(self):
        self.jugadores.borrar(self.app.canvas)
        self.jugadores.reiniciar(self.inicio_x, self.inicio_y)
        for piso in self.pisos_fragiles:
            piso.reiniciar(self.app.canvas)
        for barrera in self.barreras:
            barrera.reiniciar(self.app.canvas)
        for placa in self.placas:
            placa.reiniciar(self.app.canvas)
        self.puerta.actualizar_estado(False)
        self.puerta.dibujar(self.app.canvas)
        self.timer.reiniciar(self.app.canvas)
        self.jugadores.dibujar(self.app.canvas)

    def actualizar(self):
        self._actualizar_estrellas(self.app.canvas)
        if self.timer.actualizar():
            self._reiniciar_nivel()
            return
        self.timer.dibujar(self.app.canvas)

        self.jugadores.actualizar(
            self.app.teclas,
            self.suelo_y,
            self.app.canvas,
            superficies=self._superficies_activas(),
        )
        self._resolver_colisiones_solidas()
        activas = self.jugadores.bolas_activas()

        for pincho in self.pinchos:
            if pincho.colisiona_con_bolas(activas):
                self._reiniciar_nivel()
                return

        for piso in self.pisos_fragiles:
            piso.comprobar_y_romper(activas, self.app.canvas)

        for trampolin in self.trampolines:
            trampolin.comprobar_y_impulsar(activas)
            trampolin.dibujar(self.app.canvas)

        for placa in self.placas:
            placa.comprobar(activas, self.app.canvas)
            placa.dibujar(self.app.canvas)

        puerta_abierta = any(
            p.activada for p in self.placas if p.nombre_requerido == "fusion"
        )
        self.puerta.actualizar_estado(puerta_abierta)
        self.puerta.dibujar(self.app.canvas)
        self.jugadores.dibujar(self.app.canvas)
