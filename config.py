import os
from dotenv import load_dotenv


load_dotenv()


class Config:
    SQLALCHEMY_DATABASE_URI = (
    "postgresql+psycopg2://chernobay_es:p%241Bmf0%23W%25%25"
    "@5942e-rw.db.pub.dbaas.postgrespro.ru:5432/dbproject"
    "?sslmode=require"
)
    SECRET_KEY = os.environ.get('SECRET_KEY', 'change-this-secret')
    JWT_EXP_DELTA_SECONDS = int(os.environ.get('JWT_EXP_DELTA_SECONDS', 3600))
    SQLALCHEMY_TRACK_MODIFICATIONS = False

