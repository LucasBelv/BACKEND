from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.model_usuario import Usuario
from datetime import timedelta
from flask_jwt_extended import create_access_token
from app.auth.decorations import roles_required
from app.auth.roles import *

bp = Blueprint("usuarios", __name__)

@bp.get("/usuarios")
@roles_required(USUARIO, ADMIN, EMPLEADO, PROFESOR)
def get_usuarios():
    usuarios = Usuario.query.all()
    
    return jsonify([{
        "id": u.id,
        "Nombre": u.nombre,
        "Apellido": u.apellido,
        "password": u.password,
        "mail": u.mail,
        "rol": u.rol}
        for u in usuarios]), 200

@bp.get("/usuarios/<int:usuario_id>")
@roles_required(USUARIO, ADMIN, EMPLEADO, PROFESOR)
def get_usuario(usuario_id):
    usuario = Usuario.query.get_or_404(usuario_id)
    return jsonify (
            {"mesage": "Usuario esncontrado",
            "id" : usuario.id,
            "nombre" : usuario.nombre,
            "rol" : usuario.rol}
            ), 200

@bp.post("/login")
def login_usuario():
    data = request.json

    mail =  data.get("mail")
    password = data.get("password")
    if not mail or not password:
        return jsonify({"error": "Faltan datos"}), 400
    
    usuario = Usuario.query.filter_by(mail=mail).first()

    if not usuario or not usuario.check_password(password):
        return jsonify({"error": "Credenciales incorrectas"}), 401
    
    acces_token = create_access_token(
        identity = str(usuario.id),
        additional_claims={"rol": usuario.rol},
        expires_delta = timedelta(hours=1)
    )
    
    return jsonify({
        "acces_token": acces_token,
        "token_type": "Bearer",
    }), 200

@bp.post("/usuarios")
@roles_required(USUARIO, ADMIN, EMPLEADO, PROFESOR)
def create_usuarios():
    data = request.json

    nombre = data.get("nombre")
    apellido = data.get("apellido")
    password = data.get("password")
    mail = data.get("mail")
    rol = data.get("rol")

    if not nombre or not apellido or not mail or not password:
        return jsonify({"error": "Faltan campos requeridos"}), 400
    
    usuario=Usuario(nombre=nombre, apellido=apellido, password=password, mail=mail, rol = rol)
    if usuario.rol not in ROLES_VALIDOS:
        return jsonify({
            "error" : "Rol invalido"
        }), 400
    usuario.set_password(password)
    
    try:
        db.session.add(usuario)
        db.session.commit()
        return jsonify({
            "mesage": "Usuario creado con exito",
            "id": usuario.id,
            "Nombre": usuario.nombre,
            "Apellido": usuario.apellido,
            "Mail": usuario.mail,
            "rol": usuario.rol}
            ), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({
            "Error": str(e)}
            ), 500
    
@bp.put("/usuarios/<int:usuario_id>")
@roles_required(USUARIO, ADMIN, EMPLEADO, PROFESOR)
def update_usuario(usuario_id):

    usuario = Usuario.query.get_or_404(usuario_id)
    data = request.json

    if data.get("nombre"):
        usuario.nombre = data.get("nombre")

    if data.get("apellido"):
        usuario.apellido = data.get("apellido")

    if data.get("mail"):
        usuario.mail = data.get("mail")

    if data.get("password"):
        usuario.set_password(data.get("password"))

    if data.get("rol"):
        usuario.rol = data.get("rol")

        if usuario.rol not in ROLES_VALIDOS:
            return jsonify({
                "eror" : "Rol invalido"
            }), 400

    db.session.add(usuario)
    
    try:
        db.session.commit()
        return jsonify(
            {"message":"Usuario actualizado correctamente"}
            ), 200
    
    except Exception as e: 
        db.session.rollback()
        return jsonify(
            {"error": str(e)}
            ), 500
    

@bp.delete("/usuarios/<int:usuario_id>")
@roles_required(USUARIO, ADMIN, EMPLEADO, PROFESOR)
def delete_usuario(usuario_id):
    usuario = Usuario.query.get_or_404(usuario_id)
    db.session.delete(usuario)

    try:
        db.session.commit()
        return jsonify(
            {"message": "Usuario eliminado correctamente"}
            ), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify(
                {"error": str(e)}
                ), 500