import os
DEFAULT_DSN = "mysql+pymysql://root:@localhost:3306/tienda_db?charset=utf8mb4"
class Config:
    SQLALCHEMY_DATABASE_URI = os.getenv ("DATABASE_URL", DEFAULT_DSN)
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.getenv ("SECRET_KEY", "secret")
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True, "pool_recycle": 280}
    