from mascota import Mascota


def main():
    print("=== Sistema de Mascotas (POO) ===")

    # Creamos dos mascotas como objetos independientes
    mascota_1 = Mascota("Max", "Perro", 3)
    mascota_2 = Mascota("Luna", "Gato", 2)

    # Probamos los métodos con la primera mascota
    mascota_1.mostrar_informacion()
    mascota_1.hacer_sonido()

    # Probamos los métodos con la segunda mascota
    mascota_2.mostrar_informacion()
    mascota_2.hacer_sonido()


if __name__ == "__main__":
    main()