#!/usr/bin/env python3
"""
Script de test pour vérifier que le site web fonctionne correctement
"""

import requests
import time
import subprocess
import sys
import os

def test_server():
    """Test basique du serveur web"""
    print("🧪 Test du serveur NumPy Book")
    print("=" * 50)

    # Vérifier si le serveur est accessible
    try:
        response = requests.get('http://localhost:5000', timeout=5)
        if response.status_code == 200:
            print("✅ Serveur accessible sur http://localhost:5000")
        else:
            print(f"⚠️ Serveur répond avec le code {response.status_code}")
    except requests.exceptions.RequestException as e:
        print("❌ Impossible de contacter le serveur"        print("   Assurez-vous que le serveur est lancé avec 'python app.py'")
        return False

    # Test de quelques pages
    pages_to_test = [
        ('/', 'Page d\'accueil'),
        ('/about', 'Page À propos'),
        ('/contact', 'Page Contact'),
        ('/chapter/introduction/1.1', 'Chapitre 1.1'),
        ('/chapter/tableaux/2.1', 'Chapitre 2.1'),
    ]

    for url, description in pages_to_test:
        try:
            response = requests.get(f'http://localhost:5000{url}', timeout=5)
            if response.status_code == 200:
                print(f"✅ {description} - OK")
            else:
                print(f"⚠️ {description} - Code {response.status_code}")
        except requests.exceptions.RequestException:
            print(f"❌ {description} - Erreur de connexion")
        time.sleep(0.1)  # Petit délai pour éviter de surcharger

    print("\n🎯 Tests terminés !")
    return True

def check_dependencies():
    """Vérifier que toutes les dépendances sont installées"""
    print("📦 Vérification des dépendances...")

    required_modules = ['flask', 'requests', 'markdown']
    missing = []

    for module in required_modules:
        try:
            __import__(module)
            print(f"✅ {module} - OK")
        except ImportError:
            print(f"❌ {module} - Manquant")
            missing.append(module)

    if missing:
        print("
Installation des dépendances manquantes :"        print(f"pip install {' '.join(missing)}")
        return False

    return True

def main():
    """Fonction principale"""
    print("🚀 Test du site NumPy Book\n")

    # Vérifier les dépendances
    if not check_dependencies():
        return

    # Attendre un peu que le serveur se lance
    print("\n⏳ Attente du démarrage du serveur...")
    time.sleep(3)

    # Tester le serveur
    test_server()

if __name__ == '__main__':
    main()
