import serial
import time
from .config import WalleConfig


class WalleSerial:
    def __init__(self, port=None, baud=None):
        port = port or WalleConfig.SERIAL_PORT
        baud = baud or WalleConfig.BAUD_RATE
        self._ser = serial.Serial(port, baud, timeout=WalleConfig.TIMEOUT)
        time.sleep(2)  # Attente reset Arduino
        self._read()   # Consomme le message READY

    def _send(self, cmd):
        self._ser.write((cmd + "\n").encode())

    def _read(self):
        return self._ser.readline().decode().strip()

    def led(self, r, g, b):
        """Allume la LED RGB. Valeurs 0-255. Calibration par canal appliquée."""
        r = min(255, int(r * WalleConfig.R_SCALE))
        g = min(255, int(g * WalleConfig.G_SCALE))
        b = min(255, int(b * WalleConfig.B_SCALE))
        self._send(f"LED {r} {g} {b}")
        return self._read()

    def servo(self, angle):
        """Positionne le servo. Angle 0-180°."""
        self._send(f"SERVO {angle}")
        return self._read()

    def stepper(self, steps):
        """Fait tourner le stepper. Négatif = sens inverse."""
        self._send(f"STEPPER {steps}")
        self._read()  # OK STEPPER
        return self._read()  # DONE STEPPER

    def close(self):
        self._ser.close()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()
