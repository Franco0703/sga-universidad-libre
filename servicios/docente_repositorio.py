"""Repositorio de docentes en MySQL."""

from database.conexion import obtener_conexion
from modelos.docente import Docente


class DocenteRepositorio:
    """Guarda y consulta docentes en MySQL."""

    def guardar(self, doc):
        """Inserta un docente."""
        sql = (
            "INSERT INTO docentes (id, nombre, email, especialidad, titulo) "
            "VALUES (%s, %s, %s, %s, %s)"
        )
        datos = (
            doc.get_id(),
            doc.get_nombre(),
            doc.get_email(),
            doc.get_especialidad(),
            doc.get_titulo(),
        )
        con = obtener_conexion()
        try:
            cur = con.cursor()
            cur.execute(sql, datos)
            con.commit()
            cur.close()
        finally:
            con.close()

    def buscar_por_id(self, id_doc):
        """Devuelve el docente con ese id, o None."""
        sql = (
            "SELECT id, nombre, email, especialidad, titulo "
            "FROM docentes WHERE id = %s"
        )
        con = obtener_conexion()
        try:
            cur = con.cursor()
            cur.execute(sql, (id_doc,))
            fila = cur.fetchone()
            cur.close()
        finally:
            con.close()
        return Docente(*fila) if fila else None

    def listar_todos(self):
        """Devuelve todos los docentes ordenados por nombre."""
        sql = (
            "SELECT id, nombre, email, especialidad, titulo "
            "FROM docentes ORDER BY nombre"
        )
        con = obtener_conexion()
        try:
            cur = con.cursor()
            cur.execute(sql)
            filas = cur.fetchall()
            cur.close()
        finally:
            con.close()
        return [Docente(*f) for f in filas]

    def eliminar(self, id_doc):
        """Elimina un docente por id."""
        con = obtener_conexion()
        try:
            cur = con.cursor()
            cur.execute("DELETE FROM docentes WHERE id = %s", (id_doc,))
            con.commit()
            cur.close()
        finally:
            con.close()