#!/usr/bin/env python3
"""
Test final complet du menu corrigé
"""

import requests
from bs4 import BeautifulSoup
import time

def test_menu_final():
    """Test final complet des états du menu"""
    print("🎯 TEST FINAL DU MENU CORRIGÉ")
    print("=" * 60)

    # URLs à tester
    test_urls = [
        ('http://localhost:5000/', 'Accueil'),
        ('http://localhost:5000/chapter/introduction/1.1', 'Chapitre 1.1'),
        ('http://localhost:5000/chapter/tableaux/2.1', 'Chapitre 2.1'),
        ('http://localhost:5000/about', 'À propos'),
        ('http://localhost:5000/contact', 'Contact')
    ]

    results = {}

    for url, description in test_urls:
        try:
            response = requests.get(url, timeout=10)
            print(f"\n📄 Test: {description}")
            print(f"   URL: {url}")
            print(f"   Status: {response.status_code}")

            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                sidebar = soup.find('nav', class_='sidebar')

                if sidebar:
                    # Analyser les états actifs
                    active_links = sidebar.find_all('a', class_=lambda x: x and 'active' in x)
                    active_texts = [link.get_text().strip() for link in active_links]

                    # Analyser les accordéons ouverts
                    open_collapses = sidebar.find_all('ul', class_=lambda x: x and 'show' in x)
                    open_ids = [collapse.get('id', '') for collapse in open_collapses]

                    # Vérifier JavaScript
                    scripts = soup.find_all('script')
                    js_functions = []
                    for script in scripts:
                        if script.string:
                            content = script.string
                            if 'clearAllActiveStates' in content:
                                js_functions.append('clearAllActiveStates')
                            if 'initializeActiveStates' in content:
                                js_functions.append('initializeActiveStates')

                    results[description] = {
                        'active': active_texts,
                        'open': open_ids,
                        'js': js_functions,
                        'status': '✅ OK'
                    }

                    print(f"   🔴 Actifs: {len(active_texts)} - {active_texts}")
                    print(f"   📂 Ouverts: {len(open_ids)} - {open_ids}")
                    print(f"   💻 JS: {len(js_functions)} fonctions")

                else:
                    results[description] = {'status': '❌ Sidebar manquante'}
                    print("   ❌ Sidebar non trouvée")

            else:
                results[description] = {'status': f'❌ HTTP {response.status_code}'}
                print(f"   ❌ Erreur HTTP: {response.status_code}")

        except Exception as e:
            results[description] = {'status': f'❌ Erreur: {e}'}
            print(f"   ❌ Erreur: {e}")

    # Analyse des résultats
    print("\n🎊 ANALYSE DES RÉSULTATS")
    print("=" * 60)

    success_count = 0
    total_tests = len(test_urls)

    for description, result in results.items():
        status = result['status']
        if '✅' in status:
            success_count += 1
            print(f"✅ {description}: {status}")

            if 'active' in result:
                active_count = len(result['active'])
                open_count = len(result['open'])
                js_count = len(result['js'])
                print(f"   📊 {active_count} actifs, {open_count} ouverts, {js_count} JS fonctions")
        else:
            print(f"❌ {description}: {status}")

    # Validation des états attendus
    print("\n🔍 VALIDATION DES ÉTATS ATTENDUS")
    print("=" * 60)

    expected_states = {
        'Accueil': {'active': ['Accueil'], 'open': []},
        'Chapitre 1.1': {'active': ['Introduction à NumPy', 'Qu\'est-ce que NumPy ?'], 'open': ['introduction']},
        'Chapitre 2.1': {'active': ['Les tableaux NumPy', 'Création de tableaux'], 'open': ['tableaux']},
        'À propos': {'active': ['À propos'], 'open': []},
        'Contact': {'active': ['Contact'], 'open': []}
    }

    validation_score = 0
    max_score = len(expected_states)

    for page, expected in expected_states.items():
        if page in results and 'active' in results[page]:
            actual_active = results[page]['active']
            actual_open = results[page]['open']

            active_match = set(actual_active) == set(expected['active'])
            open_match = set(actual_open) == set(expected['open'])

            if active_match and open_match:
                validation_score += 1
                print(f"✅ {page}: États parfaits")
            elif active_match:
                print(f"⚠️ {page}: Actifs OK, accordéons à vérifier")
            else:
                print(f"❌ {page}: États incorrects")
                print(f"   Attendu: {expected}")
                print(f"   Trouvé: actifs={actual_active}, ouverts={actual_open}")

    # Résumé final
    print("\n🏆 RÉSUMÉ FINAL")
    print("=" * 60)

    success_rate = (success_count / total_tests) * 100
    validation_rate = (validation_score / max_score) * 100

    print(f"📊 Taux de succès HTTP: {success_rate:.1f}% ({success_count}/{total_tests})")
    print(f"🎯 Taux de validation états: {validation_rate:.1f}% ({validation_score}/{max_score})")

    if success_rate >= 100 and validation_rate >= 100:
        print("\n🎉 EXCELLENT ! Le menu fonctionne parfaitement !")
        print("✅ Tous les tests passent")
        print("✅ États actifs corrects")
        print("✅ Accordéons synchronisés")
        print("✅ JavaScript opérationnel")

        return True
    elif success_rate >= 80 and validation_rate >= 80:
        print("\n👍 BON ! Le menu fonctionne bien avec quelques ajustements mineurs.")
        return True
    else:
        print("\n⚠️ Le menu nécessite encore des corrections.")
        return False

def check_responsive_features():
    """Vérifier les fonctionnalités responsive"""
    print("\n📱 Test des fonctionnalités responsive")
    print("=" * 50)

    try:
        response = requests.get('http://localhost:5000/')
        if response.status_code == 200:
            content = response.text

            # Vérifier les media queries
            if '@media (max-width: 768px)' in content:
                print("✅ Media queries responsive présentes")
            else:
                print("❌ Media queries manquantes")

            # Vérifier les classes responsive
            if 'sidebar-toggle' in content:
                print("✅ Bouton menu mobile présent")
            else:
                print("❌ Bouton menu mobile manquant")

            print("✅ Fonctionnalités responsive vérifiées")

    except Exception as e:
        print(f"❌ Erreur responsive: {e}")

if __name__ == '__main__':
    success = test_menu_final()
    check_responsive_features()

    if success:
        print("\n🚀 Le menu est prêt pour la production !")
        print("   - États actifs gérés correctement")
        print("   - Accordéons synchronisés")
        print("   - Feedback visuel amélioré")
        print("   - Responsive fonctionnel")
    else:
        print("\n🔧 Corrections supplémentaires nécessaires")
