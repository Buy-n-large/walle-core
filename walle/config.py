import os

class WalleConfig:
    # Port série
    SERIAL_PORT = os.environ.get("WALLE_PORT", "/dev/ttyUSB0")
    BAUD_RATE   = int(os.environ.get("WALLE_BAUD", 9600))
    TIMEOUT     = 2

    # Calibration des canaux LED (0.0 - 1.0)
    # Le vert est souvent trop brillant → réduire R_SCALE si rouge trop faible,
    # G_SCALE si vert trop dominant, B_SCALE si bleu trop faible.
    # Ajustables via variables d'environnement sur le Raspberry Pi.
    R_SCALE = float(os.environ.get("WALLE_R_SCALE", 1.0))
    G_SCALE = float(os.environ.get("WALLE_G_SCALE", 0.25))
    B_SCALE = float(os.environ.get("WALLE_B_SCALE", 0.6))
