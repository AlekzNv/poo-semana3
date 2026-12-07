# Comparación entre Programación Tradicional y Programación Orientada a Objetos en Python

**Estudiante:** Duffer Alejandro Ojeda Utreras

## Descripción de los programas desarrollados

Este repositorio contiene dos soluciones en Python para un sistema básico de gestión de mascotas (registro y visualización de nombre, especie y edad), desarrolladas bajo dos paradigmas distintos:

1. **Programación Tradicional (`programacion_tradicional/tradicional.py`):**
   Resuelve el problema de forma secuencial mediante variables independientes y funciones (`registrar_mascota`, `mostrar_informacion` y `main`). Los datos se solicitan por teclado y se transfieren como argumentos entre funciones sin emplear clases ni objetos.

2. **Programación Orientada a Objetos (`programacion_poo/`):**
   Modela la entidad mediante abstracción en dos módulos separados:
   - `mascota.py`: Define la clase `Mascota` con los atributos `nombre`, `especie` y `edad`, además de los métodos `mostrar_informacion()` y `hacer_sonido()`.
   - `main.py`: Importa la clase `Mascota`, instancia dos objetos (`mascota_1` y `mascota_2`) y ejecuta sus respectivos métodos.

## Estructura del repositorio

```text
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md