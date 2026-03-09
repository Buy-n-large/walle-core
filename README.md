# walle-core

Librairie Python centrale du projet WALL-E.

Gère la communication série avec l'Arduino et la configuration globale du robot.

## Installation

```bash
pip install git+https://github.com/Buy-n-large/walle-core.git
```

## Contenu

- `walle/serial.py` — communication série avec l'Arduino (LED, SERVO, STEPPER)
- `walle/config.py` — configuration (port série, baudrate, pins)

## Utilisation

```python
from walle.serial import WalleSerial

robot = WalleSerial()
robot.led(255, 0, 0)   # LED rouge
robot.servo(90)         # Servo à 90°
robot.stepper(1024)     # Stepper avance
```
