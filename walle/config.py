import os

class WalleConfig:
    # Port série — peut être surchargé via variable d'environnement
    SERIAL_PORT = os.environ.get("WALLE_PORT", "/dev/ttyUSB0")
    BAUD_RATE   = int(os.environ.get("WALLE_BAUD", 9600))
    TIMEOUT     = 2
