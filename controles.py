import ctypes
import sys


class _XINPUT_GAMEPAD(ctypes.Structure):
    _fields_ = [
        ("wButtons", ctypes.c_uint16),
        ("bLeftTrigger", ctypes.c_uint8),
        ("bRightTrigger", ctypes.c_uint8),
        ("sThumbLX", ctypes.c_int16),
        ("sThumbLY", ctypes.c_int16),
        ("sThumbRX", ctypes.c_int16),
        ("sThumbRY", ctypes.c_int16),
    ]


class _XINPUT_STATE(ctypes.Structure):
    _fields_ = [
        ("dwPacketNumber", ctypes.c_uint32),
        ("Gamepad", _XINPUT_GAMEPAD),
    ]


_XINPUT_DPAD_UP = 0x0001
_XINPUT_DPAD_DOWN = 0x0002
_XINPUT_DPAD_LEFT = 0x0004
_XINPUT_DPAD_RIGHT = 0x0008
_XINPUT_A = 0x1000


def _cargar_xinput():
    if not sys.platform.startswith("win"):
        return None
    for nombre in ("xinput1_4.dll", "xinput1_3.dll", "xinput9_1_0.dll"):
        try:
            dll = ctypes.windll.LoadLibrary(nombre)
            dll.XInputGetState.argtypes = [ctypes.c_uint32, ctypes.POINTER(_XINPUT_STATE)]
            dll.XInputGetState.restype = ctypes.c_uint32
            return dll
        except OSError:
            continue
    return None


_xinput = _cargar_xinput()


class _LectorXbox:
    def __init__(self, puerto=0, deadzone=8000, umbral_gatillo=60):
        self.puerto = puerto
        self.deadzone = deadzone
        self.umbral_gatillo = umbral_gatillo
        self._gatillo_prev = False

    def _leer_gamepad(self):
        if _xinput is None:
            return None
        estado = _XINPUT_STATE()
        if _xinput.XInputGetState(self.puerto, ctypes.byref(estado)) == 0:
            return estado.Gamepad
        return None

    def leer_estado(self):
        activas = set()
        gp = self._leer_gamepad()
        if gp is None:
            return activas

        if gp.wButtons & _XINPUT_DPAD_LEFT or gp.sThumbLX < -self.deadzone:
            activas.add("izq")
        if gp.wButtons & _XINPUT_DPAD_RIGHT or gp.sThumbLX > self.deadzone:
            activas.add("der")
        if gp.wButtons & _XINPUT_DPAD_UP or gp.sThumbLY > self.deadzone:
            activas.add("arr")
        if gp.wButtons & _XINPUT_DPAD_DOWN or gp.sThumbLY < -self.deadzone:
            activas.add("aba")
        if gp.wButtons & _XINPUT_A:
            activas.add("saltar")
        if gp.bLeftTrigger > self.umbral_gatillo or gp.bRightTrigger > self.umbral_gatillo:
            activas.add("accion")

        return activas

    def accion_recien_pulsada(self):
        gp = self._leer_gamepad()
        if gp is None:
            self._gatillo_prev = False
            return False

        actual = (
            gp.bLeftTrigger > self.umbral_gatillo
            or gp.bRightTrigger > self.umbral_gatillo
        )
        recien = actual and not self._gatillo_prev
        self._gatillo_prev = actual
        return recien


_lector_xbox = _LectorXbox()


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
            mando = _lector_xbox.leer_estado()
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
            mando = _lector_xbox.leer_estado()
            if "arr" in mando or "saltar" in mando:
                dy -= 1
            if "aba" in mando:
                dy += 1

        return max(-1, min(1, dy))

    def accion_pulsada_mando(self):
        if not self.usar_mando:
            return False
        return _lector_xbox.accion_recien_pulsada()


controles_fu = Controles("a", "d", "w", "s", accion="e", usar_mando=True)
controles_fi = Controles("left", "right", "up", "down", accion="e", usar_mando=True)