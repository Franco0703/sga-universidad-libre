from modelos.estudiante import Estudiante
from modelos.docente import Docente
from modelos.curso import Curso
from modelos.matricula import Matricula
from servicios.estudiante_repositorio import EstudianteRepositorio
from servicios.docente_repositorio import DocenteRepositorio
from servicios.curso_repositorio import CursoRepositorio
from servicios.matricula_repositorio import MatriculaRepositorio

repo_est = EstudianteRepositorio()
repo_doc = DocenteRepositorio()
repo_cur = CursoRepositorio()
repo_mat = MatriculaRepositorio()

ana = Estudiante("EST001", "Ana Ruiz", "ana@correo.com", "ING-SIS-01", "Sistemas")
lopez = Docente("DOC001", "Dr. Lopez", "lopez@correo.com", "POO", "Magíster")
curso = Curso("IS-101", "Programación I", 3, 30)
curso.asignar_docente(lopez)

repo_est.guardar(ana)
repo_doc.guardar(lopez)
repo_cur.guardar(curso)

mat = Matricula(ana, curso)
mat.agregar_calificacion("Parcial", 4.0)
mat.agregar_calificacion("Final", 5.0)
mat_id = repo_mat.guardar(mat)

for m in repo_mat.listar_todas():
    print(m.mostrar_info())
print(repo_cur.buscar_por_codigo("IS-101").mostrar_info())

# Limpieza (en orden, por las llaves foráneas)
repo_mat.eliminar(mat_id)
repo_cur.eliminar("IS-101")
repo_doc.eliminar("DOC001")
repo_est.eliminar("EST001")
print("Limpieza lista")