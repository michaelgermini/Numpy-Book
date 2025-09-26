# 📖 EXEMPLES DÉTAILLÉS DE CONTENU POUR LES CHAPITRES

Ce fichier montre comment structurer et expliquer le code dans chaque chapitre du livre NumPy.

---

## 📋 MÉTHODOLOGIE POUR EXPLIQUER LE CODE

### **Structure recommandée pour chaque explication de code :**

1. **🎯 Objectif** : Que fait ce code ?
2. **📝 Syntaxe** : Comment l'écrire
3. **🔍 Explication détaillée** : Chaque ligne/partie
4. **💡 Concepts clés** : Notions apprises
5. **⚠️ Points importants** : Choses à retenir
6. **🚀 Exemples pratiques** : Cas d'usage
7. **🔧 Alternatives** : Autres façons de faire

---

## 📚 CHAPITRE 1.1 : QU'EST-CE QUE NUMPY ?

### **Contenu du fichier : `sous_chapitre_1_1_quest_ce_numpy.md`**

```markdown
# Qu'est-ce que NumPy ? Les tableaux multidimensionnels

## Introduction

NumPy (Numerical Python) est la bibliothèque fondamentale pour le calcul scientifique en Python. Au cœur de NumPy se trouvent les **tableaux multidimensionnels** (arrays), qui offrent des performances et une syntaxe bien supérieures aux listes Python traditionnelles.

## Différences avec les listes Python

### Comparaison visuelle

| Aspect | Liste Python | Tableau NumPy |
|--------|--------------|---------------|
| **Création** | `[1, 2, 3]` | `np.array([1, 2, 3])` |
| **Type** | `list` | `numpy.ndarray` |
| **Performance** | Lente | 10-100x plus rapide |
| **Mémoire** | Inefficace | Optimisée |
| **Opérations** | Boucles requises | Vectorisées |

### Exemple comparatif

```python
import numpy as np
import time

# Création de données de test
size = 1000000

# === AVEC LISTES PYTHON ===
python_list = list(range(size))
start_time = time.time()

# Addition élément par élément (LENTE)
result_list = []
for i in range(len(python_list)):
    result_list.append(python_list[i] + 1)

python_time = time.time() - start_time
print(f"Listes Python : {python_time:.4f} secondes")

# === AVEC NUMPY ===
numpy_array = np.arange(size)
start_time = time.time()

# Addition vectorisée (RAPIDE)
result_array = numpy_array + 1

numpy_time = time.time() - start_time
print(f"NumPy : {numpy_time:.4f} secondes")
print(f"NumPy est {python_time/numpy_time:.1f}x plus rapide !")
```

**🎯 Objectif du code :**
Démontrer la différence de performance entre les listes Python et les tableaux NumPy pour les mêmes opérations.

**📝 Syntaxe utilisée :**
- `import numpy as np` : Import conventionnel de NumPy
- `np.arange(size)` : Création d'une séquence de nombres
- `array + 1` : Addition vectorisée (pas de boucle !)
- `time.time()` : Mesure du temps d'exécution

**🔍 Explication détaillée :**
1. **Ligne 9** : Import de NumPy avec l'alias standard `np`
2. **Ligne 12** : Création d'une liste Python avec `range()`
3. **Ligne 15-18** : Boucle explicite pour additionner 1 à chaque élément
4. **Ligne 22** : Création d'un tableau NumPy équivalent
5. **Ligne 25** : Addition vectorisée - NumPy fait la boucle automatiquement !
6. **Ligne 28** : Calcul du gain de performance

**💡 Concepts clés apprentissage :**
- **Vectorisation** : NumPy évite les boucles explicites
- **Broadcasting** : Opérations appliquées automatiquement à tous les éléments
- **Performance** : Algorithmes optimisés en C sous le capot

**⚠️ Points importants à retenir :**
- NumPy est **mutable** (modifiable) contrairement aux tuples
- Les opérations sont **élément-par-élément** par défaut
- La **mémoire est contiguë** pour des accès plus rapides
- **Types homogènes** : tous les éléments du même type

**🚀 Exemples pratiques :**
```python
# Calcul scientifique
temperatures = np.array([20.5, 25.3, 18.9, 22.1])
moyenne = np.mean(temperatures)  # Calcul automatique

# Traitement d'images
image = np.zeros((100, 100, 3))  # Image RGB 100x100
image[:, :, 0] = 1  # Canal rouge à 100%

# Statistiques
notes = np.array([12, 15, 8, 18, 14])
mediane = np.median(notes)
ecart_type = np.std(notes)
```

## Installation et premiers pas

### Installation

```bash
# Via pip (recommandé)
pip install numpy

# Via conda
conda install numpy

# Vérification
python -c "import numpy as np; print('NumPy version:', np.__version__)"
```

### Import et utilisation de base

```python
# Import standard
import numpy as np

# Vérification de la version
print("Version NumPy :", np.__version__)
print("Version Python :", np.__version__)

# Premier tableau
mon_tableau = np.array([1, 2, 3, 4, 5])
print("Mon premier tableau :", mon_tableau)
print("Type :", type(mon_tableau))
print("Forme :", mon_tableau.shape)
print("Type des éléments :", mon_tableau.dtype)
```

**🔍 Explication détaillée :**
- **Import** : `import numpy as np` est la convention standard
- **Version** : `__version__` pour vérifier l'installation
- **Création** : `np.array()` transforme une liste en tableau NumPy
- **Propriétés** :
  - `.shape` : dimensions du tableau
  - `.dtype` : type des éléments (int64, float64, etc.)
  - `.ndim` : nombre de dimensions

## Types de données NumPy

### Types numériques courants

| Type NumPy | Description | Plage | Taille |
|------------|-------------|-------|--------|
| `int8` | Entier 8 bits | -128 à 127 | 1 octet |
| `int16` | Entier 16 bits | -32,768 à 32,767 | 2 octets |
| `int32` | Entier 32 bits | -2.1e9 à 2.1e9 | 4 octets |
| `int64` | Entier 64 bits | -9.2e18 à 9.2e18 | 8 octets |
| `float16` | Flottant 16 bits | ~1e-4 précision | 2 octets |
| `float32` | Flottant 32 bits | ~1e-7 précision | 4 octets |
| `float64` | Flottant 64 bits | ~1e-15 précision | 8 octets |

### Exemple d'utilisation des types

```python
# Types entiers
entiers = np.array([1, 2, 3], dtype=np.int32)
print("Entiers 32 bits :", entiers.dtype)

# Types flottants
flottants = np.array([1.0, 2.0, 3.0], dtype=np.float64)
print("Flottants 64 bits :", flottants.dtype)

# Conversion automatique
mixte = np.array([1, 2.5, 3])  # Devient float64
print("Type automatique :", mixte.dtype)

# Économie de mémoire
petits_entiers = np.array([1, 2, 3], dtype=np.int8)
print("Économie mémoire :", petits_entiers.dtype)
print("Taille en mémoire :", petits_entiers.nbytes, "octets")
```

**💡 Concepts clés :**
- **Types explicites** : Contrôle précis du stockage
- **Conversion automatique** : NumPy choisit le type le plus général
- **Économie mémoire** : Types plus petits pour les grandes données
- **Précision** : Choix entre vitesse et précision

## Exercices pratiques

### Exercice 1 : Premiers pas avec NumPy

**Objectif :** Créer vos premiers tableaux et découvrir les propriétés.

```python
import numpy as np

# 1. Créer un tableau simple
mon_tableau = np.array([10, 20, 30, 40, 50])
print("Tableau créé :", mon_tableau)

# 2. Examiner les propriétés
print("Forme :", mon_tableau.shape)
print("Nombre de dimensions :", mon_tableau.ndim)
print("Nombre d'éléments :", mon_tableau.size)
print("Type des éléments :", mon_tableau.dtype)

# 3. Créer un tableau multidimensionnel
matrice = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("\\nMatrice créée :")
print(matrice)
print("Forme de la matrice :", matrice.shape)
```

### Exercice 2 : Comparaison de performance

**Objectif :** Mesurer concrètement les gains de performance.

```python
import numpy as np
import time

# Créer des données de test
taille = 1000000

# Test avec listes Python
liste_python = list(range(taille))
debut = time.time()

# Opération avec liste (boucle explicite)
resultat_liste = [x * 2 + 1 for x in liste_python]

temps_liste = time.time() - debut

# Test avec NumPy
tableau_numpy = np.arange(taille)
debut = time.time()

# Opération vectorisée
resultat_numpy = tableau_numpy * 2 + 1

temps_numpy = time.time() - debut

# Résultats
print("=== COMPARAISON DE PERFORMANCE ===")
print(f"Temps listes Python : {temps_liste:.4f} secondes")
print(f"Temps NumPy : {temps_numpy:.4f} secondes")
print(f"Gain de performance : {temps_liste/temps_numpy:.1f}x plus rapide")

# Vérification des résultats
print("\\nRésultats identiques :", np.array_equal(resultat_liste, resultat_numpy))
```

## Résumé du chapitre

Dans ce chapitre inaugural, nous avons découvert :

✅ **Qu'est-ce que NumPy** : Bibliothèque fondamentale du calcul scientifique Python
✅ **Les tableaux multidimensionnels** : Structure de données au cœur de NumPy
✅ **Les différences avec les listes** : Performance, mémoire, syntaxe
✅ **L'installation** : Via pip ou conda
✅ **Les premiers pas** : Création et propriétés des tableaux
✅ **Les types de données** : Contrôle précis du stockage mémoire

**Point clé :** NumPy révolutionne le calcul numérique en Python en offrant des performances exceptionnelles grâce à la vectorisation et à des algorithmes optimisés en C.

---

**Exercice de synthèse :**
Créez un programme qui :
1. Génère un tableau de 1 million de nombres aléatoires
2. Calcule la moyenne, l'écart-type et les quartiles
3. Mesure le temps d'exécution
4. Compare avec une implémentation utilisant uniquement des listes Python
```

---

## 📚 CHAPITRE 2.1 : CRÉATION DE TABLEAUX

### **Contenu du fichier : `sous_chapitre_2_1_creation_tableaux.md`**

```markdown
# Création de tableaux NumPy : Toutes les méthodes

## Introduction

NumPy offre de nombreuses méthodes pour créer des tableaux. Cette flexibilité permet d'adapter la création aux besoins spécifiques de chaque problème.

## 1. Création à partir de séquences existantes

### De listes Python

```python
import numpy as np

# Liste simple
liste = [1, 2, 3, 4, 5]
tableau = np.array(liste)
print("De liste :", tableau)
print("Type :", tableau.dtype)

# Liste imbriquée (matrice)
matrice_liste = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
matrice = np.array(matrice_liste)
print("\\nMatrice 3x3 :")
print(matrice)
print("Forme :", matrice.shape)
```

**🎯 Objectif :**
Convertir des structures Python classiques en tableaux NumPy.

**📝 Syntaxe :**
- `np.array(sequence)` : Constructeur principal
- Supporte listes, tuples, autres arrays
- Infère automatiquement le type approprié

**🔍 Détails techniques :**
- **Inférence de type** : NumPy choisit le type le plus général
- **Copie vs référence** : `np.array()` crée toujours une copie
- **Dimensions** : Détecte automatiquement les dimensions

### De tuples et autres séquences

```python
# De tuple
tuple_data = (10, 20, 30, 40)
array_from_tuple = np.array(tuple_data)
print("De tuple :", array_from_tuple)

# De range
range_array = np.array(range(5))
print("De range :", range_array)

# De générateur (attention : consomme le générateur)
def generateur():
    for i in range(3):
        yield i * 10

gen_array = np.array(list(generateur()))
print("De générateur :", gen_array)
```

## 2. Création de tableaux spéciaux

### Tableaux de zéros

```python
# Vecteur de zéros
zeros_1d = np.zeros(5)
print("Zéros 1D :", zeros_1d)

# Matrice de zéros
zeros_2d = np.zeros((3, 4))
print("\\nZéros 2D :")
print(zeros_2d)

# Tenseur de zéros
zeros_3d = np.zeros((2, 3, 4))
print("\\nZéros 3D forme :", zeros_3d.shape)

# Avec type spécifique
zeros_int = np.zeros(5, dtype=np.int32)
print("\\nZéros entiers :", zeros_int.dtype)
```

**💡 Concepts clés :**
- **Initialisation** : Mémoire pré-allouée avec des valeurs par défaut
- **Types explicites** : Contrôle du type de données
- **Multi-dimensions** : Support natif des tableaux N-D

### Tableaux d'uns

```python
# Similaire à zeros() mais avec des 1
ones_1d = np.ones(4)
print("Uns 1D :", ones_1d)

ones_2d = np.ones((2, 3))
print("\\nUns 2D :")
print(ones_2d)

# Combinaison avec multiplication
dix_matrix = 10 * np.ones((3, 3))
print("\\nMatrice de 10 :")
print(dix_matrix)
```

### Tableaux vides (non initialisés)

```python
# ⚠️ ATTENTION : valeurs aléatoires !
empty_array = np.empty(5)
print("Tableau vide :", empty_array)

# Plus rapide que zeros() mais valeurs imprévisibles
empty_matrix = np.empty((2, 3))
print("\\nMatrice vide :")
print(empty_matrix)
```

**⚠️ Points importants :**
- `np.empty()` est le plus rapide mais contient des valeurs aléatoires
- Utilisez uniquement quand vous allez réécrire toutes les valeurs
- Préférez `np.zeros()` pour l'initialisation propre

## 3. Création de séquences

### arange() : plage arithmétique

```python
# Similaire à range() mais retourne un array
sequence = np.arange(10)
print("0 à 9 :", sequence)

# Avec pas
pas_2 = np.arange(0, 10, 2)
print("0,2,4,6,8 :", pas_2)

# Nombres négatifs
negatifs = np.arange(-5, 6, 2)
print("-5,-3,-1,1,3,5 :", negatifs)

# Type flottant
flottants = np.arange(0, 2, 0.5)
print("0.0,0.5,1.0,1.5 :", flottants)
```

**🎯 Objectif :**
Créer des séquences arithmétiques (progression arithmétique).

**📝 Comparaison avec range() :**
```python
# Python range()
python_range = range(0, 10, 2)
print("Range Python :", list(python_range))

# NumPy arange()
numpy_arange = np.arange(0, 10, 2)
print("NumPy arange :", numpy_arange)
print("Type range :", type(python_range))
print("Type arange :", type(numpy_arange))
```

### linspace() : valeurs espacées régulièrement

```python
# 11 valeurs entre 0 et 1 (inclus)
lineaire = np.linspace(0, 1, 11)
print("Linspace 0 à 1 :", lineaire)

# 5 valeurs entre 10 et 20
espaces = np.linspace(10, 20, 5)
print("\\n10 à 20 (5 valeurs) :", espaces)

# Avec retour des pas
valeurs, pas = np.linspace(0, 10, 6, retstep=True)
print("\\nValeurs :", valeurs)
print("Pas entre valeurs :", pas)
```

**🔍 Différence arange vs linspace :**
- **arange** : Définit le pas, calcule le nombre de points
- **linspace** : Définit le nombre de points, calcule le pas

```python
# Même intervalle, résultats différents
arange_result = np.arange(0, 1, 0.2)  # Pas de 0.2
linspace_result = np.linspace(0, 1, 6)  # 6 points

print("arange(0, 1, 0.2) :", arange_result)
print("linspace(0, 1, 6) :", linspace_result)
```

### logspace() : échelle logarithmique

```python
# 5 points entre 10^0 et 10^2
log_values = np.logspace(0, 2, 5)
print("Logspace 1 à 100 :", log_values)

# Base 2
log2_values = np.logspace(0, 3, 4, base=2)
print("\\nBase 2 (1,2,4,8) :", log2_values)
```

## 4. Création de matrices spéciales

### Matrice identité

```python
# Matrice identité 3x3
identite = np.eye(3)
print("Identité 3x3 :")
print(identite)

# Matrice identité 4x4 avec décalage
identite_decalee = np.eye(4, k=1)  # Diagonale supérieure
print("\\nIdentité décalée :")
print(identite_decalee)
```

### Matrices triangulaires

```python
# Triangle inférieur
triangle_inf = np.tril(np.array([[1,2,3],[4,5,6],[7,8,9]]))
print("Triangle inférieur :")
print(triangle_inf)

# Triangle supérieur
triangle_sup = np.triu(np.array([[1,2,3],[4,5,6],[7,8,9]]))
print("\\nTriangle supérieur :")
print(triangle_sup)
```

## 5. Création aléatoire

### Nombres aléatoires uniformes

```python
# Array 1D aléatoire [0,1)
random_1d = np.random.rand(5)
print("Aléatoire uniforme 1D :", random_1d)

# Array 2D aléatoire
random_2d = np.random.rand(3, 4)
print("\\nAléatoire uniforme 2D :")
print(random_2d)

# Array 3D aléatoire
random_3d = np.random.rand(2, 3, 4)
print("\\nAléatoire uniforme 3D forme :", random_3d.shape)
```

### Nombres aléatoires entiers

```python
# Entiers aléatoires entre 0 et 9
entiers_random = np.random.randint(0, 10, 8)
print("Entiers 0-9 :", entiers_random)

# Matrice d'entiers
matrix_random = np.random.randint(1, 7, (3, 3))  # Comme un dé
print("\\nMatrice dé 3x3 :")
print(matrix_random)
```

### Distributions normales

```python
# Loi normale standard (moyenne=0, écart-type=1)
normal_standard = np.random.randn(5)
print("Normale standard :", normal_standard)

# Loi normale personnalisée
normal_custom = np.random.normal(10, 2, 5)  # Moyenne=10, écart-type=2
print("Normale μ=10, σ=2 :", normal_custom)
```

## 6. Performance et bonnes pratiques

### Comparaison des méthodes

```python
import time

size = 10000

# Méthode 1: Liste Python puis conversion
start = time.time()
liste = list(range(size))
array1 = np.array(liste)
time1 = time.time() - start

# Méthode 2: Création directe NumPy
start = time.time()
array2 = np.arange(size)
time2 = time.time() - start

print("=== COMPARAISON PERFORMANCE ===")
print(f"Liste → Array : {time1:.6f} secondes")
print(f"Création directe : {time2:.6f} secondes")
print(f"Gain : {time1/time2:.1f}x plus rapide")

print("\\nRésultats identiques :", np.array_equal(array1, array2))
```

### Bonnes pratiques

```python
# ✅ RECOMMANDÉ
# Type explicite pour la précision
coords = np.array([1.5, 2.7, 3.9], dtype=np.float32)

# Taille connue à l'avance
matrice = np.zeros((1000, 1000), dtype=np.float64)

# Utilisation des fonctions spécialisées
identite = np.eye(5)  # Plus lisible que np.diag([1]*5)

# ❌ À ÉVITER
# Type implicite (peut surprendre)
vague = np.array([1, 2, 3.14])  # Devient float64

# Listes de listes inefficaces pour grandes matrices
big_matrix = np.array([[i*j for i in range(100)] for j in range(100)])
# Préférez : np.outer(np.arange(100), np.arange(100))
```

## Exercices pratiques

### Exercice 1 : Création de motifs

Créez les tableaux suivants :

```python
import numpy as np

# 1. Damier 4x4
print("=== DAMIER 4x4 ===")
damier = np.zeros((4, 4), dtype=int)
damier[::2, ::2] = 1
damier[1::2, 1::2] = 1
print(damier)

# 2. Triangle de Pascal (simplifié)
print("\\n=== TRIANGLE DE PASCAL 5x5 ===")
p = 5
pascal = np.zeros((p, p), dtype=int)
for i in range(p):
    for j in range(i+1):
        if j == 0 or j == i:
            pascal[i, j] = 1
        else:
            pascal[i, j] = pascal[i-1, j-1] + pascal[i-1, j]
print(pascal)

# 3. Spirale
print("\\n=== SPIRALE 5x5 ===")
n = 5
spirale = np.zeros((n, n), dtype=int)
directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
x, y, direction = 0, 0, 0

for num in range(1, n*n + 1):
    spirale[x, y] = num
    next_x, next_y = x + directions[direction][0], y + directions[direction][1]

    if (next_x < 0 or next_x >= n or next_y < 0 or next_y >= n or
        spirale[next_x, next_y] != 0):
        direction = (direction + 1) % 4
        next_x, next_y = x + directions[direction][0], y + directions[direction][1]

    x, y = next_x, next_y

print(spirale)
```

### Exercice 2 : Optimisation mémoire

Comparez l'utilisation mémoire de différents types :

```python
import numpy as np

# Créer un grand tableau avec différents types
size = 1000000

arrays = {
    'int8': np.arange(size, dtype=np.int8),
    'int16': np.arange(size, dtype=np.int16),
    'int32': np.arange(size, dtype=np.int32),
    'int64': np.arange(size, dtype=np.int64),
    'float32': np.arange(size, dtype=np.float32),
    'float64': np.arange(size, dtype=np.float64)
}

print("=== UTILISATION MÉMOIRE ===")
for name, arr in arrays.items():
    print(f"{name:>8} : {arr.nbytes:>8} octets")

print(f"\\nÉconomie int8 vs int64 : {arrays['int64'].nbytes / arrays['int8'].nbytes:.1f}x")
print(f"Économie float32 vs float64 : {arrays['float64'].nbytes / arrays['float32'].nbytes:.1f}x")
```

## Résumé des méthodes de création

| Méthode | Usage | Exemple |
|---------|-------|---------|
| `np.array()` | De séquences existantes | `np.array([1,2,3])` |
| `np.zeros()` | Initialisation à zéro | `np.zeros((3,4))` |
| `np.ones()` | Initialisation à un | `np.ones((2,3))` |
| `np.arange()` | Plage arithmétique | `np.arange(0,10,2)` |
| `np.linspace()` | Points espacés | `np.linspace(0,1,11)` |
| `np.eye()` | Matrice identité | `np.eye(4)` |
| `np.random.rand()` | Aléatoire uniforme | `np.random.rand(5)` |
| `np.random.randn()` | Aléatoire normale | `np.random.randn(5)` |

**Points clés :**
- Choisissez la méthode adaptée à vos besoins
- Spécifiez les types pour optimiser la mémoire
- Préférez les fonctions NumPy aux conversions de listes
- Utilisez `np.empty()` uniquement quand approprié

Cette variété de méthodes fait de NumPy un outil extrêmement flexible pour créer des tableaux adaptés à chaque situation !
```

---

## 🎯 MÉTHODOLOGIE POUR ÉCRIRE LES EXPLICATIONS DE CODE

### **Structure d'explication standard :**

1. **🎯 Objectif** : 1 phrase claire
2. **📝 Syntaxe** : Code avec commentaires
3. **🔍 Explication détaillée** : Par ligne/section
4. **💡 Concepts clés** : 3-5 notions importantes
5. **⚠️ Points importants** : Choses à éviter/retenir
6. **🚀 Exemples pratiques** : Cas d'usage concrets
7. **🔧 Alternatives** : Autres approches

### **Niveaux d'explication :**

#### **Débutant :**
```python
# Simple et direct
tableau = np.array([1, 2, 3])
print(tableau)  # Affiche [1 2 3]
```

#### **Intermédiaire :**
```python
# Avec explication conceptuelle
tableau = np.array([1, 2, 3], dtype=np.float32)
# dtype spécifie le type pour économiser la mémoire
# float32 utilise 4 octets par élément vs 8 pour float64
```

#### **Avancé :**
```python
# Avec optimisation et bonnes pratiques
data = np.array(large_dataset, dtype=np.float32)
# Optimisation mémoire pour datasets volumineux
# Vectorisation automatique des opérations
```

### **Types d'exemples à inclure :**

1. **Basique** : Syntaxe simple et claire
2. **Comparatif** : Listes vs NumPy
3. **Performance** : Mesure des gains
4. **Erreurs communes** : Ce qu'il faut éviter
5. **Cas pratiques** : Applications réelles
6. **Optimisation** : Bonnes pratiques

Cette approche garantit que chaque chapitre soit à la fois éducatif et pratique ! 📚✨

---

**Résumé :** Cette méthodologie permet de créer des chapitres riches et pédagogiques qui expliquent non seulement "comment" mais aussi "pourquoi" et "quand" utiliser chaque fonctionnalité NumPy. 🚀
