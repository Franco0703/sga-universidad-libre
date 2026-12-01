from modelos.calificacion import Calificacion

c = Calificacion("Parcial", 4.5)
print(c.mostrar_info())

try:
    Calificacion("Parcial", 6.0)
except ValueError as e:
    print("Error esperado:", e)