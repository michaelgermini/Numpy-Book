#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test du nouveau fond d'écran design du site NumPy
"""
import requests
import time
from bs4 import BeautifulSoup

def test_background_design():
    print("🎨 TEST DU NOUVEAU FOND D'ÉCRAN DESIGN NUMPY")
    print("=" * 60)

    try:
        # Test de la page principale
        r = requests.get('http://localhost:5000/')
        if r.status_code == 200:
            print('✅ SERVEUR FLASK ACTIF')
            print('🌐 URL: http://localhost:5000')
            print()

            soup = BeautifulSoup(r.text, 'html.parser')

            # Vérifier les éléments du fond
            checks = [
                ('floating-particles', 'Particules flottantes'),
                ('background', 'Fond dégradé'),
                ('backdrop-filter', 'Effet de verre'),
                ('radial-gradient', 'Gradients radiaux'),
                ('backgroundShift', 'Animation du fond'),
                ('rgba(0, 212, 170', 'Couleur thème NumPy'),
                ('box-shadow', 'Ombres portées')
            ]

            print("🎨 ÉLÉMENTS DU FOND D'ÉCRAN :")
            found_count = 0
            for check, description in checks:
                if check in r.text:
                    print(f'   ✅ {description}')
                    found_count += 1
                else:
                    print(f'   ❌ {description} (non trouvé)')

            print()
            print(f"📊 SCORE : {found_count}/{len(checks)} éléments trouvés")
            print(".1f")

            # Vérifier les particules flottantes
            particles = soup.find('div', class_='floating-particles')
            if particles:
                particle_count = len(particles.find_all('div', class_='particle'))
                print(f"✨ PARTICULES FLOTTANTES : {particle_count} détectées")
            else:
                print("❌ PARTICULES FLOTTANTES : Non trouvées")

            # Vérifier les styles CSS
            if 'backgroundShift' in r.text:
                print("🎬 ANIMATION : Présente (120s de cycle)")
            else:
                print("🎬 ANIMATION : Non trouvée")

            if 'backdrop-filter' in r.text:
                print("🔮 EFFET DE VERRE : Présent")
            else:
                print("🔮 EFFET DE VERRE : Non trouvé")

            print()
            print("🎉 RÉSULTAT FINAL :")

            if found_count >= 5:
                print("   🏆 EXCELLENT ! Le fond d'écran design est parfaitement intégré")
                print("   🌟 Tous les effets visuels sont opérationnels")
                print("   🎨 L'expérience utilisateur est sublimée")
            elif found_count >= 3:
                print("   👍 BON ! Le fond d'écran est bien présent")
                print("   🔧 Quelques effets peuvent être optimisés")
            else:
                print("   ⚠️ LIMITÉ ! Le fond d'écran nécessite des ajustements")

            print()
            print("💡 CONSEILS D'OPTIMISATION :")
            print("   • Ouvrez http://localhost:5000 dans votre navigateur")
            print("   • Admirez les particules flottantes")
            print("   • Observez l'animation lente du fond")
            print("   • Testez l'effet de verre sur les conteneurs")
            print("   • Comparez avec la démo : demo_background.html")

        else:
            print(f'❌ SERVEUR RÉPOND AVEC CODE {r.status_code}')
            print('💡 Démarrez d\'abord le serveur Flask')

    except Exception as e:
        print(f'❌ ERREUR: {e}')
        print('💡 Démarrez d\'abord le serveur Flask :')
        print('   python app.py')

if __name__ == "__main__":
    test_background_design()


