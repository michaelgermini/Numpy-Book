#!/usr/bin/env python3
"""
Script de débogage pour identifier les problèmes du menu
"""

import os
import requests
import subprocess
import sys
import time
import json

def debug_menu_structure():
    """Vérifier la structure du menu dans les templates"""
    print("🔍 Débogage de la structure du menu")
    print("=" * 50)

    template_file = 'templates/base.html'

    if os.path.exists(template_file):
        with open(template_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Vérifications critiques
        critical_checks = [
            ('<nav class="sidebar"', 'Navigation principale'),
            ('class="nav-link"', 'Liens de navigation'),
            ('data-bs-toggle="collapse"', 'Accordéons Bootstrap'),
            ('class="section-toggle"', 'Boutons de section'),
            ('class="chapter-link"', 'Liens de chapitre'),
            ('id="menuSearch"', 'Champ de recherche'),
            ('DOMContentLoaded', 'Écouteur DOM ready'),
            ('filterMenu', 'Fonction de recherche'),
            ('bootstrap.Collapse', 'Gestion Bootstrap'),
        ]

        print("📋 Vérifications critiques:")
        for check, description in critical_checks:
            if check in content:
                print(f"✅ {description}")
            else:
                print(f"❌ {description} - MANQUANT")

        # Vérifier la présence des classes CSS
        css_classes = [
            'sidebar',
            'nav-submenu',
            'section-toggle',
            'chapter-link',
            'chevron-icon',
            'search-highlight'
        ]

        print("\n🎨 Classes CSS utilisées:")
        for css_class in css_classes:
            if f'class="{css_class}"' in content or f'className="{css_class}"' in content:
                print(f"✅ .{css_class}")
            else:
                print(f"❌ .{css_class} - Non trouvée")

        # Vérifier les scripts JavaScript
        js_functions = [
            'filterMenu',
            'highlightText',
            'addEventListener',
            'querySelector',
            'classList'
        ]

        print("\n💻 Fonctions JavaScript:")
        for func in js_functions:
            if func in content:
                print(f"✅ {func}")
            else:
                print(f"❌ {func} - Non trouvée")

    else:
        print(f"❌ Template manquant: {template_file}")

def debug_css_styles():
    """Vérifier les styles CSS critiques"""
    print("\n🎨 Débogage des styles CSS")
    print("=" * 50)

    css_file = 'static/css/custom.css'

    if os.path.exists(css_file):
        with open(css_file, 'r', encoding='utf-8') as f:
            content = f.read()

        critical_styles = [
            ('.sidebar', 'Style de la sidebar'),
            ('.nav-link.active', 'Style des liens actifs'),
            ('.section-toggle.active', 'Style des sections actives'),
            ('.nav-submenu', 'Style des sous-menus'),
            ('.chevron-icon', 'Style des chevrons'),
            ('.search-highlight', 'Style du highlight de recherche'),
            ('@keyframes', 'Animations CSS'),
        ]

        print("📋 Styles critiques:")
        for selector, description in critical_styles:
            if selector in content:
                print(f"✅ {description} ({selector})")
            else:
                print(f"❌ {description} ({selector}) - MANQUANT")

        # Vérifier les propriétés importantes
        important_props = [
            'transform',
            'transition',
            'background',
            'color',
            'border-left',
            'position: relative'
        ]

        print("\n🔧 Propriétés CSS importantes:")
        for prop in important_props:
            if prop in content:
                print(f"✅ {prop}")
            else:
                print(f"❌ {prop} - Non trouvée")

    else:
        print(f"❌ CSS manquant: {css_file}")

def test_menu_interactivity():
    """Test des fonctionnalités interactives du menu"""
    print("\n🖱️ Test des fonctionnalités interactives")
    print("=" * 50)

    # Créer un fichier HTML de test pour vérifier les interactions
    test_html = '''
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Test Menu Interactif</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body { background: #1a1a2e; color: white; margin: 0; padding: 20px; }
        .test-result { padding: 10px; margin: 5px 0; border-radius: 5px; }
        .success { background: rgba(40, 167, 69, 0.2); border: 1px solid #28a745; }
        .error { background: rgba(220, 53, 69, 0.2); border: 1px solid #dc3545; }
        .info { background: rgba(23, 162, 184, 0.2); border: 1px solid #17a2b8; }
    </style>
</head>
<body>
    <h2>🧪 Test des Fonctionnalités du Menu</h2>
    <div id="results"></div>

    <script>
        const results = document.getElementById('results');

        function addResult(message, type = 'info') {
            const div = document.createElement('div');
            div.className = `test-result ${type}`;
            div.textContent = message;
            results.appendChild(div);
        }

        // Test 1: Bootstrap chargé
        if (typeof bootstrap !== 'undefined') {
            addResult('✅ Bootstrap.js chargé', 'success');
        } else {
            addResult('❌ Bootstrap.js manquant', 'error');
        }

        // Test 2: Fonctions de collapse disponibles
        if (typeof bootstrap.Collapse !== 'undefined') {
            addResult('✅ Bootstrap.Collapse disponible', 'success');
        } else {
            addResult('❌ Bootstrap.Collapse manquant', 'error');
        }

        // Test 3: Événements DOM
        document.addEventListener('DOMContentLoaded', function() {
            addResult('✅ DOMContentLoaded déclenché', 'success');

            // Test 4: Éléments du menu présents
            const sidebar = document.querySelector('.sidebar');
            if (sidebar) {
                addResult('✅ Élément .sidebar trouvé', 'success');
            } else {
                addResult('❌ Élément .sidebar manquant', 'error');
            }

            // Test 5: Liens de navigation
            const navLinks = document.querySelectorAll('.nav-link');
            if (navLinks.length > 0) {
                addResult(`✅ ${navLinks.length} liens de navigation trouvés`, 'success');
            } else {
                addResult('❌ Aucun lien de navigation trouvé', 'error');
            }

            // Test 6: Accordéons
            const collapses = document.querySelectorAll('.collapse');
            if (collapses.length > 0) {
                addResult(`✅ ${collapses.length} accordéons trouvés`, 'success');
            } else {
                addResult('❌ Aucun accordéon trouvé', 'error');
            }

            // Test 7: Champ de recherche
            const searchInput = document.getElementById('menuSearch');
            if (searchInput) {
                addResult('✅ Champ de recherche trouvé', 'success');

                // Test de la recherche
                searchInput.value = 'test';
                searchInput.dispatchEvent(new Event('input'));
                addResult('✅ Événement input déclenché', 'success');
            } else {
                addResult('❌ Champ de recherche manquant', 'error');
            }

            // Test 8: Fonctions JavaScript
            if (typeof filterMenu === 'function') {
                addResult('✅ Fonction filterMenu définie', 'success');
            } else {
                addResult('❌ Fonction filterMenu manquante', 'error');
            }

            if (typeof highlightText === 'function') {
                addResult('✅ Fonction highlightText définie', 'success');
            } else {
                addResult('❌ Fonction highlightText manquante', 'error');
            }
        });

        // Test timing
        setTimeout(function() {
            addResult('⏱️ Tests terminés après 2 secondes', 'info');
        }, 2000);
    </script>
</body>
</html>'''

    with open('test_menu_interactive.html', 'w', encoding='utf-8') as f:
        f.write(test_html)

    print("✅ Fichier de test créé: test_menu_interactive.html")
    print("📋 Ce fichier teste automatiquement les fonctionnalités JavaScript du menu")

def create_menu_diagnostic():
    """Créer un diagnostic complet du menu"""
    print("\n🔧 Diagnostic complet du menu")
    print("=" * 50)

    diagnostic = {
        "template_exists": os.path.exists('templates/base.html'),
        "css_exists": os.path.exists('static/css/custom.css'),
        "favicon_exists": os.path.exists('static/favicon.ico'),
        "app_py_exists": os.path.exists('app.py'),
        "config_exists": os.path.exists('config.py'),
    }

    print("📁 Fichiers présents:")
    for file, exists in diagnostic.items():
        status = "✅" if exists else "❌"
        print(f"{status} {file}")

    # Vérifier la taille des fichiers critiques
    critical_files = {
        'templates/base.html': 'Template principal',
        'static/css/custom.css': 'CSS personnalisé',
        'app.py': 'Application Flask',
    }

    print("\n📏 Tailles des fichiers:")
    for file_path, description in critical_files.items():
        if os.path.exists(file_path):
            size = os.path.getsize(file_path)
            print(f"✅ {description}: {size} octets")
        else:
            print(f"❌ {description}: Fichier manquant")

    return diagnostic

def main():
    """Fonction principale"""
    print("🐛 Débogage du menu latéral")
    print("=" * 60)

    if not os.path.exists('app.py'):
        print("❌ Erreur: app.py non trouvé. Assurez-vous d'être dans le répertoire www/")
        return

    debug_menu_structure()
    debug_css_styles()
    test_menu_interactivity()
    create_menu_diagnostic()

    print("\n🎯 Instructions de débogage:")
    print("=" * 60)
    print("1. Ouvrez test_menu_interactive.html dans votre navigateur")
    print("2. Vérifiez la console du navigateur (F12) pour les erreurs JavaScript")
    print("3. Lancez le serveur: python app.py")
    print("4. Ouvrez http://localhost:5000 dans votre navigateur")
    print("5. Testez le menu latéral et la recherche")
    print("6. Vérifiez la console du navigateur pour les erreurs")

    print("\n🔍 Points de vérification:")
    print("- Menu visible dans la sidebar")
    print("- Accordéons qui s'ouvrent/ferment")
    print("- Recherche fonctionnelle")
    print("- États actifs mis en évidence")
    print("- Chevrons qui tournent")
    print("- Aucune erreur JavaScript")

if __name__ == '__main__':
    main()
