from pathlib import Path
from flask import Flask, redirect, url_for
from dotenv import load_dotenv
BASE_DIR = Path(__file__). resolve() . parent
load_dotenv(dotenv_path=BASE_DIR / ".env", override=True)
from config import Config
from extensions import db, migrate
from blueprints.productos import bp_productos
from models import Producto
def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    if not app.config.get("SKLALCHEMY_DATABASE_URI"):
        raise RuntimeError("DATABASE_URL no definida y no hay fallback.")
    db.init_app(app)
    migrate.init_app(app, db)
    app.register_blueprint(bp_productos)
    @app.route("/")
    def index():
        return redirect(url_for("productos.listar"))
    return app
app = create_app()
if __name__ == "__main__":
    app.run(debug = True)