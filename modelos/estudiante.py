"""Clase Estudiante, hija de Persona."""
from modelos.persona import Persona


class Estudiante(Persona):
    def __init__(self, identificacion, nombre, email, codigo, programa=""):
        super().__init__(identificacion, nombre, email)
        self.__codigo = None
        self.__programa = ""
        self.__promedio = 0.0
        self.set_codigo(codigo)
        self.set_programa(programa)

    def get_codigo(self):
        return self.__codigo

    def get_programa(self):
        return self.__programa

    def get_promedio(self):
        return self.__promedio

    def set_codigo(self, valor):
        if not valor or not str(valor).strip():
            raise ValueError("El código no puede estar vacío")
        self.__codigo = str(valor).strip()

    def set_programa(self, valor):
        self.__programa = (valor or "").strip()

    def set_promedio(self, valor):
        if not 0.0 <= valor <= 5.0:
            raise ValueError("El promedio debe estar entre 0.0 y 5.0")
        self.__promedio = valor

    def mostrar_info(self):
        return (
            f"ESTUDIANTE | ID: {self.get_id()} | {self.get_nombre()} | "
            f"Código: {self.__codigo} | Programa: {self.__programa} | "
            f"Promedio: {self.__promedio:.1f}"
        )
