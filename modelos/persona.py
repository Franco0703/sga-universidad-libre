from abc import ABC, abstractmethod


class Persona(ABC):
    """Clase base abstracta: representa a cualquier miembro universitario."""

    def __init__(self, identificacion, nombre, email):
        self.__identificacion = None
        self.__nombre = None
        self.__email = None
        self.set_identificacion(identificacion)
        self.set_nombre(nombre)
        self.set_email(email)

    # --- Getters ---
    def get_id(self):
        return self.__identificacion

    def get_nombre(self):
        return self.__nombre

    def get_email(self):
        return self.__email

    # --- Setters con validación ---
    def set_identificacion(self, valor):
        if not valor or not str(valor).strip():
            raise ValueError("La identificación no puede estar vacía")
        self.__identificacion = str(valor).strip()

    def set_nombre(self, valor):
        if not valor or not str(valor).strip():
            raise ValueError("El nombre no puede estar vacío")
        self.__nombre = str(valor).strip()

    def set_email(self, valor):
        if not valor or "@" not in valor:
            raise ValueError("El email no es válido")
        self.__email = valor.strip()

    @abstractmethod
    def mostrar_info(self):
        """Cada subclase decide cómo mostrar su información."""
