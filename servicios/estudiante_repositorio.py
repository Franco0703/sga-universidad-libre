"""Estudiante de la universidad."""
from database.conexion import obtener_conexion
from modelos.estudiante import Estudiante


class EstudianteRepositorio:
    """Guarda y consulta estudiantes en MySQL (patrón repositorio)."""

    def guardar(self, est):
        sql = (
            "INSERT INTO estudiantes (id, nombre, email, codigo, programa) "
            "VALUES (%s, %s, %s, %s, %s)"
        )
        datos = (
            est.get_id(),
            est.get_nombre(),
            est.get_email(),
            est.get_codigo(),
            est.get_programa(),
        )
        con = obtener_conexion()
        try:
            cur = con.cursor()
            cur.execute(sql, datos)
            con.commit()
            cur.close()
        finally:
            con.close()

    def buscar_por_id(self, id_est):
        sql = (
            "SELECT id, nombre, email, codigo, programa "
            "FROM estudiantes WHERE id = %s"
        )
        con = obtener_conexion()
        try:
            cur = con.cursor()
            cur.execute(sql, (id_est,))
            fila = cur.fetchone()
            cur.close()
        finally:
            con.close()
        return Estudiante(*fila) if fila else None

    def listar_todos(self):
        sql = (
            "SELECT id, nombre, email, codigo, programa "
            "FROM estudiantes ORDER BY nombre"
        )
        con = obtener_conexion()
        try:
            cur = con.cursor()
            cur.execute(sql)
            filas = cur.fetchall()
            cur.close()
        finally:
            con.close()
        return [Estudiante(*f) for f in filas]

    def eliminar(self, id_est):
        con = obtener_conexion()
        try:
            cur = con.cursor()
            cur.execute("DELETE FROM estudiantes WHERE id = %s", (id_est,))
            con.commit()
            cur.close()
        finally:
            con.close()
