# Chapitre 3 : Indexation et slicing

## 3.1 Accès aux éléments

### Indexation 1D
```python
import numpy as np

arr = np.array([10, 20, 30, 40, 50])
print("Tableau :", arr)

# Accès par indice positif
print("Premier élément :", arr[0])
print("Troisième élément :", arr[2])

# Accès par indice négatif
print("Dernier élément :", arr[-1])
print("Avant-dernier :", arr[-2])

# Modification d'un élément
arr[0] = 100
print("Après modification :", arr)
```

### Indexation 2D
```python
arr_2d = np.array([[1, 2, 3, 4],
                    [5, 6, 7, 8],
                    [9, 10, 11, 12]])
print("Tableau 2D :")
print(arr_2d)

# Accès élément [ligne, colonne]
print("Élément [0,0] :", arr_2d[0, 0])
print("Élément [1,2] :", arr_2d[1, 2])
print("Élément [2,3] :", arr_2d[2, 3])

# Modification
arr_2d[0, 0] = 99
print("Après modification [0,0] :")
print(arr_2d)
```

### Indexation 3D
```python
arr_3d = np.array([[[1, 2], [3, 4]],
                   [[5, 6], [7, 8]],
                   [[9, 10], [11, 12]]])
print("Tableau 3D forme :", arr_3d.shape)
print("Élément [0,0,0] :", arr_3d[0, 0, 0])
print("Élément [1,1,1] :", arr_3d[1, 1, 1])
```

## 3.2 Découpage (:)

### Slicing 1D
```python
arr = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])

# Syntaxe : arr[début:fin:pas]
print("Tous les éléments :", arr[:])
print("Du début à l'indice 5 :", arr[:5])
print("De l'indice 2 à la fin :", arr[2:])
print("De 2 à 7 :", arr[2:8])
print("Un élément sur deux :", arr[::2])
print("Inversion :", arr[::-1])
```

### Slicing 2D
```python
arr_2d = np.array([[1, 2, 3, 4, 5],
                    [6, 7, 8, 9, 10],
                    [11, 12, 13, 14, 15],
                    [16, 17, 18, 19, 20]])

print("Tableau 2D :")
print(arr_2d)

# Lignes
print("Première ligne :", arr_2d[0])
print("Dernière ligne :", arr_2d[-1])
print("Lignes 1 à 3 :", arr_2d[1:3])

# Colonnes
print("Première colonne :", arr_2d[:, 0])
print("Colonnes 1 à 3 :", arr_2d[:, 1:4])

# Sous-matrices
print("Bloc 2x3 du coin supérieur gauche :")
print(arr_2d[:2, :3])

print("Bloc 2x2 du coin inférieur droit :")
print(arr_2d[-2:, -2:])
```

### Slicing avec pas
```python
arr = np.array([[1, 2, 3, 4, 5],
                [6, 7, 8, 9, 10],
                [11, 12, 13, 14, 15]])

# Lignes avec pas
print("Toutes les lignes, une sur deux :")
print(arr[::2])

# Colonnes avec pas
print("Toutes les lignes, colonnes une sur deux :")
print(arr[:, ::2])

# Combinaisons
print("Lignes paires, colonnes impaires :")
print(arr[::2, 1::2])
```

## 3.3 Indexation avancée

### Indexation par listes d'indices
```python
arr = np.array([10, 20, 30, 40, 50])

# Sélection par indices spécifiques
indices = [0, 2, 4]
print("Éléments aux indices", indices, ":", arr[indices])

# Avec répétitions
indices_rep = [0, 0, 2, 2, 4]
print("Avec répétitions :", arr[indices_rep])

# Pour tableaux 2D
arr_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("Tableau 2D :")
print(arr_2d)

# Sélection de lignes spécifiques
lignes = [0, 2]
print("Lignes 0 et 2 :")
print(arr_2d[lignes])
```

### Indexation booléenne (masquage)
```python
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

# Masque booléen
masque = arr > 5
print("Masque (éléments > 5) :", masque)
print("Éléments > 5 :", arr[masque])

# Combinaisons de conditions
masque_complexe = (arr >= 3) & (arr <= 7)
print("Éléments entre 3 et 7 :", arr[masque_complexe])

# Modification conditionnelle
arr_copy = arr.copy()
arr_copy[arr_copy % 2 == 0] = -1  # Remplacer les pairs par -1
print("Pairs remplacés par -1 :", arr_copy)
```

### Indexation booléenne 2D
```python
arr_2d = np.array([[1, 2, 3, 4],
                   [5, 6, 7, 8],
                   [9, 10, 11, 12]])

print("Tableau 2D :")
print(arr_2d)

# Masque 2D
masque_2d = arr_2d > 6
print("Masque 2D (>6) :")
print(masque_2d)

print("Éléments >6 :", arr_2d[masque_2d])

# Par lignes ou colonnes
print("Lignes où la somme > 20 :")
sommes_lignes = arr_2d.sum(axis=1)
masque_lignes = sommes_lignes > 20
print(arr_2d[masque_lignes])
```

### Indexation fancy (avancée)
```python
arr_2d = np.array([[1, 2, 3, 4],
                   [5, 6, 7, 8],
                   [9, 10, 11, 12]])

# Indices pour lignes et colonnes
lignes = [0, 1, 2]
colonnes = [1, 3, 1]
print("Éléments [0,1], [1,3], [2,1] :", arr_2d[lignes, colonnes])

# Combinaison avec slicing
print("Première ligne + éléments spécifiques des autres lignes :")
print(arr_2d[0, :])  # Première ligne complète
print(arr_2d[1:, [0, 2]])  # Lignes 1+ et colonnes 0,2
```

### Utilisation de np.where()
```python
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

# Trouver les indices où la condition est vraie
indices_pairs = np.where(arr % 2 == 0)
print("Indices des éléments pairs :", indices_pairs[0])

# Remplacement conditionnel
nouveau_arr = np.where(arr > 5, arr * 2, arr / 2)
print("Si >5 alors *2, sinon /2 :", nouveau_arr)

# Pour tableaux 2D
arr_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
result_2d = np.where(arr_2d % 2 == 0, 'pair', 'impair')
print("Pair/Impair :")
print(result_2d)
```

## Exercices pratiques

### Exercice 3.1 : Indexation de base
- Créez un tableau 1D de 10 éléments
- Affichez le premier, le dernier et le 5ème élément
- Modifiez le 3ème élément

### Exercice 3.2 : Slicing
- Créez un tableau 2D 4x4
- Extrayez la première ligne, la dernière colonne
- Extrayez le sous-tableau 2x2 central
- Inversez l'ordre des lignes et des colonnes

### Exercice 3.3 : Indexation booléenne
- Créez un tableau de nombres aléatoires
- Trouvez tous les éléments > 0.5
- Remplacez les éléments < 0.3 par 0
- Comptez combien d'éléments satisfont différentes conditions

### Exercice 3.4 : Indexation fancy
- Créez une matrice 5x5
- Sélectionnez les éléments de la diagonale
- Sélectionnez des éléments spécifiques avec des indices personnalisés
- Utilisez `np.where()` pour des remplacements conditionnels

---

## 🎯 RÉSUMÉ COMPLET : INDEXATION ET SLICING

### 📋 Qu'est-ce que l'indexation et le slicing ?

**L'indexation** est l'art d'accéder aux éléments individuels ou à des portions spécifiques d'un tableau NumPy. C'est l'une des **opérations les plus fréquentes** en NumPy et la clé pour manipuler efficacement les données.

**Le slicing** permet d'extraire des sous-ensembles réguliers du tableau sans copier inutilement les données.

---

## 🔢 LES 4 TYPES D'INDEXATION EN NUMPY

### **1️⃣ INDEXATION DE BASE** : Accès par position

**Syntaxe :** `array[indice]` ou `array[ligne, colonne]`

```python
arr = np.array([10, 20, 30, 40, 50])

# Accès simple
print(arr[0])    # 10 (premier élément)
print(arr[-1])   # 50 (dernier élément)
print(arr[2])    # 30 (troisième élément)

# Modification
arr[0] = 99     # Change le premier élément
```

**🎯 Cas d'usage :**
- Accès à un élément spécifique connu
- Modification ponctuelle de valeurs
- Lecture de valeurs de configuration

---

### **2️⃣ SLICING** : Extraction de portions régulières

**Syntaxe :** `array[début:fin:pas]`

```python
arr = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])

# Portions régulières
print(arr[2:7])    # [2 3 4 5 6]  (indices 2 à 6)
print(arr[:5])     # [0 1 2 3 4]  (début à indice 4)
print(arr[3:])     # [3 4 5 6 7 8 9] (indice 3 à fin)
print(arr[::2])    # [0 2 4 6 8] (un élément sur deux)
print(arr[::-1])   # [9 8 7 6 5 4 3 2 1 0] (inversion)
```

**🔍 Syntaxe détaillée :**
- `début` : Indice de départ (inclus)
- `fin` : Indice de fin (exclus)
- `pas` : Saut entre éléments

**🎯 Cas d'usage :**
- Extraction de sous-ensembles contigus
- Échantillonnage régulier (un sur deux, etc.)
- Inversion d'ordre
- Suppression de bordures

---

### **3️⃣ INDEXATION BOOLÉENNE** : Sélection par conditions

**Syntaxe :** `array[condition]` où condition est un tableau de True/False

```python
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

# Masque booléen
masque = arr > 5
print(masque)      # [False False False False False True True True True True]
print(arr[masque]) # [6 7 8 9 10]

# Conditions complexes
masque_complexe = (arr >= 3) & (arr <= 7) & (arr % 2 == 1)
print(arr[masque_complexe])  # [3 5 7]

# Modification conditionnelle
arr_copy = arr.copy()
arr_copy[arr_copy % 2 == 0] = -1  # Pairs deviennent -1
print(arr_copy)  # [1 -1 3 -1 5 -1 7 -1 9 -1]
```

**🎯 Cas d'usage :**
- Filtrage de données selon critères
- Nettoyage et preprocessing
- Statistiques conditionnelles
- Modification sélective

---

### **4️⃣ INDEXATION FANCY** : Sélection par listes d'indices

**Syntaxe :** `array[[liste_indices]]` ou `array[lignes, colonnes]`

```python
arr = np.array([10, 20, 30, 40, 50, 60])

# Indices spécifiques
indices = [0, 2, 5]
print(arr[indices])  # [10 30 60]

# Avec répétitions
indices_rep = [1, 1, 3, 5, 5]
print(arr[indices_rep])  # [20 20 40 60 60]

# Pour matrices 2D
matrice = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
lignes = [0, 1, 2]
colonnes = [1, 2, 0]
print(matrice[lignes, colonnes])  # [2 6 7] (éléments [0,1], [1,2], [2,0])
```

**🎯 Cas d'usage :**
- Réarrangement personnalisé des données
- Sélection d'éléments non contigus
- Mapping complexe indices → valeurs
- Échantillonnage irrégulier

---

## 🛠️ OUTILS AVANCÉS

### **np.where()** : L'outil ultime de sélection

```python
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

# 1️⃣ Trouver les indices
indices_pairs = np.where(arr % 2 == 0)
print("Indices pairs :", indices_pairs[0])  # [1 3 5 7 9]

# 2️⃣ Remplacement conditionnel
nouveau = np.where(arr > 5, arr * 2, arr / 2)
print("Conditionnel :", nouveau)  # [0.5 1. 1.5 2. 2.5 12. 14. 16. 18. 20.]

# 3️⃣ Classification
classes = np.where(arr % 2 == 0, "pair", "impair")
print("Classification :", classes)
```

**🎯 Cas d'usage :**
- Localisation d'éléments selon critères
- Remplacements conditionnels complexes
- Classification automatique
- Debugging et analyse

---

## 📊 COMPARAISON DES MÉTHODES D'INDEXATION

| Méthode | Syntaxe | Usage | Performance | Flexibilité |
|---------|---------|-------|-------------|-------------|
| **Base** | `arr[5]` | Accès direct | ⭐⭐⭐⭐⭐ | ⭐ |
| **Slice** | `arr[2:8:2]` | Portions régulières | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| **Booléen** | `arr[arr > 5]` | Conditions logiques | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Fancy** | `arr[[1,3,5]]` | Indices personnalisés | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| **np.where** | `np.where(condition)` | Recherche avancée | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |

---

## 🎯 GUIDE DE CHOIX : QUELLE MÉTHODE UTILISER ?

### **Choisissez l'indexation de base si :**
- Vous connaissez exactement la position
- Vous voulez un accès/modification ponctuelle
- La performance est critique

### **Choisissez le slicing si :**
- Vous voulez une portion contiguë
- Vous voulez un échantillonnage régulier
- Vous voulez l'inversion ou réarrangement simple

### **Choisissez l'indexation booléenne si :**
- Vous avez des conditions complexes
- Vous voulez filtrer selon critères
- Vous voulez des modifications conditionnelles

### **Choisissez l'indexation fancy si :**
- Vous avez une liste d'indices spécifique
- Vous voulez du réarrangement personnalisé
- Les données ne sont pas régulières

### **Choisissez np.where() si :**
- Vous voulez localiser des éléments
- Vous voulez des remplacements conditionnels
- Vous voulez de la classification automatique

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur classique #1 : Confusion début:fin**

```python
arr = np.array([0, 1, 2, 3, 4])

# ❌ ATTENDU [2, 3] mais obtient [2, 3, 4]
mauvais = arr[2:5]  # fin=5 mais longueur=5 !

# ✅ CORRECT
bon = arr[2:4]      # [2, 3] (indices 2 et 3)
```

### **Erreur classique #2 : Copie vs référence**

```python
arr = np.array([1, 2, 3, 4, 5])

# ❌ Modifie l'original !
sous_arr = arr[1:4]
sous_arr[0] = 99  # Change arr aussi !

# ✅ Crée une vraie copie
sous_arr_copy = arr[1:4].copy()
sous_arr_copy[0] = 99  # arr inchangé
```

### **Erreur classique #3 : Dimensions perdues**

```python
matrice = np.array([[1, 2, 3], [4, 5, 6]])

# ❌ Perd une dimension
ligne = matrice[0]     # shape (3,) au lieu de (1, 3)

# ✅ Conserve les dimensions
ligne_2d = matrice[0:1]  # shape (1, 3)
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Analyse de données météo**

```python
# Températures sur 30 jours
temperatures = np.random.normal(20, 5, 30)  # Moyenne 20°C, écart 5°C

# 1️⃣ Jours de canicule (> 25°C)
jours_chauds = np.where(temperatures > 25)[0]
print(f"Jours de canicule : {jours_chauds}")

# 2️⃣ Températures des jours pairs
temp_jours_pairs = temperatures[::2]
print(f"Moyenne jours pairs : {temp_jours_pairs.mean():.1f}°C")

# 3️⃣ Remplacer les valeurs aberrantes
temp_nettoyee = np.where(temperatures > 35, 35, temperatures)
temp_nettoyee = np.where(temp_nettoyee < 5, 5, temp_nettoyee)
```

### **Exercice 2 : Manipulation d'images**

```python
# Image simulée (matrice 10x10)
image = np.random.randint(0, 256, (10, 10))

# 1️⃣ Extraire le quart supérieur gauche
quart_haut_gauche = image[:5, :5]

# 2️⃣ Créer une bordure noire
image_avec_bordure = image.copy()
image_avec_bordure[0, :] = 0    # Bordure haute
image_avec_bordure[-1, :] = 0   # Bordure basse
image_avec_bordure[:, 0] = 0    # Bordure gauche
image_avec_bordure[:, -1] = 0   # Bordure droite

# 3️⃣ Inverser les couleurs (négatif)
image_negative = 255 - image

# 4️⃣ Appliquer un seuil (noir et blanc)
image_nb = np.where(image > 128, 255, 0)
```

### **Exercice 3 : Analyse statistique**

```python
# Dataset simulé
data = np.random.normal(100, 15, 1000)  # 1000 valeurs

# 1️⃣ Détecter les outliers (au-delà de 2 écarts-types)
moyenne = data.mean()
ecart_type = data.std()
outliers = np.where(np.abs(data - moyenne) > 2 * ecart_type)[0]

# 2️⃣ Créer des classes
classes = np.where(data < moyenne - ecart_type, "faible",
          np.where(data > moyenne + ecart_type, "élevé", "moyen"))

# 3️⃣ Analyse par tranches
tranche1 = data[:333]
tranche2 = data[333:666]
tranche3 = data[666:]

print(f"Moyennes par tranche : {tranche1.mean():.1f}, {tranche2.mean():.1f}, {tranche3.mean():.1f}")
```

---

## 🎉 CONCLUSION SUR L'INDEXATION

L'**indexation et le slicing** sont les **outils de base** pour travailler efficacement avec NumPy. Ils permettent :

- 🚀 **Accès rapide** aux données sans boucles inutiles
- 🎯 **Manipulation précise** des éléments et portions
- 🔍 **Filtrage intelligent** selon des critères complexes
- 📊 **Analyse avancée** des datasets volumineux

**Règle d'or :** Maîtrisez d'abord l'indexation de base et le slicing, puis progressez vers les méthodes booléenne et fancy selon vos besoins !

---

## 📋 POINTS CLÉS À RETENIR

### **Concepts fondamentaux :**
✅ **Indexation commence à 0**, indices négatifs depuis la fin
✅ **Slicing** utilise `[début:fin:pas]` avec `fin` exclus
✅ **Indexation booléenne** pour sélections conditionnelles
✅ **Indexation fancy** pour sélections personnalisées
✅ **np.where()** pour localisations et remplacements avancés

### **Bonnes pratiques :**
✅ **Utilisez `.copy()`** pour éviter les effets de bord
✅ **Vérifiez les dimensions** après slicing
✅ **Préférez les vues** aux copies quand possible
✅ **Utilisez les masques booléens** pour la lisibilité
✅ **Combinez les méthodes** pour des sélections complexes

### **Performance :**
✅ **Slicing et indexation de base** : opérations O(1)
✅ **Indexation booléenne** : coûteuse pour très grands tableaux
✅ **np.where()** : optimisé pour les grandes matrices
✅ **Vues vs copies** : impact mémoire significatif

---

## 📋 RÉSUMÉ DÉTAILLÉ : Chapitre 3 - Indexation et Slicing

### 🎯 **Vue d'ensemble du chapitre**

Le **Chapitre 3** représente le **tournant opérationnel** de votre apprentissage de NumPy. Après avoir maîtrisé la création des tableaux, vous apprenez maintenant à les **manipuler efficacement**. Ce chapitre transforme vos tableaux statiques en **structures de données dynamiques** et interactives.

### 📚 **Contenu principal abordé**

#### **3.1 Accès aux éléments**
- **Indexation basique** : Accès par position `[i, j, k]`
- **Indices négatifs** : Comptage depuis la fin `[-1]`, `[-2]`
- **Modification in-place** : Changements directs des valeurs
- **Vérification des limites** : Gestion des erreurs d'indexation

#### **3.2 Découpage (slicing)**
- **Slices unidimensionnels** : `arr[start:stop:step]`
- **Slices multidimensionnels** : `arr[i:j, k:l, m:n]`
- **Omission d'indices** : `arr[:]` pour copie complète
- **Slices inversés** : `arr[::-1]` pour inversion

#### **3.3 Indexation avancée**
- **Indexation booléenne** : `arr[condition]` pour sélections conditionnelles
- **Indexation fancy** : `arr[[i, j, k]]` pour sélections personnalisées
- **Combinaisons complexes** : Mélange de méthodes d'indexation
- **Masques logiques** : `&`, `|`, `~` pour conditions composées

### 🔧 **Concepts techniques maîtrisés**

#### **Syntaxe fondamentale**
```python
# Indexation multidimensionnelle
arr_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

# Accès élémentaire
element = arr_2d[1, 2]        # Ligne 1, colonne 2 → 6
dernier = arr_2d[-1, -1]      # Dernier élément → 9

# Modification in-place
arr_2d[0, 0] = 99             # Changement direct
```

#### **Slicing avancé**
```python
# Découpage sophistiqué
sous_matrice = arr_2d[1:3, 0:2]    # Lignes 1-2, colonnes 0-1
colonne = arr_2d[:, 1]             # Toute la colonne 1
ligne = arr_2d[2, :]               # Toute la ligne 2
inverse = arr_2d[::-1, ::-1]       # Inversion complète
```

#### **Indexation conditionnelle**
```python
# Sélections basées sur des conditions
data = np.array([1, 5, 2, 8, 3, 9, 4, 6])
masque = data > 5                    # [False, False, False, True, False, True, False, False]
selection = data[masque]             # [8, 9]
```

### 💡 **Points clés à retenir**

#### **Règles fondamentales**
1. **Indexation commence à 0** : Premier élément `arr[0]`
2. **Slices exclusifs** : `arr[1:4]` prend indices 1, 2, 3
3. **Indices négatifs valides** : `arr[-1]` = dernier élément
4. **Vues vs copies** : Slicing crée des vues, indexation fancy crée des copies

#### **Applications stratégiques**
- **Extraction de données** : Sélection de sous-ensembles spécifiques
- **Nettoyage de données** : Suppression d'outliers et valeurs aberrantes
- **Transformation** : Modification sélective des valeurs
- **Analyse conditionnelle** : Filtrage selon des critères complexes

### 🎯 **Objectifs pédagogiques atteints**

#### **Maîtrise technique**
- ✅ **Accès fluide** : Navigation intuitive dans les tableaux
- ✅ **Manipulation précise** : Modifications ciblées des données
- ✅ **Filtrage intelligent** : Sélections basées sur des conditions
- ✅ **Optimisation mémoire** : Gestion des vues et copies

#### **Compréhension conceptuelle**
- ✅ **Architecture multidimensionnelle** : Gestion des matrices et tenseurs
- ✅ **Performance des opérations** : Impact des différentes méthodes
- ✅ **Cas d'usage appropriés** : Choix de la méthode selon le contexte

### 🚀 **Transition vers les chapitres suivants**

Ce chapitre constitue la **clé opérationnelle** pour explorer :

#### **Chapitre 4 : Opérations de base**
- **Opérations vectorielles** : `arr1 + arr2`, `arr1 * arr2`
- **Broadcasting automatique** : Diffusion intelligente des dimensions
- **Fonctions élémentaires** : Application de fonctions à tous les éléments
- **Réductions d'axes** : `sum(axis=0)`, `mean(axis=1)`

#### **Chapitre 5 : Fonctions mathématiques**
- **Trigonométrie vectorisée** : `np.sin(arr)`, `np.cos(arr)`
- **Exponentielles/logarithmes** : `np.exp(arr)`, `np.log(arr)`
- **Arrondis et seuillage** : `np.round()`, `np.clip()`
- **Opérations différentielles** : `np.diff()`, `np.gradient()`

#### **Chapitre 6 : Statistiques et agrégations**
- **Mesures de tendance centrale** : `mean()`, `median()`, `mode()`
- **Mesures de dispersion** : `std()`, `var()`, `range()`
- **Quantiles et percentiles** : `percentile()`, `quantile()`
- **Corrélations** : `corrcoef()`, tests statistiques

### 📊 **Évaluation des compétences**

#### **Niveau intermédiaire avancé** ✅
- Manipulation fluide des tableaux multidimensionnels
- Utilisation stratégique des différentes méthodes d'indexation
- Compréhension des implications mémoire (vues vs copies)

#### **Niveau expert** 🔄
- Combinaisons complexes de méthodes d'indexation
- Optimisation des performances selon les cas d'usage
- Gestion efficace de datasets volumineux

### 🔍 **Erreurs communes à éviter**

#### **Pièges classiques**
- ❌ **Confusion indices/slices** : `arr[1:3]` ≠ `arr[[1, 3]]`
- ❌ **Oubli des dimensions** : Négliger l'impact sur les shapes
- ❌ **Copies inutiles** : Indexation fancy au lieu de slicing
- ❌ **Conditions mal formulées** : Erreurs dans les masques booléens

#### **Bonnes pratiques à adopter**
- ✅ **Vérifier systématiquement** les dimensions après manipulation
- ✅ **Utiliser `.copy()`** pour éviter les effets de bord indésirables
- ✅ **Préférer les vues** pour économiser la mémoire
- ✅ **Documenter les sélections** complexes pour la maintenabilité

### 🎓 **Conseils pour la suite de l'apprentissage**

#### **Stratégie d'apprentissage**
1. **Pratique intensive** : Manipuler des tableaux de différentes dimensions
2. **Benchmark systématique** : Comparer les performances des méthodes
3. **Cas d'usage réels** : Appliquer sur des datasets concrets
4. **Débogage méthodique** : Vérifier shapes et types à chaque étape

#### **Outils avancés**
- **Visualiseurs interactifs** : Outils graphiques pour comprendre les sélections
- **Profilers de performance** : Analyse des coûts des différentes méthodes
- **Testeurs automatisés** : Validation des manipulations complexes
- **Frameworks de débogage** : Interfaces spécialisées pour NumPy

### ✨ **Conclusion du chapitre**

Le **Chapitre 3** vous a doté des **compétences opérationnelles essentielles** pour travailler efficacement avec NumPy. Vous maîtrisez désormais :

- **L'art de la navigation** dans les structures de données multidimensionnelles
- **Les techniques de sélection** sophistiquées pour extraire des informations
- **Les stratégies de modification** ciblée des données
- **L'optimisation mémoire** à travers la gestion des vues et copies

**Vous êtes maintenant capable** de manipuler des tableaux NumPy avec la précision d'un chirurgien et l'efficacité d'une machine ! 🚀

---

**Navigation :** ← [Chapitre 2 : Les tableaux NumPy](chapitre_02_tableaux_numpy.md) | [Chapitre 4 : Opérations de base](chapitre_04_operations_base.md) →
