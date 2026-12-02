from modelos.estudiante import Estudiante
from servicios.estudiante_repositorio import EstudianteRepositorio

repo = EstudianteRepositorio()

ana = Estudiante("EST001", "Ana Ruiz", "ana@correo.com", "ING-SIS-01", "Ingeniería de Sistemas")
repo.guardar(ana)

encontrada = repo.buscar_por_id("EST001")
print(encontrada.mostrar_info())

print("Total en BD:", len(repo.listar_todos()))

repo.eliminar("EST001")
print("Después de eliminar:", len(repo.listar_todos()))