#!/usr/bin/env python3
"""
Script de lancement rapide pour le site web NumPy Book
"""

import os
import sys
import subprocess
import webbrowser
from pathlib import Path

def check_dependencies():
    """Vérifie si les dépendances sont installées"""
    required_packages = ['flask', 'numpy', 'markdown']
    missing_packages = []

    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)

    if missing_packages:
        print("❌ Dépendances manquantes. Installation en cours...")
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
            print("✅ Dépendances installées avec succès !")
        except subprocess.CalledProcessError:
            print("❌ Erreur lors de l'installation des dépendances")
            print("Veuillez installer manuellement : pip install -r requirements.txt")
            return False

    return True

def start_server():
    """Démarre le serveur Flask"""
    print("🚀 Démarrage du serveur NumPy Book...")

    try:
        # Import de l'application Flask
        from app import app

        # Configuration pour le développement
        app.config['DEBUG'] = True

        print("📱 Serveur accessible sur : http://localhost:5000")
        print("💡 Appuyez sur Ctrl+C pour arrêter le serveur")
        print("🔄 Le serveur se relance automatiquement à chaque modification")

        # Ouvrir automatiquement dans le navigateur
        webbrowser.open('http://localhost:5000')

        # Démarrer le serveur
        app.run(host='0.0.0.0', port=5000, debug=True, use_reloader=True)

    except ImportError:
        print("❌ Erreur : Impossible d'importer l'application Flask")
        print("Assurez-vous que tous les fichiers sont présents")
        return False
    except Exception as e:
        print(f"❌ Erreur lors du démarrage : {e}")
        return False

def main():
    """Fonction principale"""
    print("🎯 NumPy Book - Site Web Interactif")
    print("=" * 50)

    # Vérifier que nous sommes dans le bon répertoire
    if not Path('app.py').exists():
        print("❌ Erreur : app.py non trouvé")
        print("Assurez-vous d'être dans le répertoire 'www'")
        return

    # Vérifier les dépendances
    if not check_dependencies():
        return

    # Démarrer le serveur
    start_server()

if __name__ == '__main__':
    main()
