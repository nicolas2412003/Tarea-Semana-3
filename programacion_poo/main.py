# Importamos la clase Mascota desde el archivo mascota.py
from mascota import Mascota

# Creación de dos objetos diferentes
mascota1 = Mascota("Max", "Perro", 3)
mascota2 = Mascota("Luna", "Gato", 2)

# Uso de los métodos de cada objeto
print("--- Mascota 1 ---")
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

print("\n--- Mascota 2 ---")
mascota2.mostrar_informacion()
mascota2.hacer_sonido()
