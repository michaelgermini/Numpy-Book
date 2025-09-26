#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Vérification complète du footer du site NumPy
"""
import requests
import time

def verifier_footer():
    print("🔍 VÉRIFICATION DU FOOTER NUMPY")
    print("=" * 50)

    try:
        # Attendre un peu et tester la connexion
        time.sleep(2)
        r = requests.get('http://localhost:5000/', timeout=10)

        if r.status_code == 200:
            print('✅ SERVEUR ACTIF')
            content = r.text

            # === ANALYSE DU FOOTER ===
            print('\n📋 ANALYSE DU FOOTER :')

            # 1. Présence du footer
            if 'footer' in content.lower():
                print('✅ Balise <footer> présente')
            else:
                print('❌ Aucun footer détecté')

            # 2. Structure des colonnes
            colonnes = ['col-lg-4', 'col-lg-2', 'col-lg-3', 'col-lg-3']
            print('\n🏗️ STRUCTURE DES COLONNES :')
            for i, col in enumerate(colonnes):
                if col in content:
                    print(f'   ✅ Colonne {i+1} ({col}) présente')
                else:
                    print(f'   ❌ Colonne {i+1} ({col}) manquante')

            # 3. Liens externes
            liens_externes = ['numpy.org', 'github.com']
            print('\n🔗 LIENS EXTERNES :')
            for lien in liens_externes:
                if lien in content:
                    print(f'   ✅ {lien} trouvé')
                else:
                    print(f'   ❌ {lien} manquant')

            # 4. Liens internes
            liens_internes = ['Accueil', 'Démarrer', 'Haut de page']
            print('\n🏠 LIENS INTERNES :')
            for lien in liens_internes:
                if lien in content:
                    print(f'   ✅ "{lien}" trouvé')
                else:
                    print(f'   ❌ "{lien}" manquant')

            # 5. Chapitres populaires
            chapitres_populaires = ['Qu\'est-ce que NumPy', 'Installation', 'Création de tableaux']
            print('\n⭐ CHAPITRES POPULAIRES :')
            for chapitre in chapitres_populaires:
                if chapitre in content:
                    print(f'   ✅ "{chapitre}" trouvé')
                else:
                    print(f'   ❌ "{chapitre}" manquant')

            # 6. Informations techniques
            infos_techniques = ['Flask & Bootstrap', 'Version:', 'Français']
            print('\nℹ️ INFORMATIONS TECHNIQUES :')
            for info in infos_techniques:
                if info in content:
                    print(f'   ✅ "{info}" trouvé')
                else:
                    print(f'   ❌ "{info}" manquant')

            # 7. Copyright
            if 'Tous droits réservés' in content:
                print('\n©️ MENTION COPYRIGHT : ✅ Présente')
            else:
                print('\n©️ MENTION COPYRIGHT : ❌ Manquante')

            # 8. Icônes Bootstrap
            icones_bootstrap = ['bi bi-book', 'bi bi-house', 'bi bi-info-circle', 'bi bi-heart-fill']
            print('\n🎨 ICÔNES BOOTSTRAP :')
            for icone in icones_bootstrap:
                if icone in content:
                    print(f'   ✅ {icone}')
                else:
                    print(f'   ❌ {icone} manquante')

            # 9. Classes CSS Bootstrap
            classes_bootstrap = ['bg-dark', 'text-light', 'text-decoration-none', 'border-secondary']
            print('\n💅 CLASSES CSS :')
            for classe in classes_bootstrap:
                if classe in content:
                    print(f'   ✅ .{classe}')
                else:
                    print(f'   ❌ .{classe} manquante')

            # === ÉVALUATION GLOBALE ===
            print('\n🎯 ÉVALUATION GLOBALE :')

            # Compter les éléments réussis
            tests_reussis = 0
            tests_totaux = 0

            # Tests de présence
            tests_totaux += 1
            if 'footer' in content.lower():
                tests_reussis += 1

            # Tests de colonnes
            tests_totaux += len(colonnes)
            for col in colonnes:
                if col in content:
                    tests_reussis += 1

            # Tests de liens
            tests_totaux += len(liens_externes) + len(liens_internes)
            for lien in liens_externes + liens_internes:
                if lien in content:
                    tests_reussis += 1

            # Tests d'icônes
            tests_totaux += len(icones_bootstrap)
            for icone in icones_bootstrap:
                if icone in content:
                    tests_reussis += 1

            score = (tests_reussis / tests_totaux) * 100 if tests_totaux > 0 else 0

            print('.1f')
            print(f'   ✅ {tests_reussis}/{tests_totaux} éléments validés')

            if score >= 90:
                print('   🏆 FOOTER EXCELLENT !')
                print('   🌟 Tous les éléments sont présents et correctement configurés')
            elif score >= 75:
                print('   👍 FOOTER TRÈS BON !')
                print('   🔧 Quelques éléments mineurs peuvent être optimisés')
            elif score >= 50:
                print('   ⚠️ FOOTER CORRECT !')
                print('   💡 Quelques améliorations possibles')
            else:
                print('   ❌ FOOTER À AMÉLIORER !')
                print('   🔧 Corrections nécessaires')

            print('\n📱 RESPONSIVE DESIGN :')
            if 'col-md-6' in content and 'text-md-end' in content:
                print('   ✅ Design responsive détecté')
            else:
                print('   ❌ Design responsive incomplet')

            print('\n🎨 THÈME SOMBRE :')
            if 'bg-dark' in content and 'text-light' in content:
                print('   ✅ Thème sombre appliqué')
            else:
                print('   ❌ Thème sombre manquant')

            print('\n💡 CONSEILS POUR LE FOOTER :')
            print('   • Testez tous les liens pour vérifier qu\'ils fonctionnent')
            print('   • Vérifiez l\'affichage sur mobile (devrait être responsive)')
            print('   • Les icônes Bootstrap doivent s\'afficher correctement')
            print('   • Le thème sombre doit être cohérent avec le reste du site')

        else:
            print(f'❌ ERREUR SERVEUR : Code {r.status_code}')
            print('💡 Démarrez le serveur Flask : python app.py')

    except requests.exceptions.ConnectionError:
        print('❌ IMPOSSIBLE DE SE CONNECTER')
        print('💡 Démarrez le serveur Flask : python app.py')

    except Exception as e:
        print(f'❌ ERREUR INATTENDUE : {e}')

if __name__ == "__main__":
    verifier_footer()
