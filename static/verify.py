#!/usr/bin/env python3
"""
SCRIPT DE VÉRIFICATION DES FICHIERS STATICS
Vérifie l'intégrité et la complétude des ressources statiques
"""

import os
import json
from pathlib import Path

def verify_file_exists(filepath, description):
    """Vérifie si un fichier existe"""
    if os.path.exists(filepath):
        size = os.path.getsize(filepath)
        print(f"✅ {description} : {filepath} ({size} bytes)")
        return True
    else:
        print(f"❌ {description} : {filepath} (MANQUANT)")
        return False

def verify_json_file(filepath, description):
    """Vérifie si un fichier JSON est valide"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        print(f"✅ {description} : {filepath} (JSON valide)")
        return True, data
    except json.JSONDecodeError as e:
        print(f"❌ {description} : {filepath} (JSON invalide: {e})")
        return False, None
    except FileNotFoundError:
        print(f"❌ {description} : {filepath} (Fichier non trouvé)")
        return False, None

def verify_css_file(filepath, description):
    """Vérifie si un fichier CSS existe et a du contenu"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        lines = len(content.split('\n'))
        print(f"✅ {description} : {filepath} ({lines} lignes)")
        return True
    except FileNotFoundError:
        print(f"❌ {description} : {filepath} (Fichier non trouvé)")
        return False

def verify_js_file(filepath, description):
    """Vérifie si un fichier JavaScript existe"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        lines = len(content.split('\n'))
        print(f"✅ {description} : {filepath} ({lines} lignes)")
        return True
    except FileNotFoundError:
        print(f"❌ {description} : {filepath} (Fichier non trouvé)")
        return False

def verify_svg_file(filepath, description):
    """Vérifie si un fichier SVG existe et contient du XML valide"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        if '<svg' in content and '</svg>' in content:
            print(f"✅ {description} : {filepath} (SVG valide)")
            return True
        else:
            print(f"⚠️ {description} : {filepath} (Contenu suspect)")
            return False
    except FileNotFoundError:
        print(f"❌ {description} : {filepath} (Fichier non trouvé)")
        return False

def main():
    """Fonction principale de vérification"""
    print("🚀 VÉRIFICATION DES RESSOURCES STATIQUES")
    print("=" * 50)

    static_dir = Path(".")
    all_good = True

    # Vérification des fichiers de configuration
    print("\n📋 CONFIGURATION :")
    config_ok, config_data = verify_json_file(static_dir / "config.json", "Configuration app")
    manifest_ok, manifest_data = verify_json_file(static_dir / "manifest.json", "Manifest PWA")

    if not config_ok or not manifest_ok:
        all_good = False

    # Vérification des fichiers CSS
    print("\n🎨 FEUILLES DE STYLE :")
    css_files = [
        ("css/custom.css", "CSS principal (thème sombre)"),
        ("css/print.css", "CSS d'impression")
    ]

    for filepath, description in css_files:
        if not verify_css_file(static_dir / filepath, description):
            all_good = False

    # Vérification des fichiers JavaScript
    print("\n🚀 JAVASCRIPT :")
    js_files = [
        ("js/main.js", "JavaScript principal"),
        ("js/utils.js", "Utilitaires"),
        ("js/animations.js", "Animations")
    ]

    for filepath, description in js_files:
        if not verify_js_file(static_dir / filepath, description):
            all_good = False

    # Vérification des images
    print("\n🖼️ IMAGES ET ICÔNES :")
    image_files = [
        ("img/favicon.svg", "Favicon SVG"),
        ("img/logo.svg", "Logo de l'application")
    ]

    for filepath, description in image_files:
        if not verify_svg_file(static_dir / filepath, description):
            all_good = False

    # Vérification du favicon généré
    favicon_ok = verify_file_exists(static_dir / "favicon.ico", "Favicon ICO généré")

    # Vérification du README
    print("\n📖 DOCUMENTATION :")
    readme_ok = verify_file_exists(static_dir / "README.md", "Documentation README")

    # Analyse de la configuration
    if config_ok and config_data:
        print("\n🔍 ANALYSE DE LA CONFIGURATION :")
        print(f"📱 Application : {config_data.get('app', {}).get('name', 'N/A')}")
        print(f"🎨 Thème : {config_data.get('app', {}).get('theme', 'N/A')}")
        print(f"🌐 Langue : {config_data.get('app', {}).get('language', 'N/A')}")

        features = config_data.get('features', {})
        enabled_features = [k for k, v in features.items() if v]
        print(f"✨ Fonctionnalités activées : {', '.join(enabled_features) if enabled_features else 'Aucune'}")

    # Résumé final
    print("\n" + "=" * 50)
    if all_good:
        print("🎉 TOUTES LES RESSOURCES STATIQUES SONT PRÊTES !")
        print("✅ L'application peut être déployée avec succès.")
    else:
        print("⚠️ PROBLÈMES DÉTECTÉS")
        print("❌ Certains fichiers sont manquants ou invalides.")
        print("🔧 Veuillez corriger les erreurs avant le déploiement.")

    print("\n📊 RÉSUMÉ :")
    print(f"- Configuration : {'✅' if config_ok and manifest_ok else '❌'}")
    print(f"- CSS : {'✅' if all(verify_css_file(static_dir / f, '') for f, _ in css_files) else '❌'}")
    print(f"- JavaScript : {'✅' if all(verify_js_file(static_dir / f, '') for f, _ in js_files) else '❌'}")
    print(f"- Images : {'✅' if all(verify_svg_file(static_dir / f, '') for f, _ in image_files) and favicon_ok else '❌'}")
    print(f"- Documentation : {'✅' if readme_ok else '❌'}")

if __name__ == "__main__":
    main()
