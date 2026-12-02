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


_DPAD_UP = 0x0001
_DPAD_DOWN = 0x0002
_DPAD_LEFT = 0x0004
_DPAD_RIGHT = 0x0008
_BTN_A = 0x1000
_BTN_B = 0x2000
_BTN_X = 0x4000
_BTN_Y = 0x8000

# Zona muerta de los joysticks (el rango va de -32768 a 32767)
_ZONA_MUERTA = 12000


def _eje(valor):
    """Convierte un eje analógico en -1, 0 o 1 (con zona muerta)."""
    if valor < -_ZONA_MUERTA:
        return -1
    if valor > _ZONA_MUERTA:
        return 1
    return 0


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


class _EstadoMando:
    def __init__(self, puerto=0, umbral_gatillo=60):
        self.puerto = puerto
        self.umbral_gatillo = umbral_gatillo
        self._gatillo_prev = False
        self._ultimo_packet = None
        self._gp = None

    def actualizar_frame(self):
        if _xinput is None:
            self._gp = None
            return
        estado = _XINPUT_STATE()
        if _xinput.XInputGetState(self.puerto, ctypes.byref(estado)) == 0:
            self._gp = estado.Gamepad
        else:
            self._gp = None
            self._gatillo_prev = False

    def gp(self):
        return self._gp

    def gatillo_recien_pulsado(self):
        if self._gp is None:
            self._gatillo_prev = False
            return False
        actual = (
            self._gp.bLeftTrigger > self.umbral_gatillo
            or self._gp.bRightTrigger > self.umbral_gatillo
        )
        recien = actual and not self._gatillo_prev
        self._gatillo_prev = actual
        return recien


_mando = _EstadoMando()


def fusion_pulsada_mando():
    return _mando.gatillo_recien_pulsado()


class Controles:
    def __init__(self, izq, der, arr, aba, accion=None, modo_mando=None):
        self.izq = izq
        self.der = der
        self.arr = arr
        self.aba = aba
        self.accion = accion
        # "cruceta" para fu, "letras" para fi, None para solo teclado
        self.modo_mando = modo_mando

    def mover_x(self, teclas):
        dx = 0
        if self.izq in teclas:
            dx -= 1
        if self.der in teclas:
            dx += 1

        gp = _mando.gp()
        if gp is not None:
            if self.modo_mando == "cruceta":
                if gp.wButtons & _DPAD_LEFT:
                    dx -= 1
                if gp.wButtons & _DPAD_RIGHT:
                    dx += 1
                dx += _eje(gp.sThumbLX)      # palanca izquierda
            elif self.modo_mando == "letras":
                if gp.wButtons & _BTN_X:
                    dx -= 1
                if gp.wButtons & _BTN_B:
                    dx += 1
                dx += _eje(gp.sThumbRX)      # palanca derecha

        return max(-1, min(1, dx))

    def mover_y(self, teclas):
        dy = 0
        if self.arr in teclas:
            dy -= 1
        if self.aba in teclas:
            dy += 1

        gp = _mando.gp()
        if gp is not None:
            if self.modo_mando == "cruceta":
                if gp.wButtons & _DPAD_UP:
                    dy -= 1
                if gp.wButtons & _DPAD_DOWN:
                    dy += 1
                dy -= _eje(gp.sThumbLY)      # palanca izquierda (arriba = +)
            elif self.modo_mando == "letras":
                if gp.wButtons & _BTN_Y:
                    dy -= 1
                if gp.wButtons & _BTN_A:
                    dy += 1
                dy -= _eje(gp.sThumbRY)      # palanca derecha (arriba = +)

        return max(-1, min(1, dy))


controles_fu = Controles("a", "d", "w", "s", accion="e", modo_mando="cruceta")
controles_fi = Controles("left", "right", "up", "down", accion="e", modo_mando="letras")