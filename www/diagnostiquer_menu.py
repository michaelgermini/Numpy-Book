#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Diagnostic complet du menu du site NumPy
"""
import requests
import json
from bs4 import BeautifulSoup

def diagnostiquer_menu():
    print("🔍 DIAGNOSTIC COMPLET DU MENU NUMPY")
    print("=" * 60)

    try:
        # Test de la page d'accueil
        response = requests.get('http://localhost:5000/')
        if response.status_code != 200:
            print(f"❌ SERVEUR NON ACCESSIBLE (Code: {response.status_code})")
            print("💡 Démarrez d'abord le serveur Flask : python app.py")
            return

        print('✅ SERVEUR FLASK ACTIF')
        soup = BeautifulSoup(response.text, 'html.parser')

        # === DIAGNOSTIC DE LA STRUCTURE ===
        print("\n📋 STRUCTURE DU MENU :")

        # Vérifier la sidebar
        sidebar = soup.find('nav', class_='sidebar')
        if sidebar:
            print("   ✅ Sidebar trouvée")

            # Compter les éléments du menu
            nav_items = sidebar.find_all('li', class_='nav-item')
            print(f"   📊 Nombre d'éléments de menu : {len(nav_items)}")

            # Vérifier les sections
            menu_sections = sidebar.find_all('li', class_='menu-section')
            print(f"   📁 Nombre de sections : {len(menu_sections)}")

            # Lister les sections trouvées
            for i, section in enumerate(menu_sections[:5]):  # Limiter à 5 pour lisibilité
                toggle = section.find('a', class_='section-toggle')
                if toggle:
                    title = toggle.get_text(strip=True)
                    print(f"      {i+1}. {title}")

            if len(menu_sections) > 5:
                print(f"      ... et {len(menu_sections) - 5} autres sections")

        else:
            print("   ❌ Aucune sidebar trouvée")
            print("   💡 Vérifiez que le template base.html contient bien <nav class='sidebar'>")

        # === DIAGNOSTIC JAVASCRIPT ===
        print("\n💻 JAVASCRIPT :")

        # Vérifier que le fichier menu.js est chargé
        menu_js = soup.find('script', src=lambda x: x and 'menu.js' in x)
        if menu_js:
            print("   ✅ menu.js chargé")
        else:
            print("   ❌ menu.js non trouvé")
            print("   💡 Vérifiez que <script src='{{ url_for('static', filename='js/menu.js') }}'></script> est présent")

        # Vérifier Bootstrap
        bootstrap_js = soup.find('script', src=lambda x: x and 'bootstrap' in x and 'js' in x)
        if bootstrap_js:
            print("   ✅ Bootstrap JS chargé")
        else:
            print("   ❌ Bootstrap JS non trouvé")

        # === DIAGNOSTIC DES DONNÉES ===
        print("\n📊 DONNÉES DU MENU :")

        # Chercher des indices de données de menu dans le HTML
        menu_data_indicators = [
            'introduction', 'tableaux', 'indexation', 'operations',
            'fonctions', 'statistiques', 'manipulation', 'algebre'
        ]

        found_sections = 0
        for indicator in menu_data_indicators:
            if indicator in response.text.lower():
                found_sections += 1

        print(f"   📈 Sections de menu détectées : {found_sections}/{len(menu_data_indicators)}")

        if found_sections == 0:
            print("   ❌ Aucune donnée de menu trouvée")
            print("   💡 Vérifiez que BOOK_STRUCTURE est bien passé au template")
            print("   💡 Vérifiez que {% for section_key, section in book_structure.items() %} fonctionne")

        # === DIAGNOSTIC DES ACCORDÉONS ===
        print("\n📂 ACCORDÉONS :")

        collapses = soup.find_all(class_=lambda x: x and 'collapse' in x)
        print(f"   📊 Nombre d'accordéons : {len(collapses)}")

        # Vérifier les data-bs-toggle
        toggles = soup.find_all(attrs={'data-bs-toggle': 'collapse'})
        print(f"   🎯 Nombre de toggles : {len(toggles)}")

        # === DIAGNOSTIC DES LIENS ===
        print("\n🔗 LIENS DE NAVIGATION :")

        nav_links = soup.find_all('a', class_=lambda x: x and 'nav-link' in x)
        print(f"   🔗 Nombre de liens de navigation : {len(nav_links)}")

        # Vérifier quelques liens
        for i, link in enumerate(nav_links[:3]):
            href = link.get('href', '')
            text = link.get_text(strip=True)[:30]
            print(f"      {i+1}. {text} → {href}")

        # === DIAGNOSTIC DES ERREURS POTENTIELLES ===
        print("\n🚨 PROBLÈMES POTENTIELS :")

        issues = []

        # Vérifier les erreurs JavaScript dans la console (simulation)
        if 'console.error' in response.text:
            issues.append("Erreurs JavaScript détectées dans le HTML")

        if len(menu_sections) == 0:
            issues.append("Aucune section de menu trouvée")

        if len(nav_links) < 5:
            issues.append("Très peu de liens de navigation")

        if not sidebar:
            issues.append("Sidebar manquante")

        if found_sections == 0:
            issues.append("Données de menu non chargées")

        if issues:
            for issue in issues:
                print(f"   ❌ {issue}")
        else:
            print("   ✅ Aucun problème majeur détecté")

        # === RECOMMANDATIONS ===
        print("\n💡 RECOMMANDATIONS :")

        if len(menu_sections) == 0:
            print("   🔧 Vérifiez la variable 'book_structure' dans les templates")
            print("   🔧 Assurez-vous que BOOK_STRUCTURE est passé aux vues Flask")

        if found_sections == 0:
            print("   🔧 Vérifiez la boucle {% for section_key, section in book_structure.items() %}")
            print("   🔧 Debug : ajoutez {{ book_structure|tojson }} dans le template")

        if not bootstrap_js:
            print("   🔧 Ajoutez Bootstrap JS : <script src='https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/js/bootstrap.bundle.min.js'></script>")

        if not menu_js:
            print("   🔧 Ajoutez menu.js : <script src='{{ url_for('static', filename='js/menu.js') }}'></script>")

        print("\n🎯 RÉSULTAT FINAL :")

        success_rate = (len(menu_sections) > 0) + (found_sections > 0) + (len(nav_links) > 5) + (sidebar is not None)
        max_score = 4

        if success_rate == max_score:
            print("   🏆 MENU PARFAIT ! Tout fonctionne correctement")
        elif success_rate >= max_score * 0.75:
            print("   👍 MENU BON ! Quelques ajustements mineurs possibles")
        elif success_rate >= max_score * 0.5:
            print("   ⚠️ MENU MOYEN ! Nécessite des corrections")
        else:
            print("   ❌ MENU DÉFAILLANT ! Corrections urgentes nécessaires")

        print(".1f"
    except requests.exceptions.ConnectionError:
        print('❌ IMPOSSIBLE DE SE CONNECTER AU SERVEUR')
        print('💡 Démarrez d\'abord le serveur Flask :')
        print('   python app.py')

    except Exception as e:
        print(f'❌ ERREUR INATTENDUE: {e}')

if __name__ == "__main__":
    diagnostiquer_menu()
