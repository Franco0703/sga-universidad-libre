"""Repositorio de cursos en MySQL."""
import os

import mysql.connector
from dotenv import load_dotenv
from mysql.connector import Error

load_dotenv()


def obtener_conexion():
    """Devuelve una conexión nueva a la base de datos sga_universidad."""
    try:
        return mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            database=os.getenv("DB_NAME", "sga_universidad"),
            charset="utf8mb4",
        )
    except Error as e:
        raise ConnectionError(f"No se pudo conectar: {e}") from e
