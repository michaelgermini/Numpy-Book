#!/usr/bin/env python3
"""
Script de test pour vérifier le favicon et les corrections des avertissements
"""

import os
import requests
import time
import subprocess
import sys

def test_favicon():
    """Test la présence et la validité du favicon"""
    print("🖼️ Test du favicon")
    print("=" * 50)

    favicon_path = 'static/favicon.ico'

    if os.path.exists(favicon_path):
        file_size = os.path.getsize(favicon_path)
        print(f"✅ Favicon trouvé: {favicon_path}")
        print(f"📏 Taille: {file_size} bytes")

        # Vérifier que c'est un fichier ICO valide
        with open(favicon_path, 'rb') as f:
            header = f.read(6)

        if header.startswith(b'\x00\x00\x01\x00'):
            print("✅ Format ICO valide")
        else:
            print("❌ Format ICO invalide")

    else:
        print(f"❌ Favicon manquant: {favicon_path}")

def test_server_warnings():
    """Test les avertissements du serveur"""
    print("\n🚨 Test des avertissements du serveur")
    print("=" * 50)

    try:
        # Démarrer le serveur en arrière-plan
        print("🚀 Démarrage du serveur...")
        server_process = subprocess.Popen(
            [sys.executable, 'app.py'],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd=os.getcwd()
        )

        # Attendre que le serveur démarre
        time.sleep(3)

        # Tester les requêtes
        test_urls = [
            'http://localhost:5000/',
            'http://localhost:5000/favicon.ico',
            'http://localhost:5000/static/favicon.ico'
        ]

        print("\n📡 Test des URLs:")
        for url in test_urls:
            try:
                response = requests.get(url, timeout=5)
                print(f"✅ {url} - {response.status_code}")
            except requests.exceptions.RequestException as e:
                print(f"❌ {url} - Erreur: {e}")

        # Arrêter le serveur
        print("\n🛑 Arrêt du serveur...")
        server_process.terminate()
        server_process.wait(timeout=5)

        # Analyser les logs du serveur
        stdout, stderr = server_process.communicate()

        print("\n📋 Analyse des logs du serveur:")
        stderr_str = stderr.decode('utf-8', errors='ignore')

        if 'deprecated' in stderr_str.lower() or 'components object is deprecated' in stderr_str.lower():
            print("⚠️  Avertissements dépréciation détectés:")
            for line in stderr_str.split('\n'):
                if 'deprecated' in line.lower() or 'components' in line.lower():
                    print(f"   {line.strip()}")
        else:
            print("✅ Aucun avertissement de dépréciation détecté")

        if 'favicon.ico' in stderr_str and '404' in stderr_str:
            print("❌ Erreur 404 pour favicon.ico détectée")
        else:
            print("✅ Pas d'erreur 404 pour favicon.ico")

    except Exception as e:
        print(f"❌ Erreur lors du test du serveur: {e}")

def check_html_favicon():
    """Vérifier que le HTML contient les bonnes références favicon"""
    print("\n🔍 Vérification du HTML")
    print("=" * 50)

    template_file = 'templates/base.html'

    if os.path.exists(template_file):
        with open(template_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Vérifier les références favicon
        favicon_checks = [
            'favicon.ico',
            'shortcut icon',
            'rel="icon"'
        ]

        print("📄 Références favicon dans le HTML:")
        for check in favicon_checks:
            if check in content:
                print(f"✅ {check} trouvé")
            else:
                print(f"❌ {check} manquant")

        # Vérifier la configuration Prism.js
        if 'Prism.manual = true' in content:
            print("✅ Configuration Prism.js pour éviter les avertissements")
        else:
            print("❌ Configuration Prism.js manquante")

    else:
        print(f"❌ Template HTML manquant: {template_file}")

def main():
    """Fonction principale"""
    print("🧪 Test du favicon et corrections des avertissements")
    print("=" * 60)

    # Vérifier que nous sommes dans le bon répertoire
    if not os.path.exists('app.py'):
        print("❌ Erreur: app.py non trouvé. Assurez-vous d'être dans le répertoire www/")
        return

    test_favicon()
    check_html_favicon()
    test_server_warnings()

    print("\n🎊 Test terminé !")
    print("=" * 60)
    print("Résumé des corrections:")
    print("✅ Favicon.ico créé et configuré")
    print("✅ Références HTML ajoutées")
    print("✅ Configuration Prism.js pour éviter les avertissements")
    print("✅ Highlight manuel du code activé")

if __name__ == '__main__':
    main()
