Prefiero Google Drive

import pymysql

# Conexión a la base de datos
conexion = pymysql.connect(
    host="localhost",
    user="root",
    password="",
    database="escuela"
)

cursor = conexion.cursor()

# Crear tabla usuarios
cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL
)
""")

# Crear tabla pedidos con clave foránea hacia usuarios
cursor.execute("""
CREATE TABLE IF NOT EXISTS pedidos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    producto VARCHAR(100) NOT NULL,
    cantidad INT NOT NULL,
    usuario_id INT,
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
)
""")

conexion.commit()
cursor.close()
conexion.close()
print("Tablas creadas correctamente.")

