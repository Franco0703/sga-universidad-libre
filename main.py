from modelos.estudiante import Estudiante
from modelos.curso import Curso
from modelos.matricula import Matricula

est = Estudiante("EST001", "Ana Ruiz", "ana@correo.com", "ING-SIS-01")
curso = Curso("IS-101", "Programación I")

mat = Matricula(est, curso)
mat.agregar_calificacion("Parcial", 4.0)
mat.agregar_calificacion("Final", 5.0)

print(mat.mostrar_info())
print("Promedio:", mat.promedio())

try:
    mat.agregar_calificacion("Taller", 7.0)
except ValueError as e:
    print("Error esperado:", e)