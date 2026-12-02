import ctypes
import time


class XINPUT_GAMEPAD(ctypes.Structure):
    _fields_ = [
        ("wButtons", ctypes.c_uint16),
        ("bLeftTrigger", ctypes.c_uint8),
        ("bRightTrigger", ctypes.c_uint8),
        ("sThumbLX", ctypes.c_int16),
        ("sThumbLY", ctypes.c_int16),
        ("sThumbRX", ctypes.c_int16),
        ("sThumbRY", ctypes.c_int16),
    ]


class XINPUT_STATE(ctypes.Structure):
    _fields_ = [
        ("dwPacketNumber", ctypes.c_uint32),
        ("Gamepad", XINPUT_GAMEPAD),
    ]


xi = ctypes.windll.LoadLibrary("xinput1_4.dll")
estado = XINPUT_STATE()

for _ in range(80):
    res = xi.XInputGetState(0, ctypes.byref(estado))
    if res == 0:
        gp = estado.Gamepad
        print(f"wButtons={hex(gp.wButtons)} LT={gp.bLeftTrigger} RT={gp.bRightTrigger}")
    else:
        print("Mando no conectado en puerto 0, codigo:", res)
    time.sleep(0.1)