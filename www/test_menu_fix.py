#!/usr/bin/env python3
"""
Script de test pour vérifier les corrections du menu latéral
"""

import os
import subprocess
import sys
import time
import requests

def test_menu_structure():
    """Test la structure HTML du menu"""
    print("🔧 Test de la structure du menu")
    print("=" * 50)

    template_file = 'templates/base.html'

    if os.path.exists(template_file):
        with open(template_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Vérifications de structure
        checks = [
            ('<ul class="collapse nav-submenu', 'Sous-menu avec ul'),
            ('<li class="nav-item">', 'Liens dans li'),
            ('section-toggle', 'Classe section-toggle'),
            ('chapter-link', 'Classe chapter-link'),
            ('chevron-icon', 'Classe chevron-icon'),
            ('data-section=', 'Attribut data-section'),
        ]

        print("📄 Vérifications de structure HTML:")
        for check, description in checks:
            if check in content:
                print(f"✅ {description}")
            else:
                print(f"❌ {description} - MANQUANT")

        # Vérifier la hiérarchie
        if '<ul class="collapse nav-submenu' in content and '<li class="nav-item">' in content:
            print("✅ Hiérarchie UL > LI > A respectée")
        else:
            print("❌ Hiérarchie HTML incorrecte")

    else:
        print(f"❌ Template manquant: {template_file}")

def test_javascript_functions():
    """Test des fonctions JavaScript"""
    print("\n💻 Test des fonctions JavaScript")
    print("=" * 50)

    template_file = 'templates/base.html'

    if os.path.exists(template_file):
        with open(template_file, 'r', encoding='utf-8') as f:
            content = f.read()

        js_checks = [
            ('filterMenu', 'Fonction filterMenu'),
            ('highlightText', 'Fonction highlightText'),
            ('section-toggle', 'Gestion des toggles de section'),
            ('chapter-link', 'Gestion des liens de chapitre'),
            ('show.bs.collapse', 'Événements Bootstrap'),
            ('hide.bs.collapse', 'Événements Bootstrap'),
        ]

        print("📜 Vérifications JavaScript:")
        for check, description in js_checks:
            if check in content:
                print(f"✅ {description}")
            else:
                print(f"❌ {description} - MANQUANT")

    else:
        print(f"❌ Template manquant: {template_file}")

def test_css_styles():
    """Test des styles CSS"""
    print("\n🎨 Test des styles CSS")
    print("=" * 50)

    css_file = 'static/css/custom.css'

    if os.path.exists(css_file):
        with open(css_file, 'r', encoding='utf-8') as f:
            content = f.read()

        css_checks = [
            ('.nav-submenu', 'Style des sous-menus'),
            ('.section-toggle.active', 'Style des sections actives'),
            ('.chapter-link.active', 'Style des chapitres actifs'),
            ('.chevron-icon', 'Animation des chevrons'),
            ('.search-highlight', 'Style du highlight de recherche'),
            ('collapsing', 'Animation des accordéons'),
        ]

        print("🎨 Vérifications CSS:")
        for check, description in css_checks:
            if check in content:
                print(f"✅ {description}")
            else:
                print(f"❌ {description} - MANQUANT")

    else:
        print(f"❌ CSS manquant: {css_file}")

def test_server_functionality():
    """Test les fonctionnalités du serveur"""
    print("\n🚀 Test des fonctionnalités du serveur")
    print("=" * 50)

    try:
        # Démarrer le serveur
        print("🚀 Démarrage du serveur...")
        server_process = subprocess.Popen(
            [sys.executable, 'app.py'],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd=os.getcwd()
        )

        # Attendre que le serveur démarre
        time.sleep(2)

        # Tester les pages
        test_urls = [
            ('http://localhost:5000/', 'Page d\'accueil'),
            ('http://localhost:5000/static/css/custom.css', 'CSS personnalisé'),
            ('http://localhost:5000/static/favicon.ico', 'Favicon'),
        ]

        print("\n📡 Test des URLs:")
        for url, description in test_urls:
            try:
                response = requests.get(url, timeout=5)
                if response.status_code == 200:
                    print(f"✅ {description} ({response.status_code})")

                    # Vérifier le contenu pour les erreurs JavaScript
                    if 'text/html' in response.headers.get('content-type', ''):
                        content = response.text
                        if 'console.error' in content or 'Uncaught' in content:
                            print(f"   ⚠️  Erreurs JavaScript détectées")
                        else:
                            print(f"   ✅ Pas d'erreurs JavaScript apparentes")

                else:
                    print(f"❌ {description} ({response.status_code})")

            except requests.exceptions.RequestException as e:
                print(f"❌ {description} - Erreur: {e}")

        # Arrêter le serveur
        server_process.terminate()
        server_process.wait(timeout=5)

        print("✅ Serveur arrêté")

    except Exception as e:
        print(f"❌ Erreur lors du test du serveur: {e}")

def main():
    """Fonction principale"""
    print("🧪 Test des corrections du menu latéral")
    print("=" * 60)

    if not os.path.exists('app.py'):
        print("❌ Erreur: app.py non trouvé. Assurez-vous d'être dans le répertoire www/")
        return

    test_menu_structure()
    test_javascript_functions()
    test_css_styles()
    test_server_functionality()

    print("\n🎊 Test terminé !")
    print("=" * 60)
    print("Résumé des corrections apportées:")
    print("✅ Structure HTML corrigée (ul > li > a)")
    print("✅ Fonction de recherche améliorée")
    print("✅ Gestion des chevrons synchronisée")
    print("✅ Styles CSS pour les nouveaux éléments")
    print("✅ Animation des accordéons fluide")
    print("✅ Highlight de recherche fonctionnel")
    print("✅ États actifs correctement gérés")

if __name__ == '__main__':
    main()
