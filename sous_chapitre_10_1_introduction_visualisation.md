# 10.1 Introduction à la Visualisation de Données avec NumPy

## Introduction

**La visualisation de données transforme les nombres en histoires visuelles.** NumPy et Matplotlib forment un duo puissant pour créer des graphiques informatifs, élégants et performants. Ce chapitre explore les principes fondamentaux de la visualisation scientifique.

## 🎯 Qu'est-ce que la Visualisation Scientifique ?

**La visualisation scientifique convertit des données numériques complexes en représentations graphiques compréhensibles.** Elle permet d'explorer, analyser et communiquer des résultats de manière intuitive.

### 📝 Objectifs de la Visualisation :
- **Explorer** les données (patterns, outliers, tendances)
- **Analyser** les relations et corrélations
- **Communiquer** des résultats complexes simplement
- **Valider** des hypothèses visuellement
- **Découvrir** des insights cachés dans les données

### 💡 Pourquoi NumPy + Matplotlib ?
- **Performance** : Calculs vectorisés ultra-rapides
- **Intégration** : API cohérente entre NumPy et Matplotlib
- **Flexibilité** : Contrôle total sur l'apparence et les fonctionnalités
- **Publication** : Graphiques de qualité professionnelle
- **Écosystème** : Compatible avec Jupyter, web, publications

## 🛠️ Installation et Configuration

### **Installation de Matplotlib**

```python
# Méthodes d'installation
print("=== INSTALLATION DE MATPLOTLIB ===")

# Via pip (recommandé)
# pip install matplotlib

# Via conda
# conda install matplotlib

# Vérification de l'installation
import matplotlib
print(f"Matplotlib version : {matplotlib.__version__}")

# Test d'import
import matplotlib.pyplot as plt
import numpy as np
print("✓ Import réussi")
```

### **Configuration pour Différents Environnements**

```python
print("=== CONFIGURATION MATPLOTLIB ===")

# Configuration pour Jupyter notebooks
# %matplotlib inline   # Graphiques statiques dans les cellules
# %matplotlib notebook # Graphiques interactifs
# %matplotlib widget   # Graphiques interactifs modernes

# Configuration globale
plt.rcParams.update({
    # Style général
    'figure.figsize': (10, 6),
    'figure.dpi': 100,
    'savefig.dpi': 300,

    # Polices
    'font.size': 12,
    'font.family': 'sans-serif',
    'font.sans-serif': ['Arial', 'DejaVu Sans'],

    # Couleurs et styles
    'axes.grid': True,
    'grid.alpha': 0.3,
    'axes.linewidth': 1.5,

    # Lignes et marqueurs
    'lines.linewidth': 2,
    'lines.markersize': 6,
})

print("Configuration appliquée")
```

---

## 🎨 **COMPARAISONS DE GRAPHIQUES MATPLOTLIB**

### 📊 **Schéma 1 : Types de Graphiques - Vue d'ensemble**

```
TYPES DE GRAPHIQUES MATPLOTLIB - QUAND LES UTILISER ?
═══════════════════════════════════════════════════════════════

DONNÉES : [1, 3, 2, 5, 4, 7, 6, 8, 9, 10]
═══════════════════════════════════════════════════════════════

1. PLOT (LIGNE) :         2. SCATTER (POINTS) :
   ↑                        ↑
 10│      •••••             10│ • • • • • • • • • •
   │     •    •               │•  •  •  •  •  •  •
   │    •      •              │ • • • • • • • • • •
   │   •        •             │•  •  •  •  •  •  •
   │  •          •            │ • • • • • • • • • •
   0└─────────────────►      0└─────────────────►
    0 1 2 3 4 5 6 7 8 9       0 1 2 3 4 5 6 7 8 9

   USAGE : Tendances, séries temporelles
   AVANTAGE : Lisse les variations

3. BAR (BARRES) :         4. HISTOGRAMME :
   ↑                        ↑
 10│ ▓▓▓▓▓▓▓▓▓▓             10│ ███ ███████ ███
   │ ▓▓▓▓▓▓▓▓▓▓               │ ███████ ████████████
   │ ▓▓▓▓▓▓▓▓▓▓               │ ████████████████ ███
   │ ▓▓▓▓▓▓▓▓▓▓               │ ███ ███████ ████████
   │ ▓▓▓▓▓▓▓▓▓▓               │ ███████ ███ ███████
   0└─────────────────►      0└─────────────────►
    A B C D E F G H I J        0 1 2 3 4 5 6 7 8 9

   USAGE : Comparaisons discrètes
   AVANTAGE : Valeurs exactes visibles

5. PIE (SECTEURS) :       6. BOXPLOT :
   ↑                        ↑
   │   ███ (30%)            15│     │
   │ ███████ (70%)            │     │
   │                          │ ┌───┼───┐
   │                          │ │   │   │
   │                          │ │   │   │
   │                          │ │   │   │
   │                          │ └─●─┴─●─┘
   │                           │
   0└─────────────────►       5└─────────►

   USAGE : Proportions globales
   AVANTAGE : Vue d'ensemble rapide

7. HEATMAP :              8. CONTOUR :
   ↑                        ↑
   │ 123456789ABC           15│ ..........
   │ 123456789ABC             │ .........
   │ 123456789ABC             │ .......░..
   │ 123456789ABC             │ ......░░░.
   │ 123456789ABC             │ .....░░░░░
   │ 123456789ABC             │ ....░░░░░░
   │ 123456789ABC             │ ...░░░░░░░
   │ 123456789ABC             │ ..░░░░░░░░
   │ 123456789ABC             │ .░░░░░░░░░
   │ 123456789ABC             │ ░░░░░░░░░░
   0└─────────────────►       0└─────────►

   USAGE : Matrices, corrélations
   AVANTAGE : Patterns multidimensionnels
```

### 📊 **Schéma 2 : Graphiques 1D - Comparaisons**

```
GRAPHIQUES 1D : QUELLE DIFFÉRENCE ?
═══════════════════════════════════════════════════════════════

DONNÉES : x = [0,1,2,3,4], y = [0,1,4,9,16]
═══════════════════════════════════════════════════════════════

PLOT() - LIGNE CONTINUE :
   ↑
 16│          •
   │         •
   │       •
   │     •
  8│   •
   │  •
   │ •
   0└─────────────────►
    0 1 2 3 4

   • Relie les points par des lignes
   • Montre les tendances continues
   • Idéal pour fonctions mathématiques

SCATTER() - POINTS SEULS :
   ↑
 16│          •
   │
   │
   │       •
   │
  8│   •
   │
   │  •
   │
   0└─────────────────►
    0 1 2 3 4

   • Affiche seulement les points de données
   • Met en évidence les valeurs individuelles
   • Utile pour détecter les clusters/outliers

BAR() - BARRES VERTICALES :
   ↑
 16│          ███
   │          ███
   │          ███
   │       ███████
   │       ███████
  8│   ███████████
   │   ███████████
   │  █████████████
   │  █████████████
   │ ███████████████
   0└─────────────────►
    0 1 2 3 4

   • Hauteur proportionnelle à la valeur
   • Compare facilement les valeurs
   • Utile pour données catégorielles
```

### 📊 **Schéma 3 : Graphiques 2D - Applications**

```
GRAPHIQUES 2D : QUAND LES UTILISER ?
═══════════════════════════════════════════════════════════════

DONNÉES : x = [1,2,3,4,5], y = [2,5,3,8,7], z = matrice 5×5
═══════════════════════════════════════════════════════════════

IMSHOW() - IMAGE :
   ↑ 5×5 MATRIX VISUALIZATION
   │ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
   │ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
   │ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
   │ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
   │ ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
   └─────────────────────────────────────────────────────────►

   • Visualise les matrices comme des images
   • Couleur proportionnelle à la valeur
   • Idéal pour données spatiales

CONTOUR() - COURBES DE NIVEAU :
   ↑
   │            ...............
   │          .................
   │         ...................
   │       .....................
   │     .......................
   │   .........................
   │ ...........................
   │.............................
   │.............................
   └─────────────────────────────────►

   • Représente les fonctions de 2 variables
   • Lignes reliant points de même valeur
   • Utile pour surfaces 3D projetées

SCATTER() 2D - NUAGE DE POINTS :
   ↑
   │        •     •
   │     •           •
   │  •     •   •
   │     •       •
   │        • •
   │  •         •
   │      •   •
   └────────────────────►

   • Montre les relations entre 2 variables
   • Détecte les corrélations et patterns
   • Utile pour analyse exploratoire
```

---

## 🎨 **COMPARAISONS DE GRAPHIQUES MATPLOTLIB**

```python
print("=== STYLES PRÉDÉFINIS ===")

# Styles disponibles
available_styles = plt.style.available
print(f"Styles disponibles ({len(available_styles)}) :")
for i, style in enumerate(available_styles):
    print("15")

# Application d'un style
plt.style.use('seaborn-v0_8')  # Style moderne et propre
print("\nStyle 'seaborn-v0_8' appliqué")

# Test du style
x = np.linspace(0, 10, 100)
y = np.sin(x)

plt.figure(figsize=(10, 6))
plt.plot(x, y, label='sin(x)')
plt.plot(x, np.cos(x), label='cos(x)')
plt.title('Test de style Seaborn')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()
```

## 📊 Anatomie d'un Graphique Matplotlib

### **Comprendre la Structure**

```python
print("=== ANATOMIE D'UN GRAPHIQUE ===")

# Création d'un graphique avec annotations
x = np.linspace(0, 10, 50)
y = x**2

plt.figure(figsize=(12, 8))

# Le graphique principal
plt.plot(x, y, 'b-', linewidth=3, label='y = x²')

# Éléments anatomiques
plt.title('Anatomie d\'un Graphique Matplotlib', fontsize=16, pad=20)
plt.xlabel('Axe X (abscisses)', fontsize=14)
plt.ylabel('Axe Y (ordonnées)', fontsize=14)

# Grille
plt.grid(True, alpha=0.3)

# Légende
plt.legend(loc='upper left', fontsize=12)

# Annotations
plt.annotate('Point maximum visible',
             xy=(10, 100),
             xytext=(7, 80),
             arrowprops=dict(arrowstyle='->', color='red'),
             fontsize=12)

# Zones de texte explicatives
plt.text(2, 30, 'Zone de croissance\nlente', bbox=dict(boxstyle='round,pad=0.3', facecolor='yellow', alpha=0.5))
plt.text(7, 80, 'Zone de croissance\nrapide', bbox=dict(boxstyle='round,pad=0.3', facecolor='lightblue', alpha=0.5))

plt.tight_layout()
plt.show()

print("\nÉléments clés d'un graphique :")
print("• Figure : Conteneur principal")
print("• Axes : Zone de tracé avec axes")
print("• Title : Titre du graphique")
print("• Labels : Étiquettes des axes")
print("• Legend : Légende des séries")
print("• Grid : Grille de référence")
print("• Annotations : Texte explicatif")
```

### **Gestion des Figures et Axes**

```python
print("=== GESTION DES FIGURES ET AXES ===")

# Création de figures multiples
fig1 = plt.figure(figsize=(8, 6))
ax1 = fig1.add_subplot(111)

x = np.linspace(0, 4*np.pi, 100)
ax1.plot(x, np.sin(x), 'r-', label='sin(x)')
ax1.set_title('Figure 1 : Sinus')
ax1.legend()

# Sous-graphiques
fig2, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(12, 8))

# Remplissage des sous-graphiques
functions = [np.sin, np.cos, np.tan, lambda x: np.sin(x)*np.cos(x)]
titles = ['sin(x)', 'cos(x)', 'tan(x)', 'sin(x)×cos(x)']

for ax, func, title in zip([ax1, ax2, ax3, ax4], functions, titles):
    ax.plot(x, func(x))
    ax.set_title(title)
    ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

print("\nGestion des figures :")
print("• plt.figure() : Nouvelle figure")
print("• fig.add_subplot() : Ajout d'axes")
print("• plt.subplots() : Grille de sous-graphiques")
print("• plt.tight_layout() : Ajustement automatique")
```

## 🎨 Graphiques de Base : L'Art de la Ligne

### **Courbes Simples**

```python
print("=== COURBES SIMPLES ===")

# Données de base
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)
y3 = np.sin(x) * np.exp(-x/10)

# Styles de ligne
plt.figure(figsize=(12, 8))

# Différents styles
plt.plot(x, y1, 'b-', linewidth=2, label='Sinus - ligne continue')
plt.plot(x, y2, 'r--', linewidth=2, label='Cosinus - pointillés')
plt.plot(x, y3, 'g-.', linewidth=3, label='Sinus amorti - trait-point')

plt.title('Styles de Ligne en Matplotlib', fontsize=16)
plt.xlabel('x', fontsize=14)
plt.ylabel('y', fontsize=14)
plt.legend(fontsize=12)
plt.grid(True, alpha=0.3)

# Ajout de marqueurs
plt.plot(x[::10], y1[::10], 'bo', markersize=8, label='Marqueurs bleus')
plt.legend()

plt.show()

print("\nStyles de ligne disponibles :")
styles = ['-', '--', '-.', ':']
for style in styles:
    print(f"  '{style}' : {style.replace('-', 'trait').replace('.', 'point').replace(':', 'pointillés')}")
```

### **Marqueurs et Points**

```python
print("=== MARQUEURS ET POINTS ===")

# Données discrètes
x_discrete = np.arange(0, 11, 2)
y_discrete = x_discrete**2

plt.figure(figsize=(12, 8))

# Différents marqueurs
markers = ['o', 's', '^', 'D', 'v', 'p', '*', 'h']
colors = ['red', 'blue', 'green', 'orange', 'purple', 'brown', 'pink', 'gray']
labels = ['Cercle', 'Carré', 'Triangle ↑', 'Diamant', 'Triangle ↓', 'Pentagone', 'Étoile', 'Hexagone']

for i, (marker, color, label) in enumerate(zip(markers, colors, labels)):
    plt.plot(x_discrete + i*0.1, y_discrete,
             marker=marker, markersize=10, markerfacecolor=color,
             markeredgecolor='black', markeredgewidth=2,
             linestyle='-', linewidth=1, color=color, alpha=0.7,
             label=label)

plt.title('Galerie de Marqueurs Matplotlib', fontsize=16)
plt.xlabel('x', fontsize=14)
plt.ylabel('y²', fontsize=14)
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

print("\nPropriétés des marqueurs :")
print("• marker : Forme ('o', 's', '^', etc.)")
print("• markersize : Taille du marqueur")
print("• markerfacecolor : Couleur intérieure")
print("• markeredgecolor : Couleur du bord")
print("• markeredgewidth : Épaisseur du bord")
```

### **Couleurs et Palettes**

```python
print("=== COULEURS ET PALETTES ===")

# Méthodes de spécification des couleurs
plt.figure(figsize=(15, 10))

# 1. Noms de couleurs
plt.subplot(2, 3, 1)
x = np.linspace(0, 10, 50)
colors = ['red', 'green', 'blue', 'orange', 'purple', 'brown']
for i, color in enumerate(colors):
    plt.plot(x, np.sin(x + i), color=color, linewidth=2, label=color)

plt.title('Noms de Couleurs')
plt.legend()
plt.grid(True, alpha=0.3)

# 2. Codes hexadécimaux
plt.subplot(2, 3, 2)
hex_colors = ['#FF0000', '#00FF00', '#0000FF', '#FFFF00', '#FF00FF', '#00FFFF']
for i, color in enumerate(hex_colors):
    plt.plot(x, np.sin(x + i), color=color, linewidth=2, label=color)

plt.title('Codes Hexadécimaux')
plt.legend()
plt.grid(True, alpha=0.3)

# 3. RGB normalisé
plt.subplot(2, 3, 3)
rgb_colors = [(1,0,0), (0,1,0), (0,0,1), (1,1,0), (1,0,1), (0,1,1)]
for i, color in enumerate(rgb_colors):
    plt.plot(x, np.sin(x + i), color=color, linewidth=2, label=str(color))

plt.title('RGB Normalisé')
plt.legend()
plt.grid(True, alpha=0.3)

# 4. Palette qualitative
plt.subplot(2, 3, 4)
cmap = plt.cm.Set1
for i in range(6):
    color = cmap(i/6)
    plt.plot(x, np.sin(x + i), color=color, linewidth=2, label=f'Palette {i}')

plt.title('Palette Qualitative (Set1)')
plt.legend()
plt.grid(True, alpha=0.3)

# 5. Palette séquentielle
plt.subplot(2, 3, 5)
cmap = plt.cm.viridis
for i in range(6):
    color = cmap(i/6)
    plt.plot(x, np.sin(x + i), color=color, linewidth=2, label='.2f')

plt.title('Palette Séquentielle (Viridis)')
plt.legend()
plt.grid(True, alpha=0.3)

# 6. Palette divergente
plt.subplot(2, 3, 6)
cmap = plt.cm.RdYlBu
for i in range(6):
    color = cmap(i/6)
    plt.plot(x, np.sin(x + i), color=color, linewidth=2, label='.2f')

plt.title('Palette Divergente (RdYlBu)')
plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

print("\nTypes de palettes :")
print("• Qualitative : Pour catégories (Set1, Set2, etc.)")
print("• Séquentielle : Pour valeurs continues (viridis, plasma)")
print("• Divergente : Pour données centrées (RdYlBu, RdBu)")
```

## 📏 Échelles et Axes

### **Échelles Linéaires vs Logarithmiques**

```python
print("=== ÉCHELLES ET AXES ===")

# Données avec large dynamique
x = np.logspace(0, 3, 100)  # 1 à 1000
y1 = x
y2 = x**2
y3 = np.sqrt(x)

plt.figure(figsize=(15, 5))

# Échelle linéaire
plt.subplot(1, 3, 1)
plt.plot(x, y1, 'b-', label='y = x')
plt.plot(x, y2, 'r-', label='y = x²')
plt.plot(x, y3, 'g-', label='y = √x')
plt.title('Échelle Linéaire')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid(True, alpha=0.3)

# Échelle log-log
plt.subplot(1, 3, 2)
plt.loglog(x, y1, 'b-', label='y = x')
plt.loglog(x, y2, 'r-', label='y = x²')
plt.loglog(x, y3, 'g-', label='y = √x')
plt.title('Échelle Log-Log')
plt.xlabel('x (log)')
plt.ylabel('y (log)')
plt.legend()
plt.grid(True, alpha=0.3)

# Échelle semi-log
plt.subplot(1, 3, 3)
plt.semilogy(x, y1, 'b-', label='y = x')
plt.semilogy(x, y2, 'r-', label='y = x²')
plt.semilogy(x, y3, 'g-', label='y = √x')
plt.title('Échelle Semi-Log (Y)')
plt.xlabel('x')
plt.ylabel('y (log)')
plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

print("\nÉchelles disponibles :")
print("• plt.plot() : Linéaire (défaut)")
print("• plt.semilogx() : Log en X, linéaire en Y")
print("• plt.semilogy() : Linéaire en X, log en Y")
print("• plt.loglog() : Log en X et Y")
```

### **Personnalisation des Axes**

```python
print("=== PERSONNALISATION DES AXES ===")

# Données
x = np.linspace(0, 4*np.pi, 200)
y = np.sin(x) * np.exp(-x/10)

plt.figure(figsize=(12, 8))

# Graphique principal
plt.plot(x, y, 'b-', linewidth=2)

# Personnalisation des ticks
plt.xticks(np.arange(0, 4*np.pi + 0.1, np.pi),
           ['0', 'π', '2π', '3π', '4π'])
plt.yticks(np.arange(-1, 1.1, 0.5))

# Limites des axes
plt.xlim(0, 4*np.pi)
plt.ylim(-1.2, 1.2)

# Grille personnalisée
plt.grid(True, which='major', linestyle='-', alpha=0.5)
plt.grid(True, which='minor', linestyle=':', alpha=0.3)

# Axes secondaires (exemple)
ax1 = plt.gca()
ax2 = ax1.twinx()
ax2.plot(x, np.cos(x), 'r--', alpha=0.7)
ax2.set_ylabel('cos(x)', color='red')
ax2.tick_params(axis='y', labelcolor='red')

plt.title('Personnalisation Avancée des Axes', fontsize=16)
plt.xlabel('Angle (radians)', fontsize=14)
plt.ylabel('Amplitude', fontsize=14)

# Annotations sur les axes
plt.axhline(y=0, color='black', linestyle='-', alpha=0.3)
plt.axvline(x=np.pi, color='red', linestyle='--', alpha=0.7,
            label='π')
plt.legend()

plt.tight_layout()
plt.show()
```

## 💾 Export et Formats

### **Sauvegarde de Graphiques**

```python
print("=== EXPORT DE GRAPHIQUES ===")

# Création d'un graphique d'exemple
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

plt.figure(figsize=(10, 6))
plt.plot(x, y1, 'b-', linewidth=2, label='sin(x)')
plt.plot(x, y2, 'r--', linewidth=2, label='cos(x)')
plt.title('Graphique d\'Exemple pour Export')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid(True, alpha=0.3)

# Formats disponibles
formats = ['png', 'pdf', 'svg', 'eps', 'jpg', 'tiff']

print("Formats de sauvegarde disponibles :")
for fmt in formats:
    filename = f'graphique_exemple.{fmt}'
    plt.savefig(filename, dpi=300, bbox_inches='tight',
                facecolor='white', edgecolor='none')
    print(f"✓ Sauvegardé : {filename}")

# Fermeture de la figure
plt.close()

print("\nParamètres importants :")
print("• dpi : Résolution (300 pour publication)")
print("• bbox_inches='tight' : Supprime les marges")
print("• facecolor, edgecolor : Couleurs du fond")
print("• format : Type de fichier")
```

### **Optimisation pour Publications**

```python
print("=== OPTIMISATION POUR PUBLICATIONS ===")

# Configuration pour publication scientifique
plt.rcParams.update({
    # Haute résolution
    'figure.dpi': 300,
    'savefig.dpi': 600,

    # Polices vectorielles
    'font.family': 'serif',
    'font.serif': ['Times New Roman', 'DejaVu Serif'],
    'font.size': 10,
    'axes.labelsize': 12,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,

    # Épaisseurs de ligne
    'axes.linewidth': 1.0,
    'xtick.major.width': 1.0,
    'ytick.major.width': 1.0,

    # Tailles de marqueurs
    'lines.markersize': 4,
    'lines.linewidth': 1.5,
})

# Graphique optimisé pour publication
x = np.linspace(0, 10, 100)
y = np.sin(x) * np.exp(-x/10)

plt.figure(figsize=(8, 6))  # Format standard (colonne)

plt.plot(x, y, 'k-', linewidth=1.5, label='Signal amorti')
plt.axhline(y=0, color='black', linestyle='-', linewidth=0.5, alpha=0.5)

plt.xlabel('Temps (s)')
plt.ylabel('Amplitude (V)')
plt.title('Signal Sinusoïdal Amorti')
plt.legend(frameon=False)

# Suppression des spines inutiles
ax = plt.gca()
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

plt.tight_layout()

# Sauvegarde en PDF (vectoriel)
plt.savefig('publication_ready.pdf', format='pdf', bbox_inches='tight')
plt.savefig('publication_ready.png', format='png', dpi=600, bbox_inches='tight')

plt.show()
plt.close()

print("Graphiques sauvegardés pour publication")
print("• PDF : Format vectoriel, idéal pour LaTeX")
print("• PNG : Haute résolution pour documents Word")
```

## 🚀 Applications Pratiques

### **1️⃣ Analyse de Fonctions Mathématiques**

```python
print("=== APPLICATION : ANALYSE DE FONCTIONS ===")

def analyze_function(func, func_name, x_range=(-5, 5), n_points=1000):
    """Analyse complète d'une fonction mathématique"""

    x = np.linspace(x_range[0], x_range[1], n_points)
    y = func(x)

    # Calculs analytiques
    dy_dx = np.gradient(y, x)  # Dérivée numérique
    d2y_dx2 = np.gradient(dy_dx, x)  # Dérivée seconde

    # Statistiques
    mean_val = np.mean(y)
    std_val = np.std(y)
    max_val = np.max(y)
    min_val = np.min(y)

    # Zéros de la fonction
    zeros = x[np.where(np.diff(np.sign(y)))[0]]

    # Création de la visualisation
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))

    # Graphique principal
    ax1.plot(x, y, 'b-', linewidth=2)
    ax1.axhline(y=0, color='black', linestyle='-', alpha=0.3)
    ax1.axvline(x=0, color='black', linestyle='-', alpha=0.3)
    ax1.set_title(f'Fonction {func_name}')
    ax1.grid(True, alpha=0.3)
    ax1.set_xlabel('x')
    ax1.set_ylabel('f(x)')

    # Dérivée
    ax2.plot(x, dy_dx, 'r-', linewidth=2)
    ax2.axhline(y=0, color='black', linestyle='-', alpha=0.3)
    ax2.set_title('Dérivée Première')
    ax2.grid(True, alpha=0.3)
    ax2.set_xlabel('x')
    ax2.set_ylabel("f'(x)")

    # Dérivée seconde
    ax3.plot(x, d2y_dx2, 'g-', linewidth=2)
    ax3.axhline(y=0, color='black', linestyle='-', alpha=0.3)
    ax3.set_title('Dérivée Seconde')
    ax3.grid(True, alpha=0.3)
    ax3.set_xlabel('x')
    ax3.set_ylabel("f''(x)")

    # Analyse statistique
    ax4.hist(y, bins=50, alpha=0.7, color='purple', edgecolor='black')
    ax4.axvline(x=mean_val, color='red', linestyle='--', linewidth=2, label='.2f')
    ax4.axvline(x=mean_val + std_val, color='orange', linestyle=':', linewidth=2, label='±σ')
    ax4.axvline(x=mean_val - std_val, color='orange', linestyle=':', linewidth=2)
    ax4.set_title('Distribution des Valeurs')
    ax4.legend()
    ax4.grid(True, alpha=0.3)
    ax4.set_xlabel('f(x)')
    ax4.set_ylabel('Fréquence')

    plt.suptitle(f'Analyse Complète de {func_name}', fontsize=16)
    plt.tight_layout()
    plt.show()

    print(f"\nAnalyse de {func_name} :")
    print(".6f")
    print(".6f")
    print(".6f")
    print(".6f")
    print(f"Zéros approximatifs : {zeros[:5]}...")

    return {
        'x': x, 'y': y,
        'derivative': dy_dx,
        'second_derivative': d2y_dx2,
        'zeros': zeros,
        'stats': {'mean': mean_val, 'std': std_val, 'max': max_val, 'min': min_val}
    }

# Analyse de différentes fonctions
functions_to_analyze = [
    (lambda x: np.sin(x) * np.exp(-x**2/10), 'sin(x)×exp(-x²/10)'),
    (lambda x: 1/(1 + x**2), '1/(1+x²)'),
    (lambda x: x**3 - 3*x, 'x³-3x'),
]

for func, name in functions_to_analyze:
    result = analyze_function(func, name)
```

### **2️⃣ Visualisation de Données Temps-Réel**

```python
print("=== APPLICATION : DONNÉES TEMPS-RÉEL ===")

import time

def real_time_plot(duration=10, update_interval=0.1):
    """Simulation de visualisation temps-réel"""

    plt.ion()  # Mode interactif

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))

    # Données initiales
    time_data = []
    signal1_data = []
    signal2_data = []

    start_time = time.time()

    while time.time() - start_time < duration:
        current_time = time.time() - start_time

        # Génération de données simulées
        signal1 = np.sin(2*np.pi*1*current_time) + 0.1*np.random.randn()
        signal2 = np.cos(2*np.pi*0.5*current_time) + 0.1*np.random.randn()

        time_data.append(current_time)
        signal1_data.append(signal1)
        signal2_data.append(signal2)

        # Mise à jour du graphique
        ax1.clear()
        ax2.clear()

        # Signal temporel
        ax1.plot(time_data, signal1_data, 'b-', linewidth=2, label='Signal 1')
        ax1.plot(time_data, signal2_data, 'r-', linewidth=2, label='Signal 2')
        ax1.set_title('Signaux Temps-Réel')
        ax1.set_xlabel('Temps (s)')
        ax1.set_ylabel('Amplitude')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        ax1.set_xlim(max(0, current_time - 10), current_time + 1)

        # Spectre (FFT)
        if len(time_data) > 10:
            n = len(time_data)
            fft1 = np.fft.fft(signal1_data)
            freqs = np.fft.fftfreq(n, update_interval)

            # Spectre positif seulement
            pos_mask = freqs >= 0
            ax2.plot(freqs[pos_mask], np.abs(fft1[pos_mask]), 'g-', linewidth=2)
            ax2.set_title('Spectre en Temps-Réel')
            ax2.set_xlabel('Fréquence (Hz)')
            ax2.set_ylabel('Amplitude')
            ax2.grid(True, alpha=0.3)
            ax2.set_xlim(0, 5)

        plt.pause(update_interval)

    plt.ioff()
    plt.show()

    return time_data, signal1_data, signal2_data

print("Démarrage de la visualisation temps-réel...")
print("Cette simulation créerait un graphique interactif")
print("Dans un environnement réel, elle mettrait à jour les données en continu")
```

### **3️⃣ Benchmark de Performance**

```python
print("=== APPLICATION : BENCHMARK PERFORMANCE ===")

import time

def performance_comparison():
    """Comparaison des performances de visualisation"""

    # Données de test
    sizes = [1000, 10000, 100000, 1000000]
    results = {}

    for n in sizes:
        print(f"\nTest avec {n} points...")

        x = np.linspace(0, 10, n)
        y = np.sin(x) * np.exp(-x/10)

        # Test 1: Graphique simple
        start = time.time()
        plt.figure(figsize=(8, 6))
        plt.plot(x, y)
        plt.close()
        time_simple = time.time() - start

        # Test 2: Graphique stylisé
        start = time.time()
        plt.figure(figsize=(8, 6))
        plt.plot(x, y, 'r-', linewidth=2, alpha=0.8)
        plt.title('Graphique Stylisé')
        plt.xlabel('x')
        plt.ylabel('sin(x)×exp(-x/10)')
        plt.grid(True, alpha=0.3)
        plt.close()
        time_styled = time.time() - start

        # Test 3: Multi-courbes
        start = time.time()
        plt.figure(figsize=(8, 6))
        for i in range(5):
            plt.plot(x, y + i*0.2, label=f'Courbe {i+1}')
        plt.legend()
        plt.close()
        time_multi = time.time() - start

        results[n] = {
            'simple': time_simple,
            'styled': time_styled,
            'multi': time_multi
        }

        print(".4f")
        print(".4f")
        print(".4f")

    return results

# Exécution du benchmark
print("Benchmark de performance Matplotlib...")
benchmark_results = performance_comparison()

# Visualisation des résultats
sizes = list(benchmark_results.keys())
simple_times = [benchmark_results[n]['simple'] for n in sizes]
styled_times = [benchmark_results[n]['styled'] for n in sizes]
multi_times = [benchmark_results[n]['multi'] for n in sizes]

plt.figure(figsize=(12, 8))

plt.loglog(sizes, simple_times, 'bo-', linewidth=2, markersize=8, label='Graphique simple')
plt.loglog(sizes, styled_times, 'rs-', linewidth=2, markersize=8, label='Graphique stylisé')
plt.loglog(sizes, multi_times, 'g^-', linewidth=2, markersize=8, label='Multi-courbes')

plt.title('Performance Matplotlib selon la Taille des Données', fontsize=16)
plt.xlabel('Nombre de points', fontsize=14)
plt.ylabel('Temps (secondes)', fontsize=14)
plt.legend(fontsize=12)
plt.grid(True, alpha=0.3)

# Annotations
for i, n in enumerate(sizes):
    plt.annotate('.1f',
                 (n, simple_times[i]),
                 xytext=(5, 5), textcoords='offset points',
                 fontsize=10)

plt.tight_layout()
plt.show()

print("\nConclusions du benchmark :")
print("• Matplotlib reste performant jusqu'à ~100k points")
print("• Au-delà, considérer des alternatives (Plotly, Bokeh)")
print("• La stylisation ajoute peu de coût")
print("• Multi-courbes : coût linéaire avec le nombre de courbes")
```

## ⚠️ Pièges Courants et Solutions

### **Problème #1 : Figures Non-Fermées**

```python
print("=== PROBLÈME : FIGURES NON-FERMÉES ===")

# Problème : Accumulation de figures en mémoire
for i in range(5):
    plt.figure()  # Crée une nouvelle figure à chaque itération
    plt.plot([1, 2, 3], [1, 4, 2])
    # La figure reste en mémoire !

print(f"Nombre de figures ouvertes : {len(plt.get_fignums())}")

# Solution : Fermer explicitement les figures
plt.close('all')  # Ferme toutes les figures
print(f"Après plt.close('all') : {len(plt.get_fignums())}")

# Bonne pratique
def safe_plot():
    fig, ax = plt.subplots()
    ax.plot([1, 2, 3], [1, 4, 2])
    plt.show()
    plt.close(fig)  # Fermeture explicite

safe_plot()
```

### **Problème #2 : Échelles Incorrectes**

```python
print("=== PROBLÈME : ÉCHELLES INCORRECTES ===")

# Données avec valeurs extrêmes
data = np.array([1, 2, 3, 4, 1000])  # Valeur aberrante

plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.plot(data, 'bo-')
plt.title('Échelle Linéaire (Problématique)')
plt.grid(True)

plt.subplot(1, 2, 2)
plt.semilogy(data, 'ro-')
plt.title('Échelle Logarithmique (Solution)')
plt.grid(True)

plt.tight_layout()
plt.show()

print("Solutions pour les échelles :")
print("• plt.xlim(), plt.ylim() : Limites manuelles")
print("• plt.autoscale() : Ajustement automatique")
print("• Échelles log : semilogx(), semilogy(), loglog()")
```

### **Problème #3 : Chevauchement de Texte**

```python
print("=== PROBLÈME : CHEVAUCHEMENT DE TEXTE ===")

# Données denses
x = np.linspace(0, 10, 50)
y = np.sin(x)

plt.figure(figsize=(12, 6))

plt.subplot(1, 2, 1)
plt.plot(x, y, 'bo-')
plt.title('Problème : Texte Chevauché')
plt.xlabel('Valeur de x très longue pour tester')
plt.ylabel('Valeur de y très longue pour tester')

# Ticks trop nombreux
plt.xticks(np.arange(0, 11, 0.5))
plt.yticks(np.arange(-1, 1.1, 0.1))

plt.subplot(1, 2, 2)
plt.plot(x, y, 'bo-')
plt.title('Solution : Texte Ajusté')

# Rotation des labels
plt.xticks(rotation=45, ha='right')
plt.yticks(rotation=0)

# Ticks moins nombreux
plt.xticks(np.arange(0, 11, 2))
plt.yticks(np.arange(-1, 1.1, 0.5))

# Ajustement automatique
plt.tight_layout()

plt.show()

print("Solutions pour le chevauchement :")
print("• plt.xticks(rotation=45) : Rotation des labels")
print("• Moins de ticks : np.arange(start, end, step)")
print("• plt.tight_layout() : Ajustement automatique")
print("• ha='right' : Alignement horizontal")
```

---

## 🎯 GUIDE DE CHOIX : Quand Utiliser Quoi ?

### **Choisissez Matplotlib quand :**
- Vous voulez un contrôle total sur l'apparence
- Vous générez des graphiques pour publications scientifiques
- Vous travaillez principalement avec NumPy
- Vous avez besoin de graphiques statiques de haute qualité

### **Choisissez Plotly quand :**
- Vous voulez des graphiques interactifs
- Vous publiez sur le web
- Vous avez besoin de 3D interactif
- L'interactivité est plus importante que la performance

### **Choisissez Seaborn quand :**
- Vous voulez des graphiques statistiques élégants
- Vous travaillez avec des DataFrames pandas
- Vous voulez des graphiques par défaut plus jolis
- Vous faites de l'analyse exploratoire de données

### **Choisissez Bokeh quand :**
- Vous voulez des dashboards interactifs
- Vous publiez des applications web
- Vous traitez des données en temps réel
- La performance web est critique

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : Import Incorrect**

```python
# ❌ Mauvaise pratique
import matplotlib.pyplot as plt
from matplotlib import pyplot as plt  # Redondant

# ✅ Bonne pratique
import matplotlib.pyplot as plt
import numpy as np

# Pour les 3D
from mpl_toolkits.mplot3d import Axes3D
```

### **Erreur #2 : Figures Non-Gérées**

```python
# ❌ Accumulation de figures
for i in range(10):
    plt.plot([1, 2, 3])  # Crée une figure implicite

# ✅ Gestion explicite
fig, ax = plt.subplots()
for i in range(10):
    ax.clear()  # Réutilise la même figure
    ax.plot([1, 2, 3])
    # Sauvegarde ou affichage
plt.close(fig)
```

### **Erreur #3 : Paramètres Incorrects**

```python
# ❌ Paramètres problématiques
plt.plot(x, y, color='red', c='blue')  # Conflit
plt.savefig('plot.jpg', dpi=10)        # Trop basse résolution

# ✅ Paramètres corrects
plt.plot(x, y, color='red', linewidth=2)
plt.savefig('plot.png', dpi=300, bbox_inches='tight')
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Visualisation de Données Climatiques**

```python
print("=== EXERCICE : DONNÉES CLIMATIQUES ===")

def climate_data_visualization():
    """Visualisation de données climatiques simulées"""

    # Simulation de données météorologiques
    np.random.seed(42)
    days = 365
    time = np.arange(days)

    # Températures (modèle saisonnier + bruit)
    temperature = 15 + 10 * np.sin(2 * np.pi * time / 365) + np.random.normal(0, 3, days)

    # Précipitations (processus de Poisson)
    rainfall = np.random.exponential(2, days)
    rainy_days = rainfall > 5  # Jours de pluie

    # Création des visualisations
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))

    # 1. Évolution temporelle de la température
    ax1.plot(time, temperature, 'b-', alpha=0.7, linewidth=1)
    ax1.fill_between(time, temperature, alpha=0.3)
    ax1.set_title('Évolution de la Température')
    ax1.set_xlabel('Jour de l\'année')
    ax1.set_ylabel('Température (°C)')
    ax1.grid(True, alpha=0.3)

    # Ligne de tendance
    z = np.polyfit(time, temperature, 3)
    p = np.poly1d(z)
    ax1.plot(time, p(time), 'r-', linewidth=2, label='Tendance')
    ax1.legend()

    # 2. Distribution des températures
    ax2.hist(temperature, bins=30, alpha=0.7, color='skyblue', edgecolor='black')
    ax2.axvline(np.mean(temperature), color='red', linestyle='--', linewidth=2,
                label='.1f')
    ax2.axvline(np.median(temperature), color='green', linestyle='--', linewidth=2,
                label='.1f')
    ax2.set_title('Distribution des Températures')
    ax2.set_xlabel('Température (°C)')
    ax2.set_ylabel('Fréquence')
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    # 3. Précipitations
    ax3.bar(time, rainfall, alpha=0.6, color='lightblue', width=1)
    ax3.set_title('Précipitations Quotidiennes')
    ax3.set_xlabel('Jour')
    ax3.set_ylabel('Précipitations (mm)')
    ax3.grid(True, alpha=0.3)

    # 4. Analyse saisonnière (moyennes mensuelles)
    monthly_temp = []
    monthly_rain = []

    for month in range(12):
        start_day = month * 30
        end_day = min((month + 1) * 30, days)
        monthly_temp.append(np.mean(temperature[start_day:end_day]))
        monthly_rain.append(np.sum(rainfall[start_day:end_day]))

    months = ['Jan', 'Fév', 'Mar', 'Avr', 'Mai', 'Jun',
              'Jul', 'Aoû', 'Sep', 'Oct', 'Nov', 'Déc']

    ax4_t = ax4.twinx()
    bars = ax4.bar(months, monthly_rain, alpha=0.6, color='blue', label='Précipitations')
    line = ax4_t.plot(months, monthly_temp, 'r-o', linewidth=2, markersize=6, label='Température')

    ax4.set_ylabel('Précipitations (mm)', color='blue')
    ax4_t.set_ylabel('Température (°C)', color='red')
    ax4.set_title('Analyse Saisonnière')

    # Légende combinée
    lines = bars + line
    labels = [l.get_label() for l in lines]
    ax4.legend(lines, labels, loc='upper left')

    plt.suptitle('Analyse Climatique Annuelle', fontsize=16)
    plt.tight_layout()
    plt.show()

    # Statistiques détaillées
    print("
Statistiques climatiques :")
    print(".1f")
    print(".1f")
    print(".1f")
    print(".1f")
    print(".1f")
    print(f"Jours de pluie (>5mm) : {np.sum(rainy_days)} ({np.mean(rainy_days)*100:.1f}%)")
    print(".1f")

climate_data_visualization()
```

### **Exercice 2 : Analyse de Signal Électronique**

```python
print("=== EXERCICE : ANALYSE DE SIGNAL ===")

def signal_analysis_visualization():
    """Analyse complète d'un signal électronique"""

    # Paramètres du signal
    fs = 1000  # Fréquence d'échantillonnage
    duration = 2.0  # Durée en secondes
    t = np.linspace(0, duration, int(fs * duration))

    # Signal composite
    signal_clean = (np.sin(2*np.pi*50*t) +                    # 50 Hz
                   0.5 * np.sin(2*np.pi*150*t) +             # 150 Hz
                   0.3 * np.sin(2*np.pi*250*t))              # 250 Hz

    # Ajout de bruit
    noise = 0.2 * np.random.randn(len(t))
    signal_noisy = signal_clean + noise

    # Filtrage simple (moyenne glissante)
    window_size = 21
    filtered = np.convolve(signal_noisy, np.ones(window_size)/window_size, mode='same')

    # Analyse spectrale
    fft_clean = np.fft.fft(signal_clean)
    fft_noisy = np.fft.fft(signal_noisy)
    fft_filtered = np.fft.fft(filtered)

    freqs = np.fft.fftfreq(len(t), 1/fs)
    pos_mask = freqs >= 0

    # Création des visualisations
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 10))

    # 1. Signaux temporels
    ax1.plot(t, signal_clean, 'b-', linewidth=1.5, label='Signal propre', alpha=0.8)
    ax1.plot(t, signal_noisy, 'r-', linewidth=1, label='Signal bruité', alpha=0.6)
    ax1.plot(t, filtered, 'g-', linewidth=1.5, label='Signal filtré')
    ax1.set_title('Signaux dans le Domaine Temporel')
    ax1.set_xlabel('Temps (s)')
    ax1.set_ylabel('Amplitude')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    ax1.set_xlim(0, 0.2)  # Zoom sur les premières 200ms

    # 2. Spectres
    ax2.plot(freqs[pos_mask], np.abs(fft_clean[pos_mask])/len(t)*2,
             'b-', linewidth=2, label='Spectre propre')
    ax2.plot(freqs[pos_mask], np.abs(fft_noisy[pos_mask])/len(t)*2,
             'r-', linewidth=1, label='Spectre bruité', alpha=0.7)
    ax2.plot(freqs[pos_mask], np.abs(fft_filtered[pos_mask])/len(t)*2,
             'g-', linewidth=2, label='Spectre filtré')
    ax2.set_title('Spectres de Fréquence')
    ax2.set_xlabel('Fréquence (Hz)')
    ax2.set_ylabel('Amplitude')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    ax2.set_xlim(0, 300)  # Focus sur les basses fréquences

    # Lignes verticales pour les fréquences du signal
    for freq in [50, 150, 250]:
        ax2.axvline(x=freq, color='black', linestyle='--', alpha=0.5)
        ax2.text(freq+5, ax2.get_ylim()[1]*0.9, '.0f', rotation=90)

    # 3. Comparaison temporelle détaillée
    ax3.plot(t, signal_clean - signal_noisy, 'purple', linewidth=1, label='Bruit')
    ax3.plot(t, signal_clean - filtered, 'orange', linewidth=1, label='Erreur de filtrage')
    ax3.set_title('Analyse des Erreurs')
    ax3.set_xlabel('Temps (s)')
    ax3.set_ylabel('Erreur')
    ax3.legend()
    ax3.grid(True, alpha=0.3)
    ax3.set_xlim(0, 0.2)

    # 4. Métriques de qualité
    time_window = slice(200, 800)  # Fenêtre d'analyse
    clean_segment = signal_clean[time_window]
    noisy_segment = signal_noisy[time_window]
    filtered_segment = filtered[time_window]

    # Calcul du SNR
    def calculate_snr(signal, noise):
        return 20 * np.log10(np.sqrt(np.mean(signal**2)) / np.sqrt(np.mean(noise**2)))

    snr_original = calculate_snr(clean_segment, noisy_segment - clean_segment)
    snr_filtered = calculate_snr(clean_segment, filtered_segment - clean_segment)

    # Graphique des métriques
    metrics = ['SNR Original', 'SNR Filtré', 'Amélioration']
    values = [snr_original, snr_filtered, snr_filtered - snr_original]

    bars = ax4.bar(metrics, values, color=['red', 'green', 'blue'], alpha=0.7)
    ax4.set_title('Métriques de Qualité du Signal')
    ax4.set_ylabel('SNR (dB)')
    ax4.grid(True, alpha=0.3, axis='y')

    # Valeurs sur les barres
    for bar, value in zip(bars, values):
        ax4.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                '.1f', ha='center', va='bottom', fontsize=10)

    plt.suptitle('Analyse Complète d\'un Signal Électronique', fontsize=16)
    plt.tight_layout()
    plt.show()

    print("
Analyse du signal électronique :")
    print(".2f")
    print(".2f")
    print(".2f")
    print(".2f")
    print(".2f")

signal_analysis_visualization()
```

### **Exercice 3 : Dashboard de Monitoring Système**

```python
print("=== EXERCICE : DASHBOARD MONITORING ===")

def system_monitoring_dashboard():
    """Dashboard de monitoring système simulé"""

    # Simulation de métriques système
    np.random.seed(42)
    time_points = 100
    time_axis = np.arange(time_points)

    # CPU Usage (%)
    cpu_base = 20 + 30 * np.sin(2 * np.pi * time_axis / 24)  # Cycle quotidien
    cpu_noise = np.random.normal(0, 5, time_points)
    cpu_usage = np.clip(cpu_base + cpu_noise, 0, 100)

    # Memory Usage (%)
    memory_trend = 50 + 0.5 * time_axis  # Léger trend croissant
    memory_noise = np.random.normal(0, 3, time_points)
    memory_usage = np.clip(memory_trend + memory_noise, 0, 100)

    # Network I/O (MB/s)
    network_base = 10 + 5 * np.sin(2 * np.pi * time_axis / 12)  # Cycle de 12 points
    network_spikes = np.random.exponential(0.1, time_points) * 20  # Pics occasionnels
    network_io = network_base + network_spikes

    # Disk Usage (%)
    disk_usage = 45 + np.random.normal(0, 2, time_points)
    disk_usage = np.clip(disk_usage, 35, 95)

    # Création du dashboard
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 10))

    # 1. CPU Usage
    ax1.plot(time_axis, cpu_usage, 'b-', linewidth=2, label='CPU Usage')
    ax1.fill_between(time_axis, cpu_usage, alpha=0.3, color='blue')
    ax1.axhline(y=80, color='red', linestyle='--', alpha=0.7, label='Seuil critique')
    ax1.set_title('Utilisation CPU (%)', fontsize=14, fontweight='bold')
    ax1.set_ylabel('Pourcentage')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    ax1.set_ylim(0, 100)

    # Statistiques CPU
    cpu_mean = np.mean(cpu_usage)
    cpu_max = np.max(cpu_usage)
    cpu_over_80 = np.sum(cpu_usage > 80)
    ax1.text(0.02, 0.98, '.1f',
             transform=ax1.transAxes, verticalalignment='top',
             bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.8))

    # 2. Memory Usage
    ax2.plot(time_axis, memory_usage, 'g-', linewidth=2, label='Memory Usage')
    ax2.fill_between(time_axis, memory_usage, alpha=0.3, color='green')
    ax2.axhline(y=90, color='red', linestyle='--', alpha=0.7, label='Seuil critique')
    ax2.set_title('Utilisation Mémoire (%)', fontsize=14, fontweight='bold')
    ax2.set_ylabel('Pourcentage')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    ax2.set_ylim(0, 100)

    # Tendance mémoire
    z = np.polyfit(time_axis, memory_usage, 1)
    trend = z[0] * time_axis + z[1]
    ax2.plot(time_axis, trend, 'r--', linewidth=2, label='Tendance')
    ax2.legend()

    # 3. Network I/O
    ax3.plot(time_axis, network_io, 'purple', linewidth=2, label='Network I/O')
    ax3.fill_between(time_axis, network_io, alpha=0.3, color='purple')
    ax3.set_title('E/S Réseau (MB/s)', fontsize=14, fontweight='bold')
    ax3.set_xlabel('Temps')
    ax3.set_ylabel('Débit (MB/s)')
    ax3.legend()
    ax3.grid(True, alpha=0.3)

    # Histogramme intégré
    ax3_hist = ax3.twinx()
    ax3_hist.hist(network_io, bins=20, alpha=0.3, color='orange', density=True)
    ax3_hist.set_ylabel('Densité de probabilité', color='orange')
    ax3_hist.tick_params(axis='y', labelcolor='orange')

    # 4. Disk Usage + Status
    ax4.plot(time_axis, disk_usage, 'orange', linewidth=2, label='Disk Usage')
    ax4.fill_between(time_axis, disk_usage, alpha=0.3, color='orange')

    # Zones colorées pour les seuils
    ax4.axhspan(0, 70, alpha=0.2, color='green', label='Normal')
    ax4.axhspan(70, 85, alpha=0.2, color='yellow', label='Attention')
    ax4.axhspan(85, 100, alpha=0.2, color='red', label='Critique')

    ax4.set_title('Utilisation Disque (%)', fontsize=14, fontweight='bold')
    ax4.set_xlabel('Temps')
    ax4.set_ylabel('Pourcentage')
    ax4.legend()
    ax4.grid(True, alpha=0.3)
    ax4.set_ylim(30, 100)

    # Indicateurs visuels
    disk_current = disk_usage[-1]
    if disk_current > 85:
        status_color = 'red'
        status_text = 'CRITIQUE'
    elif disk_current > 70:
        status_color = 'orange'
        status_text = 'ATTENTION'
    else:
        status_color = 'green'
        status_text = 'NORMAL'

    ax4.text(0.02, 0.98, 'Statut: ' + status_text,
             transform=ax4.transAxes, verticalalignment='top',
             bbox=dict(boxstyle='round', facecolor=status_color, alpha=0.8),
             color='white', fontweight='bold')

    plt.suptitle('Dashboard de Monitoring Système', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.show()

    # Rapport de synthèse
    print("
Rapport de synthèse du système :")
    print(".1f")
    print(".1f")
    print(".1f")
    print(".1f")
    print(".1f")
    print(".1f")

    # Alertes
    alerts = []
    if np.mean(cpu_usage) > 70:
        alerts.append("CPU : Utilisation moyenne élevée")
    if memory_usage[-1] > 90:
        alerts.append("Mémoire : Seuil critique dépassé")
    if np.max(network_io) > 50:
        alerts.append("Réseau : Pics de trafic détectés")
    if disk_usage[-1] > 85:
        alerts.append("Disque : Espace critique")

    if alerts:
        print("
🚨 ALERTES :")
        for alert in alerts:
            print(f"  • {alert}")
    else:
        print("
✅ Aucun problème critique détecté")

system_monitoring_dashboard()
```

---

## 🎉 CONCLUSION

**La visualisation avec NumPy et Matplotlib est un art qui transforme les données brutes en insights visuels puissants.** Cette introduction couvre les principes fondamentaux pour créer des graphiques professionnels et informatifs.

**Règle d'or :**
- **Comprendre l'anatomie** des graphiques avant de les créer
- **Choisir le bon type** de graphique pour vos données
- **Personnaliser systématiquement** l'apparence et les labels
- **Optimiser pour le format** final (écran, publication, web)

---

## 📋 POINTS CLÉS À RETENIR

### **Installation et Configuration :**
✅ **pip install matplotlib** : Installation simple
✅ **plt.style.use()** : Styles prédéfinis modernes
✅ **plt.rcParams** : Configuration globale
✅ **%matplotlib inline** : Intégration Jupyter

### **Éléments de Base :**
✅ **plt.figure()** : Conteneur principal
✅ **plt.plot()** : Courbes et lignes
✅ **plt.xlabel/ylabel()** : Étiquettes des axes
✅ **plt.title()** : Titre du graphique
✅ **plt.legend()** : Légende des séries

### **Personnalisation :**
✅ **color, linewidth, linestyle** : Apparence des lignes
✅ **marker, markersize** : Forme et taille des points
✅ **alpha** : Transparence
✅ **plt.grid()** : Grille de référence
✅ **plt.xlim/ylim()** : Limites des axes

### **Styles et Couleurs :**
✅ **Noms de couleurs** : 'red', 'blue', etc.
✅ **Codes hexadécimaux** : '#FF0000', '#00FF00'
✅ **RGB normalisé** : (1,0,0), (0,1,0)
✅ **Palettes** : 'viridis', 'plasma', 'Set1'

### **Export et Formats :**
✅ **plt.savefig()** : Sauvegarde haute qualité
✅ **dpi=300** : Résolution publication
✅ **bbox_inches='tight'** : Suppression marges
✅ **format='pdf'** : Vectoriel pour LaTeX

### **Bonnes Pratiques :**
✅ **plt.tight_layout()** : Ajustement automatique
✅ **plt.close()** : Gestion mémoire
✅ **Figsize approprié** : (10,6) standard
✅ **Police lisible** : 12pt minimum
✅ **Contraste suffisant** : Couleurs distinctes

### **Types de Graphiques :**
✅ **plot()** : Courbes continues
✅ **scatter()** : Nuages de points
✅ **bar()** : Diagramme en barres
✅ **hist()** : Histogrammes
✅ **imshow()** : Images et matrices
✅ **contour()** : Lignes de niveau

### **Échelles et Axes :**
✅ **plt.xscale()/yscale()** : Échelles log, symlog
✅ **plt.xticks()/yticks()** : Personnalisation ticks
✅ **plt.axhline()/axvline()** : Lignes de référence
✅ **Axes secondaires** : plt.twinx(), twiny()

### **Annotations :**
✅ **plt.text()** : Texte arbitraire
✅ **plt.annotate()** : Flèches et labels
✅ **bbox** : Boîtes autour du texte
✅ **arrowprops** : Style des flèches

### **Performance :**
✅ **Vectorisation NumPy** : Calculs optimisés
✅ **Éviter les boucles** explicites
✅ **plt.ioff()** : Mode non-interactif
✅ **Réutiliser les figures** : clear() au lieu de figure()

### **Débogage :**
✅ **Vérifier les dimensions** des données
✅ **plt.show()** : Affichage explicite
✅ **len(plt.get_fignums())** : Nombre de figures
✅ **plt.close('all')** : Nettoyage complet
✅ **try/except** : Gestion d'erreurs
