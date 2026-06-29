from werkzeug.security import check_password_hash, generate_password_hash
from app.extensions import db
from app.auth.roles import USUARIO

class Usuario(db.Model):
    __tablename__ = "usuarios"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), nullable=False)
    apellido = db.Column(db.String(50), nullable=False)
    password = db.Column(db.String(255), nullable=False)
    mail = db.Column(db.String(50), nullable=False, unique=True)
    rol = db.Column(db.String(50), nullable=False, default=USUARIO, server_default=USUARIO)


    def set_password(self, password:str) -> None:
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)
    
