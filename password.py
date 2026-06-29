from werkzeug.security import generate_password_hash
from app import create_app
from app.extensions import db
from app.models.model_usuario import Usuario

app = create_app()
with app.app_context():
    usuarios = Usuario.query.all()

    for usuario in usuarios:
        if not usuario.password:
            usuario.password = generate_password_hash("123456")
            db.session.commit()

        elif usuario.password and not (
            usuario.password.startswith("pbkdf2:sha256") or
            usuario.password.startswith("scrypt:")
        ):
            usuario.password = generate_password_hash(usuario.password)
            db.session.commit()

