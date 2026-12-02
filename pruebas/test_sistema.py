import pytest

from modelos.persona import Persona
from modelos.estudiante import Estudiante
from modelos.docente import Docente
from modelos.curso import Curso
from modelos.calificacion import Calificacion
from modelos.matricula import Matricula
from servicios.gestor_estudiantes import GestorEstudiantes
from servicios.gestor_cursos import GestorCursos


def crear_estudiante():
    return Estudiante("EST001", "Ana Ruiz", "ana@correo.com", "ING-SIS-01")


def test_estudiante_valido():
    est = crear_estudiante()
    assert est.get_nombre() == "Ana Ruiz"


def test_nombre_vacio_lanza_error():
    with pytest.raises(ValueError):
        Estudiante("EST002", "", "x@correo.com", "C2")


def test_persona_es_abstracta():
    with pytest.raises(TypeError):
        Persona(
            "1", "Ana", "ana@correo.com"
        )  # pylint: disable=abstract-class-instantiated


def test_calificacion_invalida():
    with pytest.raises(ValueError):
        Calificacion("Parcial", 6.0)


def test_promedio_correcto():
    mat = Matricula(crear_estudiante(), Curso("IS-101", "Programación I"))
    mat.agregar_calificacion("Parcial", 4.0)
    mat.agregar_calificacion("Final", 5.0)
    assert mat.promedio() == 4.5


def test_mostrar_info_polimorfismo():
    doc = Docente("DOC001", "Dr. Lopez", "lopez@correo.com", "POO")
    assert crear_estudiante().mostrar_info() != doc.mostrar_info()


def test_asignar_docente_asociacion():
    doc = Docente("DOC001", "Dr. Lopez", "lopez@correo.com", "POO")
    curso = Curso("IS-101", "Programación I")
    curso.asignar_docente(doc)
    assert curso.get_docente() is doc
    assert len(doc.get_cursos()) == 1


def test_gestor_rechaza_estudiante_duplicado():
    gestor = GestorEstudiantes()
    gestor.registrar(crear_estudiante())
    with pytest.raises(ValueError):
        gestor.registrar(crear_estudiante())


def test_cupo_lleno():
    gestor = GestorCursos()
    curso = Curso("IS-101", "Programación I", 3, 1)
    gestor.crear_curso(curso)
    gestor.matricular(crear_estudiante(), curso)
    otro = Estudiante("EST002", "Luis Perez", "luis@correo.com", "C2")
    with pytest.raises(ValueError):
        gestor.matricular(otro, curso)
