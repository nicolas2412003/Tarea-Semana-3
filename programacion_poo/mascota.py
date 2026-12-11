# Definición de la clase Mascota
class Mascota:
    # Constructor con los atributos nombre, especie y edad
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Método 1: mostrar los datos del objeto
    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre} | Especie: {self.especie} | Edad: {self.edad} años")

    # Método 2: simular el sonido según la especie
    def hacer_sonido(self):
        if self.especie.lower() == "perro":
            print(f"{self.nombre} dice: ¡Guau, guau!")
        elif self.especie.lower() == "gato":
            print(f"{self.nombre} dice: ¡Miau!")
        else:
            print(f"{self.nombre} hace un sonido.")
