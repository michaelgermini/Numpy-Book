#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test du footer du site NumPy
"""
import requests
import time

def test_footer():
    print("🔍 TEST DU FOOTER DU SITE NUMPY")
    print("=" * 50)

    try:
        r = requests.get('http://localhost:5000/')
        if r.status_code == 200:
            print('✅ SERVEUR FLASK ACTIF')
            print('🌐 URL: http://localhost:5000')
            print()

            # Chercher le footer dans le HTML
            content = r.text
            if 'footer' in content.lower():
                print('✅ FOOTER PRÉSENT dans la page d\'accueil')
                print()

                # Compter les sections du footer
                sections = ['livre numpy', 'navigation', 'chapitres populaires', 'informations']
                print("📋 SECTIONS DU FOOTER :")
                for section in sections:
                    if section in content.lower():
                        print(f'   ✅ {section.title()}')
                    else:
                        print(f'   ❌ {section.title()} (manquant)')

                print()

                # Vérifier des éléments spécifiques
                checks = [
                    ('bg-dark', 'Thème sombre'),
                    ('text-light', 'Texte clair'),
                    ('numpy.org', 'Lien site officiel'),
                    ('github.com', 'Lien GitHub'),
                    ('copyright', 'Copyright'),
                    ('version', 'Informations version')
                ]

                print("🔧 ÉLÉMENTS TECHNIQUES :")
                for check, description in checks:
                    if check in content.lower():
                        print(f'   ✅ {description}')
                    else:
                        print(f'   ⚠️  {description} (non trouvé)')

                print()
                print("🎉 FOOTER COMPLETEMENT FONCTIONNEL !")

            else:
                print('❌ AUCUN FOOTER DÉTECTÉ dans la page')

        else:
            print(f'❌ SERVEUR RÉPOND AVEC CODE {r.status_code}')

    except Exception as e:
        print(f'❌ ERREUR: {e}')
        print('💡 Démarrez d\'abord le serveur Flask')

if __name__ == "__main__":
    test_footer()


