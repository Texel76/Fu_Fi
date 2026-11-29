import json
import os
import random
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog

ANCHO_DEF = 1100
ALTO_DEF = 650

COLORES_TIPO = {
    "plataforma": ("#808080", "#9ca3af"),
    "trampolin": ("#22c55e", "#86efac"),
    "pinchos": ("#7f1d1d", "#fca5a5"),
    "piso_fragil": ("#0ea5e9", "#bae6fd"),
    "barrera": ("#eab308", "#fef08a"),
    "placa": ("#f97316", "#ffffff"),
    "puerta": ("#a56c43", "#78350f"),
    "inicio": ("#f59e0b", "#fde68a"),
    "timer": ("#111827", "#facc15"),
}

COLORES_JUGADOR = {
    "fu": ("#eab308", "#fef08a"),
    "fi": ("#ef4444", "#fecaca"),
    "fufi": ("#fb923c", "#ffedd5"),
}


def _normalizar_jugador(valor):
    if not valor:
        return "fu"
    v = valor.strip().lower()
    if v in ("fusion", "fufi"):
        return "fufi"
    if v in ("fu", "fi"):
        return v
    return "fu"


def _nombre_requerido_py(jugador):
    j = _normalizar_jugador(jugador)
    return "fusion" if j == "fufi" else j


class EditorNiveles:
    def __init__(self, root, ancho=ANCHO_DEF, alto=ALTO_DEF):
        self.root = root
        self.root.title("Editor de Niveles - Fusión y Fisión")
        self.root.attributes("-fullscreen", True)
        self.root.update_idletasks()

        ancho_disp = self.root.winfo_width()
        alto_disp = self.root.winfo_height()
        if ancho_disp <= 1 or alto_disp <= 1:
            ancho_disp = self.root.winfo_screenwidth()
            alto_disp = self.root.winfo_screenheight()

        # Deja espacio al panel izquierdo (~160px) y a la barra superior (~55px)
        self.w = max(600, min(ancho, ancho_disp - 160)) if ancho != ANCHO_DEF else max(600, ancho_disp - 160)
        self.h = max(400, min(alto, alto_disp - 55)) if alto != ALTO_DEF else max(400, alto_disp - 55)

        self.herramienta = "plataforma"
        self.jugador_actual = "fu"
        self.rotacion_actual = 0
        self.snap_grilla = True
        self.tam_grilla = 10
        self.tiempo_limite = 0

        self.objetos = []
        self.seleccionado_idx = None

        self.accion = None
        self.last_x = 0
        self.last_y = 0

        self.estrellas = []
        self._generar_estrellas(65)

        self._construir_ui()
        self._enlazar_eventos()
        self._loop()

    def cerrar_editor(self, _event=None):
        self.root.destroy()

    def _generar_estrellas(self, cantidad=65):
        self.estrellas = []
        for _ in range(cantidad):
            self.estrellas.append([
                random.uniform(0, self.w),
                random.uniform(0, self.h),
                random.choice([1.5, 2.0, 2.5]),
                random.uniform(-0.8, -0.2),
                random.uniform(-0.15, 0.15),
            ])

    def _snap(self, val):
        if not self.snap_grilla:
            return int(val)
        return int(round(val / self.tam_grilla) * self.tam_grilla)

    def _siguiente_id_enlace(self, tipo):
        usados = {
            o.get("enlace")
            for o in self.objetos
            if o["type"] == tipo and o.get("enlace") is not None
        }
        n = 1
        while n in usados:
            n += 1
        return n

    def _barreras_ordenadas(self):
        return [(idx, o) for idx, o in enumerate(self.objetos) if o["type"] == "barrera"]

    def _construir_ui(self):
        barra_top = tk.Frame(self.root, bg="#111827", pady=6, padx=8)
        barra_top.pack(fill="x")

        tk.Label(
            barra_top,
            text="NIVEL:",
            bg="#111827",
            fg="#9ca3af",
            font=("Arial", 9, "bold"),
        ).pack(side="left", padx=(0, 6))

        tk.Button(
            barra_top,
            text="Cargar .JSON",
            command=self.cargar_json,
            bg="#4b5563",
            fg="#ffffff",
            relief="flat",
            padx=9,
            pady=3,
            font=("Arial", 9, "bold"),
        ).pack(side="left", padx=2)

        tk.Button(
            barra_top,
            text="Guardar .JSON",
            command=self.guardar_json,
            bg="#1d4ed8",
            fg="#ffffff",
            relief="flat",
            padx=9,
            pady=3,
            font=("Arial", 9, "bold"),
        ).pack(side="left", padx=2)

        tk.Button(
            barra_top,
            text="Exportar .PY",
            command=self.exportar_py,
            bg="#b45309",
            fg="#ffffff",
            relief="flat",
            padx=10,
            pady=3,
            font=("Arial", 9, "bold"),
        ).pack(side="left", padx=4)

        tk.Button(
            barra_top,
            text="✕",
            command=self.cerrar_editor,
            bg="#991b1b",
            fg="#ffffff",
            activebackground="#dc2626",
            activeforeground="#ffffff",
            relief="flat",
            padx=10,
            pady=2,
            font=("Arial", 10, "bold"),
        ).pack(side="right", padx=(6, 0))

        self.btn_timer = tk.Button(
            barra_top,
            text="Timer: OFF",
            command=self.configurar_timer,
            bg="#374151",
            fg="#ffffff",
            relief="flat",
            padx=10,
            pady=3,
            font=("Arial", 9, "bold"),
        )
        self.btn_timer.pack(side="right", padx=2)

        cuerpo = tk.Frame(self.root, bg="#0b0f19")
        cuerpo.pack(fill="both", expand=True)

        panel_izq = tk.Frame(cuerpo, bg="#111827", padx=6, pady=8, width=155)
        panel_izq.pack(side="left", fill="y")
        panel_izq.pack_propagate(False)

        tk.Label(
            panel_izq,
            text="CREAR",
            bg="#111827",
            fg="#9ca3af",
            font=("Arial", 8, "bold"),
        ).pack(anchor="w", pady=(0, 4))

        herramientas = [
            ("1: Plataforma", "plataforma"),
            ("2: Trampolín", "trampolin"),
            ("3: Pinchos", "pinchos"),
            ("4: Piso Frágil", "piso_fragil"),
            ("5: Barrera", "barrera"),
            ("6: Placa", "placa"),
            ("7: Puerta", "puerta"),
            ("8: Inicio", "inicio"),
            ("9: Timer Bloque", "timer"),
        ]

        self.botones_herr = {}
        for texto, clave in herramientas:
            btn = tk.Button(
                panel_izq,
                text=texto,
                command=lambda k=clave: self.set_herramienta(k),
                bg="#1f2937",
                fg="#f9fafb",
                relief="flat",
                anchor="w",
                padx=8,
                pady=4,
                font=("Arial", 9, "bold"),
            )
            btn.pack(fill="x", pady=2)
            self.botones_herr[clave] = btn

        tk.Label(
            panel_izq,
            text="AJUSTES",
            bg="#111827",
            fg="#9ca3af",
            font=("Arial", 8, "bold"),
        ).pack(anchor="w", pady=(10, 4))

        self.btn_jugador = tk.Button(
            panel_izq,
            text="Pj: FU",
            command=self.ciclar_jugador_actual,
            bg="#eab308",
            fg="#000000",
            relief="flat",
            padx=8,
            pady=4,
            font=("Arial", 9, "bold"),
        )
        self.btn_jugador.pack(fill="x", pady=2)

        self.btn_rotar = tk.Button(
            panel_izq,
            text="Rotar 90° (R): 0°",
            command=self.rotar_seleccionado_o_actual,
            bg="#312e81",
            fg="#ffffff",
            relief="flat",
            padx=8,
            pady=4,
            font=("Arial", 9, "bold"),
        )
        self.btn_rotar.pack(fill="x", pady=2)

        self.btn_snap = tk.Button(
            panel_izq,
            text="Grilla: ON",
            command=self.toggle_snap,
            bg="#065f46",
            fg="#ffffff",
            relief="flat",
            padx=8,
            pady=4,
            font=("Arial", 9, "bold"),
        )
        self.btn_snap.pack(fill="x", pady=2)

        self.btn_config_sel = tk.Button(
            panel_izq,
            text="Config / Vincular",
            command=self.configurar_seleccionado,
            bg="#374151",
            fg="#f9fafb",
            relief="flat",
            padx=8,
            pady=4,
            font=("Arial", 9, "bold"),
        )
        self.btn_config_sel.pack(fill="x", pady=2)

        self.canvas = tk.Canvas(
            cuerpo,
            width=self.w,
            height=self.h,
            bg="#000000",
            highlightthickness=0,
        )
        self.canvas.pack(side="left", fill="both", expand=True)

        self.set_herramienta(self.herramienta)
        self._actualizar_boton_jugador()
        self._actualizar_boton_timer()

    def _actualizar_boton_timer(self):
        if self.tiempo_limite > 0:
            self.btn_timer.config(
                text=f"Timer: {self.tiempo_limite}s",
                bg="#7c2d12",
                fg="#ffedd5",
            )
        else:
            self.btn_timer.config(
                text="Timer: OFF",
                bg="#374151",
                fg="#ffffff",
            )

    def configurar_timer(self):
        actual = self.tiempo_limite if self.tiempo_limite > 0 else 30
        seg = simpledialog.askinteger(
            "Timer del Nivel",
            "Segundos límite para completar el nivel (0 para desactivar):",
            initialvalue=actual,
            minvalue=0,
            maxvalue=3600,
            parent=self.root,
        )
        if seg is not None:
            self.tiempo_limite = int(seg)
            self._actualizar_boton_timer()
            if self.tiempo_limite > 0 and not any(o["type"] == "timer" for o in self.objetos):
                x2 = self._snap(self.w - 20)
                x1 = x2 - 110
                y1 = self._snap(20)
                y2 = y1 + 36
                self.objetos.append({
                    "type": "timer",
                    "x1": x1,
                    "y1": y1,
                    "x2": x2,
                    "y2": y2,
                })
                self.seleccionado_idx = len(self.objetos) - 1

    def set_herramienta(self, clave):
        self.herramienta = clave
        for k, btn in self.botones_herr.items():
            if k == clave:
                btn.config(bg="#f59e0b", fg="#000000")
            else:
                btn.config(bg="#1f2937", fg="#f9fafb")

    def _actualizar_boton_jugador(self):
        col, _ = COLORES_JUGADOR[self.jugador_actual]
        self.btn_jugador.config(
            text=f"Pj: {self.jugador_actual.upper()}",
            bg=col,
            fg="#000000" if self.jugador_actual == "fu" else "#ffffff",
        )

    def ciclar_jugador_actual(self):
        orden = ["fu", "fi", "fufi"]
        idx = (orden.index(self.jugador_actual) + 1) % len(orden)
        self.jugador_actual = orden[idx]
        self._actualizar_boton_jugador()

        if self.seleccionado_idx is not None and 0 <= self.seleccionado_idx < len(self.objetos):
            obj = self.objetos[self.seleccionado_idx]
            if obj["type"] in ("barrera", "placa"):
                self._aplicar_jugador_a_objeto(obj, self.jugador_actual)

    def _aplicar_jugador_a_objeto(self, obj, jugador):
        j = _normalizar_jugador(jugador)
        col_relleno, col_borde = COLORES_JUGADOR[j]
        obj["jugador"] = j
        obj["req"] = j
        obj["color"] = col_relleno
        obj["borde"] = col_borde

    def rotar_seleccionado_o_actual(self, _event=None):
        if self.seleccionado_idx is not None and 0 <= self.seleccionado_idx < len(self.objetos):
            obj = self.objetos[self.seleccionado_idx]
            if obj["type"] == "pinchos":
                obj["rotacion"] = (obj.get("rotacion", 0) + 90) % 360
                self.btn_rotar.config(text=f"Rotar 90° (R): {obj['rotacion']}°")
                return

        self.rotacion_actual = (self.rotacion_actual + 90) % 360
        self.btn_rotar.config(text=f"Rotar 90° (R): {self.rotacion_actual}°")

    def toggle_snap(self):
        self.snap_grilla = not self.snap_grilla
        self.btn_snap.config(
            text=f"Grilla: {'ON' if self.snap_grilla else 'OFF'}",
            bg="#065f46" if self.snap_grilla else "#374151",
        )

    def _enlazar_eventos(self):
        self.canvas.bind("<Button-1>", self._on_clic_izq)
        self.canvas.bind("<B1-Motion>", self._on_arrastrar_izq)
        self.canvas.bind("<ButtonRelease-1>", self._on_soltar_izq)
        self.canvas.bind("<Button-3>", self._on_clic_der)
        self.root.bind("<Escape>", self.cerrar_editor)
        self.root.bind("<Delete>", self._on_borrar_tecla)
        self.root.bind("<BackSpace>", self._on_borrar_tecla)
        self.root.bind("r", self.rotar_seleccionado_o_actual)
        self.root.bind("R", self.rotar_seleccionado_o_actual)

        atajos = {
            "1": "plataforma",
            "2": "trampolin",
            "3": "pinchos",
            "4": "piso_fragil",
            "5": "barrera",
            "6": "placa",
            "7": "puerta",
            "8": "inicio",
            "9": "timer",
        }
        for tecla, herr in atajos.items():
            self.root.bind(tecla, lambda _e, h=herr: self.set_herramienta(h))

    def _buscar_objeto_en(self, x, y):
        for idx in range(len(self.objetos) - 1, -1, -1):
            obj = self.objetos[idx]
            if obj["x1"] - 3 <= x <= obj["x2"] + 3 and obj["y1"] - 3 <= y <= obj["y2"] + 3:
                return idx
        return None

    def _on_clic_izq(self, event):
        x = self._snap(event.x)
        y = self._snap(event.y)

        if self.herramienta == "inicio":
            self.objetos = [o for o in self.objetos if o["type"] != "inicio"]
            self.objetos.append({
                "type": "inicio",
                "x1": x - 16,
                "y1": y - 16,
                "x2": x + 16,
                "y2": y + 16,
            })
            self.seleccionado_idx = len(self.objetos) - 1
            self.accion = "mover"
            self.last_x, self.last_y = x, y
            return

        if self.herramienta == "timer":
            idx_existente = next(
                (i for i, o in enumerate(self.objetos) if o["type"] == "timer"),
                None,
            )
            if idx_existente is not None:
                t_obj = self.objetos[idx_existente]
                ancho_t = max(80, t_obj["x2"] - t_obj["x1"])
                alto_t = max(28, t_obj["y2"] - t_obj["y1"])
                t_obj["x1"] = x
                t_obj["y1"] = y
                t_obj["x2"] = x + ancho_t
                t_obj["y2"] = y + alto_t
                self.seleccionado_idx = idx_existente
                self.accion = "mover"
                self.last_x, self.last_y = x, y
                if self.tiempo_limite <= 0:
                    self.tiempo_limite = 30
                    self._actualizar_boton_timer()
                return

        idx_hit = self._buscar_objeto_en(event.x, event.y)
        if idx_hit is not None:
            self.seleccionado_idx = idx_hit
            obj_sel = self.objetos[idx_hit]
            if obj_sel["type"] == "pinchos":
                self.btn_rotar.config(text=f"Rotar 90° (R): {obj_sel.get('rotacion', 0)}°")
            self.accion = "mover"
            self.last_x, self.last_y = x, y
        else:
            nuevo = {
                "type": self.herramienta,
                "x1": x,
                "y1": y,
                "x2": x + (100 if self.herramienta == "timer" else 20),
                "y2": y + (34 if self.herramienta == "timer" else 20),
                "jugador": self.jugador_actual,
                "req": self.jugador_actual,
                "rotacion": self.rotacion_actual if self.herramienta == "pinchos" else 0,
                "un_solo_uso": True,
                "enlace": None,
                "barrera_enlace": None,
                "color": None,
                "borde": None,
            }
            if self.herramienta == "timer" and self.tiempo_limite <= 0:
                self.tiempo_limite = 30
                self._actualizar_boton_timer()
            elif self.herramienta == "barrera":
                nuevo["enlace"] = self._siguiente_id_enlace("barrera")
                self._aplicar_jugador_a_objeto(nuevo, self.jugador_actual)
            elif self.herramienta == "placa":
                id_p = self._siguiente_id_enlace("placa")
                nuevo["enlace"] = id_p
                barreras = self._barreras_ordenadas()
                mismo_id = [b_obj.get("enlace") for _b_idx, b_obj in barreras if b_obj.get("enlace") == id_p]
                if mismo_id:
                    nuevo["barrera_enlace"] = mismo_id[0]
                elif barreras:
                    nuevo["barrera_enlace"] = barreras[-1][1].get("enlace")
                self._aplicar_jugador_a_objeto(nuevo, self.jugador_actual)
            elif self.herramienta == "piso_fragil":
                nuevo["color"] = "#0ea5e9"
                nuevo["borde"] = "#bae6fd"

            self.objetos.append(nuevo)
            self.seleccionado_idx = len(self.objetos) - 1
            self.accion = "crear"

    def _on_arrastrar_izq(self, event):
        if self.seleccionado_idx is None or self.seleccionado_idx >= len(self.objetos):
            return
        x = self._snap(event.x)
        y = self._snap(event.y)
        obj = self.objetos[self.seleccionado_idx]

        if self.accion == "crear":
            obj["x2"] = max(obj["x1"] + 10, x)
            obj["y2"] = max(obj["y1"] + 10, y)
        elif self.accion == "mover":
            dx = x - self.last_x
            dy = y - self.last_y
            obj["x1"] += dx
            obj["y1"] += dy
            obj["x2"] += dx
            obj["y2"] += dy
            self.last_x, self.last_y = x, y

    def _on_soltar_izq(self, _event):
        if self.seleccionado_idx is not None and self.seleccionado_idx < len(self.objetos):
            obj = self.objetos[self.seleccionado_idx]
            if obj["x1"] > obj["x2"]:
                obj["x1"], obj["x2"] = obj["x2"], obj["x1"]
            if obj["y1"] > obj["y2"]:
                obj["y1"], obj["y2"] = obj["y2"], obj["y1"]
        self.accion = None

    def _borrar_objeto_en_indice(self, idx):
        borrado = self.objetos.pop(idx)
        if borrado["type"] == "barrera":
            id_b = borrado.get("enlace")
            quedan_iguales = any(
                o["type"] == "barrera" and o.get("enlace") == id_b for o in self.objetos
            )
            if not quedan_iguales:
                for o in self.objetos:
                    if o["type"] == "placa" and o.get("barrera_enlace") == id_b:
                        o["barrera_enlace"] = None

        if self.seleccionado_idx == idx:
            self.seleccionado_idx = None
        elif self.seleccionado_idx is not None and self.seleccionado_idx > idx:
            self.seleccionado_idx -= 1

    def _on_clic_der(self, event):
        idx_hit = self._buscar_objeto_en(event.x, event.y)
        if idx_hit is not None:
            self._borrar_objeto_en_indice(idx_hit)

    def _on_borrar_tecla(self, _event=None):
        if self.seleccionado_idx is not None and 0 <= self.seleccionado_idx < len(self.objetos):
            self._borrar_objeto_en_indice(self.seleccionado_idx)

    def configurar_seleccionado(self):
        if self.seleccionado_idx is None or self.seleccionado_idx >= len(self.objetos):
            messagebox.showinfo("Editor", "Primero selecciona un objeto con clic izquierdo.")
            return

        obj = self.objetos[self.seleccionado_idx]
        if obj["type"] == "timer":
            self.configurar_timer()
        elif obj["type"] == "barrera":
            actual_pj = _normalizar_jugador(obj.get("jugador") or obj.get("req"))
            elegido = simpledialog.askstring(
                "Configurar Barrera",
                "Personaje ('fu', 'fi' o 'fufi'):",
                initialvalue=actual_pj,
                parent=self.root,
            )
            if elegido:
                j = _normalizar_jugador(elegido)
                self._aplicar_jugador_a_objeto(obj, j)
                self.jugador_actual = j
                self._actualizar_boton_jugador()

            nuevo_id = simpledialog.askinteger(
                "ID de Barrera",
                "Número de enlace de esta barrera (ej. 1, 2, 3...):",
                initialvalue=obj.get("enlace") or 1,
                minvalue=1,
                parent=self.root,
            )
            if nuevo_id is not None:
                obj["enlace"] = int(nuevo_id)

        elif obj["type"] == "placa":
            actual_pj = _normalizar_jugador(obj.get("jugador") or obj.get("req"))
            elegido = simpledialog.askstring(
                "Configurar Placa",
                "Personaje ('fu', 'fi' o 'fufi'):",
                initialvalue=actual_pj,
                parent=self.root,
            )
            if elegido:
                j = _normalizar_jugador(elegido)
                self._aplicar_jugador_a_objeto(obj, j)
                self.jugador_actual = j
                self._actualizar_boton_jugador()

            barreras = self._barreras_ordenadas()
            if barreras:
                resumen = ", ".join(
                    f"#{b_obj.get('enlace')} ({_normalizar_jugador(b_obj.get('jugador'))})"
                    for _b_idx, b_obj in barreras
                )
                id_b = simpledialog.askinteger(
                    "Vincular Barrera a Placa",
                    f"Barreras disponibles: {resumen}\nEscribe el # de barrera que esta placa debe quitar (0 para ninguna):",
                    initialvalue=obj.get("barrera_enlace") or 0,
                    minvalue=0,
                    parent=self.root,
                )
                if id_b is not None:
                    obj["barrera_enlace"] = int(id_b) if int(id_b) > 0 else None
            else:
                messagebox.showinfo(
                    "Sin barreras",
                    "Aún no hay barreras en el nivel. Crea barreras primero para vincularlas.",
                )

            uso = messagebox.askyesno(
                "Configurar Placa",
                "¿Es de un solo uso?",
                parent=self.root,
            )
            obj["un_solo_uso"] = uso

        elif obj["type"] == "pinchos":
            rot = simpledialog.askinteger(
                "Rotar Pinchos",
                "Ángulo en grados (0, 90, 180 o 270):",
                initialvalue=obj.get("rotacion", 0),
                parent=self.root,
            )
            if rot is not None:
                obj["rotacion"] = int(rot) % 360
                self.btn_rotar.config(text=f"Rotar 90° (R): {obj['rotacion']}°")

        elif obj["type"] == "piso_fragil":
            col = simpledialog.askstring(
                "Color Piso Frágil",
                "Color hexadecimal (ej. #0ea5e9, #dc2626):",
                initialvalue=obj.get("color") or "#0ea5e9",
                parent=self.root,
            )
            if col and col.strip():
                obj["color"] = col.strip()
        else:
            messagebox.showinfo("Editor", f"Tipo '{obj['type']}' sin opciones extra.")

    def _dibujar_pincho_rotado(self, canvas, x1, y1, x2, y2, rotacion, relleno, borde):
        ang = rotacion % 360
        cx = (x1 + x2) / 2
        cy = (y1 + y2) / 2

        if ang == 0:
            pts = (x1, y2, cx, y1, x2, y2)
        elif ang == 90:
            pts = (x1, y1, x2, cy, x1, y2)
        elif ang == 180:
            pts = (x1, y1, cx, y2, x2, y1)
        else:
            pts = (x2, y1, x1, cy, x2, y2)

        canvas.create_polygon(*pts, fill=relleno, outline=borde, width=1)

    def _actualizar_estrellas(self):
        for est in self.estrellas:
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

    def _dibujar(self):
        c = self.canvas
        c.delete("all")

        c.create_rectangle(0, 0, self.w, self.h, fill="#000000", outline="")
        for x, y, r, _vx, _vy in self.estrellas:
            c.create_oval(x - r, y - r, x + r, y + r, fill="#ffffff", outline="")

        if self.snap_grilla:
            for gx in range(0, self.w, self.tam_grilla * 5):
                c.create_line(gx, 0, gx, self.h, fill="#111827")
            for gy in range(0, self.h, self.tam_grilla * 5):
                c.create_line(0, gy, self.w, gy, fill="#111827")

        barreras_por_id = {
            o.get("enlace"): o for o in self.objetos if o["type"] == "barrera" and o.get("enlace") is not None
        }
        for obj in self.objetos:
            if obj["type"] == "placa" and obj.get("barrera_enlace") in barreras_por_id:
                b_obj = barreras_por_id[obj.get("barrera_enlace")]
                px = (obj["x1"] + obj["x2"]) / 2
                py = (obj["y1"] + obj["y2"]) / 2
                bx = (b_obj["x1"] + b_obj["x2"]) / 2
                by = (b_obj["y1"] + b_obj["y2"]) / 2
                c.create_line(px, py, bx, by, fill="#38bdf8", width=1, dash=(3, 3))

        for idx, obj in enumerate(self.objetos):
            t = obj["type"]
            x1, y1, x2, y2 = obj["x1"], obj["y1"], obj["x2"], obj["y2"]
            relleno, borde = COLORES_TIPO.get(t, ("#808080", "#ffffff"))
            if t in ("barrera", "placa"):
                j = _normalizar_jugador(obj.get("jugador") or obj.get("req"))
                relleno, borde = COLORES_JUGADOR[j]
            elif obj.get("color"):
                relleno = obj["color"]
                borde = obj.get("borde") or borde

            if t == "pinchos":
                self._dibujar_pincho_rotado(
                    c, x1, y1, x2, y2, obj.get("rotacion", 0), relleno, borde
                )
            elif t == "inicio":
                c.create_oval(x1, y1, x2, y2, fill=relleno, outline=borde, width=2)
                c.create_text((x1 + x2) / 2, y1 - 10, text="INICIO", fill="#fde68a", font=("Arial", 8, "bold"))
            elif t == "timer":
                c.create_rectangle(x1, y1, x2, y2, fill=relleno, outline=borde, width=2)
                lbl_t = f"{self.tiempo_limite:.1f}s" if self.tiempo_limite > 0 else "TIMER"
                c.create_text((x1 + x2) / 2, (y1 + y2) / 2, text=lbl_t, fill="#facc15", font=("Arial", 10, "bold"))
            else:
                c.create_rectangle(x1, y1, x2, y2, fill=relleno, outline=borde, width=2)

            if t == "placa":
                j = _normalizar_jugador(obj.get("jugador") or obj.get("req"))
                b_lnk = obj.get("barrera_enlace")
                lnk_txt = f" -> B#{b_lnk}" if b_lnk else " -> sin B"
                c.create_text((x1 + x2) / 2, y1 - 10, text=f"PLACA ({j}){lnk_txt}", fill="#ffffff", font=("Arial", 8, "bold"))
            elif t == "barrera":
                j = _normalizar_jugador(obj.get("jugador") or obj.get("req"))
                b_id = obj.get("enlace", "?")
                c.create_text((x1 + x2) / 2, y1 - 10, text=f"BARRERA #{b_id} ({j})", fill="#ffffff", font=("Arial", 8, "bold"))

            if idx == self.seleccionado_idx:
                c.create_rectangle(
                    x1 - 3, y1 - 3, x2 + 3, y2 + 3,
                    outline="#22d3ee", width=2, dash=(4, 2)
                )

        sel_txt = "Sel: Ninguno"
        if self.seleccionado_idx is not None and self.seleccionado_idx < len(self.objetos):
            s_obj = self.objetos[self.seleccionado_idx]
            extra = ""
            if s_obj["type"] == "pinchos":
                extra = f" | rot={s_obj.get('rotacion', 0)}°"
            elif s_obj["type"] == "barrera":
                extra = f" | #{s_obj.get('enlace')} | pj={_normalizar_jugador(s_obj.get('jugador') or s_obj.get('req'))}"
            elif s_obj["type"] == "placa":
                extra = f" | pj={_normalizar_jugador(s_obj.get('jugador') or s_obj.get('req'))} | ->B#{s_obj.get('barrera_enlace')}"
            sel_txt = f"Sel: #{self.seleccionado_idx} ({s_obj['type']}{extra})"

        timer_txt = f"{self.tiempo_limite}s" if self.tiempo_limite > 0 else "OFF"
        c.create_text(
            12,
            12,
            anchor="nw",
            text=f"Herr: {self.herramienta} | {sel_txt} | Timer: {timer_txt} | R: Rotar 90° | Esc / ✕: Salir",
            fill="#e5e7eb",
            font=("Arial", 10, "bold"),
        )

    def _loop(self):
        self._actualizar_estrellas()
        self._dibujar()
        self.root.after(16, self._loop)

    def guardar_json(self):
        ruta = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json")],
            initialfile="nivel1.json",
        )
        if not ruta:
            return
        data = {
            "ancho": self.w,
            "alto": self.h,
            "tiempo_limite": self.tiempo_limite,
            "objetos": self.objetos,
        }
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        messagebox.showinfo("Guardado", f"Nivel guardado en:\n{ruta}")

    def cargar_json(self):
        ruta = filedialog.askopenfilename(filetypes=[("JSON files", "*.json")])
        if not ruta:
            return
        with open(ruta, "r", encoding="utf-8") as f:
            data = json.load(f)
        self.objetos = data.get("objetos", [])
        self.tiempo_limite = int(data.get("tiempo_limite", 0) or 0)
        self._actualizar_boton_timer()
        self.seleccionado_idx = None
        messagebox.showinfo("Cargado", f"Nivel cargado desde:\n{ruta}")

    def exportar_py(self):
        os.makedirs("niveles", exist_ok=True)

        nombre_archivo = simpledialog.askstring(
            "Nombre del archivo",
            "Nombre del archivo dentro de 'niveles/' (sin o con .py, ej: nivel1):",
            initialvalue="nivel1",
            parent=self.root,
        )
        if not nombre_archivo:
            return

        nombre_limpio = nombre_archivo.strip()
        if not nombre_limpio.endswith(".py"):
            nombre_limpio += ".py"

        ruta = os.path.join("niveles", nombre_limpio)

        if os.path.exists(ruta):
            sobrescribir = messagebox.askyesno(
                "Archivo existente",
                f"El archivo '{ruta}' ya existe.\n¿Quieres sobrescribirlo?",
                parent=self.root,
            )
            if not sobrescribir:
                return

        base_sin_ext = os.path.splitext(nombre_limpio)[0]
        clase_sugerida = "".join(
            parte.capitalize() for parte in base_sin_ext.replace("-", "_").split("_") if parte
        ) or "Nivel1"

        nombre_clase = simpledialog.askstring(
            "Nombre de Clase",
            "Nombre de la clase del nivel (ej. Nivel1, Nivel2):",
            initialvalue=clase_sugerida,
            parent=self.root,
        )
        if not nombre_clase or not nombre_clase.strip():
            nombre_clase = clase_sugerida
        else:
            nombre_clase = nombre_clase.strip()

        def nx1(o):
            return round(o["x1"] / self.w, 3)

        def ny1(o):
            return round(o["y1"] / self.h, 3)

        def nx2(o):
            return round(o["x2"] / self.w, 3)

        def ny2(o):
            return round(o["y2"] / self.h, 3)

        inicios = [o for o in self.objetos if o["type"] == "inicio"]
        if inicios:
            ini_x = round(((inicios[0]["x1"] + inicios[0]["x2"]) / 2) / self.w, 3)
            ini_y = round(((inicios[0]["y1"] + inicios[0]["y2"]) / 2) / self.h, 3)
        else:
            ini_x, ini_y = 0.125, 0.72

        timers = [o for o in self.objetos if o["type"] == "timer"]
        if timers:
            t0 = timers[0]
            timer_line = (
                f"        self.timer = Timer(rx({nx1(t0)}), ry({ny1(t0)}), rx({nx2(t0)}), ry({ny2(t0)}), "
                f"segundos_limite={int(self.tiempo_limite)})"
            )
        else:
            timer_line = (
                f"        self.timer = Timer(rx(0.86), ry(0.02), rx(0.97), ry(0.07), "
                f"segundos_limite={int(self.tiempo_limite)})"
            )

        plats = [
            f"            (rx({nx1(o)}), ry({ny1(o)}), rx({nx2(o)}), ry({ny2(o)})),"
            for o in self.objetos if o["type"] == "plataforma"
        ]
        tramps = [
            f"            Trampolin(rx({nx1(o)}), ry({ny1(o)}), rx({nx2(o)}), ry({ny2(o)}), "
            f"impulso_base=-21.0, multiplicadores={{'fu': 1.25, 'fi': 1.4, 'fusion': 1.1}}),"
            for o in self.objetos if o["type"] == "trampolin"
        ]

        pinchos_lines = []
        for o in self.objetos:
            if o["type"] == "pinchos":
                rot = o.get("rotacion", 0) % 360
                pinchos_lines.append(
                    f"            Pinchos(rx({nx1(o)}), ry({ny1(o)}), rx({nx2(o)}), ry({ny2(o)}), "
                    f"cantidad=1, color='#7f1d1d', rotacion={rot}),"
                )

        pisos = [
            f"            PisoFragil(rx({nx1(o)}), ry({ny1(o)}), rx({nx2(o)}), ry({ny2(o)}), "
            f"nombres_que_rompen=('fu', 'fusion'), color='{o.get('color') or '#0ea5e9'}', borde='#bae6fd'),"
            for o in self.objetos if o["type"] == "piso_fragil"
        ]

        barreras_objs = [o for o in self.objetos if o["type"] == "barrera"]
        id_a_indice_barrera = {}
        barreras_lines = []
        for idx_b, o in enumerate(barreras_objs):
            b_id = o.get("enlace", idx_b + 1)
            if b_id is not None and b_id not in id_a_indice_barrera:
                id_a_indice_barrera[b_id] = idx_b
            j = _normalizar_jugador(o.get("jugador") or o.get("req"))
            col, bor = COLORES_JUGADOR[j]
            barreras_lines.append(
                f"            # barrera #{b_id} jugador={j}\n"
                f"            Barrera(rx({nx1(o)}), ry({ny1(o)}), rx({nx2(o)}), ry({ny2(o)}), "
                f"color_relleno='{col}', color_borde='{bor}'),"
            )

        placas_lines = []
        for o in self.objetos:
            if o["type"] == "placa":
                j = _normalizar_jugador(o.get("jugador") or o.get("req"))
                req_py = _nombre_requerido_py(j)
                col, _bor = COLORES_JUGADOR[j]
                b_lnk = o.get("barrera_enlace")
                if b_lnk in id_a_indice_barrera:
                    obj_arg = f"self.barreras[{id_a_indice_barrera[b_lnk]}]"
                else:
                    obj_arg = "None"
                placas_lines.append(
                    f"            # placa jugador={j} -> barrera #{b_lnk}\n"
                    f"            PlacaPresion(rx({nx1(o)}), ry({ny1(o)}), rx({nx2(o)}), ry({ny2(o)}), "
                    f"nombre_requerido='{req_py}', color_base='{col}', color_activa='{col}', "
                    f"barrera_objetivo={obj_arg}, un_solo_uso={bool(o.get('un_solo_uso', True))}),"
                )

        puertas = [o for o in self.objetos if o["type"] == "puerta"]
        if puertas:
            p0 = puertas[0]
            puerta_line = (
                f"        self.puerta = Puerta(rx({nx1(p0)}), ry({ny1(p0)}), rx({nx2(p0)}), ry({ny2(p0)}), "
                f"color_borde='#78350f', color_cerrada='#a56c43', color_abierta='#ffffff', grosor_borde=3)"
            )
        else:
            puerta_line = (
                "        self.puerta = Puerta(rx(0.82), ry(0.65), rx(0.93), ry(0.88), "
                "color_borde='#78350f', color_cerrada='#a56c43', color_abierta='#ffffff', grosor_borde=3)"
            )

        codigo = (
            f"# Importar con: from niveles.{base_sin_ext} import {nombre_clase}\n"
            "import random\n\n"
            "from entorno import Barrera, Pinchos, PisoFragil, PlacaPresion, Puerta, Timer, Trampolin\n"
            "from personajes import SistemaJugadores\n\n\n"
            f"class {nombre_clase}:\n"
            "    def __init__(self, app):\n"
            "        self.app = app\n"
            "        self.w = self.app.ancho\n"
            "        self.h = self.app.alto\n"
            "        self.suelo_y = self.h - 40\n"
            "        self.elementos = []\n"
            "        self._items_estrellas = []\n"
            "        self._items_bloques = []\n\n"
            "        def rx(px):\n"
            "            return int(px * self.w)\n\n"
            "        def ry(py):\n"
            "            return int(py * self.h)\n\n"
            f"        self.inicio_x = rx({ini_x})\n"
            f"        self.inicio_y = ry({ini_y})\n"
            "        self.jugadores = SistemaJugadores(\n"
            "            x=self.inicio_x,\n"
            "            y=self.inicio_y,\n"
            "            controles_fu=self.app.controles_fu,\n"
            "            controles_fi=self.app.controles_fi,\n"
            "        )\n\n"
            f"{timer_line}\n\n"
            "        self.plataformas_solidas = [\n"
            f"{chr(10).join(plats)}\n"
            "        ]\n\n"
            "        self.trampolines = [\n"
            f"{chr(10).join(tramps)}\n"
            "        ]\n\n"
            "        self.pinchos = [\n"
            f"{chr(10).join(pinchos_lines)}\n"
            "        ]\n\n"
            "        self.pisos_fragiles = [\n"
            f"{chr(10).join(pisos)}\n"
            "        ]\n\n"
            "        self.barreras = [\n"
            f"{chr(10).join(barreras_lines)}\n"
            "        ]\n\n"
            "        self.placas = [\n"
            f"{chr(10).join(placas_lines)}\n"
            "        ]\n\n"
            f"{puerta_line}\n\n"
            "        self._generar_estrellas(65)\n\n"
            "    def _generar_estrellas(self, cantidad=65):\n"
            "        self.estrellas = []\n"
            "        for _ in range(cantidad):\n"
            "            self.estrellas.append([\n"
            "                random.uniform(0, max(600, self.w)),\n"
            "                random.uniform(0, max(400, self.h)),\n"
            "                random.choice([1.5, 2.0, 2.5]),\n"
            "                random.uniform(-0.8, -0.2),\n"
            "                random.uniform(-0.15, 0.15),\n"
            "            ])\n\n"
            "    def _actualizar_estrellas(self, canvas):\n"
            "        for i, est in enumerate(self.estrellas):\n"
            "            est[0] += est[3]\n"
            "            est[1] += est[4]\n"
            "            if est[0] < 0:\n"
            "                est[0] = self.w\n"
            "            elif est[0] > self.w:\n"
            "                est[0] = 0\n"
            "            if est[1] < 0:\n"
            "                est[1] = self.h\n"
            "            elif est[1] > self.h:\n"
            "                est[1] = 0\n"
            "            x, y, r = est[0], est[1], est[2]\n"
            "            if i < len(self._items_estrellas):\n"
            "                canvas.coords(self._items_estrellas[i], x - r, y - r, x + r, y + r)\n\n"
            "    def _superficies_activas(self):\n"
            "        superficies = [(x1, y1, x2) for x1, y1, x2, _y2 in self.plataformas_solidas]\n"
            "        for piso in self.pisos_fragiles:\n"
            "            if not piso.roto:\n"
            "                superficies.append((piso.x1, piso.y1, piso.x2))\n"
            "        return superficies\n\n"
            "    def _resolver_colisiones_solidas(self):\n"
            "        activas = self.jugadores.bolas_activas()\n"
            "        for bola in activas:\n"
            "            for x1, y1, x2, y2 in self.plataformas_solidas:\n"
            "                dentro_x = bola.x + bola.radio > x1 and bola.x - bola.radio < x2\n"
            "                if dentro_x and bola.vy < 0:\n"
            "                    cabeza_anterior = bola.y - bola.radio - bola.vy\n"
            "                    cabeza_actual = bola.y - bola.radio\n"
            "                    if cabeza_anterior >= y2 - 6 and cabeza_actual <= y2:\n"
            "                        bola.y = y2 + bola.radio + 1\n"
            "                        bola.vy = 0.0\n"
            "                        continue\n"
            "                cruza_y = bola.y + bola.radio > y1 + 10 and bola.y - bola.radio < y2 - 8\n"
            "                if cruza_y and dentro_x:\n"
            "                    dist_izq = abs((bola.x + bola.radio) - x1)\n"
            "                    dist_der = abs(x2 - (bola.x - bola.radio))\n"
            "                    if dist_izq < dist_der:\n"
            "                        bola.x = x1 - bola.radio - 1\n"
            "                    else:\n"
            "                        bola.x = x2 + bola.radio + 1\n\n"
            "        for bola in activas:\n"
            "            for b in self.barreras:\n"
            "                if b.destruida:\n"
            "                    continue\n"
            "                cruza_y = bola.y + bola.radio > b.y1 + 4 and bola.y - bola.radio < b.y2 - 2\n"
            "                if not cruza_y:\n"
            "                    continue\n"
            "                toca_x = bola.x + bola.radio > b.x1 and bola.x - bola.radio < b.x2\n"
            "                if toca_x:\n"
            "                    dist_izq = abs((bola.x + bola.radio) - b.x1)\n"
            "                    dist_der = abs(b.x2 - (bola.x - bola.radio))\n"
            "                    if dist_izq < dist_der:\n"
            "                        bola.x = b.x1 - bola.radio - 1\n"
            "                    else:\n"
            "                        bola.x = b.x2 + bola.radio + 1\n\n"
            "        for bola in activas:\n"
            "            if bola.x - bola.radio < 0:\n"
            "                bola.x = bola.radio\n"
            "            elif bola.x + bola.radio > self.w:\n"
            "                bola.x = self.w - bola.radio\n"
            "            if bola.y - bola.radio < 0:\n"
            "                bola.y = bola.radio\n"
            "                if bola.vy < 0:\n"
            "                    bola.vy = 0\n\n"
            "    def mostrar(self):\n"
            "        self.ocultar()\n"
            "        c = self.app.canvas\n"
            "        fondo = c.create_rectangle(0, 0, self.w, self.h, fill=\"#000000\", outline=\"\")\n"
            "        self.elementos = [fondo]\n\n"
            "        self._items_estrellas = []\n"
            "        for x, y, r, _vx, _vy in self.estrellas:\n"
            "            self._items_estrellas.append(c.create_oval(x - r, y - r, x + r, y + r, fill=\"#ffffff\", outline=\"\"))\n\n"
            "        self._items_bloques = []\n"
            "        for x1, y1, x2, y2 in self.plataformas_solidas:\n"
            "            self._items_bloques.append(c.create_rectangle(x1, y1, x2, y2, fill=\"#808080\", outline=\"#9ca3af\", width=1))\n\n"
            "        for barrera in self.barreras:\n"
            "            barrera.dibujar(c)\n"
            "        for placa in self.placas:\n"
            "            placa.dibujar(c)\n"
            "        for pincho in self.pinchos:\n"
            "            pincho.dibujar(c)\n"
            "        for piso in self.pisos_fragiles:\n"
            "            piso.dibujar(c)\n"
            "        for trampolin in self.trampolines:\n"
            "            trampolin.dibujar(c)\n"
            "        self.puerta.dibujar(c)\n"
            "        self.timer.reiniciar(c)\n"
            "        self.jugadores.dibujar(c)\n\n"
            "    def ocultar(self):\n"
            "        for item in self.elementos:\n"
            "            self.app.canvas.delete(item)\n"
            "        self.elementos = []\n"
            "        for item in self._items_estrellas:\n"
            "            self.app.canvas.delete(item)\n"
            "        self._items_estrellas = []\n"
            "        for item in self._items_bloques:\n"
            "            self.app.canvas.delete(item)\n"
            "        self._items_bloques = []\n"
            "        for barrera in self.barreras:\n"
            "            barrera.borrar(self.app.canvas)\n"
            "        for placa in self.placas:\n"
            "            placa.borrar(self.app.canvas)\n"
            "        for pincho in self.pinchos:\n"
            "            pincho.borrar(self.app.canvas)\n"
            "        for piso in self.pisos_fragiles:\n"
            "            piso.borrar(self.app.canvas)\n"
            "        for trampolin in self.trampolines:\n"
            "            trampolin.borrar(self.app.canvas)\n"
            "        self.puerta.borrar(self.app.canvas)\n"
            "        self.timer.borrar(self.app.canvas)\n"
            "        self.jugadores.borrar(self.app.canvas)\n\n"
            "    def _reiniciar_nivel(self):\n"
            "        self.jugadores.borrar(self.app.canvas)\n"
            "        self.jugadores.reiniciar(self.inicio_x, self.inicio_y)\n"
            "        for piso in self.pisos_fragiles:\n"
            "            piso.reiniciar(self.app.canvas)\n"
            "        for barrera in self.barreras:\n"
            "            barrera.reiniciar(self.app.canvas)\n"
            "        for placa in self.placas:\n"
            "            placa.reiniciar(self.app.canvas)\n"
            "        self.puerta.actualizar_estado(False)\n"
            "        self.puerta.dibujar(self.app.canvas)\n"
            "        self.timer.reiniciar(self.app.canvas)\n"
            "        self.jugadores.dibujar(self.app.canvas)\n\n"
            "    def actualizar(self):\n"
            "        self._actualizar_estrellas(self.app.canvas)\n"
            "        if self.timer.actualizar():\n"
            "            self._reiniciar_nivel()\n"
            "            return\n"
            "        self.timer.dibujar(self.app.canvas)\n\n"
            "        self.jugadores.actualizar(\n"
            "            self.app.teclas,\n"
            "            self.suelo_y,\n"
            "            self.app.canvas,\n"
            "            superficies=self._superficies_activas(),\n"
            "        )\n"
            "        self._resolver_colisiones_solidas()\n"
            "        activas = self.jugadores.bolas_activas()\n\n"
            "        for pincho in self.pinchos:\n"
            "            if pincho.colisiona_con_bolas(activas):\n"
            "                self._reiniciar_nivel()\n"
            "                return\n\n"
            "        for piso in self.pisos_fragiles:\n"
            "            piso.comprobar_y_romper(activas, self.app.canvas)\n\n"
            "        for trampolin in self.trampolines:\n"
            "            trampolin.comprobar_y_impulsar(activas)\n"
            "            trampolin.dibujar(self.app.canvas)\n\n"
            "        for placa in self.placas:\n"
            "            placa.comprobar(activas, self.app.canvas)\n"
            "            placa.dibujar(self.app.canvas)\n\n"
            "        puerta_abierta = any(\n"
            "            p.activada for p in self.placas if p.nombre_requerido == \"fusion\"\n"
            "        )\n"
            "        self.puerta.actualizar_estado(puerta_abierta)\n"
            "        self.puerta.dibujar(self.app.canvas)\n"
            "        self.jugadores.dibujar(self.app.canvas)\n"
        )

        with open(ruta, "w", encoding="utf-8") as f:
            f.write(codigo)
        messagebox.showinfo(
            "Exportado",
            f"Nivel guardado en:\n{ruta}\n\nClase: {nombre_clase}",
        )


if __name__ == "__main__":
    ventana = tk.Tk()
    app_editor = EditorNiveles(ventana)
    ventana.mainloop()