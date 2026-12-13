# Taller Programación y Robótica en CMM BML – 2026-2027
# Lesson / Project : Proyecto General - Radar 
# Goal : Basic HW test servo girando + sensor distancia HCSR04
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
p_project = "Radar servo y HCSR04 / Basic HW test- Sin visualizacion"
p_file = "PG_RadarNoV_1_0.py"
p_version = "2.0"
print(f"Project: {p_project} - Version: {p_version}")
print(f"Extra HW & connect.: {p_HWdesc}")
print(f"Key library : {p_keyLib}")
print(f"Fichero del script : {p_file}")
print(f"Valid for Microcontroler: {p_ucontroler}")
print("=====================================================================")
# Informative block - End

from LibServo180v3 import *
from hcsr04l import HCSR04
from time import sleep, sleep_ms

DELAY = 5
servo = Servo(15, 600, 2485, 1550) # cambiado calibracion para 180º
medidor = HCSR04(trigger_pin = 13, echo_pin = 12) # INTERCAMBIADOS 
servo.angle = 0 # initial position 0º

for angulo in range(0,181):
    try:
        servo.angle = angulo
        distancia = medidor.distance_cm()
        print(f"Distancia = {distancia:.1f}cm \t angulo {angulo}º")
        sleep_ms(DELAY)
    except OSError as ex:
        print("Error!", ex)
        sleep(1)
        
servo.angle = 90 # final position 90º