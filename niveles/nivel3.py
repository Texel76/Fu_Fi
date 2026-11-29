# Importar con: from niveles.nivel3 import Nivel3
import random

from entorno import Barrera, Pinchos, PisoFragil, PlacaPresion, Puerta, Timer, Trampolin
from personajes import SistemaJugadores


class Nivel3:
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

        self.inicio_x = rx(0.129)
        self.inicio_y = ry(0.112)
        self.jugadores = SistemaJugadores(
            x=self.inicio_x,
            y=self.inicio_y,
            controles_fu=self.app.controles_fu,
            controles_fi=self.app.controles_fi,
        )

        self.timer = Timer(rx(0.879), ry(0.012), rx(0.959), ry(0.057), segundos_limite=20)

        self.plataformas_solidas = [
            (rx(0.003), ry(0.74), rx(0.962), ry(0.802)),
            (rx(0.089), ry(0.148), rx(0.175), ry(0.161)),
            (rx(0.076), ry(0.006), rx(0.182), ry(0.019)),
            (rx(0.08), ry(0.224), rx(0.094), ry(0.692)),
            (rx(0.19), ry(0.127), rx(0.217), ry(0.14)),
            (rx(0.176), ry(0.203), rx(0.369), ry(0.215)),
            (rx(0.033), ry(0.407), rx(0.046), ry(0.419)),
            (rx(0.053), ry(0.464), rx(0.078), ry(0.476)),
            (rx(0.262), ry(0.129), rx(0.27), ry(0.141)),
            (rx(0.158), ry(0.597), rx(0.172), ry(0.737)),
            (rx(0.174), ry(0.601), rx(0.254), ry(0.613)),
            (rx(0.344), ry(0.601), rx(0.43), ry(0.613)),
            (rx(0.52), ry(0.602), rx(0.598), ry(0.614)),
            (rx(0.355), ry(0.15), rx(0.406), ry(0.162)),
            (rx(0.447), ry(0.148), rx(0.493), ry(0.161)),
            (rx(0.138), ry(0.63), rx(0.16), ry(0.643)),
            (rx(0.589), ry(0.148), rx(0.756), ry(0.161)),
            (rx(0.654), ry(0.124), rx(0.69), ry(0.148)),
            (rx(0.712), ry(0.111), rx(0.756), ry(0.148)),
            (rx(0.836), ry(0.63), rx(0.85), ry(0.742)),
            (rx(0.908), ry(0.63), rx(0.959), ry(0.742)),
            (rx(0.312), ry(0.124), rx(0.349), ry(0.136)),
            (rx(0.778), ry(0.099), rx(0.828), ry(0.148)),
            (rx(0.756), ry(0.148), rx(0.828), ry(0.161)),
            (rx(0.661), ry(0.606), rx(0.698), ry(0.618)),
            (rx(0.959), ry(0.012), rx(1.003), ry(0.803)),
            (rx(0.0), ry(0.037), rx(0.015), ry(0.803)),
            (rx(0.029), ry(0.235), rx(0.051), ry(0.247)),
            (rx(0.015), ry(0.222), rx(0.029), ry(0.742)),
            (rx(0.051), ry(0.297), rx(0.08), ry(0.309)),
            (rx(0.77), ry(0.519), rx(0.792), ry(0.742)),
            (rx(0.698), ry(0.507), rx(0.719), ry(0.742)),
        ]

        self.trampolines = [
            Trampolin(rx(0.528), ry(0.19), rx(0.552), ry(0.203), impulso_base=-21.0, multiplicadores={'fu': 1.25, 'fi': 1.4, 'fusion': 1.1}),
            Trampolin(rx(0.865), ry(0.729), rx(0.901), ry(0.742), impulso_base=-21.0, multiplicadores={'fu': 1.25, 'fi': 1.4, 'fusion': 1.1}),
        ]

        self.pinchos = [
            Pinchos(rx(0.186), ry(0.178), rx(0.201), ry(0.203), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.208), ry(0.177), rx(0.222), ry(0.201), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.232), ry(0.18), rx(0.246), ry(0.205), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.257), ry(0.183), rx(0.271), ry(0.208), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.304), ry(0.182), rx(0.318), ry(0.206), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.279), ry(0.18), rx(0.294), ry(0.205), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.329), ry(0.179), rx(0.344), ry(0.204), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.031), ry(0.376), rx(0.046), ry(0.4), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.031), ry(0.554), rx(0.046), ry(0.578), cantidad=1, color='#7f1d1d', rotacion=90),
            Pinchos(rx(0.188), ry(0.658), rx(0.227), ry(0.732), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.238), ry(0.66), rx(0.278), ry(0.733), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.296), ry(0.661), rx(0.341), ry(0.735), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.35), ry(0.659), rx(0.404), ry(0.739), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.413), ry(0.669), rx(0.469), ry(0.733), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.474), ry(0.651), rx(0.543), ry(0.733), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.548), ry(0.646), rx(0.607), ry(0.734), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.422), ry(0.179), rx(0.437), ry(0.204), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.56), ry(0.185), rx(0.574), ry(0.21), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.501), ry(0.185), rx(0.516), ry(0.21), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.792), ry(0.643), rx(0.836), ry(0.742), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.61), ry(0.655), rx(0.661), ry(0.742), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.015), ry(0.198), rx(0.029), ry(0.222), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.08), ry(0.198), rx(0.094), ry(0.222), cantidad=1, color='#7f1d1d', rotacion=0),
            Pinchos(rx(0.661), ry(0.643), rx(0.698), ry(0.742), cantidad=1, color='#7f1d1d', rotacion=0),
        ]

        self.pisos_fragiles = [
            PisoFragil(rx(0.18), ry(0.151), rx(0.354), ry(0.163), nombres_que_rompen=('fu', 'fusion'), color='#0ea5e9', borde='#bae6fd'),
            PisoFragil(rx(0.625), ry(0.358), rx(0.77), ry(0.371), nombres_que_rompen=('fu', 'fusion'), color='#0ea5e9', borde='#bae6fd'),
            PisoFragil(rx(0.77), ry(0.507), rx(0.959), ry(0.519), nombres_que_rompen=('fu', 'fusion'), color='#0ea5e9', borde='#bae6fd'),
        ]

        self.barreras = [
            # barrera #2 jugador=fu
            Barrera(rx(0.037), ry(0.428), rx(0.051), ry(0.462), color_relleno='#eab308', color_borde='#fef08a'),
            # barrera #3 jugador=fu
            Barrera(rx(0.436), ry(0.423), rx(0.517), ry(0.435), color_relleno='#eab308', color_borde='#fef08a'),
            # barrera #4 jugador=fi
            Barrera(rx(0.828), ry(0.148), rx(0.959), ry(0.161), color_relleno='#ef4444', color_borde='#fecaca'),
            # barrera #1 jugador=fi
            Barrera(rx(0.356), ry(0.012), rx(0.371), ry(0.148), color_relleno='#ef4444', color_borde='#fecaca'),
            # barrera #5 jugador=fufi
            Barrera(rx(0.719), ry(0.569), rx(0.77), ry(0.593), color_relleno='#fb923c', color_borde='#ffedd5'),
        ]

        self.placas = [
            # placa jugador=fu -> barrera #2
            PlacaPresion(rx(0.32), ry(0.111), rx(0.346), ry(0.126), nombre_requerido='fu', color_base='#eab308', color_activa='#eab308', barrera_objetivo=self.barreras[0], un_solo_uso=True),
            # placa jugador=fu -> barrera #3
            PlacaPresion(rx(0.589), ry(0.136), rx(0.618), ry(0.148), nombre_requerido='fu', color_base='#eab308', color_activa='#eab308', barrera_objetivo=self.barreras[1], un_solo_uso=True),
            # placa jugador=fi -> barrera #4
            PlacaPresion(rx(0.916), ry(0.494), rx(0.959), ry(0.507), nombre_requerido='fi', color_base='#ef4444', color_activa='#ef4444', barrera_objetivo=self.barreras[2], un_solo_uso=True),
            # placa jugador=fi -> barrera #1
            PlacaPresion(rx(0.029), ry(0.729), rx(0.08), ry(0.742), nombre_requerido='fi', color_base='#ef4444', color_activa='#ef4444', barrera_objetivo=self.barreras[3], un_solo_uso=True),
            # placa jugador=fufi -> barrera #5
            PlacaPresion(rx(0.727), ry(0.346), rx(0.756), ry(0.358), nombre_requerido='fusion', color_base='#fb923c', color_activa='#fb923c', barrera_objetivo=self.barreras[4], un_solo_uso=True),
        ]

        self.puerta = Puerta(rx(0.734), ry(0.63), rx(0.763), ry(0.742), color_borde='#78350f', color_cerrada='#a56c43', color_abierta='#ffffff', grosor_borde=3)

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
