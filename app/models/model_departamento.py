from app.extensions import db

class Departamento(db.Model):
    __tablename__ = "departamento"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.Text, nullable=True)

    posts = db.relationship('Post', backref='departamento', lazy=True)