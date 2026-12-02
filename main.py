import tkinter as tk
from menu import Menu
from modales import NivelCompletado, Pausa
from seleccion_niveles import SeleccionNiveles
from niveles.nivel1 import Nivel1
from niveles.nivel2 import Nivel2
from niveles.nivel3 import Nivel3
from niveles.nivel4 import Nivel4
from controles import _mando, controles_fi, controles_fu, fusion_pulsada_mando


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Fusión y Fisión")
        self.root.attributes("-fullscreen", True)
        self.root.update_idletasks()

        self.ancho = self.root.winfo_width()
        self.alto = self.root.winfo_height()
        if self.ancho <= 1 or self.alto <= 1:
            self.ancho = self.root.winfo_screenwidth()
            self.alto = self.root.winfo_screenheight()

        self.canvas = tk.Canvas(
            root,
            width=self.ancho,
            height=self.alto,
            bg="black",
            highlightthickness=0,
        )
        self.canvas.pack(fill="both", expand=True)

        self.teclas = set()
        self.modo = "menu"
        self.nivel_actual_num = None
        self.nivel_completado = False

        self.controles_fu = controles_fu
        self.controles_fi = controles_fi
        self.niveles = {
            1: Nivel1(self),
            2: Nivel2(self),
            3: Nivel3(self),
            4: Nivel4(self),
        }
        self.nivel_actual = None

        self.menu = Menu(self)
        self.pausa = Pausa(self)
        self.completado = NivelCompletado(self)
        self.seleccion = SeleccionNiveles(self)
        self.menu.mostrar()

        root.bind("<KeyPress>", self.tecla_abajo)
        root.bind("<KeyRelease>", self.tecla_arriba)

        self._after_id = None
        self.bucle()

    def _sincronizar_niveles(self):
        for nivel in self.niveles.values():
            if nivel is not None:
                nivel.w = self.ancho
                nivel.h = self.alto
                nivel.suelo_y = self.alto - 40

    def limpiar_completado(self):
        self.completado.ocultar()
        self.nivel_completado = False

    def ocultar_nivel_actual(self):
        self.pausa.ocultar()
        self.limpiar_completado()
        if self.nivel_actual is not None:
            self.nivel_actual.ocultar()
            self.nivel_actual = None
        self.nivel_actual_num = None

    def limpiar_seleccion_niveles(self):
        self.seleccion.ocultar()

    def ir_a_menu(self):
        self.modo = "menu"
        self.limpiar_seleccion_niveles()
        self.ocultar_nivel_actual()
        self.menu.mostrar()

    def ir_a_seleccion_niveles(self):
        self.menu.ocultar()
        self.ocultar_nivel_actual()
        self.limpiar_seleccion_niveles()
        self.modo = "seleccion_niveles"
        self.seleccion.mostrar()

    def ir_a_nivel(self, numero):
        if numero not in self.niveles:
            self.ir_a_seleccion_niveles()
            return
        self.menu.ocultar()
        self.limpiar_seleccion_niveles()
        self.pausa.ocultar()
        self.limpiar_completado()
        if self.nivel_actual is not None and self.nivel_actual is not self.niveles[numero]:
            self.nivel_actual.ocultar()
        self.modo = "nivel"
        self.nivel_actual_num = numero
        self._sincronizar_niveles()
        self.nivel_actual = self.niveles[numero]
        self.nivel_actual.mostrar()

    def ir_a_siguiente_nivel(self):
        if self.nivel_actual_num is None:
            self.ir_a_seleccion_niveles()
            return
        siguiente = self.nivel_actual_num + 1
        if siguiente in self.niveles:
            self.ir_a_nivel(siguiente)
        else:
            self.ir_a_seleccion_niveles()

    def _toco_puerta(self, nivel):
        if nivel is None or not hasattr(nivel, "puerta"):
            return False
        # Solo cuenta si Fu y Fi están fusionados (FuFi); separados no vale
        if nivel.jugadores.dividido:
            return False
        puerta = nivel.puerta
        for bola in nivel.jugadores.bolas_activas():
            if (
                bola.x + bola.radio >= puerta.x1
                and bola.x - bola.radio <= puerta.x2
                and bola.y + bola.radio >= puerta.y1
                and bola.y - bola.radio <= puerta.y2
            ):
                return True
        return False

    def mostrar_completado(self):
        if self.nivel_completado:
            return
        self.pausa.ocultar()
        self.nivel_completado = True
        self.teclas.clear()
        hay_siguiente = (
            self.nivel_actual_num is not None
            and (self.nivel_actual_num + 1) in self.niveles
        )
        self.completado.mostrar(hay_siguiente)

    def salir_juego(self):
        if self._after_id is not None:
            self.root.after_cancel(self._after_id)
            self._after_id = None
        self.root.destroy()
        self.root.quit()

    def tecla_abajo(self, evento):
        tecla = evento.keysym.lower()
        self.teclas.add(tecla)
        if tecla == "escape":
            if self.nivel_completado:
                self.ir_a_menu()
            elif self.modo == "nivel":
                self.pausa.alternar()
            elif self.modo == "seleccion_niveles":
                self.ir_a_menu()
            elif self.modo != "menu":
                self.ir_a_seleccion_niveles()
        elif (
            tecla == "e"
            and self.modo == "nivel"
            and not self.pausa.visible
            and not self.nivel_completado
            and self.nivel_actual is not None
        ):
            self.nivel_actual.jugadores.alternar_division(self.canvas)

    def tecla_arriba(self, evento):
        self.teclas.discard(evento.keysym.lower())

    def bucle(self):
        _mando.actualizar_frame()

        if self.modo == "menu":
            self.menu.actualizar()
        elif (
            self.modo == "nivel"
            and self.nivel_actual is not None
            and not self.nivel_completado
            and not self.pausa.visible
        ):
            if fusion_pulsada_mando():
                self.nivel_actual.jugadores.alternar_division(self.canvas)
            self.nivel_actual.actualizar()
            if self._toco_puerta(self.nivel_actual):
                self.mostrar_completado()

        self._after_id = self.root.after(16, self.bucle)


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()