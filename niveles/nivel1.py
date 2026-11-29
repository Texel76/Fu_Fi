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

        self.inicio_x = rx(0.564)
        self.inicio_y = ry(0.723)
        self.jugadores = SistemaJugadores(
            x=self.inicio_x,
            y=self.inicio_y,
            controles_fu=self.app.controles_fu,
            controles_fi=self.app.controles_fi,
        )

        self.timer = Timer(rx(0.409), ry(0.046), rx(0.509), ry(0.102), segundos_limite=30)

        self.plataformas_solidas = [
            (rx(0.064), ry(0.769), rx(0.664), ry(0.785)),
        ]

        self.trampolines = [

        ]

        self.pinchos = [
            # pinchos rotacion=0
            Pinchos(rx(0.655), ry(0.738), rx(0.682), ry(0.785), cantidad=1, color='#7f1d1d'),
        ]

        self.pisos_fragiles = [
            PisoFragil(rx(0.018), ry(0.723), rx(0.091), ry(0.738), nombres_que_rompen=('fu', 'fusion'), color='#0ea5e9', borde='#bae6fd'),
        ]

        self.barreras = [
            # barrera #1 jugador=fu
            Barrera(rx(0.136), ry(0.169), rx(0.145), ry(0.369), color_relleno='#eab308', color_borde='#fef08a'),
            # barrera #2 jugador=fi
            Barrera(rx(0.173), ry(0.154), rx(0.182), ry(0.369), color_relleno='#ef4444', color_borde='#fecaca'),
            # barrera #3 jugador=fi
            Barrera(rx(0.245), ry(0.138), rx(0.255), ry(0.323), color_relleno='#ef4444', color_borde='#fecaca'),
            # barrera #4 jugador=fu
            Barrera(rx(0.282), ry(0.154), rx(0.3), ry(0.338), color_relleno='#eab308', color_borde='#fef08a'),
            # barrera #5 jugador=fi
            Barrera(rx(0.345), ry(0.154), rx(0.364), ry(0.415), color_relleno='#ef4444', color_borde='#fecaca'),
            # barrera #6 jugador=fufi
            Barrera(rx(0.427), ry(0.185), rx(0.436), ry(0.4), color_relleno='#fb923c', color_borde='#ffedd5'),
        ]

        self.placas = [
            # placa jugador=fu -> barrera #1
            PlacaPresion(rx(0.182), ry(0.738), rx(0.2), ry(0.754), nombre_requerido='fu', color_base='#eab308', color_activa='#eab308', barrera_objetivo=self.barreras[0], un_solo_uso=True),
            # placa jugador=fi -> barrera #2
            PlacaPresion(rx(0.218), ry(0.738), rx(0.236), ry(0.754), nombre_requerido='fi', color_base='#ef4444', color_activa='#ef4444', barrera_objetivo=self.barreras[1], un_solo_uso=True),
            # placa jugador=fi -> barrera #3
            PlacaPresion(rx(0.264), ry(0.738), rx(0.282), ry(0.754), nombre_requerido='fi', color_base='#ef4444', color_activa='#ef4444', barrera_objetivo=self.barreras[2], un_solo_uso=True),
            # placa jugador=fu -> barrera #4
            PlacaPresion(rx(0.309), ry(0.738), rx(0.336), ry(0.754), nombre_requerido='fu', color_base='#eab308', color_activa='#eab308', barrera_objetivo=self.barreras[3], un_solo_uso=True),
            # placa jugador=fi -> barrera #5
            PlacaPresion(rx(0.373), ry(0.738), rx(0.427), ry(0.754), nombre_requerido='fi', color_base='#ef4444', color_activa='#ef4444', barrera_objetivo=self.barreras[4], un_solo_uso=True),
            # placa jugador=fufi -> barrera #6
            PlacaPresion(rx(0.455), ry(0.738), rx(0.482), ry(0.754), nombre_requerido='fusion', color_base='#fb923c', color_activa='#fb923c', barrera_objetivo=self.barreras[5], un_solo_uso=True),
        ]

        self.puerta = Puerta(rx(0.627), ry(0.662), rx(0.655), ry(0.754), color_borde='#78350f', color_cerrada='#a56c43', color_abierta='#ffffff', grosor_borde=3)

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
