# Aplicación CRUD de Usuarios

Esta es una aplicación web desarrollada con Flask que permite gestionar usuarios siguiendo el patrón Modelo-Vista-Controlador (MVC).

## Características

- ✅ Listar todos los usuarios
- ✅ Crear nuevos usuarios
- ✅ Ver detalles de un usuario específico
- ✅ Editar usuarios existentes
- ✅ Eliminar usuarios
- ✅ Diseño responsive con tema gris personalizable
- ✅ Validación de formularios
- ✅ Mensajes de confirmación

## Requisitos

- Python 3.8+
- MySQL
- pipenv (recomendado) o pip

## Instalación

1. **Clonar el repositorio:**
   ```bash
   git clone <url-del-repositorio>
   cd crud_mod
   ```

2. **Instalar dependencias:**
   ```bash
   pipenv install
   # o si usas pip:
   # pip install flask pymysql
   ```

3. **Configurar la base de datos:**
   - Asegúrate de que MySQL esté ejecutándose
   - Ejecuta el archivo SQL para crear la base de datos:
   ```bash
   mysql -u root -p < usuarios_db.sql
   ```

4. **Configurar la conexión a la base de datos:**
   - Edita el archivo `flask_app/config/mysqlconnection.py`
   - Cambia los valores de `user` y `password` según tu configuración de MySQL

5. **Ejecutar la aplicación:**
   ```bash
   pipenv run python server.py
   # o si usas pip:
   # python server.py
   ```

6. **Abrir en el navegador:**
   - Ve a `http://127.0.0.1:5000/usuarios`

## Estructura del Proyecto

```
crud_mod/
├── flask_app/
│   ├── __init__.py
│   ├── config/
│   │   └── mysqlconnection.py
│   ├── controllers/
│   │   └── tacos.py
│   ├── models/
│   │   └── taco.py
│   ├── static/
│   │   └── css/
│   │       └── style.css
│   └── templates/
│       ├── index.html
│       ├── nuevo_usuario.html
│       ├── detalle.html
│       └── editar.html
├── server.py
├── usuarios_db.sql
├── Pipfile
└── README.md
```

## Rutas de la Aplicación

- `GET /` - Redirige a `/usuarios`
- `GET /usuarios` - Lista todos los usuarios
- `GET /usuarios/nuevo` - Formulario para crear usuario
- `POST /usuarios/crear` - Crea un nuevo usuario
- `GET /usuarios/<id>` - Muestra detalles de un usuario
- `GET /usuarios/editar/<id>` - Formulario para editar usuario
- `POST /usuarios/actualizar` - Actualiza un usuario
- `GET /usuarios/borrar/<id>` - Elimina un usuario

## Personalización del Tema

El archivo `flask_app/static/css/style.css` contiene variables CSS que puedes modificar para personalizar el tema:

```css
:root {
    --primary-color: #6c757d;      /* Color principal */
    --secondary-color: #495057;    /* Color secundario */
    --light-gray: #f8f9fa;         /* Fondo claro */
    --medium-gray: #dee2e6;        /* Gris medio */
    --dark-gray: #343a40;          /* Gris oscuro */
    /* ... más variables */
}
```

## Tecnologías Utilizadas

- **Backend:** Flask (Python)
- **Base de datos:** MySQL
- **Frontend:** HTML5, CSS3, JavaScript
- **Patrón:** MVC (Modelo-Vista-Controlador)

## Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para más detalles.
