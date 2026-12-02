from modelos.estudiante import Estudiante
from modelos.docente import Docente
from modelos.curso import Curso
from modelos.matricula import Matricula
from modelos.calificacion import Calificacion
from servicios.estudiante_repositorio import EstudianteRepositorio
from servicios.docente_repositorio import DocenteRepositorio
from servicios.curso_repositorio import CursoRepositorio
from servicios.matricula_repositorio import MatriculaRepositorio


class Menu:
    """Menú de consola del SGA."""

    def __init__(self):
        self.__repo_est = EstudianteRepositorio()
        self.__repo_doc = DocenteRepositorio()
        self.__repo_cur = CursoRepositorio()
        self.__repo_mat = MatriculaRepositorio()

    # ---------- utilidades ----------
    @staticmethod
    def _pedir(texto):
        return input(texto).strip()

    @staticmethod
    def _pedir_entero(texto):
        return int(input(texto).strip())

    # ---------- estudiantes ----------
    def _menu_estudiantes(self):
        print("\n--- ESTUDIANTES ---")
        print("1. Registrar estudiante")
        print("2. Listar estudiantes")
        print("3. Buscar por identificación")
        print("4. Eliminar estudiante")
        opcion = self._pedir("Opción: ")
        if opcion == "1":
            est = Estudiante(self._pedir("Identificación: "),
                             self._pedir("Nombre: "),
                             self._pedir("Email: "),
                             self._pedir("Código: "),
                             self._pedir("Programa: "))
            self.__repo_est.guardar(est)
            print("Estudiante registrado.")
        elif opcion == "2":
            estudiantes = self.__repo_est.listar_todos()
            if not estudiantes:
                print("No hay estudiantes registrados.")
            for est in estudiantes:
                print(est.mostrar_info())
        elif opcion == "3":
            est = self.__repo_est.buscar_por_id(self._pedir("Identificación: "))
            print(est.mostrar_info() if est else "No encontrado.")
        elif opcion == "4":
            self.__repo_est.eliminar(self._pedir("Identificación: "))
            print("Estudiante eliminado (si existía).")
        else:
            print("Opción no válida.")

    # ---------- cursos ----------
    def _menu_cursos(self):
        print("\n--- CURSOS ---")
        print("1. Registrar docente")
        print("2. Crear curso")
        print("3. Listar cursos")
        opcion = self._pedir("Opción: ")
        if opcion == "1":
            doc = Docente(self._pedir("Identificación: "),
                          self._pedir("Nombre: "),
                          self._pedir("Email: "),
                          self._pedir("Especialidad: "),
                          self._pedir("Título: "))
            self.__repo_doc.guardar(doc)
            print("Docente registrado.")
        elif opcion == "2":
            curso = Curso(self._pedir("Código: "),
                          self._pedir("Nombre: "),
                          self._pedir_entero("Créditos: "),
                          self._pedir_entero("Cupo máximo: "))
            id_doc = self._pedir("Identificación del docente (Enter si no hay): ")
            if id_doc:
                docente = self.__repo_doc.buscar_por_id(id_doc)
                if docente is None:
                    raise ValueError("No existe un docente con esa identificación")
                curso.asignar_docente(docente)
            self.__repo_cur.guardar(curso)
            print("Curso creado.")
        elif opcion == "3":
            cursos = self.__repo_cur.listar_todos()
            if not cursos:
                print("No hay cursos registrados.")
            for curso in cursos:
                print(curso.mostrar_info())
        else:
            print("Opción no válida.")

    # ---------- matrículas ----------
    def _menu_matriculas(self):
        print("\n--- MATRÍCULAS ---")
        print("1. Matricular estudiante en curso")
        print("2. Agregar calificación")
        opcion = self._pedir("Opción: ")
        if opcion == "1":
            est = self.__repo_est.buscar_por_id(self._pedir("ID del estudiante: "))
            curso = self.__repo_cur.buscar_por_codigo(self._pedir("Código del curso: "))
            if est is None or curso is None:
                raise ValueError("Estudiante o curso no encontrado")
            self.__repo_mat.guardar(Matricula(est, curso))
            print("Matrícula registrada.")
        elif opcion == "2":
            est_id = self._pedir("ID del estudiante: ")
            curso_cod = self._pedir("Código del curso: ")
            mat_id = self.__repo_mat.buscar_id(est_id, curso_cod)
            if mat_id is None:
                raise ValueError("Ese estudiante no está matriculado en ese curso")
            actividad = self._pedir("Actividad: ")
            nota = float(self._pedir("Nota (0.0 a 5.0): "))
            Calificacion(actividad, nota)  # valida el rango (lanza ValueError)
            self.__repo_mat.agregar_calificacion(mat_id, actividad, nota)
            print("Calificación guardada.")
        else:
            print("Opción no válida.")

    # ---------- reportes ----------
    def _menu_reportes(self):
        print("\n--- REPORTES ---")
        matriculas = self.__repo_mat.listar_todas()
        if not matriculas:
            print("No hay matrículas.")
        for mat in matriculas:
            print(mat.mostrar_info())

    # ---------- bucle principal ----------
    def ejecutar(self):
        acciones = {
            "1": self._menu_estudiantes,
            "2": self._menu_cursos,
            "3": self._menu_matriculas,
            "4": self._menu_reportes,
        }
        while True:
            print("\n===== SGA - Sistema de Gestión Académica =====")
            print("1. Estudiantes")
            print("2. Cursos")
            print("3. Matrículas")
            print("4. Reportes")
            print("5. Salir")
            opcion = self._pedir("Elige una opción: ")
            if opcion == "5":
                print("Hasta luego.")
                break
            accion = acciones.get(opcion)
            if accion is None:
                print("Opción no válida.")
                continue
            try:
                accion()
            except ValueError as error:
                print("Dato inválido:", error)
            except ConnectionError as error:
                print("Error de base de datos:", error)
            except Exception as error:  # pylint: disable=broad-except
                print("Ocurrió un error:", error)
                