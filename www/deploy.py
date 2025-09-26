#!/usr/bin/env python3
"""
Script de déploiement pour l'application NumPy Book
Utilise Gunicorn pour le serveur de production
"""

import os
import sys
import subprocess
import argparse
from pathlib import Path

def check_requirements():
    """Vérifie que toutes les dépendances sont installées"""
    try:
        import flask
        import numpy
        import gunicorn
        print("✅ Toutes les dépendances sont installées")
        return True
    except ImportError as e:
        print(f"❌ Dépendance manquante: {e}")
        print("Installez avec: pip install -r requirements.txt")
        return False

def create_env_file():
    """Crée un fichier .env avec les variables d'environnement"""
    env_content = """# Configuration de production pour NumPy Book
FLASK_ENV=production
SECRET_KEY=your-production-secret-key-change-this
FLASK_APP=app.py

# Configuration du serveur
HOST=0.0.0.0
PORT=8000
WORKERS=4

# Base de données (si utilisée)
# DATABASE_URL=postgresql://user:password@localhost/db

# Cache (optionnel)
# REDIS_URL=redis://localhost:6379
"""

    with open('.env', 'w') as f:
        f.write(env_content)

    print("✅ Fichier .env créé")

def run_development():
    """Lance le serveur de développement"""
    print("🚀 Lancement du serveur de développement...")
    os.environ['FLASK_ENV'] = 'development'
    os.system('python app.py')

def run_production():
    """Lance le serveur de production avec Gunicorn"""
    print("🚀 Lancement du serveur de production...")

    # Configuration Gunicorn
    host = os.environ.get('HOST', '0.0.0.0')
    port = os.environ.get('PORT', '8000')
    workers = os.environ.get('WORKERS', '4')

    cmd = [
        'gunicorn',
        '--bind', f'{host}:{port}',
        '--workers', workers,
        '--worker-class', 'gevent',
        '--access-logfile', '-',
        '--error-logfile', '-',
        '--log-level', 'info',
        'app:app'
    ]

    try:
        subprocess.run(cmd, cwd='www')
    except KeyboardInterrupt:
        print("\n🛑 Serveur arrêté")
    except Exception as e:
        print(f"❌ Erreur lors du lancement: {e}")

def build_docker():
    """Construit l'image Docker"""
    print("🐳 Construction de l'image Docker...")
    try:
        subprocess.run(['docker', 'build', '-t', 'numpy-book', '.'], check=True)
        print("✅ Image Docker construite avec succès")
        print("Lancez avec: docker run -p 8000:8000 numpy-book")
    except subprocess.CalledProcessError as e:
        print(f"❌ Erreur Docker: {e}")
    except FileNotFoundError:
        print("❌ Docker n'est pas installé ou n'est pas dans le PATH")

def deploy_nginx():
    """Génère la configuration Nginx"""
    nginx_config = """
# Configuration Nginx pour NumPy Book
server {
    listen 80;
    server_name your-domain.com;

    # Logs
    access_log /var/log/nginx/numpy_book_access.log;
    error_log /var/log/nginx/numpy_book_error.log;

    # Configuration de base
    client_max_body_size 16M;

    # Fichiers statiques avec cache
    location /static {
        alias /path/to/numpy-book/www/static;
        expires 1y;
        add_header Cache-Control "public, immutable";
    }

    # Application Flask
    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;

        # Timeouts
        proxy_connect_timeout 30s;
        proxy_send_timeout 30s;
        proxy_read_timeout 30s;
    }

    # Sécurité
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;
}
"""

    with open('nginx.conf', 'w') as f:
        f.write(nginx_config)

    print("✅ Configuration Nginx créée (nginx.conf)")

def main():
    parser = argparse.ArgumentParser(description='Déploiement de NumPy Book')
    parser.add_argument('action', choices=['dev', 'prod', 'docker', 'nginx', 'setup'],
                       help='Action à effectuer')
    parser.add_argument('--host', default='0.0.0.0', help='Adresse d\'écoute')
    parser.add_argument('--port', type=int, default=8000, help='Port d\'écoute')

    args = parser.parse_args()

    # Configuration des variables d'environnement
    os.environ['HOST'] = args.host
    os.environ['PORT'] = str(args.port)

    if args.action == 'setup':
        print("🔧 Configuration du projet...")
        create_env_file()
        print("✅ Configuration terminée")

    elif args.action == 'dev':
        if not check_requirements():
            sys.exit(1)
        run_development()

    elif args.action == 'prod':
        if not check_requirements():
            sys.exit(1)
        os.environ['FLASK_ENV'] = 'production'
        run_production()

    elif args.action == 'docker':
        build_docker()

    elif args.action == 'nginx':
        deploy_nginx()

if __name__ == '__main__':
    main()
