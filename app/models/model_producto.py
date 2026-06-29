from app.extensions import db

class Producto(db.Model):

    _tablename_ = "productos"

    id = db.Collumn(db.Interger, primary_key = True)
    nombreProducto = db.Column(db.String(50), nullable=False)
    precio = db.Column(db.Interger, nullable=False)
    cantStock = db.Column(db.Interger, nullable=False)
    