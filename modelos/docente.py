"""Clase Docente, hija de Persona."""
from modelos.persona import Persona


class Docente(Persona):
    def __init__(self, identificacion, nombre, email, especialidad, titulo=""):
        super().__init__(identificacion, nombre, email)
        self.__especialidad = None
        self.__titulo = ""
        self.__cursos = []  # un docente dicta muchos cursos
        self.set_especialidad(especialidad)
        self.set_titulo(titulo)

    def get_especialidad(self):
        return self.__especialidad

    def get_titulo(self):
        return self.__titulo

    def get_cursos(self):
        return list(self.__cursos)  # devuelve una copia

    def set_especialidad(self, valor):
        if not valor or not str(valor).strip():
            raise ValueError("La especialidad no puede estar vacía")
        self.__especialidad = str(valor).strip()

    def set_titulo(self, valor):
        self.__titulo = (valor or "").strip()

    def agregar_curso(self, curso):
        if curso not in self.__cursos:
            self.__cursos.append(curso)

    def mostrar_info(self):
        return (
            f"DOCENTE | ID: {self.get_id()} | {self.get_nombre()} | "
            f"Especialidad: {self.__especialidad} | Título: {self.__titulo} | "
            f"Cursos que dicta: {len(self.__cursos)}"
        )
