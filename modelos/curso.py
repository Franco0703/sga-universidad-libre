class Curso:
    """Curso académico. Se asocia con un Docente (puede no tener)."""

    def __init__(self, codigo, nombre, creditos=3, cupo_maximo=30):
        self.__codigo = None
        self.__nombre = None
        self.__creditos = 3
        self.__cupo_maximo = 30
        self.__docente = None  # asociación: puede o no tener docente
        self.set_codigo(codigo)
        self.set_nombre(nombre)
        self.set_creditos(creditos)
        self.set_cupo_maximo(cupo_maximo)

    def get_codigo(self):
        return self.__codigo

    def get_nombre(self):
        return self.__nombre

    def get_creditos(self):
        return self.__creditos

    def get_cupo_maximo(self):
        return self.__cupo_maximo

    def get_docente(self):
        return self.__docente

    def set_codigo(self, valor):
        if not valor or not str(valor).strip():
            raise ValueError("El código del curso no puede estar vacío")
        self.__codigo = str(valor).strip()

    def set_nombre(self, valor):
        if not valor or not str(valor).strip():
            raise ValueError("El nombre del curso no puede estar vacío")
        self.__nombre = str(valor).strip()

    def set_creditos(self, valor):
        if not isinstance(valor, int) or valor <= 0:
            raise ValueError("Los créditos deben ser un entero mayor que 0")
        self.__creditos = valor

    def set_cupo_maximo(self, valor):
        if not isinstance(valor, int) or valor <= 0:
            raise ValueError("El cupo máximo debe ser un entero mayor que 0")
        self.__cupo_maximo = valor

    def asignar_docente(self, docente):
        self.__docente = docente
        docente.agregar_curso(self)

    def mostrar_info(self):
        if self.__docente is None:
            nombre_docente = "Sin docente"
        else:
            nombre_docente = self.__docente.get_nombre()
        return (
            f"CURSO | {self.__codigo} | {self.__nombre} | "
            f"Créditos: {self.__creditos} | Cupo: {self.__cupo_maximo} | "
            f"Docente: {nombre_docente}"
        )
