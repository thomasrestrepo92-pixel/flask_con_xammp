from extensions import db
class Producto(db.Model):
    __tablename__ = "productos"
    id = db.Column(db.Integer, primary_key = True)
    nombre = db.Column(db.String(120), nullable = False, index = True)
    precio = db.Column(db.Numeric(10,2), nullable = False)
    stock = db.Column (db.Integer, nullable = False, default = 0)
    activo = db.Column(db.Boolean, nullable = False, default = True)