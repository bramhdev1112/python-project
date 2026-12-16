import os
class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-only-change-before-deployment')
    DATABASE_URL = os.environ.get('DATABASE_URL', 'postgresql://postgres:YOUR_PASSWORD@localhost:5432/incidentiq')
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    SESSION_COOKIE_SECURE = os.environ.get('COOKIE_SECURE') == '1'
