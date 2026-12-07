# Clase que modela una mascota con sus datos y acciones básicas
class Mascota:
    # Guardamos los datos iniciales al crear cada mascota
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Imprime los datos guardados de esta mascota
    def mostrar_informacion(self):
        print("\n--- Datos de la Mascota ---")
        print(f"Nombre:  {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad:    {self.edad} años")

    # Muestra el sonido que hace según la especie
    def hacer_sonido(self):
        especie = self.especie.lower()
        if especie == "perro":
            print(f"{self.nombre} dice: ¡Guau, guau!")
        elif especie == "gato":
            print(f"{self.nombre} dice: ¡Miau!")
        elif especie in ("ave", "loro"):
            print(f"{self.nombre} dice: ¡Pío, pío!")
        else:
            print(f"{self.nombre} hace un sonido propio de su especie.")