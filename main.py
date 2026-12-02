from database.conexion import obtener_conexion

con = obtener_conexion()
print("Conectado:", con.is_connected())
con.close()