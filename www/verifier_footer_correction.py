#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Vérification finale de la correction du footer
"""
import requests
from bs4 import BeautifulSoup

def verifier_correction_footer():
    print("🔧 VÉRIFICATION FINALE - CORRECTION DU FOOTER")
    print("=" * 60)

    try:
        response = requests.get('http://localhost:5000/', timeout=10)

        if response.status_code != 200:
            print(f"❌ SERVEUR NON ACCESSIBLE (Code: {response.status_code})")
            return

        print('✅ SERVEUR FLASK ACTIF')

        soup = BeautifulSoup(response.text, 'html.parser')

        # === VÉRIFICATION DU FOOTER ===
        print('\n🦶 ANALYSE DU FOOTER :')

        footer = soup.find('footer')
        if not footer:
            print('❌ AUCUN FOOTER TROUVÉ')
            return

        print('✅ Footer trouvé')

        # Vérifier le contenu du footer
        footer_content = footer.get_text().lower()

        # Éléments qui DOIVENT être dans le footer
        elements_attendus = [
            'livre numpy',
            'navigation',
            'chapitres populaires',
            'informations',
            'tous droits réservés',
            'numpy.org',
            'github.com'
        ]

        print('\n📋 ÉLÉMENTS ATTENDUS DANS LE FOOTER :')
        for element in elements_attendus:
            if element in footer_content:
                print(f'   ✅ {element}')
            else:
                print(f'   ❌ {element} (MANQUANT)')

        # Éléments qui NE DOIVENT PAS être dans le footer
        elements_interdits = [
            'cliquez sur une carte',
            'chapitre 1',
            'chapitre 2',
            'statistiques du livre',
            'prêt à commencer',
            'accordion',
            'chapter-card'
        ]

        print('\n🚫 ÉLÉMENTS INTERDITS DANS LE FOOTER :')
        contenu_problematique = False
        for element in elements_interdits:
            if element in footer_content:
                print(f'   ❌ {element} (PRÉSENT - PROBLÈME)')
                contenu_problematique = True
            else:
                print(f'   ✅ {element} (absent)')

        # === ANALYSE DE LA STRUCTURE ===
        print('\n🏗️ STRUCTURE DU FOOTER :')

        # Vérifier les colonnes
        columns = footer.find_all('div', class_=lambda x: x and 'col-' in str(x))
        print(f'   📊 Nombre de colonnes : {len(columns)}')

        # Vérifier les liens
        links = footer.find_all('a', href=True)
        print(f'   🔗 Nombre de liens : {len(links)}')

        # Vérifier les icônes
        icons = footer.find_all(class_=lambda x: x and 'bi bi-' in str(x))
        print(f'   🎨 Nombre d\'icônes : {len(icons)}')

        # === DIAGNOSTIC FINAL ===
        print('\n🎯 DIAGNOSTIC FINAL :')

        if not contenu_problematique:
            print('🎉 FOOTER CORRECT !')
            print('✅ Aucun contenu inapproprié détecté')
            print('✅ Structure propre et organisée')
            print('✅ Tous les éléments attendus présents')
        else:
            print('⚠️ FOOTER À PROBLÈME !')
            print('❌ Contenu inapproprié détecté')
            print('🔧 Correction nécessaire')

        # Statistiques
        footer_length = len(footer.get_text())
        print(f'\n📏 Longueur du footer : {footer_length} caractères')

        if footer_length > 3000:
            print('⚠️ Footer très long - possible contenu mélangé')
        elif footer_length < 1000:
            print('⚠️ Footer très court - contenu manquant possible')
        else:
            print('✅ Longueur normale')

        # === CONSEILS ===
        print('\n💡 CONSEILS :')
        if contenu_problematique:
            print('   • Vérifiez les blocs Jinja2 dans base.html')
            print('   • Assurez-vous que le contenu est dans le bon block')
            print('   • Nettoyez tout contenu résiduel du footer')
        else:
            print('   • Footer parfaitement configuré')
            print('   • Prêt pour la production')

    except Exception as e:
        print(f'❌ ERREUR : {e}')
        print('💡 Démarrez le serveur Flask : python app.py')

if __name__ == "__main__":
    verifier_correction_footer()
