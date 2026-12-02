class Calificacion:
    """Nota de una actividad. Es parte de una Matricula (composición)."""

    def __init__(self, actividad, nota):
        self.__actividad = None
        self.__nota = 0.0
        self.set_actividad(actividad)
        self.set_nota(nota)

    def get_actividad(self):
        return self.__actividad

    def get_nota(self):
        return self.__nota

    def set_actividad(self, valor):
        if not valor or not str(valor).strip():
            raise ValueError("La actividad no puede estar vacía")
        self.__actividad = str(valor).strip()

    def set_nota(self, valor):
        if not isinstance(valor, (int, float)):
            raise ValueError("La nota debe ser un número")
        if not 0.0 <= valor <= 5.0:
            raise ValueError("La nota debe estar entre 0.0 y 5.0")
        self.__nota = float(valor)

    def mostrar_info(self):
        return f"{self.__actividad}: {self.__nota:.1f}"
