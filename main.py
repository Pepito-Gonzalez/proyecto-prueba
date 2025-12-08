from logic.operaciones import suma, resta
from data.in_out import leer_datos, guardar_datos
from config import config

config(datos={"hola": "chau"})

a: float = 10.0
b: float = 20.0

print(suma(a=a, b=b))
print(resta(a=a, b=b))

leer_datos(archivo="datos.txt")

guardar_datos(archivo="datos_procesados.txt")
