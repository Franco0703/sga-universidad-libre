from modelos.calificacion import Calificacion


class Matricula:
    """Une un Estudiante con un Curso. Compone sus Calificaciones."""

    def __init__(self, estudiante, curso):
        if estudiante is None or curso is None:
            raise ValueError("La matrícula necesita un estudiante y un curso")
        self.__estudiante = estudiante
        self.__curso = curso
        self.__calificaciones = []  # composición: nacen y mueren con la matrícula

    def get_estudiante(self):
        return self.__estudiante

    def get_curso(self):
        return self.__curso

    def get_calificaciones(self):
        return list(self.__calificaciones)  # copia, protege la lista original

    def agregar_calificacion(self, actividad, nota):
        # La Matricula CREA la Calificacion: eso es composición
        self.__calificaciones.append(Calificacion(actividad, nota))

    def promedio(self):
        if not self.__calificaciones:
            return 0.0
        total = sum(c.get_nota() for c in self.__calificaciones)
        return total / len(self.__calificaciones)

    def mostrar_info(self):
        detalle = ", ".join(c.mostrar_info() for c in self.__calificaciones)
        if not detalle:
            detalle = "Sin calificaciones"
        return (
            f"MATRICULA | {self.__estudiante.get_nombre()} en "
            f"{self.__curso.get_nombre()} | Promedio: {self.promedio():.1f} | "
            f"{detalle}"
        )
