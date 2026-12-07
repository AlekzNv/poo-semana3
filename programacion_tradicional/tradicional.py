# Pedimos los datos de la mascota por teclado y los devolvemos
def registrar_mascota():
    print("=== Registro de Mascota ===")
    nombre = input("Nombre de la mascota: ")
    especie = input("Especie (ej. Perro, Gato): ")
    edad = int(input("Edad (en años): "))
    return nombre, especie, edad


# Recibe los datos sueltos e imprime la ficha en pantalla
def mostrar_informacion(nombre, especie, edad):
    print("\n--- Datos de la Mascota ---")
    print(f"Nombre:  {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad:    {edad} años")
    print("---------------------------")


# Flujo principal del programa usando variables y funciones
def main():
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)


if __name__ == "__main__":
    main()