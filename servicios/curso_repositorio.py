from database.conexion import obtener_conexion
from modelos.curso import Curso
from servicios.docente_repositorio import DocenteRepositorio


class CursoRepositorio:
    """Guarda y consulta cursos en MySQL."""

    def guardar(self, curso):
        docente = curso.get_docente()
        docente_id = docente.get_id() if docente else None
        sql = (
            "INSERT INTO cursos (codigo, nombre, creditos, cupo_maximo, docente_id) "
            "VALUES (%s, %s, %s, %s, %s)"
        )
        datos = (
            curso.get_codigo(),
            curso.get_nombre(),
            curso.get_creditos(),
            curso.get_cupo_maximo(),
            docente_id,
        )
        con = obtener_conexion()
        try:
            cur = con.cursor()
            cur.execute(sql, datos)
            con.commit()
            cur.close()
        finally:
            con.close()

    def _fila_a_curso(self, fila):
        codigo, nombre, creditos, cupo, docente_id = fila
        curso = Curso(codigo, nombre, creditos, cupo)
        if docente_id:
            docente = DocenteRepositorio().buscar_por_id(docente_id)
            if docente:
                curso.asignar_docente(docente)
        return curso

    def buscar_por_codigo(self, codigo):
        sql = (
            "SELECT codigo, nombre, creditos, cupo_maximo, docente_id "
            "FROM cursos WHERE codigo = %s"
        )
        con = obtener_conexion()
        try:
            cur = con.cursor()
            cur.execute(sql, (codigo,))
            fila = cur.fetchone()
            cur.close()
        finally:
            con.close()
        return self._fila_a_curso(fila) if fila else None

    def listar_todos(self):
        sql = (
            "SELECT codigo, nombre, creditos, cupo_maximo, docente_id "
            "FROM cursos ORDER BY nombre"
        )
        con = obtener_conexion()
        try:
            cur = con.cursor()
            cur.execute(sql)
            filas = cur.fetchall()
            cur.close()
        finally:
            con.close()
        return [self._fila_a_curso(f) for f in filas]

    def eliminar(self, codigo):
        con = obtener_conexion()
        try:
            cur = con.cursor()
            cur.execute("DELETE FROM cursos WHERE codigo = %s", (codigo,))
            con.commit()
            cur.close()
        finally:
            con.close()
