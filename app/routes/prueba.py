from flask import Blueprint

bp = Blueprint("pruebas", __name__)

@bp.route("/pruebas")

def pruebas():

    return "Hola Mundo!"