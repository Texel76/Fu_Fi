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

        self.inicio_x = rx(0.161)
        self.inicio_y = ry(0.155)
        self.jugadores = SistemaJugadores(
            x=self.inicio_x,
            y=self.inicio_y,
            controles_fu=self.app.controles_fu,
            controles_fi=self.app.controles_fi,
        )

        self.timer = Timer(rx(1.1), ry(0.015), rx(1.2), ry(0.071), segundos_limite=120)

        self.plataformas_solidas = [
            (rx(0.004), ry(0.922), rx(1.204), ry(0.998)),
            (rx(0.112), ry(0.185), rx(0.219), ry(0.2)),
            (rx(0.095), ry(0.008), rx(0.227), ry(0.023)),
            (rx(0.001), ry(0.038), rx(0.01), ry(0.92)),
            (rx(1.204), ry(0.023), rx(1.225), ry(0.995)),
            (rx(0.016), ry(0.283), rx(0.036), ry(0.915)),
            (rx(0.1), ry(0.278), rx(0.117), ry(0.862)),
            (rx(0.246), ry(0.158), rx(0.28), ry(0.174)),
            (rx(0.363), ry(0.16), rx(0.396), ry(0.175)),
            (rx(0.22), ry(0.252), rx(0.462), ry(0.268)),
            (rx(0.064), ry(0.366), rx(0.096), ry(0.382)),
            (rx(0.041), ry(0.506), rx(0.057), ry(0.522)),
            (rx(0.066), ry(0.577), rx(0.097), ry(0.592)),
            (rx(0.04), ry(0.285), rx(0.065), ry(0.3)),
            (rx(0.319), ry(0.16), rx(0.328), ry(0.175)),
            (rx(0.198), ry(0.743), rx(0.215), ry(0.917)),
            (rx(0.217), ry(0.748), rx(0.318), ry(0.763)),
            (rx(0.43), ry(0.748), rx(0.538), ry(0.763)),
            (rx(0.651), ry(0.749), rx(0.748), ry(0.765)),
            (rx(0.444), ry(0.186), rx(0.508), ry(0.202)),
            (rx(0.559), ry(0.185), rx(0.616), ry(0.2)),
            (rx(0.173), ry(0.785), rx(0.2), ry(0.8)),
            (rx(0.755), ry(0.631), rx(0.782), ry(0.923)),
            (rx(0.736), ry(0.185), rx(0.945), ry(0.2)),
            (rx(0.818), ry(0.154), rx(0.864), ry(0.185)),
            (rx(0.891), ry(0.138), rx(0.945), ry(0.185)),
            (rx(0.964), ry(0.785), rx(0.982), ry(0.923)),
            (rx(1.045), ry(0.785), rx(1.064), ry(0.923)),
            (rx(1.136), ry(0.785), rx(1.2), ry(0.923)),
        ]

        self.trampolines = [
            Trampolin(rx(0.66), ry(0.237), rx(0.69), ry(0.252), impulso_base=-21.0, multiplicadores={'fu': 1.25, 'fi': 1.4, 'fusion': 1.1}),
            Trampolin(rx(0.991), ry(0.908), rx(1.036), ry(0.923), impulso_base=-21.0, multiplicadores={'fu': 1.25, 'fi': 1.4, 'fusion': 1.1}),
            Trampolin(rx(1.082), ry(0.908), rx(1.127), ry(0.923), impulso_base=-21.0, multiplicadores={'fu': 1.25, 'fi': 1.4, 'fusion': 1.1}),
        ]

        self.pinchos = [
            # pinchos rotacion=0
            Pinchos(rx(0.233), ry(0.222), rx(0.251), ry(0.252), cantidad=1, color='#7f1d1d'),
            # pinchos rotacion=0
            Pinchos(rx(0.26), ry(0.22), rx(0.278), ry(0.251), cantidad=1, color='#7f1d1d'),
            # pinchos rotacion=0
            Pinchos(rx(0.29), ry(0.225), rx(0.308), ry(0.255), cantidad=1, color='#7f1d1d'),
            # pinchos rotacion=0
            Pinchos(rx(0.321), ry(0.228), rx(0.339), ry(0.258), cantidad=1, color='#7f1d1d'),
            # pinchos rotacion=0
            Pinchos(rx(0.38), ry(0.226), rx(0.398), ry(0.257), cantidad=1, color='#7f1d1d'),
            # pinchos rotacion=0
            Pinchos(rx(0.349), ry(0.225), rx(0.367), ry(0.255), cantidad=1, color='#7f1d1d'),
            # pinchos rotacion=0
            Pinchos(rx(0.412), ry(0.223), rx(0.43), ry(0.254), cantidad=1, color='#7f1d1d'),
            # pinchos rotacion=0
            Pinchos(rx(0.016), ry(0.243), rx(0.035), ry(0.274), cantidad=1, color='#7f1d1d'),
            # pinchos rotacion=0
            Pinchos(rx(0.099), ry(0.237), rx(0.117), ry(0.268), cantidad=1, color='#7f1d1d'),
            # pinchos rotacion=0
            Pinchos(rx(0.039), ry(0.468), rx(0.057), ry(0.498), cantidad=1, color='#7f1d1d'),
            # pinchos rotacion=90
            Pinchos(rx(0.039), ry(0.689), rx(0.057), ry(0.72), cantidad=1, color='#7f1d1d'),
            # pinchos rotacion=0
            Pinchos(rx(0.235), ry(0.818), rx(0.284), ry(0.911), cantidad=1, color='#7f1d1d'),
            # pinchos rotacion=0
            Pinchos(rx(0.298), ry(0.822), rx(0.348), ry(0.912), cantidad=1, color='#7f1d1d'),
            # pinchos rotacion=0
            Pinchos(rx(0.37), ry(0.823), rx(0.426), ry(0.915), cantidad=1, color='#7f1d1d'),
            # pinchos rotacion=0
            Pinchos(rx(0.438), ry(0.82), rx(0.505), ry(0.92), cantidad=1, color='#7f1d1d'),
            # pinchos rotacion=0
            Pinchos(rx(0.516), ry(0.832), rx(0.587), ry(0.912), cantidad=1, color='#7f1d1d'),
            # pinchos rotacion=0
            Pinchos(rx(0.593), ry(0.811), rx(0.679), ry(0.912), cantidad=1, color='#7f1d1d'),
            # pinchos rotacion=0
            Pinchos(rx(0.685), ry(0.805), rx(0.759), ry(0.914), cantidad=1, color='#7f1d1d'),
            # pinchos rotacion=0
            Pinchos(rx(0.528), ry(0.223), rx(0.546), ry(0.254), cantidad=1, color='#7f1d1d'),
            # pinchos rotacion=0
            Pinchos(rx(0.7), ry(0.231), rx(0.718), ry(0.262), cantidad=1, color='#7f1d1d'),
            # pinchos rotacion=0
            Pinchos(rx(0.627), ry(0.231), rx(0.645), ry(0.262), cantidad=1, color='#7f1d1d'),
        ]

        self.pisos_fragiles = [
            PisoFragil(rx(0.225), ry(0.188), rx(0.443), ry(0.203), nombres_que_rompen=('fu', 'fusion'), color='#0ea5e9', borde='#bae6fd'),
            PisoFragil(rx(0.755), ry(0.615), rx(1.2), ry(0.631), nombres_que_rompen=('fu', 'fusion'), color='#0ea5e9', borde='#bae6fd'),
        ]

        self.barreras = [
            # barrera #1 jugador=fi
            Barrera(rx(0.444), ry(0.008), rx(0.458), ry(0.18), color_relleno='#ef4444', color_borde='#fecaca'),
            # barrera #2 jugador=fu
            Barrera(rx(0.101), ry(0.871), rx(0.118), ry(0.914), color_relleno='#eab308', color_borde='#fef08a'),
            # barrera #3 jugador=fu
            Barrera(rx(0.545), ry(0.572), rx(0.647), ry(0.588), color_relleno='#eab308', color_borde='#fef08a'),
            # barrera #4 jugador=fi
            Barrera(rx(0.945), ry(0.185), rx(1.2), ry(0.2), color_relleno='#ef4444', color_borde='#fecaca'),
            # barrera #5 jugador=fufi
            Barrera(rx(0.864), ry(0.631), rx(0.882), ry(0.923), color_relleno='#fb923c', color_borde='#ffedd5'),
        ]

        self.placas = [
            # placa jugador=fi -> barrera #1
            PlacaPresion(rx(0.041), ry(0.898), rx(0.089), ry(0.914), nombre_requerido='fi', color_base='#ef4444', color_activa='#ef4444', barrera_objetivo=self.barreras[0], un_solo_uso=True),
            # placa jugador=fu -> barrera #2
            PlacaPresion(rx(0.465), ry(0.169), rx(0.496), ry(0.188), nombre_requerido='fu', color_base='#eab308', color_activa='#eab308', barrera_objetivo=self.barreras[1], un_solo_uso=True),
            # placa jugador=fu -> barrera #3
            PlacaPresion(rx(0.736), ry(0.169), rx(0.773), ry(0.185), nombre_requerido='fu', color_base='#eab308', color_activa='#eab308', barrera_objetivo=self.barreras[2], un_solo_uso=True),
            # placa jugador=fi -> barrera #4
            PlacaPresion(rx(1.055), ry(0.6), rx(1.1), ry(0.615), nombre_requerido='fi', color_base='#ef4444', color_activa='#ef4444', barrera_objetivo=self.barreras[3], un_solo_uso=True),
            # placa jugador=fufi -> barrera #5
            PlacaPresion(rx(0.909), ry(0.908), rx(0.955), ry(0.923), nombre_requerido='fusion', color_base='#fb923c', color_activa='#fb923c', barrera_objetivo=self.barreras[4], un_solo_uso=True),
        ]

        self.puerta = Puerta(rx(0.809), ry(0.785), rx(0.845), ry(0.923), color_borde='#78350f', color_cerrada='#a56c43', color_abierta='#ffffff', grosor_borde=3)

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
