#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test complet du footer du site NumPy
"""
import requests
import time

def test_footer_complet():
    print("🔍 TEST COMPLET DU FOOTER NUMPY")
    print("=" * 60)

    try:
        r = requests.get('http://localhost:5000/')
        if r.status_code == 200:
            print('✅ SERVEUR FLASK ACTIF')
            print('🌐 URL: http://localhost:5000')
            print()

            content = r.text

            # Tests du footer
            footer_checks = [
                ('footer', 'Balise footer présente'),
                ('bg-dark', 'Thème sombre appliqué'),
                ('text-light', 'Texte clair'),
                ('Livre NumPy', 'Titre principal'),
                ('Navigation', 'Section navigation'),
                ('Chapitres populaires', 'Section chapitres'),
                ('Informations', 'Section informations'),
                ('numpy.org', 'Lien site officiel'),
                ('github.com', 'Lien GitHub'),
                ('Copyright', 'Mention copyright'),
                ('Flask & Bootstrap', 'Technologies mentionnées'),
                ('Français', 'Langue française'),
                ('heart-fill', 'Icône cœur')
            ]

            print("📋 ÉLÉMENTS DU FOOTER :")
            score = 0
            for check, description in footer_checks:
                if check.lower() in content.lower():
                    print(f'   ✅ {description}')
                    score += 1
                else:
                    print(f'   ❌ {description} (manquant)')

            print()
            print(f"📊 SCORE DU FOOTER : {score}/{len(footer_checks)} éléments trouvés")
            print(".1f")

            # Tests des liens
            if 'href=' in content:
                links = content.count('href=')
                print(f"🔗 NOMBRE DE LIENS : {links}")

            # Tests des icônes Bootstrap
            if 'bi bi-' in content:
                icons = content.count('bi bi-')
                print(f"🎨 ICÔNES BOOTSTRAP : {icons}")

            # Tests de la structure responsive
            responsive_checks = [
                ('col-lg-', 'Colonnes large'),
                ('col-md-', 'Colonnes medium'),
                ('text-md-end', 'Alignement responsive'),
                ('d-flex', 'Flexbox utilisé')
            ]

            print()
            print("📱 STRUCTURE RESPONSIVE :")
            responsive_score = 0
            for check, description in responsive_checks:
                if check in content:
                    print(f'   ✅ {description}')
                    responsive_score += 1
                else:
                    print(f'   ❌ {description}')

            print()
            print(f"📱 SCORE RESPONSIVE : {responsive_score}/{len(responsive_checks)}")

            # Tests des styles CSS
            css_checks = [
                ('border-secondary', 'Bordures secondaires'),
                ('text-decoration-none', 'Liens sans soulignement'),
                ('mt-3', 'Marges top'),
                ('mb-3', 'Marges bottom')
            ]

            print()
            print("🎨 STYLES CSS :")
            css_score = 0
            for check, description in css_checks:
                if check in content:
                    print(f'   ✅ {description}')
                    css_score += 1
                else:
                    print(f'   ⚠️  {description}')

            print()
            print(f"🎨 SCORE CSS : {css_score}/{len(css_checks)}")

            # Évaluation globale
            print()
            print("🎯 ÉVALUATION GLOBALE :")

            total_score = score + responsive_score + css_score
            max_score = len(footer_checks) + len(responsive_checks) + len(css_checks)

            if total_score >= max_score * 0.9:
                print("   🏆 EXCELLENT ! Footer parfaitement configuré")
                print("   🌟 Tous les éléments sont présents et fonctionnels")
                print("   📱 Design responsive impeccable")
                print("   🎨 Styles cohérents et professionnels")
            elif total_score >= max_score * 0.7:
                print("   👍 TRÈS BON ! Footer bien configuré")
                print("   🔧 Quelques optimisations mineures possibles")
            else:
                print("   ⚠️ À AMÉLIORER ! Footer nécessite des ajustements")
                print("   💡 Vérifiez les éléments manquants ci-dessus")

            print()
            print("💡 CONSEILS D'UTILISATION :")
            print("   • Ouvrez http://localhost:5000 dans votre navigateur")
            print("   • Testez les liens du footer (ils doivent s'ouvrir)")
            print("   • Vérifiez l'affichage sur mobile (menu hamburger)")
            print("   • Testez la navigation vers les chapitres populaires")

        else:
            print(f'❌ SERVEUR RÉPOND AVEC CODE {r.status_code}')
            print('💡 Démarrez d\'abord le serveur Flask')

    except Exception as e:
        print(f'❌ ERREUR: {e}')
        print('💡 Démarrez d\'abord le serveur Flask :')
        print('   python app.py')

if __name__ == "__main__":
    test_footer_complet()