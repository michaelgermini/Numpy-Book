#!/usr/bin/env python3
"""
Test de la syntaxe et du rendu du template
"""

import os
from jinja2 import Environment, FileSystemLoader, TemplateSyntaxError

def test_template():
    """Test du template base.html"""
    print("🧪 Test du template base.html")
    print("=" * 50)

    template_dir = 'templates'
    template_file = 'base.html'

    if not os.path.exists(os.path.join(template_dir, template_file)):
        print(f"❌ Template manquant: {template_dir}/{template_file}")
        return

    try:
        env = Environment(loader=FileSystemLoader(template_dir))
        template = env.get_template(template_file)
        print("✅ Template chargé avec succès")

        # Créer des objets mock pour le test
        class MockRequest:
            def __init__(self):
                self.endpoint = 'home'
                self.view_args = {}

        class MockUrlFor:
            def __call__(self, endpoint, **kwargs):
                if endpoint == 'static':
                    return f'/static/{kwargs.get("filename", "")}'
                return f'/{endpoint}'

        test_data = {
            'request': MockRequest(),
            'url_for': MockUrlFor(),
            'book_structure': {
                'introduction': {
                    'title': 'Introduction à NumPy',
                    'chapters': {
                        '1.1': {'title': 'Qu\'est-ce que NumPy ?', 'file': 'test.md'}
                    }
                }
            }
        }

        rendered = template.render(**test_data)
        print("✅ Template rendu avec succès")
        print(f"📏 Longueur du rendu: {len(rendered)} caractères")

        # Tests spécifiques du menu
        menu_checks = [
            ('class="sidebar"', 'Sidebar principale'),
            ('class="nav-link"', 'Liens de navigation'),
            ('data-bs-toggle="collapse"', 'Boutons d\'accordéon'),
            ('id="menuSearch"', 'Champ de recherche'),
            ('class="section-toggle"', 'Boutons de section'),
            ('class="chapter-link"', 'Liens de chapitre'),
            ('class="chevron-icon"', 'Icônes chevron'),
        ]

        print("\n📋 Éléments du menu dans le rendu:")
        for check, description in menu_checks:
            if check in rendered:
                print(f"✅ {description}")
            else:
                print(f"❌ {description} - MANQUANT")

        # Vérifier les structures HTML
        html_checks = [
            ('<nav class="sidebar"', 'Navigation principale'),
            ('<ul class="nav flex-column"', 'Liste de navigation'),
            ('<li class="nav-item"', 'Éléments de liste'),
            ('<a class="nav-link"', 'Liens de navigation'),
        ]

        print("\n🏗️ Structure HTML:")
        for check, description in html_checks:
            if check in rendered:
                print(f"✅ {description}")
            else:
                print(f"❌ {description} - MANQUANT")

        return True

    except TemplateSyntaxError as e:
        print(f"❌ Erreur de syntaxe Jinja2:")
        print(f"   Ligne {e.lineno}: {e.message}")
        print(f"   Template: {template_file}")
        return False
    except Exception as e:
        print(f"❌ Erreur lors du test: {e}")
        return False

def test_css_classes():
    """Vérifier que les classes CSS sont bien définies"""
    print("\n🎨 Test des classes CSS")
    print("=" * 50)

    css_file = 'static/css/custom.css'

    if not os.path.exists(css_file):
        print(f"❌ Fichier CSS manquant: {css_file}")
        return

    with open(css_file, 'r', encoding='utf-8') as f:
        css_content = f.read()

    css_classes = [
        '.sidebar',
        '.nav-link.active',
        '.section-toggle.active',
        '.nav-submenu',
        '.chapter-link.active',
        '.chevron-icon',
        '.search-highlight',
    ]

    print("📋 Classes CSS définies:")
    for css_class in css_classes:
        if css_class in css_content:
            print(f"✅ {css_class}")
        else:
            print(f"❌ {css_class} - MANQUANT")

def main():
    """Fonction principale"""
    print("🔧 Test du système de templates")
    print("=" * 60)

    if not os.path.exists('templates'):
        print("❌ Dossier templates manquant")
        return

    success = test_template()
    test_css_classes()

    if success:
        print("\n✅ Template valide et fonctionnel")
        print("\n🚀 Vous pouvez maintenant lancer le serveur:")
        print("   python app.py")
        print("   Puis ouvrir: http://localhost:5000")
    else:
        print("\n❌ Problèmes détectés dans le template")

if __name__ == '__main__':
    main()
