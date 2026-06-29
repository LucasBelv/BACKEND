from app import create_app
from app.extensions import db
from app.models.model_usuario import Usuario
from app.auth.roles import USUARIO

app = create_app()
with app.app_context():
    usuarios = Usuario.query.all()

    for usuario in usuarios:
        if not usuario.rol:
            usuario.rol = USUARIO
            property("Rol actualizado a {USUARIO} para usuario")
            db.session.commit()


