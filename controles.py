import ctypes
import sys


class _LectorMando:
    def __init__(self, deadzone=0.25, umbral_gatillo=0.35, joy_id=0):
        self.deadzone = deadzone
        self.umbral_gatillo = umbral_gatillo
        self.joy_id = joy_id
        self._gatillos_prev = False

    def _leer_joyinfo(self):
        if not sys.platform.startswith("win"):
            return None
        try:
            winmm = ctypes.windll.winmm
            JOY_RETURNALL = 0xFF

            class JOYINFOEX(ctypes.Structure):
                _fields_ = [
                    ("dwSize", ctypes.c_uint32),
                    ("dwFlags", ctypes.c_uint32),
                    ("dwXpos", ctypes.c_uint32),
                    ("dwYpos", ctypes.c_uint32),
                    ("dwZpos", ctypes.c_uint32),
                    ("dwRpos", ctypes.c_uint32),
                    ("dwUpos", ctypes.c_uint32),
                    ("dwVpos", ctypes.c_uint32),
                    ("dwButtons", ctypes.c_uint32),
                    ("dwButtonNumber", ctypes.c_uint32),
                    ("dwPOV", ctypes.c_uint32),
                    ("dwReserved1", ctypes.c_uint32),
                    ("dwReserved2", ctypes.c_uint32),
                ]

            info = JOYINFOEX()
            info.dwSize = ctypes.sizeof(JOYINFOEX)
            info.dwFlags = JOY_RETURNALL

            if winmm.joyGetPosEx(self.joy_id, ctypes.byref(info)) != 0:
                return None
            return info
        except Exception:
            return None

    def _gatillos_activos(self, info):
        """Detecta si alguno de los gatillos está presionado en ejes de winmm."""

        ejes_gatillo = (info.dwZpos, info.dwRpos, info.dwUpos, info.dwVpos)
        for valor in ejes_gatillo:

            if 2000 < valor < 63500:
                desvio = abs(valor - 32768) / 32768.0
                if desvio > self.umbral_gatillo:
                    return True


        if info.dwZpos <= 1000 or info.dwZpos >= 64500:
            return True
        return False

    def leer_estado(self):
        activas = set()
        info = self._leer_joyinfo()
        if info is None:
            return activas

        nx = (info.dwXpos - 32768) / 32768.0
        ny = (info.dwYpos - 32768) / 32768.0
        if nx < -self.deadzone:
            activas.add("izq")
        elif nx > self.deadzone:
            activas.add("der")
        if ny < -self.deadzone:
            activas.add("arr")
        elif ny > self.deadzone:
            activas.add("aba")

        pov = info.dwPOV
        if pov != 0xFFFF:
            if 31500 <= pov or pov <= 4500:
                activas.add("arr")
            if 4500 <= pov <= 13500:
                activas.add("der")
            if 13500 <= pov <= 22500:
                activas.add("aba")
            if 22500 <= pov <= 31500:
                activas.add("izq")

        if info.dwButtons & (1 << 0):
            activas.add("saltar")
        if self._gatillos_activos(info):
            activas.add("accion")

        return activas

    def accion_recien_pulsada(self):
        """True solo en el frame en que se aprieta un gatillo."""
        info = self._leer_joyinfo()
        if info is None:
            self._gatillos_prev = False
            return False

        actual = self._gatillos_activos(info)
        recien = actual and not self._gatillos_prev
        self._gatillos_prev = actual
        return recien


_lector_mando = _LectorMando()


class Controles:
    def __init__(self, izq, der, arr, aba, accion=None, usar_mando=True):
        self.izq = izq
        self.der = der
        self.arr = arr
        self.aba = aba
        self.accion = accion
        self.usar_mando = usar_mando

    def mover_x(self, teclas):
        dx = 0
        if self.izq in teclas:
            dx -= 1
        if self.der in teclas:
            dx += 1

        if self.usar_mando:
            mando = _lector_mando.leer_estado()
            if "izq" in mando:
                dx -= 1
            if "der" in mando:
                dx += 1

        return max(-1, min(1, dx))

    def mover_y(self, teclas):
        dy = 0
        if self.arr in teclas:
            dy -= 1
        if self.aba in teclas:
            dy += 1

        if self.usar_mando:
            mando = _lector_mando.leer_estado()
            if "arr" in mando or "saltar" in mando:
                dy -= 1
            if "aba" in mando:
                dy += 1

        return max(-1, min(1, dy))

    def accion_pulsada_mando(self):
        if not self.usar_mando:
            return False
        return _lector_mando.accion_recien_pulsada()


controles_fu = Controles("a", "d", "w", "s", accion="e", usar_mando=True)
controles_fi = Controles("left", "right", "up", "down", accion="e", usar_mando=True)