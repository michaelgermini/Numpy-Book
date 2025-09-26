#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Diagnostic des templates pour identifier le problème du footer
"""
import requests
from bs4 import BeautifulSoup

def diagnostiquer_templates():
    print("🔍 DIAGNOSTIC DES TEMPLATES - PROBLÈME FOOTER")
    print("=" * 60)

    try:
        response = requests.get('http://localhost:5000/', timeout=10)

        if response.status_code != 200:
            print(f"❌ SERVEUR NON ACCESSIBLE (Code: {response.status_code})")
            print("💡 Démarrez d'abord le serveur Flask")
            return

        print('✅ SERVEUR FLASK ACTIF')
        soup = BeautifulSoup(response.text, 'html.parser')

        # === ANALYSE DE LA STRUCTURE ===
        print('\n📋 ANALYSE DE LA STRUCTURE HTML :')

        # Vérifier les balises principales
        body = soup.find('body')
        if body:
            print('✅ Balise <body> trouvée')

            # Compter les div principales
            main_divs = body.find_all('div', recursive=False)
            print(f'📦 Nombre de div principales : {len(main_divs)}')

            for i, div in enumerate(main_divs[:3]):
                classes = div.get('class', [])
                if classes:
                    print(f'   {i+1}. <div class="{classes}">')

        # === RECHERCHE DU CONTENU PROBLÉMATIQUE ===
        print('\n🔍 RECHERCHE DU CONTENU PROBLÉMATIQUE :')

        problemes_detectes = []

        # Chercher les éléments qui devraient être dans index.html mais pas dans footer
        elements_problematiques = [
            ('Cliquez sur une carte', 'Contenu de page d\'accueil'),
            ('Statistiques du livre', 'Section statistiques'),
            ('Prêt à commencer', 'Call-to-action'),
            ('Chapitre 1', 'Carte de chapitre'),
            ('Chapitre 2', 'Carte de chapitre'),
            ('chapter-card', 'Classe CSS de carte'),
            ('accordion', 'Accordéon de structure')
        ]

        for element, description in elements_problematiques:
            if element.lower() in response.text.lower():
                print(f'   ❌ {description} trouvé dans le HTML ({element})')
                problemes_detectes.append(element)
            else:
                print(f'   ✅ {description} non trouvé ({element})')

        # === ANALYSE DU FOOTER ===
        print('\n🦶 ANALYSE DU FOOTER :')

        footer = soup.find('footer')
        if footer:
            print('✅ Footer trouvé dans le HTML')

            # Vérifier le contenu du footer
            footer_text = footer.get_text()
            if 'Livre NumPy' in footer_text:
                print('✅ Contenu normal du footer trouvé')
            else:
                print('❌ Contenu du footer anormal')

            # Vérifier la taille du footer
            footer_length = len(footer_text)
            print(f'📏 Longueur du texte du footer : {footer_length} caractères')

            if footer_length > 2000:
                print('⚠️ Footer très long - possible contenu mélangé')
            elif footer_length < 500:
                print('ℹ️ Footer normal')

        else:
            print('❌ Aucun footer trouvé dans le HTML')

        # === ANALYSE DU CONTENU PRINCIPAL ===
        print('\n📄 ANALYSE DU CONTENU PRINCIPAL :')

        main_content = soup.find('div', class_='main-content')
        if main_content:
            print('✅ Contenu principal trouvé')

            main_text = main_content.get_text()
            main_length = len(main_text)
            print(f'📏 Longueur du contenu principal : {main_length} caractères')

            if main_length < 1000:
                print('⚠️ Contenu principal très court - problème possible')

        else:
            print('❌ Contenu principal non trouvé')

        # === DIAGNOSTIC FINAL ===
        print('\n🎯 DIAGNOSTIC FINAL :')

        if problemes_detectes:
            print(f'❌ {len(problemes_detectes)} PROBLÈMES DÉTECTÉS :')
            for i, probleme in enumerate(problemes_detectes, 1):
                print(f'   {i}. {probleme}')

            print('\n💡 CAUSES POSSIBLES :')
            print('   • Template index.html rendu dans le footer')
            print('   • Problème de {% block content %} dans base.html')
            print('   • JavaScript qui modifie le DOM incorrectement')
            print('   • Erreur de syntaxe Jinja2')

            print('\n🔧 SOLUTIONS RECOMMANDÉES :')
            print('   1. Vérifier que {% block content %}{% endblock %} est correct dans base.html')
            print('   2. Vérifier que index.html étend bien base.html')
            print('   3. Vérifier la syntaxe Jinja2 dans les templates')
            print('   4. Examiner les scripts JavaScript qui modifient le DOM')

        else:
            print('✅ AUCUN PROBLÈME DÉTECTÉ')
            print('ℹ️ Le contenu semble normal')

        # === CONSEILS DE DEBUG ===
        print('\n🐛 CONSEILS DE DEBUG :')
        print('   • Ouvrez http://localhost:5000 dans le navigateur')
        print('   • Inspectez l\'élément footer avec les dev tools')
        print('   • Vérifiez la console pour les erreurs JavaScript')
        print('   • Comparez avec une sauvegarde connue du template')

    except requests.exceptions.ConnectionError:
        print('❌ IMPOSSIBLE DE SE CONNECTER AU SERVEUR')
        print('💡 Démarrez d\'abord le serveur Flask')

    except Exception as e:
        print(f'❌ ERREUR INATTENDUE : {e}')

if __name__ == "__main__":
    diagnostiquer_templates()
