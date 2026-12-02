from database.conexion import obtener_conexion
from modelos.matricula import Matricula
from servicios.curso_repositorio import CursoRepositorio
from servicios.estudiante_repositorio import EstudianteRepositorio


class MatriculaRepositorio:
    """Guarda matrículas y sus calificaciones en MySQL."""

    def guardar(self, matricula):
        """Inserta la matrícula y devuelve su id. Si ya existe, devuelve el existente."""
        est_id = matricula.get_estudiante().get_id()
        cur_cod = matricula.get_curso().get_codigo()
        con = obtener_conexion()
        try:
            cur = con.cursor()
            cur.execute(
                "INSERT INTO matriculas (estudiante_id, curso_codigo) VALUES (%s, %s)",
                (est_id, cur_cod),
            )
            matricula_id = cur.lastrowid
            for cal in matricula.get_calificaciones():
                cur.execute(
                    "INSERT INTO calificaciones (matricula_id, actividad, nota) "
                    "VALUES (%s, %s, %s)",
                    (matricula_id, cal.get_actividad(), cal.get_nota()),
                )
            con.commit()
            cur.close()
        finally:
            con.close()
        return matricula_id

    def agregar_calificacion(self, matricula_id, actividad, nota):
        con = obtener_conexion()
        try:
            cur = con.cursor()
            cur.execute(
                "INSERT INTO calificaciones (matricula_id, actividad, nota) "
                "VALUES (%s, %s, %s)",
                (matricula_id, actividad, nota),
            )
            con.commit()
            cur.close()
        finally:
            con.close()

    def listar_todas(self):
        con = obtener_conexion()
        try:
            cur = con.cursor()
            cur.execute("SELECT id, estudiante_id, curso_codigo FROM matriculas")
            filas = cur.fetchall()
            matriculas = []
            for mat_id, est_id, cur_cod in filas:
                estudiante = EstudianteRepositorio().buscar_por_id(est_id)
                curso = CursoRepositorio().buscar_por_codigo(cur_cod)
                matricula = Matricula(estudiante, curso)
                cur.execute(
                    "SELECT actividad, nota FROM calificaciones WHERE matricula_id = %s",
                    (mat_id,),
                )
                for actividad, nota in cur.fetchall():
                    matricula.agregar_calificacion(actividad, float(nota))
                matriculas.append(matricula)
            cur.close()
        finally:
            con.close()
        return matriculas

    def eliminar(self, matricula_id):
        """Al borrar la matrícula, MySQL borra sus calificaciones (ON DELETE CASCADE)."""
        con = obtener_conexion()
        try:
            cur = con.cursor()
            cur.execute("DELETE FROM matriculas WHERE id = %s", (matricula_id,))
            con.commit()
            cur.close()
        finally:
            con.close()

    def listar_con_id(self):
        """Devuelve tuplas (id, nombre del estudiante, nombre del curso)."""
        sql = (
            "SELECT m.id, e.nombre, c.nombre FROM matriculas m "
            "JOIN estudiantes e ON e.id = m.estudiante_id "
            "JOIN cursos c ON c.codigo = m.curso_codigo ORDER BY m.id"
        )
        con = obtener_conexion()
        try:
            cur = con.cursor()
            cur.execute(sql)
            filas = cur.fetchall()
            cur.close()
        finally:
            con.close()
        return filas

    def buscar_id(self, estudiante_id, curso_codigo):
        """Devuelve el id de la matrícula de un estudiante en un curso, o None."""
        sql = (
            "SELECT id FROM matriculas "
            "WHERE estudiante_id = %s AND curso_codigo = %s"
        )
        con = obtener_conexion()
        try:
            cur = con.cursor()
            cur.execute(sql, (estudiante_id, curso_codigo))
            fila = cur.fetchone()
            cur.close()
        finally:
            con.close()
        return fila[0] if fila else None
