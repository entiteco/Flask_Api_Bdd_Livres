import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'votre_secret_key'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///bibliotheque.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY') or 'votre_jwt_secret_key'
