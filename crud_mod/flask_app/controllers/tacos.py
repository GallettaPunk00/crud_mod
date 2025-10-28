from flask import render_template, request, redirect, flash
from flask_app import app
from flask_app.models.taco import Usuario

@app.route('/')
def index():
    return redirect('/usuarios')

@app.route('/usuarios')
def mostrar_usuarios():
    usuarios = Usuario.obtener_todos()
    return render_template('index.html', usuarios=usuarios)

@app.route('/usuarios/nuevo')
def nuevo_usuario():
    return render_template('nuevo_usuario.html')

@app.route('/usuarios/crear', methods=['POST'])
def crear_usuario():
    data = {
        'nombre': request.form['nombre'],
        'apellido': request.form['apellido'],
        'email': request.form['email']
    }
    
    if not data['nombre'] or not data['apellido'] or not data['email']:
        flash("Todos los campos son obligatorios", "error")
        return redirect('/usuarios/nuevo')
    
    Usuario.guardar(data)
    flash("Usuario creado exitosamente", "success")
    return redirect('/usuarios')

@app.route('/usuarios/<int:id>')
def mostrar_usuario(id):
    data = {'id': id}
    usuario = Usuario.obtener_por_id(data)
    if not usuario:
        flash("Usuario no encontrado", "error")
        return redirect('/usuarios')
    return render_template('detalle.html', usuario=usuario)

@app.route('/usuarios/editar/<int:id>')
def editar_usuario(id):
    data = {'id': id}
    usuario = Usuario.obtener_por_id(data)
    if not usuario:
        flash("Usuario no encontrado", "error")
        return redirect('/usuarios')
    return render_template('editar.html', usuario=usuario)

@app.route('/usuarios/actualizar', methods=['POST'])
def actualizar_usuario():
    data = {
        'id': request.form['id'],
        'nombre': request.form['nombre'],
        'apellido': request.form['apellido'],
        'email': request.form['email']
    }
    
    if not data['nombre'] or not data['apellido'] or not data['email']:
        flash("Todos los campos son obligatorios", "error")
        return redirect(f'/usuarios/editar/{data["id"]}')
    
    Usuario.actualizar(data)
    flash("Usuario actualizado exitosamente", "success")
    return redirect('/usuarios')

@app.route('/usuarios/borrar/<int:id>')
def borrar_usuario(id):
    data = {'id': id}
    usuario = Usuario.obtener_por_id(data)
    if not usuario:
        flash("Usuario no encontrado", "error")
        return redirect('/usuarios')
    
    Usuario.eliminar(data)
    flash("Usuario eliminado exitosamente", "success")
    return redirect('/usuarios')
