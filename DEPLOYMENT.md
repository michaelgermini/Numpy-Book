# 🚀 Guide de Déploiement - NumPy Book

## Table des matières

- [Prérequis](#prérequis)
- [Déploiement Local](#déploiement-local)
- [Déploiement avec Docker](#déploiement-avec-docker)
- [Déploiement en Production](#déploiement-en-production)
- [Configuration Avancée](#configuration-avancée)
- [Monitoring et Maintenance](#monitoring-et-maintenance)

## Prérequis

### Système
- Python 3.8+ ou Docker
- 2GB RAM minimum
- 1GB espace disque

### Dépendances Python
```bash
pip install -r www/requirements.txt
```

### Docker (optionnel)
```bash
# Installation Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Installation Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/download/v2.17.2/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose
```

---

## 🚀 Déploiement Local

### Développement
```bash
cd www
python app.py
```
- Accès : http://localhost:5000
- Mode debug activé
- Rechargement automatique

### Production Locale
```bash
cd www
python deploy.py prod
```
- Serveur Gunicorn optimisé
- 4 workers par défaut
- Logs détaillés

### Configuration Personnalisée
```bash
# Variables d'environnement
export HOST=0.0.0.0
export PORT=8000
export WORKERS=2

# Lancement
python deploy.py prod
```

---

## 🐳 Déploiement avec Docker

### Démarrage Simple
```bash
# Construction et lancement
docker-compose up -d

# Accès
http://localhost:8000
```

### Avec Cache Redis
```bash
# Avec cache Redis
docker-compose --profile with-cache up -d
```

### Avec Nginx (Production)
```bash
# Configuration complète
docker-compose --profile with-nginx up -d

# Accès
http://localhost:80
```

### Construction Manuelle
```bash
# Construction de l'image
docker build -t numpy-book .

# Lancement du conteneur
docker run -p 8000:8000 numpy-book

# Avec variables d'environnement
docker run -p 8000:8000 \
  -e SECRET_KEY=your-secret-key \
  -e FLASK_ENV=production \
  numpy-book
```

---

## 🏭 Déploiement en Production

### Serveur VPS/Dédié

#### 1. Préparation du serveur
```bash
# Mise à jour du système
sudo apt update && sudo apt upgrade -y

# Installation Python et pip
sudo apt install python3 python3-pip python3-venv -y

# Installation Nginx
sudo apt install nginx -y
```

#### 2. Configuration de l'application
```bash
# Clonage du dépôt
git clone https://github.com/michaelgermini/numpy-book.git
cd numpy-book

# Configuration de l'environnement
cp www/config.py www/.env
nano www/.env  # Éditer les variables de production

# Installation des dépendances
cd www
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### 3. Configuration Nginx
```bash
# Copie de la configuration
sudo cp nginx.conf /etc/nginx/sites-available/numpy-book

# Activation du site
sudo ln -s /etc/nginx/sites-available/numpy-book /etc/nginx/sites-enabled/

# Test de la configuration
sudo nginx -t

# Redémarrage Nginx
sudo systemctl restart nginx
```

#### 4. Lancement avec Systemd
```bash
# Création du service
sudo nano /etc/systemd/system/numpy-book.service

# Contenu du service
[Unit]
Description=NumPy Book Application
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/path/to/numpy-book/www
Environment="FLASK_ENV=production"
Environment="SECRET_KEY=your-production-secret-key"
ExecStart=/path/to/numpy-book/www/venv/bin/gunicorn --bind 127.0.0.1:8000 --workers 4 app:app
Restart=always

[Install]
WantedBy=multi-user.target

# Activation et démarrage
sudo systemctl enable numpy-book
sudo systemctl start numpy-book
```

### Plateformes Cloud

#### Heroku
```bash
# Fichier Procfile
echo "web: gunicorn --bind 0.0.0.0:$PORT --workers 4 app:app" > Procfile

# Déploiement
git push heroku main
```

#### DigitalOcean App Platform
```yaml
# .do/app.yaml
name: numpy-book
services:
- name: web
  source_dir: www
  github:
    repo: michaelgermini/numpy-book
  run_command: gunicorn --bind 0.0.0.0:$PORT --workers 4 app:app
  environment_slug: python
  instance_count: 1
  instance_size_slug: basic-xxs
```

#### AWS EC2
```bash
# Installation sur EC2 Ubuntu
sudo apt update
sudo apt install python3-pip nginx -y

# Configuration sécurité (ports 80, 443)
# AWS Console > EC2 > Security Groups

# Déploiement
git clone https://github.com/michaelgermini/numpy-book.git
cd numpy-book/www
pip3 install -r requirements.txt
gunicorn --bind 0.0.0.0:8000 --workers 4 app:app
```

---

## ⚙️ Configuration Avancée

### Variables d'Environnement

```bash
# Production
export FLASK_ENV=production
export SECRET_KEY=your-very-secure-secret-key
export HOST=0.0.0.0
export PORT=8000

# Base de données (si utilisée)
export DATABASE_URL=postgresql://user:password@localhost/db

# Cache Redis
export REDIS_URL=redis://localhost:6379

# Email (pour formulaires de contact)
export SMTP_SERVER=smtp.gmail.com
export SMTP_PORT=587
export SMTP_USERNAME=your-email@gmail.com
export SMTP_PASSWORD=your-app-password
```

### Configuration Gunicorn

```python
# gunicorn.conf.py
bind = "0.0.0.0:8000"
workers = 4
worker_class = "gevent"
worker_connections = 1000
max_requests = 1000
max_requests_jitter = 50
timeout = 30
keepalive = 2
```

### Optimisations de Performance

```python
# Configuration Flask avancée
class ProductionConfig:
    DEBUG = False
    TESTING = False

    # Cache
    CACHE_TYPE = 'redis'
    CACHE_REDIS_URL = os.environ.get('REDIS_URL')

    # Sessions
    SESSION_TYPE = 'redis'
    SESSION_REDIS_URL = os.environ.get('REDIS_URL')

    # Compression
    COMPRESS_MIMETYPES = ['text/html', 'text/css', 'text/javascript']
    COMPRESS_LEVEL = 6
    COMPRESS_MIN_SIZE = 500
```

---

## 📊 Monitoring et Maintenance

### Logs et Monitoring

```bash
# Logs Gunicorn
tail -f /var/log/gunicorn/access.log
tail -f /var/log/gunicorn/error.log

# Logs Nginx
tail -f /var/log/nginx/access.log
tail -f /var/log/nginx/error.log

# Logs application
tail -f /path/to/app/logs/app.log
```

### Métriques de Performance

```bash
# Monitoring des processus
ps aux | grep gunicorn
htop

# Utilisation mémoire
free -h
df -h

# Test de charge simple
ab -n 1000 -c 10 http://localhost:8000/
```

### Sauvegarde et Mise à Jour

```bash
# Sauvegarde des données
tar -czf backup-$(date +%Y%m%d).tar.gz /path/to/numpy-book

# Mise à jour de l'application
cd /path/to/numpy-book
git pull origin main
cd www
source venv/bin/activate
pip install -r requirements.txt --upgrade

# Redémarrage
sudo systemctl restart numpy-book
sudo systemctl restart nginx
```

### Alertes et Notifications

```bash
# Script de monitoring simple
#!/bin/bash
STATUS=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:8000/)

if [ "$STATUS" -ne 200 ]; then
    echo "ALERTE: Site indisponible (HTTP $STATUS)"
    # Envoyer email ou notification
    # mail -s "Alerte NumPy Book" admin@domain.com
fi
```

---

## 🔧 Dépannage

### Problèmes Courants

#### Erreur de connexion à la base de données
```bash
# Vérifier la connexion
psql -h localhost -U user -d db

# Logs de l'application
tail -f /path/to/logs/app.log
```

#### Erreur 502 Bad Gateway
```bash
# Vérifier que Gunicorn fonctionne
sudo systemctl status numpy-book

# Redémarrer les services
sudo systemctl restart numpy-book
sudo systemctl restart nginx
```

#### Mémoire pleine
```bash
# Vérifier l'utilisation mémoire
free -h
ps aux --sort=-%mem | head

# Redémarrer l'application
sudo systemctl restart numpy-book
```

#### Certificat SSL expiré
```bash
# Renouveler Let's Encrypt
certbot renew

# Redémarrer Nginx
sudo systemctl restart nginx
```

---

## 📋 Checklist de Déploiement

- [ ] Prérequis installés (Python, Docker)
- [ ] Variables d'environnement configurées
- [ ] Clé secrète de production définie
- [ ] Domaine DNS configuré
- [ ] Certificat SSL installé (Let's Encrypt)
- [ ] Sauvegarde automatique configurée
- [ ] Monitoring et alertes en place
- [ ] Tests de charge effectués
- [ ] Documentation utilisateur à jour

---

## 🎯 Support et Maintenance

### Mises à Jour
```bash
# Mise à jour mineure
pip install -r requirements.txt --upgrade

# Mise à jour majeure
# Tester en développement d'abord
# Sauvegarder la base de données
# Déployer progressivement
```

### Support
- 📧 **Email** : michael@germini.info
- 📚 **Documentation** : [docs.numpy-book.dev](https://docs.numpy-book.dev)
- 🐛 **Issues** : [GitHub Issues](https://github.com/michaelgermini/numpy-book/issues)

---

**🚀 Prêt pour le déploiement ? Consultez la section appropriée ci-dessus !**

**🎉 Bonne chance avec votre déploiement de NumPy Book !**
