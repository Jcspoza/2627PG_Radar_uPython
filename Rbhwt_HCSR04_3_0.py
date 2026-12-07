# Taller Programación y Robótica en CMM BML – 2026-2027
# Lesson / Project : Sensores de distancia - HCSR04
# Goal : Basic HW test de un sensor de distancia HCSR04
# Hardware platform: Pico _,2, 2W & W / funciona igual sin cambios
# Montaje #1 : Vcc = +3,3vol / GDN - GND / Triger - GPIO12 / Echo GPIO13
# Librerias : machine -> Pin y time.sleep
# Ref librerias: no
# Autor y Fecha: https://github.com/Jcspoza - 2026 11
# Licencia : CC BY-NC-SA 4.0
# References
# 1- https://github.com/rsc1975/micropython-hcsr04
# 2- https://www.profetolocka.com.ar/2020/12/19/micropython-usando-el-sensor-hc-sr04/

# Informative block - Start
p_ucontroler = "Pico _,W,2,2W"
p_HWdesc = "Sensor distancia HCSR04 Trigger GPIO12, Echo GPIO13 // 3,3v"
p_keyLib = "hcsr04m adaptada de github.com/rsc1975/micropython-hcsr04"
p_project = "Basic HW test Ultrasonic distance HCSR04"
p_file = "Rbhwt_HCSR04_3_0"
p_version = "3.0"
print(f"Project: {p_project} - Version: {p_version}")
print(f"Extra HW & connect.: {p_HWdesc}")
print(f"Key library : {p_keyLib}")
print(f"Fichero del script : {p_file}")
print(f"Valid for Microcontroler: {p_ucontroler}")
print("=====================================================================")
# Informative block - End

from hcsr04m import HCSR04
from time import sleep

medidor = HCSR04(trigger_pin = 12, echo_pin = 13)
while True:
    try:
        distancia = medidor.distance_cm()
        print(f"Distancia = {distancia:.1f} cm +/- 0.3 cm")
        sleep(1)
    except OSError as ex:
        print("Error!", ex)
        sleep(1)