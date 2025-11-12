from flask import Blueprint, render_template, request, redirect, url_for, flash
from extensions import db
from models import Producto
bp_productos = Blueprint("productos", __name__, url_prefix = "/productos")

@bp_productos.get("/")
def listar():
    productos = Producto.query.order_by( Producto.nombre.asc()). all()
    return render_template("productos/listar.html", productos = productos)

@bp_productos.get("/crear")
def crear_form():
    return render_template(" productos/crear.html")

@bp_productos.post("/crear")
def crear():
    nombre = request.form.get("nombre", ""). strip()
    precio = float(request.form.get("precio", "0"))
    stock = int(request.form.get("stock", "0"))
    nuevo = Producto (nombre = nombre, precio = precio, stock = stock, activo = True)
    db.session.add(nuevo)
    db.session.commit()
    flash ("producto creado exitosamente.", "success")
    return redirect(url_for("productos.listar"))

@bp_productos.get("/editar/<int:id>")
def editar_form(id):
    p = Producto.query.get_or_404(id)
    return render_template("productos/editar.html", p = p)

@bp_productos.post("/editar/<init:id>")
def editar_form(id):
    p = Producto.query.get_or_404(id)
    p.nombre = request.form.get("nombre", p.nombre).strip()
    p.precio = float(request.form.get( "precio". p.precio))
    p.stock = int (request.form.get("stock", p.stock))
    p.activo = ("activo" in request.form)
    db.session.comit()
    flash ("producto actualizado.", "succes")
    return redirect(url_for("productos.listar"))

@bp_productos.post("/eliminar/<int:id>")
def eliminar(id):
    p = Producto.query.get_or_404(id)
    db.session.delete(p)
    db.session.commit()
    flash("producto eliminado.", "warning")
    return redirect(url_for("productos.listar"))
