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

2.2 Prototipo SSU con almacenamiento local de datos

2.3 Prototipo SSU con envio / almacenamiento en PC de datos

---

## Materiales necesarios (visión en Fase 0)

| Material      | Descripcion | Kit SF | Montaje |
| ------------- | ----------- | ------ | ------- |
| uC PICO       |             | SI     |         |
| Servo 0-180º  |             | SI     |         |
| HCSR04        |             |        |         |
| Cables dupond |             | SI     |         |
| Protoboard    |             | SI     |         |

### Enlaces a Proyectos similares y Librerías útiles

| Nombre                                                                                                                                                    | Estructura / Elementos                   | uPy o C++ | Notas                                                                               |
| --------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------- | --------- | ----------------------------------------------------------------------------------- |
| [Luke-Corwin- Pico Radar](https://github.com/Luke-Corwin/Pico_Radar)                                                                                      | Raspberry Pi Pico + HC-SR04 + Servo SG90 | **uPy**   | Visualización en PC                                                                 |
| [CircuitDigest - Raspberry Pi Pico HC-SR04](https://circuitdigest.com/microcontroller-projects/how-to-interface-ultrasonic-sensor-with-raspberry-pi-pico) |                                          |           |                                                                                     |
|                                                                                                                                                           |                                          |           |                                                                                     |
| [Instructables - Arduino Radar with OLED Display](https://www.instructables.com/Arduino-Radar-Using-Ultrasonic-and-OLED-Display/)                         |                                          | C++       | lógica del radar                                                                    |
| [HC-SR04 Sensor driver in micropython](https://github.com/rsc1975/micropython-hcsr04)                                                                     | Libreria para HC-SR04, bien diseñada     | uPy       | Usa el método nuevo : `machine.time_pulse_us() ` , que es mas exacto                |
|                                                                                                                                                           | Libreria para SH1106                     |           | Muy parecida a la del SSD1306, se puede caso copiar un proyecto con el otro display |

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

### Fase 2 - Prototipo servo + sensor distancia

#### 2.1 Prototipo básico SSU : servo + sensor Ultrasónico

Primer prototipo hecho el día 6 de diciembre 

![](./doc/1erprotoServoHCSR04_sinuC1.jpg)

![](./doc/1erprotoServoHCSR04_sinuC21.jpg)

Probado con este programa

[PG_RadarNoV_1_0.py](PG_RadarNoV_1_0.py)  ==> FUNCIONA OK, salvo algunos errores de tipo '-1' que aparecen de vez en cuando

Todo : en vez de tomar 1 sola medida por ángulo, tomar 3 y hacer una media

---

### Todo:
