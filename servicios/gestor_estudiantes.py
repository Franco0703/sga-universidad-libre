"""Repositorio de cursos en MySQL."""
class GestorEstudiantes:
    """Administra una lista de estudiantes (agregación)."""

    def __init__(self):
        self.__estudiantes = []  # agrega objetos Estudiante que ya existen

    def registrar(self, estudiante):
        if self.buscar(estudiante.get_id()) is not None:
            raise ValueError("Ya existe un estudiante con esa identificación")
        self.__estudiantes.append(estudiante)

    def buscar(self, identificacion):
        for estudiante in self.__estudiantes:
            if estudiante.get_id() == identificacion:
                return estudiante
        return None

    def eliminar(self, identificacion):
        estudiante = self.buscar(identificacion)
        if estudiante is None:
            raise ValueError("No existe un estudiante con esa identificación")
        self.__estudiantes.remove(estudiante)

    def listar(self):
        return list(self.__estudiantes)  # copia, protege la lista original
