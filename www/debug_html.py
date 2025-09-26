#!/usr/bin/env python3
"""
Débogage de la structure HTML du menu
"""

import requests
from bs4 import BeautifulSoup

def debug_html_structure():
    """Analyser la vraie structure HTML générée"""
    print("🔍 Analyse de la structure HTML réelle")
    print("=" * 50)

    try:
        # Récupérer la page d'accueil
        response = requests.get('http://localhost:5000/')

        if response.status_code != 200:
            print(f"❌ Erreur HTTP: {response.status_code}")
            return

        soup = BeautifulSoup(response.text, 'html.parser')
        sidebar = soup.find('nav', class_='sidebar')

        if not sidebar:
            print("❌ Sidebar non trouvée")
            return

        print("✅ Sidebar trouvée")

        # Analyser la structure de la liste principale
        main_nav = sidebar.find('ul', class_='nav flex-column')

        if main_nav:
            print("\n📋 Analyse de la liste principale nav flex-column:")

            # Compter tous les éléments
            all_li = main_nav.find_all('li')
            all_ul = main_nav.find_all('ul')
            all_a = main_nav.find_all('a')

            print(f"Total <li>: {len(all_li)}")
            print(f"Total <ul>: {len(all_ul)}")
            print(f"Total <a>: {len(all_a)}")

            # Analyser les premiers éléments li
            print("\n🔍 Analyse des premiers éléments <li>:")

            for i, li in enumerate(all_li[:10]):  # Premiers 10
                classes = li.get('class', [])
                has_nested_ul = li.find('ul', recursive=False)
                has_a = li.find('a', recursive=False)

                print(f"LI {i+1}:")
                print(f"  Classes: {classes}")
                print(f"  A imbriqué: {has_a is not None}")
                print(f"  UL imbriqué: {has_nested_ul is not None}")

                if has_a:
                    a_tag = li.find('a', recursive=False)
                    a_text = a_tag.get_text().strip()[:40]
                    a_href = a_tag.get('href', '')
                    a_classes = a_tag.get('class', [])
                    print(f"  Texte lien: '{a_text}'")
                    print(f"  Href: {a_href}")
                    print(f"  Classes lien: {a_classes}")

                if has_nested_ul:
                    nested_ul = li.find('ul', recursive=False)
                    nested_classes = nested_ul.get('class', [])
                    nested_id = nested_ul.get('id', '')
                    nested_li_count = len(nested_ul.find_all('li', recursive=False))
                    print(f"  UL imbriqué - ID: {nested_id}, Classes: {nested_classes}")
                    print(f"  Nombre de LI dans UL imbriqué: {nested_li_count}")

                    # Analyser les li dans l'ul imbriqué
                    for j, nested_li in enumerate(nested_ul.find_all('li', recursive=False)[:3]):
                        nested_a = nested_li.find('a')
                        if nested_a:
                            nested_text = nested_a.get_text().strip()[:30]
                            nested_href = nested_a.get('href', '')
                            print(f"    LI imbriqué {j+1}: '{nested_text}' -> {nested_href}")

                print()

        else:
            print("❌ Liste principale 'nav flex-column' non trouvée")
            print("HTML de la sidebar:")
            print(sidebar.prettify()[:1000])

    except Exception as e:
        print(f"❌ Erreur: {e}")
        import traceback
        traceback.print_exc()

def check_template_rendering():
    """Vérifier comment le template est rendu"""
    print("\n🧪 Test du rendu du template")
    print("=" * 50)

    try:
        from jinja2 import Environment, FileSystemLoader

        # Simuler le contexte Flask
        class MockRequest:
            def __init__(self):
                self.endpoint = 'home'
                self.view_args = {}

        class MockUrlFor:
            def __call__(self, endpoint, **kwargs):
                if endpoint == 'static':
                    return f'/static/{kwargs.get("filename", "")}'
                return f'/{endpoint}'

        # Charger le template
        env = Environment(loader=FileSystemLoader('templates'))
        template = env.get_template('base.html')

        # Données de test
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

        # Rendre le template
        rendered = template.render(**test_data)

        # Analyser le rendu
        soup = BeautifulSoup(rendered, 'html.parser')
        sidebar = soup.find('nav', class_='sidebar')

        if sidebar:
            main_nav = sidebar.find('ul', class_='nav flex-column')
            if main_nav:
                li_elements = main_nav.find_all('li', recursive=False)
                print(f"Nombre d'éléments LI de premier niveau: {len(li_elements)}")

                for i, li in enumerate(li_elements):
                    has_section_toggle = li.find('a', class_='section-toggle')
                    has_chapter_link = li.find('a', class_='chapter-link')
                    has_nested_ul = li.find('ul', recursive=False)

                    print(f"LI {i+1}: section-toggle={has_section_toggle is not None}, chapter-link={has_chapter_link is not None}, nested-ul={has_nested_ul is not None}")

                    if has_section_toggle:
                        print("  → C'est un bouton de section")
                    elif has_chapter_link:
                        print("  → C'est un lien de chapitre")
                    else:
                        a_tag = li.find('a')
                        if a_tag:
                            text = a_tag.get_text().strip()
                            print(f"  → Élément fixe: '{text}'")

        print("✅ Test du template terminé")

    except Exception as e:
        print(f"❌ Erreur lors du test du template: {e}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    debug_html_structure()
    check_template_rendering()
