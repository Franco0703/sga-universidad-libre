from modelos.matricula import Matricula


class GestorCursos:
    """Administra cursos y matrículas (agregación)."""

    def __init__(self):
        self.__cursos = []
        self.__matriculas = []

    def crear_curso(self, curso):
        if self.buscar_curso(curso.get_codigo()) is not None:
            raise ValueError("Ya existe un curso con ese código")
        self.__cursos.append(curso)

    def buscar_curso(self, codigo):
        for curso in self.__cursos:
            if curso.get_codigo() == codigo:
                return curso
        return None

    def matriculas_de_curso(self, curso):
        return [m for m in self.__matriculas if m.get_curso() is curso]

    def matricular(self, estudiante, curso):
        if curso not in self.__cursos:
            raise ValueError("El curso no está registrado")
        for matricula in self.matriculas_de_curso(curso):
            if matricula.get_estudiante() is estudiante:
                raise ValueError("El estudiante ya está matriculado en este curso")
        if len(self.matriculas_de_curso(curso)) >= curso.get_cupo_maximo():
            raise ValueError("El curso no tiene cupos disponibles")
        matricula = Matricula(estudiante, curso)
        self.__matriculas.append(matricula)
        return matricula

    def listar_cursos(self):
        return list(self.__cursos)

    def listar_matriculas(self):
        return list(self.__matriculas)
