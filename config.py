import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'vts-auto-secret-key'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///vts_auto.db'
