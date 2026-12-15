# 2627PG- Proyecto General: Radar en uPython - <u>en evolución</u>

Indice evolutivo del las clases del taller + libros y webs de referencia:

[GitHub - Jcspoza/26_27Prog_RobotCMMBML_Index: Indice - Taller Programacion y Robotica 2026 - 2027 en CMM Benito Martin Lozano · GitHub](https://github.com/Jcspoza/26_27Prog_RobotCMMBML_Index)

## Resumen de fases del proyecto (v0.1)

Fase 0- Investigación y configuración

0.1 Investigación de proyectos similares

   Proyecto General: Radar en uPyhton 1ra aproximación

0.2 Configuración del proyecto en fases

1. Fase 1 - Manejo básico de elementos HW

1.1 Manejo de servos con POO

1.2 Manejo de Sensores de distancia

1.3 Manejo de display b/n grafico SH1106 ( puede posponerse)

Fase 2 - Prototipo servo + sensor distancia

2.1 Prototipo básico SSU : servo + sensor Ultrasónico

2.3 Prototipo V2 SSU : servo + sensor Ultrasónico --> Evitar errores time-out -> '-1'

Fase 3 - Prototipo servo + sensor distancia + Envio datos por USB 

3.1 Estudio proyectos con envio de datos por USB y visualizacion en PC

3.2 Prototipo servo + sensor distancia + Envio datos por USB / Usar un programa de visualizacion 'prestado"'

---

## Materiales necesarios (visión en Fase 0)

| Material                                                                                                  | Descripcion                                                                                     | Kit SF | Montaje                                                                                                                                                                                                                                            |
| --------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | ------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| uC PICO                                                                                                   |                                                                                                 | SI     |                                                                                                                                                                                                                                                    |
| [Servo 0-180º](https://docs.sunfounder.com/projects/pico-2w-kit/en/latest/component/component_servo.html) | Mecanismo tipo motor, en el que podemos controlar su giro entre 0º y 180º                       | SI     | Señal de control PWM en GPIO15 (con lógica 3.3volt), alimentación a **5volt**                                                                                                                                                                      |
| [HCSR04](https://docs.sunfounder.com/projects/pico-2w-kit/en/latest/component/component_ultrasonic.html)  | Mide distancias por ultrasonidos. Rango 2cm a 400 cm. si es moderno alimentación a 3,3v posible | SI     | SUS#1 : Triger en GPIO12 + Echo en GPIO 13 / alimentación 3,3volt // SUS#2 : Triger en GPIO13 + Echo en GPIO 12 / alimentación**5.0volt**// Triger con lógica 3.3 volt // Compatible con display SH1106 que usa los GPIOS:4, 5, 16, 17, 18, 19, 20 |
| Cables dupond                                                                                             |                                                                                                 | SI     |                                                                                                                                                                                                                                                    |
| Protoboard                                                                                                |                                                                                                 | SI     |                                                                                                                                                                                                                                                    |

### Enlaces a Proyectos similares y Librerías útiles

| Nombre                                                                                                                            | Estructura / Elementos                   | uPy o C++ | Notas                                                                               |
| --------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------- | --------- | ----------------------------------------------------------------------------------- |
| [Luke-Corwin- Pico Radar](https://github.com/Luke-Corwin/Pico_Radar)                                                              | Raspberry Pi Pico + HC-SR04 + Servo SG90 | **uPy**   | Visualización en PC con Pygame                                                      |
| [code scrip Radar](https://youtu.be/6bLh4tXjEls?si=MsHkJ2ZltuFR6OXB)                                                              | Raspberry Pi Pico + HC-SR04 + Servo SG90 | uPy       | No tiene visualización, usa funciones asincronas ==> para futuras mejoras??         |
| [Instructables - Arduino Radar with OLED Display](https://www.instructables.com/Arduino-Radar-Using-Ultrasonic-and-OLED-Display/) |                                          | C++       | lógica del radar                                                                    |
| [HC-SR04 Sensor driver in micropython](https://github.com/rsc1975/micropython-hcsr04)                                             | Libreria para HC-SR04, bien diseñada     | uPy       | Usa el método nuevo : `machine.time_pulse_us() ` , que es mas exacto                |
| [hcsr04 filtra medias](https://newbiely.com/tutorials/raspberry-pico/raspberry-pi-pico-ultrasonic-sensor)                         |                                          |           | Flitra medias                                                                       |
|                                                                                                                                   | Libreria para SH1106                     |           | Muy parecida a la del SSD1306, se puede caso copiar un proyecto con el otro display |

### Programas importantes para el proyecto

| Programa-Libreria                    | Objetivo                                 | version                                      | Notas HW |
| ------------------------------------ | ---------------------------------------- | -------------------------------------------- | -------- |
| [LibServo180v3.py](LibServo180v3.py) | Encapsular servo                         | v3 : mejoras en posicionar angulo y __Rep___ |          |
| [hcsr04m.py](hcsr04m.py)             | Encapsular HCSR04 usando` time_pulse_us` |                                              |          |
|                                      |                                          |                                              |          |

---

| Programa                                 | Montaje | Objetivo                                                                                                      | Notas HW                                   | Librerías          |
| ---------------------------------------- | ------- | ------------------------------------------------------------------------------------------------------------- | ------------------------------------------ | ------------------ |
| [PG_RadarNoV_1_0.py](PG_RadarNoV_1_0.py) | SSU#3   | 1er prototipo servo + hcsr04 SIN visualizacion // mueve de grado en grado de 0º a 180º y muestra la distancia | Errores esporádicos '-1' del sensor hcsr04 | LibServo180v3.py + |
|                                          |         |                                                                                                               |                                            |                    |
|                                          |         |                                                                                                               |                                            |                    |

---

## Descripcion inicial del proyecto

Se quiere construir un radar con un sensor de distancia montado sobre un servo de 0-180º, y representar los objetos detectados en una pantalla, con una plantilla de semicírculo, de forma que la distancia se represente como un punto en un radio y el ángulo, como el ángulo del radio.

<u>uConbtrolador</u> : familia raspberry PICO programado en micropython (uPyhon)

<u>Servo</u>: se usara el típico SG90

<u>Sensor:</u> Típicamente se usara un sensor ultrasónico HCSR04 / se probara un sensor ToF

<u>Pantalla:</u> hay 2 posibilidades, no excluyentes, 

- pantalla display tipo b/n SH1106, o un equivalente en color como el ILI9341

- representar el radar en un PC con python y una libreria GUI como pygame y Tkinter

<u>Comunicacion</u> si se considera la opcion de representar el radar en el PC

- cable USB en una primera fase

- Wifi

- bluetooth ( posibilidad remota) 

## Fase 0- Investigación y configuración

### 0.1 Investigación de proyectos similares

Nunca hay que inventar la rueda en robotica, otra cosa es que se reproduzca para aprender. -siempre hay que empezar buscando proyectos iguales o similares.  Una serie de búsquedas por internet, y finalmente con ayuda de la IA da este resultado

[Radar_Ultrasónico_Fuentes.md](Radar_Ultrasónico_Fuentes.md)

Es decir :

* Fue un proyecto muy popular hecho en Arduino ( C++), pero hay pocas versiones en uPython
* Lógicamente se recomienda ir aprendiendo el funcionamiento de los elementos uno a uno y luego ir uniéndolos
* Para mantener la modularidad recomienda usar POO con todo : servo, sensor ultrasonico, radar, etc.
* Puede ser muy interesante y didáctico volcar a informacion de (ángulo, distancia) a un PC y representar el radar con un GUI como Pygame y Tkinter
* Si se usa un PC para representar, lo ideal es enviar la informacion por Wifi
* Podría ser un reto enviar la informacion por Bluetooth : las librerías Bluetooth son relativamente nievas en la Pico W y Pico 2W

### 0.2 Organización de proyecto en Fases (ver 0.1)

Ver indice de este documento

### Fase 1 - Manejo básico de elementos HW

#### 1.1 Manejo de servos con POO

Ver clase 

[GitHub - Jcspoza/2627CL03Servos: CMM BML-PyR - R Servos · GitHub](https://github.com/Jcspoza/2627CL03Servos)

La **libreria  de control de servos POO**, es la de version 3 es la que se usara para controlar el servo

[LibServo180v3.py](LibServo180v3.py)

**Montaje HW**

Servo <u>se alimenta a +5 volt</u>

Control PWM de servo en **GPIO15**

**Programa de test HW servo** POO con libreria en versión 3

[R2627_servoclassv3_demo_v1.py](R2627_servoclassv3_demo_v1.py)

#### 1.2 Manejo de Sensores de distancia - HCSR04

Ver clase [GitHub - Jcspoza/2627CL4_Sensores_Distancia: 2627 Robotica: Sensores para medir Distancia · GitHub](https://github.com/Jcspoza/2627CL4_Sensores_Distancia)

En la clase se usa la **libreria de control de sensor HCSR04 en la versión 'n'**, pero luego se evolucionara esta versión

[2627PG_Radar_uPython](2627PG_Radar_uPython)

**Montaje HW SUS#1**

El sensor se alimenta a 3.3 volt

Trigger -> GPIO12

Echo -> GPIO13

**Programa test de HW**

[Rbhwt_HCSR04_3_0.py](Rbhwt_HCSR04_3_0.py)

### Fase 2 - Prototipo servo + sensor distancia

#### 2.1 1er Prototipo básico SSU : servo + sensor Ultrasónico

Primer prototipo hecho el día 6 de diciembre 

![](./doc/1erprotoServoHCSR04_sinuC1.jpg)

![](./doc/1erprotoServoHCSR04_sinuC21.jpg)

Probado con este programa

[PG_RadarNoV_1_0.py](PG_RadarNoV_1_0.py)  ==> FUNCIONA OK, salvo algunos errores de tipo '-1' que aparecen de vez en cuando

Todo : en vez de tomar 1 sola medida por ángulo, tomar 3 y hacer una media

#### 2.2 Prototipo V2 SSU : servo + sensor Ultrasónico --> Evitar errores time-out -> '-1'

Despues de múltiples pruebas para **evitar los errores '-1'** : time-out cuando echo esta en nivel 1, pero **no baja a '0'**  (indicando eco recibido), se tienen las siguientes conclusiones:

1. Cambiar a **alimentación de 5 volt** el sensor HCSR04
   
   Esto implica usar un divisor de tensión para adaptar a al lógica de 3.3 volt. Ver
   
   Yo he usado un trimer (potenciómetro) de 25k para hacer el divisor de tensión, que quedaría como 16k / 8k
   
   **Montaje SUS#2**: Por razones físicas de como estan dispuestos los pines, **he tenido que intercambiar la conexión de Triger y Echo** a 
   
   **Trig --> GPIO13**
   
   **Echo --> GPIO12**
   
   +5 volt 

2. **Si antes de la medida el pin ECHO esta en '1' --> resetearlo** => ver cambio en LibHCSR04v3
   
   Esto no evita el error '-1', pero si se da en medidas consecutivas, evita que la segunda media esta mal también

3. **Tomar 3 o mas medidas para evitar inestabilidades + tomar la mediana de esta medidas**
   
   La **mediana es mejor que la media**, porque estamos hablando de medidas al mismo ángulo, luego no deberían estar muy alejadas. Si se da el caso de una medida muy fuera de la 'nube' de las otras, se descarta

4. Usar mediciones en milímetros para evitar operaciones en coma flotante: evitar retrasos en las medidas

##### Programa de test que recorre un semicírculo de 0 a 180 y vuelve de 180 a 0

[PG_RadarNoV_3_0.py](PG_RadarNoV_3_0.py) **ver funciones de 'suavizado' de ruido en las medidas**

Basadas en proyecto

[4810/code_before_25.10/pico2W/radar.py at 0d6331edae64b4e3c147da7485dc3725507b6c7a · Jingqim/4810 · GitHub](https://github.com/Jingqim/4810/blob/0d6331edae64b4e3c147da7485dc3725507b6c7a/code_before_25.10/pico2W/radar.py)

Que tiene funciones para suavizar ruido y conseguir **medidas estables**

Uso mi libreria 

[LibHCSR04v3.py](LibHCSR04v3.py)

---

### Fase 3 - Prototipo servo + sensor distancia + Envio datos por USB

#### 3.1 Estudio proyectos con envio de datos por USB y visualización en PC

Estudiar 

[Luke-Corwin- Pico Radar](https://github.com/Luke-Corwin/Pico_Radar)

y

[GitHub - deaconsham/arduino-servo-radar: radar project · GitHub](https://github.com/deaconsham/arduino-servo-radar)

Ambos usan pygame para dibujar el radar y pyserial para tomar los datos desde el uControlador

Los dos proyectos usan la misma estructura de envio de informacion por USB : angulo, distancia que en nuestro codio en uPtyhon seria

```
print(f"{angulo},{edistancia}")
```

Cambio el programa en V3 a V4 modificando solo la linea de envio visualización de datos, y lo cargo como main.py en la PICO

[RPG_RadarMain_4_0.py](RPG_RadarMain_4_0.py)

si doy un CTRL + D en Thony , reseteo la Pico y comenzara a ejecutar el programa 'main.py' y veré en la consola de Thony algo como esto

```
MPY: soft reboot
Project: Radar servo y HCSR04 ida + vuelta Continua + Emite datos por USB / Conecta con visulizacion en PC - Version: 4.0
Extra HW & connect.: HCSR04 Trig GPIO13, Echo GPIO12 // 5v + Servo +5vol pwm en GPIO15
Key library : hcsr04n adaptada de github.com/rsc1975/micropython-hcsr04 v2
Fichero del script : PG_RadarMain_4_0.py
Valid for Microcontroler: Pico _,W,2,2W
=====================================================================
0,853
1,460
2,464
3,570
4,570
5,570
6,570
7,570
8,570
9,570
10,570
11,570
12,570
13,575
```

Para estar seguro de que el puerto serie "emite" esta informacion, podemso probar con un programa de lectura de puertos serie como PuTTy, y configurarlo 

![](./doc/ConfigPutty_pico.png)

Si ejecutamos la sesion serie veremos

![](./doc/SalidaPutty_radar4.png)

#### 3.2 Prototipo servo + sensor distancia + Envio datos por USB / Usar un programa de visualización 'prestado"'

Ahora con el programa 

[RPG_RadarMain_4_0.py](RPG_RadarMain_4_0.py)

cargado como main en la PICO, pasamos Thonny a Python y nos aseguramso de tener las librerias 

```
import pygame
import serial
```

disponibles para importacion ( ver pip)

Luego con pequeños retoques en los programas de visualización, probamos la parte del PC tomando prestado de los proyectos arriba indicados

[PcPGradar_pygame_v1MAL.py](PcPGradar_pygame_v1MAL.py)

[PcPGradar_pygame_v2.py](PcPGradar_pygame_v2.py)



en el primer caso no funciona y en el segundo si , pero con algunos matices

---

### Todo:

Prototipo SSU con almacenamiento local de datos
