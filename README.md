# 2627PG- Proyecto General: Radar en uPython - <u>en evolución</u>

Indice evolutivo del las clases del taller + libros y webs de referencia:

[GitHub - Jcspoza/26_27Prog_RobotCMMBML_Index: Indice - Taller Programacion y Robotica 2026 - 2027 en CMM Benito Martin Lozano · GitHub](https://github.com/Jcspoza/26_27Prog_RobotCMMBML_Index)

## Resumen de fases del proyecto (v0.1)

### Fase 0- Investigación y configuración

### 0.1 Investigación de proyectos similares

Proyecto General: Radar en uPyhton 1ra aproximación

### 0.2 Configuración del proyecto en fases

### 1. Fase 1 - Manejo básico de elementos HW

#### 1.1 Manejo de servos con POO

#### 1.2 Manejo de Sensores de distancia

#### 1.3 Manejo de display b/n grafico SH1106 ( puede posponerse)

### Fase 2 - Prototipo servo + sensor distancia

#### 2.1 Prototipo básico SSU : servo + sensor Ultrasónico

#### 2.2 Prototipo SSU con almacenamiento local de datos

#### 2.3 Prototipo SSU con envio / almacenamiento en PC de datos

---

## Materiales necesarios (visión en Fase 0)

| Material      | Descripcion | Kit SF | Montaje |
| ------------- | ----------- | ------ | ------- |
| uC PICO       |             | SI     |         |
| Servo 0-180º  |             | SI     |         |
| Cables dupond |             | SI     |         |
| Protoboard    |             | SI     |         |

### Enlaces a tutoriales e información

| Tutorial                                                                                                       | Nivel  | Notas |
| -------------------------------------------------------------------------------------------------------------- | ------ | ----- |
| [Tutorial SF servo](https://docs.sunfounder.com/projects/pico-2w-kit/en/latest/component/component_servo.html) | Básico |       |
|                                                                                                                |        |       |
|                                                                                                                |        |       |

### Programas importantes para el proyecto

| Programa | Montaje | Objetivo | Notas HW |
| -------- | ------- | -------- | -------- |
|          |         |          |          |
|          |         |          |          |
|          |         |          |          |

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

Veer indice de este documento

---

### Todo:
