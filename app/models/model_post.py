from app.extensions import db

class Post(db.Model):
    __tablename__ = "posts"

    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    contenido = db.Column(db.Text, nullable=False)
    autor_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)
    fecha_publicacion = db.Column(db.DateTime, nullable=False)
    departamento_id = db.Column(db.Integer, db.ForeignKey('departamento.id'), nullable=False)
    archivo_id = db.Column(db.Integer, db.ForeignKey('archivos.id'), nullable=False)

    autor = db.relationship('Usuario', backref=db.backref('posts', lazy=True))