# Importar lñibreria de mysql.connector para conectar python con MySQL
import mysql.connector

# definir una funcion llamada obtener_conexion
def obtener_conexion():
    # Crea la conexion con la base de datos
    conexion = mysql.connector.connect(
        # Indica que MySQL esta en la misma compiutadora
        host="localhost",
        # indica el usuario de MySQL
        user="root",
        # indica la contraseña del usuario root
        password="admin",
        # indica a la db la cual apunta
        database="ferreteria_db",
    )
    # Devuelve la conexion para ser utilizada
    return conexion
