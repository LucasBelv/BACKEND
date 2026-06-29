from functools import wraps

from flask import jsonify
from flask_jwt_extended import get_jwt, jwt_required

def roles_required(*roles):
    def decorator(fn):
        @wraps(fn)
        @jwt_required()
        def wrapper(*args, **kwargs):
            rol = get_jwt().get("rol")

            if rol not in roles:
                return jsonify({
                    "error" : "No tiene permiso para accedere a este recurso"
                }), 403
            
            return fn(*args, **kwargs)
        return wrapper
    return decorator

def permisos_required(*permisos):
    def decorator(fn):
        @wraps(fn)
        @jwt_required()
        def wrapper(*args, **kwargs):
            permiso = get_jwt().get("permiso")

            if permiso == "publico":
                pass