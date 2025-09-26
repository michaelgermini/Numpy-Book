# Indexation et Slicing : Accès aux Éléments

## Introduction

L'indexation et le slicing sont des opérations fondamentales en NumPy. Elles permettent d'accéder, modifier et extraire des parties spécifiques des tableaux de manière efficace et intuitive.

## Indexation de base

### Accès par indice

```python
import numpy as np

# Création d'un tableau 1D
arr = np.array([10, 20, 30, 40, 50])
print("Tableau original :", arr)

# Accès au premier élément (indice 0)
premier = arr[0]
print("Premier élément :", premier)

# Accès au dernier élément
dernier = arr[-1]
print("Dernier élément :", dernier)

# Accès à un élément spécifique
troisieme = arr[2]
print("Troisième élément :", troisieme)
```

**🎯 Objectif :**
Accéder aux éléments individuels d'un tableau NumPy.

**📝 Syntaxe :**
- `array[indice]` : Accès par position
- `array[-1]` : Dernier élément
- Indices commencent à 0

**🔍 Explication détaillée :**
- **arr[0]** : Premier élément (position 0)
- **arr[-1]** : Dernier élément (équivalent à arr[4] pour un tableau de 5 éléments)
- **arr[2]** : Troisième élément (position 2)

### Indexation multidimensionnelle

```python
# Création d'une matrice 2D
matrice = np.array([[1, 2, 3],
                    [4, 5, 6],
                    [7, 8, 9]])
print("Matrice 2D :")
print(matrice)

# Accès élément [ligne, colonne]
element_1_2 = matrice[1, 2]  # Ligne 1, colonne 2
print("Élément [1,2] :", element_1_2)

# Première ligne
ligne_0 = matrice[0, :]
print("Première ligne :", ligne_0)

# Deuxième colonne
colonne_1 = matrice[:, 1]
print("Deuxième colonne :", colonne_1)
```

**💡 Concepts clés :**
- **Coordonnées** : [ligne, colonne] pour les matrices 2D
- **Slice complet** : `:` pour toute la ligne/colonne
- **Zéro-based** : Indices commencent toujours à 0

## Slicing de base

### Extraction de sous-tableaux

```python
arr = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
print("Tableau original :", arr)

# Slicing [début:fin:pas]
sous_tableau = arr[2:7]  # Éléments d'indice 2 à 6
print("arr[2:7] :", sous_tableau)

# Tous les 2 éléments
pas_2 = arr[::2]
print("arr[::2] :", pas_2)

# Inverser le tableau
inverse = arr[::-1]
print("arr[::-1] :", inverse)
```

**🎯 Objectif :**
Extraire des portions continues ou avec un pas régulier.

**📝 Syntaxe générale :**
```python
array[début:fin:pas]
```

**🔍 Explication détaillée :**
- **arr[2:7]** : De l'indice 2 (inclus) à 7 (exclus)
- **arr[::2]** : Tous les éléments avec un pas de 2
- **arr[::-1]** : Inversion complète du tableau

### Slicing multidimensionnel

```python
matrice = np.array([[1, 2, 3, 4],
                    [5, 6, 7, 8],
                    [9, 10, 11, 12]])

print("Matrice originale :")
print(matrice)

# Extraire un bloc 2x2
bloc = matrice[0:2, 1:3]
print("\\nBloc [0:2, 1:3] :")
print(bloc)

# Lignes paires, colonnes impaires
selectif = matrice[::2, 1::2]
print("\\nLignes paires, colonnes impaires :")
print(selectif)

# Dernière ligne
derniere_ligne = matrice[-1, :]
print("\\nDernière ligne :", derniere_ligne)
```

## Modification par indexation

### Modification d'éléments individuels

```python
arr = np.array([10, 20, 30, 40, 50])
print("Avant modification :", arr)

# Modifier un élément
arr[2] = 99
print("Après arr[2] = 99 :", arr)

# Modifier plusieurs éléments avec slicing
arr[1:4] = [21, 31, 41]
print("Après modification slice :", arr)
```

**⚠️ Points importants :**
- Les modifications sont **in-place** (modifient le tableau original)
- Utilisez avec précaution pour éviter les effets de bord
- Créez des copies si nécessaire : `arr.copy()`

### Modification conditionnelle

```python
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print("Tableau original :", arr)

# Modifier les éléments pairs
arr[arr % 2 == 0] = 0
print("Après modification éléments pairs :", arr)

# Créer un masque booléen
masque = arr > 5
print("Masque (éléments > 5) :", masque)

# Utiliser le masque pour modification
arr[masque] = 99
print("Après modification avec masque :", arr)
```

**🎯 Objectif :**
Modifier plusieurs éléments selon des conditions.

**💡 Concepts clés :**
- **Masque booléen** : Tableau de True/False
- **Indexation booléenne** : Sélection par conditions
- **Opérations vectorisées** : Appliquées à tous les éléments sélectionnés

## Indexation avancée

### Indexation par tableaux d'indices

```python
arr = np.array([10, 20, 30, 40, 50, 60])
print("Tableau original :", arr)

# Indices spécifiques
indices = [0, 2, 4]
selection = arr[indices]
print("Sélection par indices :", selection)

# Indices répétés (permet les doublons)
indices_rep = [1, 1, 3, 3, 5]
selection_rep = arr[indices_rep]
print("Avec répétitions :", selection_rep)
```

### Indexation fancy (avancée)

```python
# Matrice 2D
matrice = np.array([[1, 2, 3],
                    [4, 5, 6],
                    [7, 8, 9]])

print("Matrice :")
print(matrice)

# Sélection de lignes spécifiques
lignes_voulues = [0, 2]
selection_lignes = matrice[lignes_voulues, :]
print("\\nLignes 0 et 2 :")
print(selection_lignes)

# Sélection en damier
lignes = [0, 1, 2, 0, 1, 2]
colonnes = [0, 1, 2, 2, 1, 0]
damier = matrice[lignes, colonnes]
print("\\nSélection damier :", damier)
```

## Bonnes pratiques et pièges courants

### Créer des copies pour éviter les effets de bord

```python
arr = np.array([1, 2, 3, 4, 5])

# ❌ Mauvaise pratique : référence
sous_arr_ref = arr[1:4]
sous_arr_ref[0] = 99
print("Effet de bord :", arr)  # Modifié !

# ✅ Bonne pratique : copie explicite
arr = np.array([1, 2, 3, 4, 5])
sous_arr_copy = arr[1:4].copy()
sous_arr_copy[0] = 99
print("Sans effet de bord :", arr)  # Non modifié
```

### Gestion des dimensions

```python
arr = np.array([[1, 2, 3], [4, 5, 6]])

# Conserver les dimensions
ligne_conservee = arr[0:1, :]  # Forme (1, 3)
print("Avec dimension conservée :", ligne_conservee.shape)

# Réduire les dimensions
ligne_reduite = arr[0, :]  # Forme (3,)
print("Dimension réduite :", ligne_reduite.shape)

# Conserver explicitement
ligne_forcee = arr[0:1, :].squeeze()  # Force réduction
print("Forcée réduite :", ligne_forcee.shape)
```

## Exercices pratiques

### Exercice 1 : Manipulation de matrice

```python
import numpy as np

# Créer une matrice 5x5
matrice = np.arange(25).reshape(5, 5)
print("Matrice 5x5 :")
print(matrice)

# 1. Extraire la diagonale
diagonale = matrice.diagonal()
print("\\nDiagonale :", diagonale)

# 2. Extraire le coin supérieur gauche 3x3
coin_haut_gauche = matrice[:3, :3]
print("\\nCoin supérieur gauche :")
print(coin_haut_gauche)

# 3. Inverser les lignes
lignes_inversees = matrice[::-1, :]
print("\\nLignes inversées :")
print(lignes_inversees)

# 4. Créer un damier
damier = np.zeros((5, 5), dtype=int)
damier[::2, ::2] = 1
damier[1::2, 1::2] = 1
print("\\nDamier :")
print(damier)
```

### Exercice 2 : Indexation conditionnelle

```python
# Créer un tableau avec des valeurs aléatoires
np.random.seed(42)  # Pour reproductibilité
data = np.random.randint(0, 100, 20)
print("Données aléatoires :", data)

# 1. Trouver les valeurs supérieures à 50
masque_superieur_50 = data > 50
valeurs_superieures = data[masque_superieur_50]
print("\\nValeurs > 50 :", valeurs_superieures)

# 2. Remplacer les valeurs paires par -1
data_modifie = data.copy()
data_modifie[data_modifie % 2 == 0] = -1
print("\\nValeurs paires remplacées par -1 :", data_modifie)

# 3. Créer un masque complexe
masque_complexe = (data > 30) & (data < 70) & (data % 2 == 1)
valeurs_complexes = data[masque_complexe]
print("\\nValeurs entre 30-70 et impaires :", valeurs_complexes)
```

## Résumé des techniques d'indexation

| Technique | Syntaxe | Exemple | Description |
|-----------|---------|---------|-------------|
| **Simple** | `arr[i]` | `arr[2]` | Élément à l'indice i |
| **Slice** | `arr[d:f:p]` | `arr[1:5:2]` | Portion avec pas |
| **Négatif** | `arr[-i]` | `arr[-1]` | Depuis la fin |
| **Booléen** | `arr[mask]` | `arr > 5` | Selon condition |
| **Fancy** | `arr[indices]` | `arr[[1,3,5]]` | Indices multiples |
| **Multi-D** | `arr[i,j]` | `mat[0,2]` | Coordonnées |

## Points clés à retenir

✅ **Zéro-based** : Les indices commencent toujours à 0
✅ **Slices exclusifs** : `[start:end]` exclut `end`
✅ **Copies vs références** : Utilisez `.copy()` pour éviter les effets de bord
✅ **Masques booléens** : Puissant pour la sélection conditionnelle
✅ **Vectorisation** : Appliquez les opérations à tous les éléments sélectionnés

L'indexation et le slicing sont au cœur de la manipulation efficace des données en NumPy. Maîtrisez ces techniques pour exploiter pleinement la puissance de la bibliothèque !
