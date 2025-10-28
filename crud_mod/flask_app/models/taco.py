from flask_app.config.mysqlconnection import connectToMySQL
from datetime import datetime

class Usuario:
    def __init__(self, data):
        self.id = data['id']
        self.nombre = data['nombre']
        self.apellido = data['apellido']
        self.email = data['email']
        # En la tabla existen las columnas created_at y updated_at
        self.created_at = data.get('created_at')
        self.updated_at = data.get('updated_at')

    @classmethod
    def obtener_todos(cls):
        query = "SELECT * FROM usuarios ORDER BY id;"
        results = connectToMySQL('usuarios_db').query_db(query)
        usuarios = []
        for usuario in results:
            usuarios.append(cls(usuario))
        return usuarios

    @classmethod
    def obtener_por_id(cls, data):
        query = "SELECT * FROM usuarios WHERE id = %(id)s;"
        result = connectToMySQL('usuarios_db').query_db(query, data)
        if result:
            return cls(result[0])
        return None

    @classmethod
    def guardar(cls, data):
        query = "INSERT INTO usuarios (nombre, apellido, email, created_at, updated_at) VALUES (%(nombre)s, %(apellido)s, %(email)s, NOW(), NOW());"
        return connectToMySQL('usuarios_db').query_db(query, data)

    @classmethod
    def actualizar(cls, data):
        query = "UPDATE usuarios SET nombre = %(nombre)s, apellido = %(apellido)s, email = %(email)s, updated_at = NOW() WHERE id = %(id)s;"
        return connectToMySQL('usuarios_db').query_db(query, data)

    @classmethod
    def eliminar(cls, data):
        query = "DELETE FROM usuarios WHERE id = %(id)s;"
        return connectToMySQL('usuarios_db').query_db(query, data)

    @property
    def nombre_completo(self):
        return f"{self.nombre} {self.apellido}"

    @property
    def fecha_creacion_formateada(self):
        if self.created_at:
            return self.created_at.strftime('%Y-%m-%d')
        return ''

    @property
    def fecha_actualizacion_formateada(self):
        if self.updated_at:
            return self.updated_at.strftime('%Y-%m-%d')
        return ''
