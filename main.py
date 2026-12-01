from modelos.curso import Curso
from modelos.docente import Docente

doc = Docente("DOC001", "Dr. Lopez", "lopez@correo.com", "POO", "Magíster")
curso = Curso("IS-101", "Programación I", 3, 30)

print(curso.mostrar_info())   # sin docente todavía

curso.asignar_docente(doc)
print(curso.mostrar_info())   # ahora con docente
print(doc.mostrar_info())     # el docente ya cuenta 1 curso

try:
    Curso("IS-102", "Bases de Datos", -3)
except ValueError as e:
    print("Error esperado:", e)