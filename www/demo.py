#!/usr/bin/env python3
"""
Démonstration du site web NumPy Book
Ce script montre comment utiliser le site et ses fonctionnalités
"""

import numpy as np
import matplotlib.pyplot as plt
import os

def demo_numpy_operations():
    """Démontre quelques opérations NumPy présentées dans le livre"""
    print("🎯 Démonstration des opérations NumPy")
    print("=" * 50)

    # Création de tableaux
    arr = np.array([1, 2, 3, 4, 5])
    print("Tableau créé :", arr)
    print("Type :", type(arr))
    print("Shape :", arr.shape)
    print("Type de données :", arr.dtype)

    # Opérations vectorielles
    print("\nOpérations vectorielles :")
    print("arr * 2 =", arr * 2)
    print("arr ** 2 =", arr ** 2)
    print("np.sin(arr) =", np.sin(arr))

    # Statistiques
    print("\nStatistiques :")
    print("Moyenne :", np.mean(arr))
    print("Écart-type :", np.std(arr))
    print("Somme :", np.sum(arr))

    # Broadcasting
    matrix = np.random.rand(3, 4)
    vector = np.array([1, 2, 3, 4])
    print("\nBroadcasting :")
    print("Matrice shape :", matrix.shape)
    print("Vecteur shape :", vector.shape)
    print("Résultat broadcasting shape :", (matrix + vector).shape)

def create_sample_plots():
    """Crée des graphiques d'exemple pour le livre"""
    print("\n📊 Création de graphiques d'exemple...")

    # Graphique simple
    x = np.linspace(0, 10, 100)
    y = np.sin(x) * np.exp(-x/5)

    plt.figure(figsize=(10, 6))
    plt.plot(x, y, 'b-', linewidth=2, label='sin(x) * exp(-x/5)')
    plt.title('Exemple de graphique NumPy')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig('static/img/sample_plot.png', dpi=150, bbox_inches='tight')
    plt.close()

    print("✅ Graphique sauvegardé dans static/img/sample_plot.png")

def show_book_structure():
    """Affiche la structure du livre"""
    print("\n📚 Structure du livre NumPy :")
    print("=" * 50)

    book_parts = {
        "Partie I - Bases": ["Introduction", "Tableaux NumPy", "Indexation", "Opérations"],
        "Partie II - Calcul scientifique": ["Fonctions math", "Stats", "Manipulation", "Algèbre linéaire"],
        "Partie III - Applications": ["Fichiers", "Visualisation", "Data Science", "ML"],
        "Partie IV - Avancé": ["Optimisation", "Interopérabilité", "Cas pratiques"]
    }

    for part, chapters in book_parts.items():
        print(f"\n{part}:")
        for i, chapter in enumerate(chapters, 1):
            print(f"  {i}. {chapter}")

def main():
    """Fonction principale de démonstration"""
    print("🌟 Démonstration du livre NumPy")
    print("=" * 60)

    # Vérifier que nous sommes dans le bon répertoire
    if not os.path.exists('app.py'):
        print("❌ Erreur : Veuillez exécuter ce script depuis le répertoire 'www'")
        return

    print("✅ Répertoire correct détecté")

    # Démonstration des opérations NumPy
    demo_numpy_operations()

    # Création de graphiques d'exemple
    try:
        create_sample_plots()
    except ImportError:
        print("⚠️ matplotlib non installé - graphiques non créés")

    # Affichage de la structure
    show_book_structure()

    print("\n🎯 Instructions pour lancer le site :")
    print("=" * 60)
    print("1. Installez les dépendances :")
    print("   pip install -r requirements.txt")
    print("\n2. Lancez le serveur :")
    print("   python app.py")
    print("\n3. Ouvrez votre navigateur :")
    print("   http://localhost:5000")
    print("\n4. Ou utilisez le lanceur rapide :")
    print("   python run_server.py")

    print("\n🎨 Fonctionnalités du site :")
    print("=" * 60)
    print("✓ Menu latéral sombre élégant")
    print("✓ Navigation fluide entre chapitres")
    print("✓ Code coloré avec Prism.js")
    print("✓ Responsive pour mobile")
    print("✓ Recherche dans le contenu")
    print("✓ Boutons de copie de code")
    print("✓ Animations et transitions")

    print("\n🚀 Le site est prêt ! Amusez-vous bien avec NumPy !")

if __name__ == '__main__':
    main()
