"""
Configuration pour l'application Flask NumPy Book
"""

import os
from pathlib import Path

# Configuration de base
class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    DEBUG = True

    # Chemins
    BASE_DIR = Path(__file__).parent
    CONTENT_DIR = BASE_DIR.parent  # Répertoire contenant les fichiers Markdown
    TEMPLATES_DIR = BASE_DIR / 'templates'
    STATIC_DIR = BASE_DIR / 'static'

    # Configuration Flask
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
    SESSION_COOKIE_SECURE = False  # À mettre à True en production avec HTTPS
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'

    # Configuration du livre
    BOOK_TITLE = "Apprendre NumPy - Du débutant à l'expert"
    BOOK_AUTHOR = "NumPy Book Team"
    BOOK_VERSION = "1.0.0"

class DevelopmentConfig(Config):
    DEBUG = True
    TESTING = False

    # Configuration pour le développement
    TEMPLATES_AUTO_RELOAD = True
    EXPLAIN_TEMPLATE_LOADING = True

class ProductionConfig(Config):
    DEBUG = False
    TESTING = False

    # Configuration pour la production
    SECRET_KEY = os.environ.get('SECRET_KEY')  # Doit être défini en production
    SESSION_COOKIE_SECURE = True

# Configuration par défaut
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}

def get_config(config_name=None):
    """Récupère la configuration appropriée"""
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'development')

    return config.get(config_name, config['default'])
