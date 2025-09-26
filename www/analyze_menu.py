#!/usr/bin/env python3
"""
Analyse du menu rendu par le serveur Flask
"""

import requests
from bs4 import BeautifulSoup

def analyze_menu():
    """Analyser la structure du menu"""
    print("🔍 Analyse détaillée du menu latéral")
    print("=" * 50)

    try:
        # Récupérer la page d'accueil
        response = requests.get('http://localhost:5000/')
        print(f"📄 Page d'accueil: {response.status_code}")

        if response.status_code != 200:
            print("❌ Erreur HTTP")
            return

        # Analyser avec BeautifulSoup
        soup = BeautifulSoup(response.text, 'html.parser')

        # Vérifier la sidebar
        sidebar = soup.find('nav', class_='sidebar')
        if not sidebar:
            print("❌ Sidebar non trouvée")
            print("HTML de début:", response.text[:300])
            return

        print("✅ Sidebar trouvée")

        # Analyser les liens de navigation principaux
        nav_links = sidebar.find_all('a', class_='nav-link')
        print(f"\n🔗 Liens de navigation principaux: {len(nav_links)}")

        for i, link in enumerate(nav_links):
            href = link.get('href', 'N/A')
            text = link.get_text().strip()
            classes = link.get('class', [])
            active = 'active' in classes
            print(f"  {i+1}. '{text}' -> {href} {'[ACTIVE]' if active else ''}")

        # Analyser les sections (accordéons)
        sections = sidebar.find_all('li', class_='menu-section')
        print(f"\n📂 Sections du menu: {len(sections)}")

        for i, section in enumerate(sections):
            section_link = section.find('a', class_='section-toggle')
            if section_link:
                section_text = section_link.get_text().strip()
                section_href = section_link.get('href', 'N/A')
                is_active = 'active' in section_link.get('class', [])
                print(f"  {i+1}. '{section_text}' -> {section_href} {'[ACTIVE]' if is_active else ''}")

                # Vérifier l'accordéon
                collapse = section.find('ul', class_='nav-submenu')
                if collapse:
                    is_open = 'show' in collapse.get('class', [])
                    sub_links = collapse.find_all('a', class_='chapter-link')
                    print(f"    └─ Accordéon: {'[OUVERT]' if is_open else '[FERMÉ]'} ({len(sub_links)} chapitres)")

                    # Afficher les chapitres
                    for j, chapter_link in enumerate(sub_links):
                        chapter_text = chapter_link.get_text().strip()
                        chapter_href = chapter_link.get('href', 'N/A')
                        is_chapter_active = 'active' in chapter_link.get('class', [])
                        print(f"      {j+1}. '{chapter_text}' -> {chapter_href} {'[ACTIVE]' if is_chapter_active else ''}")

        # Vérifier les éléments fixes (Accueil, À propos, Contact)
        fixed_items = []
        for item in ['Accueil', 'À propos', 'Contact']:
            link = sidebar.find('a', string=lambda text: text and item in text)
            if link:
                href = link.get('href', 'N/A')
                is_active = 'active' in link.get('class', [])
                fixed_items.append(f"{item} -> {href} {'[ACTIVE]' if is_active else ''}")

        print(f"\n🏠 Éléments fixes: {len(fixed_items)}")
        for item in fixed_items:
            print(f"  {item}")

        # Vérifier le champ de recherche
        search_input = sidebar.find('input', id='menuSearch')
        if search_input:
            print("\n✅ Champ de recherche trouvé")
            search_placeholder = search_input.get('placeholder', '')
            print(f"   Placeholder: '{search_placeholder}'")
        else:
            print("\n❌ Champ de recherche manquant")

        # Vérifier les scripts JavaScript
        scripts = soup.find_all('script')
        js_functions = []
        for script in scripts:
            if script.string:
                content = script.string
                if 'filterMenu' in content:
                    js_functions.append('filterMenu')
                if 'highlightText' in content:
                    js_functions.append('highlightText')
                if 'DOMContentLoaded' in content:
                    js_functions.append('DOMContentLoaded')

        print(f"\n💻 Fonctions JavaScript: {len(set(js_functions))}")
        for func in set(js_functions):
            print(f"  ✅ {func}")

        # Vérifier les erreurs potentielles
        if 'console.error' in response.text or 'Uncaught' in response.text:
            print("\n⚠️ Erreurs JavaScript détectées dans le HTML")

        print("\n✅ Analyse terminée")

    except Exception as e:
        print(f"❌ Erreur lors de l'analyse: {e}")
        import traceback
        traceback.print_exc()

def analyze_chapter_page():
    """Analyser une page de chapitre pour voir les états actifs"""
    print("\n📖 Analyse d'une page de chapitre")
    print("=" * 50)

    try:
        response = requests.get('http://localhost:5000/chapter/introduction/1.1')
        print(f"📄 Page chapitre: {response.status_code}")

        if response.status_code != 200:
            print("❌ Erreur HTTP")
            return

        soup = BeautifulSoup(response.text, 'html.parser')
        sidebar = soup.find('nav', class_='sidebar')

        if sidebar:
            # Vérifier les éléments actifs
            active_links = sidebar.find_all('a', class_=lambda classes: classes and 'active' in classes)
            print(f"🔴 Éléments actifs: {len(active_links)}")

            for link in active_links:
                text = link.get_text().strip()
                href = link.get('href', 'N/A')
                print(f"  ✅ '{text}' -> {href}")

            # Vérifier les accordéons ouverts
            open_collapses = sidebar.find_all('ul', class_=lambda classes: classes and 'show' in classes)
            print(f"📂 Accordéons ouverts: {len(open_collapses)}")

            for collapse in open_collapses:
                collapse_id = collapse.get('id', 'N/A')
                print(f"  📂 {collapse_id}")

        print("✅ Analyse chapitre terminée")

    except Exception as e:
        print(f"❌ Erreur: {e}")

if __name__ == '__main__':
    analyze_menu()
    analyze_chapter_page()
