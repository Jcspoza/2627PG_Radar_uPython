# Taller Programación y Robótica en CMM BML – 2026-2027
# Lesson / Project : Proyecto General - Radar 
# Goal : Basic HW test servo girando + sensor distancia HCSR04 + emite datos para USB
# Hardware platform: Pico _,2, 2W & W / funciona igual sin cambios
# Montaje #3 : HCSR04: Vcc = +5vol / GDN - GND / Triger - GPIO13 / Echo GPIO12
# Servo Vcc = +5vol / GDN - GND / Signal - GPIO15
# Librerias : Servo v3 + hcsr04m adaptada de github.com/rsc1975/micropython-hcsr04
# Ref librerias:
# 1- https://github.com/rsc1975/micropython-hcsr04
# https://www.luisllamas.es/micropython-servomotores-pwm/
# 1.0 -> 1.1 : add center setting for 90º
# 2.0 varios cambios despues de ejemplos inspirados por copilot-IA
# 3.0 añadir __rep__ y movimiento suave
#
# Autor y Fecha: https://github.com/Jcspoza - 2026 11
# Licencia : CC BY-NC-SA 4.0
# References
# 2- https://www.profetolocka.com.ar/2020/12/19/micropython-usando-el-sensor-hc-sr04/

# Informative block - Start
p_ucontroler = "Pico _,W,2,2W"
p_HWdesc = "HCSR04 Trig GPIO13, Echo GPIO12 // 5v + Servo +5vol pwm en GPIO15"
p_keyLib = "hcsr04n adaptada de github.com/rsc1975/micropython-hcsr04 v2"
p_project = "Radar servo y HCSR04 ida + vuelta Continua + Emite datos por USB / Conecta con visulizacion en PC"
p_file = "PG_RadarMain_4_0.py"
p_version = "4.0"
print(f"Project: {p_project} - Version: {p_version}")
print(f"Extra HW & connect.: {p_HWdesc}")
print(f"Key library : {p_keyLib}")
print(f"Fichero del script : {p_file}")
print(f"Valid for Microcontroler: {p_ucontroler}")
print("=====================================================================")
# Informative block - End

from LibServo180v3 import *
from LibHCSR04v3 import HCSR04
from time import sleep, sleep_ms

DELAY = 5
SAMPLES_PER_ANGLE = 3
servo = Servo(15, 600, 2485, 1550) # cambiado calibracion para 180º
medidor = HCSR04(trigger_pin = 13, echo_pin = 12) # INTERCAMBIADOS 

# F- Functions
def median(vals):
    s = sorted([v for v in vals if v > 0])
    if not s: return None
    n = len(s)
    return s[n//2] if (n % 2 == 1) else (s[n//2 - 1] + s[n//2]) / 2

def read_stable_distance(samples=SAMPLES_PER_ANGLE, delay_ms=DELAY):
    readings = []
    for _ in range(samples):
        d = medidor.distance_mm()
        readings.append(d)
        sleep_ms(delay_ms)
    return int(median(readings))

# F- End of functions


servo.angle = 0 # initial position 0º

secuencia_angulos = list(range(0,180)) + list(range(180,0, -1))
while True :
    for angulo in secuencia_angulos:
        try:
            servo.angle = angulo
            edistancia = read_stable_distance()
            print(f"{angulo},{edistancia}")
            
        except OSError as ex:
            print("Error!", ex)
            sleep(1)

