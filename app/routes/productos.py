from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.model_producto import Producto


bp = Blueprint("productos", __name__)

@bp.get("/productos")

def get_productos():
    productos = Producto.query.all()
    
    return jsonify({
        "id": p.id,
        "nombreProducto": p.nombreProducto,
        "precio": p.precio,
        "cantStock": p.cantStock
        } for p in productos), 200

@bp.get("/productos/<int:producto_id>")

def get_producto(producto_id):
    Producto = Producto.query.get_or_404(producto_id)
    return jsonify (
            {"message": "Producto encontrado",
            "id" : Producto.id,
            "nombreProducto" : Producto.nombreProducto,
            "precio" : Producto.precio,
            "cantStock" : Producto.cantStock}
            ), 200

@bp.post("/productos")

def create_productos():
    data = request.json

    nombreProducto = data.get("nombreProducto")
    precio = data.get("precio")
    cantStock = data.get("cantStock")

    if not nombreProducto or not precio or not cantStock:
        return jsonify({"error": "Faltan campos requeridos"}), 400

    producto=Producto(nombreProducto=nombreProducto, precio=precio, cantStock=cantStock)
    
    try:
        db.session.add(producto)
        db.session.commit()
        return jsonify({
            "message": "Producto creado con éxito",
            "id": producto.id,
            "nombreProducto": producto.nombreProducto,
            "precio": producto.precio,
            "cantStock": producto.cantStock
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({
            "Error": str(e)}
            ), 500
    
@bp.put("/productos/<int:producto_id>")

def update_producto(producto_id):
    producto = Producto.query.get_or_404(producto_id)
    data = request.json

    if data.get("nombreProducto"):
        producto.nombreProducto = data.get("nombreProducto")

    if data.get("precio"):
        producto.precio = data.get("precio")

    if data.get("cantStock"):
        producto.cantStock = data.get("cantStock")

    db.session.add(producto)

    try:
        db.session.commit()
        return jsonify({
            "message": "Producto actualizado con éxito"
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({
            "error": str(e)}
            ), 500
    
@bp.delete("/productos/<int:producto_id>")
def delete_producto(producto_id):
    producto = Producto.query.get_or_404(producto_id)
    db.session.delete(producto)

    try:
        db.session.commit()
        return jsonify({
            "message": "Producto eliminado con éxito"
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({
            "error": str(e)}
        ), 500
    
    