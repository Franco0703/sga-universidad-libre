from modelos.estudiante import Estudiante
from modelos.curso import Curso
from servicios.gestor_estudiantes import GestorEstudiantes
from servicios.gestor_cursos import GestorCursos

ge = GestorEstudiantes()
gc = GestorCursos()

ana = Estudiante("EST001", "Ana Ruiz", "ana@correo.com", "ING-SIS-01")
luis = Estudiante("EST002", "Luis Perez", "luis@correo.com", "ING-SIS-02")
ge.registrar(ana)
ge.registrar(luis)

curso = Curso("IS-101", "Programación I", 3, 1)  # cupo de solo 1
gc.crear_curso(curso)

mat = gc.matricular(ana, curso)
print(mat.mostrar_info())

try:
    gc.matricular(ana, curso)
except ValueError as e:
    print("Error esperado:", e)

try:
    gc.matricular(luis, curso)
except ValueError as e:
    print("Error esperado:", e)

print("Estudiantes registrados:", len(ge.listar()))