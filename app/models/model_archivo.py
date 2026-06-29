from app.extensions import db

class Archivo(db.Model):

    __tablename__ = "archivos"

    id = db.Column(db.Integer, primary_key=True)
    nombreArchivo = db.Column(db.String(50), nullable=False)
    tipoArchivo = db.Column(db.String(50), nullable=False)
    rutaArchivo = db.Column(db.String(100), nullable=False)