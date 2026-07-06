from flask import Flask, request, render_template_string
import sqlite3
import hashlib

# ---------------------------------------------
# 1. Configuración de la app Flask
# ---------------------------------------------
app = Flask(__name__)

# ---------------------------------------------
# 2. Crear la base de datos y la tabla de usuarios
# ---------------------------------------------
def crear_base_datos():
    conexion = sqlite3.connect("usuarios.db")
    cursor = conexion.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)
    conexion.commit()
    conexion.close()


# ---------------------------------------------
# 3. Función para encriptar contraseñas (hash SHA-256)
# ---------------------------------------------
def encriptar_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# ---------------------------------------------
# 4. Insertar usuarios de ejemplo
# ---------------------------------------------
def insertar_usuarios_iniciales():
    usuarios = [
        ("Alejandro_Vasquez", "clave123"),
        ("Cristal_Albornoz", "clave456"),
        ("Alexis_Vargas", "clave789")
    ]

    conexion = sqlite3.connect("usuarios.db")
    cursor = conexion.cursor()

    for nombre, password in usuarios:
        hash_pw = encriptar_password(password)
        try:
            cursor.execute(
                "INSERT INTO usuarios (nombre, password_hash) VALUES (?, ?)",
                (nombre, hash_pw)
            )
        except sqlite3.IntegrityError:
            pass  # Si el usuario ya existe, no hace nada

    conexion.commit()
    conexion.close()


# ---------------------------------------------
# 5. Función para validar usuario y contraseña
# ---------------------------------------------
def validar_usuario(nombre, password):
    hash_ingresado = encriptar_password(password)

    conexion = sqlite3.connect("usuarios.db")
    cursor = conexion.cursor()
    cursor.execute(
        "SELECT * FROM usuarios WHERE nombre = ? AND password_hash = ?",
        (nombre, hash_ingresado)
    )
    resultado = cursor.fetchone()
    conexion.close()

    return resultado is not None


# ---------------------------------------------
# 6. Página web (formulario de login)
# ---------------------------------------------
HTML_FORM = """
<h2>Login - Examen Transversal DRY7122</h2>
<form method="POST">
    Usuario: <input type="text" name="usuario"><br><br>
    Contraseña: <input type="password" name="password"><br><br>
    <input type="submit" value="Ingresar">
</form>
<p>{{ mensaje }}</p>
"""

@app.route("/", methods=["GET", "POST"])
def login():
    mensaje = ""
    if request.method == "POST":
        usuario = request.form["usuario"]
        password = request.form["password"]

        if validar_usuario(usuario, password):
            mensaje = f"✅ Acceso concedido. Bienvenido, {usuario}!"
        else:
            mensaje = "❌ Usuario o contraseña incorrectos."

    return render_template_string(HTML_FORM, mensaje=mensaje)


# ---------------------------------------------
# 7. Ejecutar el servidor en el puerto 5800
# ---------------------------------------------
if __name__ == "__main__":
    crear_base_datos()
    insertar_usuarios_iniciales()
    print("Servidor corriendo en http://127.0.0.1:5800")
    app.run(host="0.0.0.0", port=5800, debug=True)