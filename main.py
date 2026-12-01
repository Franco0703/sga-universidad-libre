from modelos.estudiante import Estudiante

est = Estudiante("EST001", "Ana Ruiz", "ana@correo.com", "ING-SIS-01", "Ingeniería de Sistemas")
print(est.mostrar_info())
print("Nombre:", est.get_nombre())

try:
    Estudiante("EST002", "", "x@correo.com", "C2")
except ValueError as e:
    print("Error esperado:", e)