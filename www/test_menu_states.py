#!/usr/bin/env python3
"""
Test de la gestion des états actifs du menu
"""

import requests
from bs4 import BeautifulSoup

def test_menu_states():
    """Test des états actifs du menu sur différentes pages"""
    print("🔍 Test des états actifs du menu")
    print("=" * 50)

    test_cases = [
        ('http://localhost:5000/', 'Accueil', ['Accueil'], []),
        ('http://localhost:5000/chapter/introduction/1.1', 'Chapitre 1.1', ['Introduction à NumPy', 'Qu\'est-ce que NumPy ?'], ['introduction']),
        ('http://localhost:5000/chapter/tableaux/2.1', 'Chapitre 2.1', ['Les tableaux NumPy', 'Création de tableaux'], ['tableaux']),
        ('http://localhost:5000/about', 'À propos', ['À propos'], []),
        ('http://localhost:5000/contact', 'Contact', ['Contact'], [])
    ]

    for url, description, expected_active, expected_open in test_cases:
        try:
            response = requests.get(url, timeout=10)
            print(f"\n📄 Test: {description}")
            print(f"   URL: {url}")
            print(f"   Status: {response.status_code}")

            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                sidebar = soup.find('nav', class_='sidebar')

                if sidebar:
                    # Vérifier les éléments actifs
                    active_links = sidebar.find_all('a', class_=lambda x: x and 'active' in x)
                    active_texts = [link.get_text().strip() for link in active_links]

                    print(f"   ✅ Éléments actifs trouvés: {len(active_links)}")
                    for text in active_texts:
                        print(f"      🔴 '{text}'")

                    # Vérifier les accordéons ouverts
                    open_collapses = sidebar.find_all('ul', class_=lambda x: x and 'show' in x)
                    open_ids = [collapse.get('id', '') for collapse in open_collapses]

                    print(f"   📂 Accordéons ouverts: {len(open_collapses)}")
                    for collapse_id in open_ids:
                        print(f"      📂 {collapse_id}")

                    # Validation
                    active_match = all(text in active_texts for text in expected_active)
                    open_match = all(acc_id in open_ids for acc_id in expected_open)

                    if active_match and open_match:
                        print("   ✅ États corrects")
                    else:
                        print("   ❌ États incorrects")
                        print(f"      Attendu actif: {expected_active}")
                        print(f"      Trouvé actif: {active_texts}")
                        print(f"      Attendu ouvert: {expected_open}")
                        print(f"      Trouvé ouvert: {open_ids}")

                else:
                    print("   ❌ Sidebar non trouvée")

            else:
                print(f"   ❌ Erreur HTTP: {response.status_code}")

        except Exception as e:
            print(f"   ❌ Erreur: {e}")

    print("\n🎯 Tests terminés")

def test_menu_click_simulation():
    """Test de simulation des clics sur le menu"""
    print("\n🖱️ Test de simulation des clics")
    print("=" * 50)

    # Ce test vérifierait le JavaScript, mais comme nous ne pouvons pas
    # exécuter du JavaScript côté serveur, nous vérifions juste
    # que les bonnes classes et attributs sont présents

    response = requests.get('http://localhost:5000/')
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')

        # Vérifier que le JavaScript de gestion des états est présent
        scripts = soup.find_all('script')
        js_functions = []
        for script in scripts:
            if script.string:
                content = script.string
                if 'clearAllActiveStates' in content:
                    js_functions.append('clearAllActiveStates')
                if 'initializeActiveStates' in content:
                    js_functions.append('initializeActiveStates')
                if 'addEventListener' in content and 'click' in content:
                    js_functions.append('click_handlers')

        print("Fonctions JavaScript pour la gestion des états:")
        for func in js_functions:
            print(f"   ✅ {func}")

        if len(js_functions) >= 3:
            print("   ✅ Gestion des états JavaScript présente")
        else:
            print("   ❌ Gestion des états JavaScript manquante")

    print("\n💡 Note: Les vrais tests de clics nécessiteraient un navigateur avec JavaScript")

if __name__ == '__main__':
    test_menu_states()
    test_menu_click_simulation()
