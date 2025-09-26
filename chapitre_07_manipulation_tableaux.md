# Chapitre 7 : Manipulation de tableaux

## 7.1 Reshape et flatten

### Reshape : changer la forme
```python
import numpy as np

# Tableau 1D
arr_1d = np.arange(12)
print("Tableau 1D :", arr_1d)

# Reshape en 2D
arr_2d = arr_1d.reshape(3, 4)
print("Reshape (3,4) :")
print(arr_2d)

# Reshape en 3D
arr_3d = arr_1d.reshape(2, 3, 2)
print("Reshape (2,3,2) :")
print(arr_3d)

# Utilisation de -1 pour dimension automatique
arr_auto = arr_1d.reshape(2, -1)  # -1 = 12/2 = 6
print("Reshape avec -1 :", arr_auto.shape)
```

### Flatten et ravel
```python
# Création d'un tableau 2D
matrix = np.array([[1, 2, 3], [4, 5, 6]])
print("Matrice originale :")
print(matrix)

# Flatten : retourne une copie
flattened = matrix.flatten()
print("Flatten :", flattened)

# Modification de la copie n'affecte pas l'original
flattened[0] = 999
print("Après modification du flatten :")
print("Original :", matrix)
print("Flatten modifié :", flattened)

# Ravel : retourne une vue (plus efficace)
raveled = matrix.ravel()
print("Ravel :", raveled)

# Modification de la vue affecte l'original
raveled[0] = 888
print("Après modification du ravel :")
print("Original :", matrix)
print("Ravel :", raveled)
```

### Différences entre flatten() et ravel()
```python
# Comparaison performance
large_array = np.random.rand(1000, 1000)

import time

# Test flatten
start = time.time()
for _ in range(100):
    flat = large_array.flatten()
end = time.time()
print(f"Flatten (100 itérations) : {end - start:.4f}s")

# Test ravel
start = time.time()
for _ in range(100):
    rav = large_array.ravel()
end = time.time()
print(f"Ravel (100 itérations) : {end - start:.4f}s")

# Test de modification
original = np.array([[1, 2], [3, 4]])
flat_copy = original.flatten()
ravel_view = original.ravel()

flat_copy[0] = 999
ravel_view[0] = 888

print("Après modification :")
print("Original :", original)
print("Flat (copie) modifiée :", flat_copy[0])
print("Ravel (vue) modifiée :", ravel_view[0])
```

## 7.2 Concaténation

### Concaténation 1D
```python
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print("a :", a)
print("b :", b)

# Concaténation simple
concatenated = np.concatenate([a, b])
print("Concaténation :", concatenated)

# Concaténation multiple
c = np.array([7, 8])
all_concat = np.concatenate([a, b, c])
print("Concaténation multiple :", all_concat)
```

### Concaténation 2D
```python
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("Matrice A :")
print(A)
print("Matrice B :")
print(B)

# Concaténation verticale (axis=0)
vertical = np.concatenate([A, B], axis=0)
print("Concaténation verticale :")
print(vertical)

# Concaténation horizontale (axis=1)
horizontal = np.concatenate([A, B], axis=1)
print("Concaténation horizontale :")
print(horizontal)
```

### vstack et hstack
```python
A = np.array([[1, 2, 3], [4, 5, 6]])
B = np.array([[7, 8, 9], [10, 11, 12]])

print("A :")
print(A)
print("B :")
print(B)

# vstack : vertical stack
vstacked = np.vstack([A, B])
print("vstack :")
print(vstacked)

# hstack : horizontal stack
hstacked = np.hstack([A, B])
print("hstack :")
print(hstacked)

# Comparaison avec concatenate
print("vstack == concatenate(axis=0) :", np.array_equal(vstacked, np.concatenate([A, B], axis=0)))
print("hstack == concatenate(axis=1) :", np.array_equal(hstacked, np.concatenate([A, B], axis=1)))
```

### dstack : concatenation en profondeur
```python
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("A :", A.shape)
print("B :", B.shape)

# dstack : depth stack
dsticked = np.dstack([A, B])
print("dstack résultat shape :", dsticked.shape)
print("dstack résultat :")
print(dsticked)
```

## 7.3 Split

### split : division en parties égales
```python
arr = np.arange(10)
print("Tableau original :", arr)

# Division en 2 parties
split_2 = np.split(arr, 2)
print("Split en 2 :", split_2)

# Division en 5 parties
split_5 = np.split(arr, 5)
print("Split en 5 :", split_5)

# Indices personnalisés
split_custom = np.split(arr, [3, 7])
print("Split aux indices [3,7] :", split_custom)
```

### array_split : division en parties inégales
```python
arr = np.arange(10)
print("Tableau :", arr)

# Division en 3 parties (inégales)
split_3 = np.array_split(arr, 3)
print("array_split en 3 :", split_3)

# Vérification des longueurs
for i, part in enumerate(split_3):
    print(f"Partie {i} : longueur {len(part)}")
```

### vplit et hsplit
```python
matrix = np.arange(20).reshape(4, 5)
print("Matrice :")
print(matrix)

# vsplit : vertical split
vsplit_result = np.vsplit(matrix, 2)
print("vsplit en 2 :")
for i, part in enumerate(vsplit_result):
    print(f"Partie {i} :")
    print(part)
    print()

# hsplit : horizontal split
hsplit_result = np.hsplit(matrix, 5)
print("hsplit en 5 :")
for i, part in enumerate(hsplit_result):
    print(f"Partie {i} :", part.flatten())
```

### Applications pratiques : traitement d'images
```python
# Simulation d'une image RGB
image_rgb = np.random.randint(0, 256, (100, 100, 3))
print("Image RGB shape :", image_rgb.shape)

# Séparation des canaux
red_channel = image_rgb[:, :, 0]
green_channel = image_rgb[:, :, 1]
blue_channel = image_rgb[:, :, 2]

print("Canal rouge shape :", red_channel.shape)

# Reconstruction de l'image
reconstructed = np.dstack([red_channel, green_channel, blue_channel])
print("Image reconstruite shape :", reconstructed.shape)
print("Images identiques :", np.array_equal(image_rgb, reconstructed))
```

### Manipulation avancée : tiling et repeating
```python
# Tiling : répétition d'un motif
base = np.array([[1, 2], [3, 4]])
print("Base :")
print(base)

# Répétition verticale et horizontale
tiled = np.tile(base, (2, 3))
print("Tile (2,3) :")
print(tiled)

# Repeat : répétition d'éléments
repeated = np.repeat(base, 3)
print("Repeat 3 fois :", repeated)

# Repeat par axe
repeated_axis0 = np.repeat(base, 2, axis=0)  # Répétition verticale
print("Repeat axis=0 :")
print(repeated_axis0)

repeated_axis1 = np.repeat(base, 2, axis=1)  # Répétition horizontale
print("Repeat axis=1 :")
print(repeated_axis1)
```

## Exercices pratiques

### Exercice 7.1 : Reshape
- Créez un tableau 1D de 24 éléments
- Transformez-le en différentes formes 2D et 3D
- Utilisez -1 pour les dimensions automatiques
- Comparez flatten() et ravel() en termes de performance

### Exercice 7.2 : Concaténation
- Créez plusieurs petits tableaux
- Concaténez-les verticalement et horizontalement
- Comparez concatenate(), vstack(), hstack()
- Gérez des tableaux de formes différentes

### Exercice 7.3 : Split
- Divisez un grand tableau en parties égales
- Utilisez des indices personnalisés pour le split
- Comparez split() et array_split()
- Divisez une matrice en sous-matrices

### Exercice 7.4 : Applications pratiques
- Simulez la manipulation de canaux d'image RGB
- Créez un patchwork d'images plus petites
- Implémentez une fonction de découpage d'image
- Gérez des données temporelles avec split

### Exercice 7.5 : Tiling et repeat
- Créez des motifs répétitifs
- Générez des textures procédurales
- Répétez des éléments selon différents axes
- Combinez tile et repeat pour des effets complexes

## Points clés à retenir

✅ reshape() change la forme sans changer les données
✅ flatten() crée une copie 1D, ravel() crée une vue
✅ concatenate(), vstack(), hstack() pour assembler des tableaux
✅ split(), vsplit(), hsplit() pour diviser des tableaux
✅ tile() et repeat() pour créer des répétitions
✅ Le choix entre copie et vue affecte les performances et la mémoire

---

## 📋 RÉSUMÉ DÉTAILLÉ : Chapitre 7 - Manipulation de Tableaux

### 🎯 **Vue d'ensemble du chapitre**

Le **Chapitre 7** représente l'**atelier de transformation** de votre apprentissage de NumPy. Après avoir maîtrisé la création et l'analyse des tableaux, vous apprenez maintenant à les **modeler selon vos besoins**. Ce chapitre transforme vos tableaux en **matière première malléable** pour tous vos projets de calcul scientifique.

### 📚 **Contenu principal abordé**

#### **7.1 Reshape et transposition**
- **Reshape** : Changement de dimensions sans altérer les données
- **Transposition** : Inversion des axes et dimensions
- **Aplatissement** : Conversion en vecteur 1D (flatten vs ravel)
- **Redimensionnement** : Ajustement automatique des shapes

#### **7.2 Concaténation**
- **Concaténation générale** : `concatenate()` avec contrôle d'axe
- **Empilement vertical** : `vstack()` pour ajouter des lignes
- **Empilement horizontal** : `hstack()` pour ajouter des colonnes
- **Empilement profondeur** : `dstack()` pour ajouter des dimensions

#### **7.3 Split et tiling**
- **Division générale** : `split()` avec indices personnalisés
- **Division verticale** : `vsplit()` pour séparer les lignes
- **Division horizontale** : `hsplit()` pour séparer les colonnes
- **Répétition** : `tile()` et `repeat()` pour dupliquer éléments

### 🔧 **Concepts techniques maîtrisés**

#### **Reshape et transposition**
```python
# Tableau original
arr = np.arange(12)  # [0, 1, 2, ..., 11]

# Reshape en matrice 3x4
matrix = arr.reshape(3, 4)
print(matrix.shape)  # (3, 4)

# Transposition
transposed = matrix.T
print(transposed.shape)  # (4, 3)

# Aplatissement
flat_copy = matrix.flatten()    # Crée une copie
flat_view = matrix.ravel()      # Crée une vue
```

#### **Concaténation avancée**
```python
# Tableaux à concaténer
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])

# Concaténation verticale (ajout de lignes)
vertical = np.vstack([a, b])    # Shape: (4, 2)

# Concaténation horizontale (ajout de colonnes)
horizontal = np.hstack([a, b])  # Shape: (2, 4)

# Concaténation avec contrôle d'axe
axis0 = np.concatenate([a, b], axis=0)  # Même que vstack
axis1 = np.concatenate([a, b], axis=1)  # Même que hstack
```

#### **Division et répétition**
```python
# Tableau à diviser
arr = np.arange(10)  # [0, 1, 2, ..., 9]

# Division en parties égales
parts = np.split(arr, 5)  # 5 parties égales

# Division à indices spécifiques
parts_custom = np.split(arr, [3, 7])  # Coupes aux indices 3 et 7

# Répétition d'éléments
repeated = np.repeat(arr, 3)     # Répète chaque élément 3 fois
tiled = np.tile(arr, 3)          # Répète tout le tableau 3 fois
```

### 💡 **Points clés à retenir**

#### **Règles fondamentales**
1. **Reshape préserve l'ordre** : Les éléments gardent leur position mémoire
2. **Vues vs copies** : `ravel()` crée une vue, `flatten()` crée une copie
3. **Dimensions compatibles** : Les shapes doivent correspondre pour la concaténation
4. **Axes multidimensionnels** : `axis=0` pour lignes, `axis=1` pour colonnes

#### **Applications stratégiques**
- **Préparation de données** : Formatage pour algorithmes d'IA
- **Traitement d'images** : Réarrangement de pixels et canaux
- **Analyse temporelle** : Restructuration de séries chronologiques
- **Optimisation mémoire** : Gestion efficace des grandes structures

### 🎯 **Objectifs pédagogiques atteints**

#### **Maîtrise transformationnelle**
- ✅ **Reshape fluide** : Changement de forme selon les besoins
- ✅ **Assemblage intelligent** : Combinaison de tableaux multiples
- ✅ **Division stratégique** : Séparation contrôlée des données
- ✅ **Répétition optimisée** : Duplication efficace d'éléments

#### **Compréhension architecturale**
- ✅ **Gestion mémoire** : Différences entre vues et copies
- ✅ **Performance** : Impact des opérations sur les ressources
- ✅ **Robustesse** : Gestion des erreurs de dimensions

### 🚀 **Transition vers les chapitres suivants**

Ce chapitre constitue la **base transformationnelle** pour explorer :

#### **Chapitre 8 : Algèbre linéaire**
- **Produit matriciel** : `@`, `np.dot()`, `np.matmul()`
- **Déterminant et inverse** : `np.linalg.det()`, `np.linalg.inv()`
- **Valeurs propres** : `np.linalg.eig()`, `np.linalg.eigvals()`
- **Décomposition** : SVD, QR, Cholesky

#### **Chapitre 9 : NumPy et fichiers**
- **Sauvegarde binaire** : `np.save()`, `np.savez()`
- **Chargement de données** : `np.load()`, `np.loadtxt()`
- **Lecture CSV** : `np.genfromtxt()` avec options avancées
- **Formats spécialisés** : Images, audio, données scientifiques

### 📊 **Évaluation des compétences**

#### **Niveau intermédiaire transformationnel** ✅
- Maîtrise des opérations de reshape et transposition
- Utilisation fluide de la concaténation et division
- Compréhension des vues vs copies

#### **Niveau expert structurel** 🔄
- Optimisation des transformations pour les gros volumes
- Gestion stratégique de la mémoire selon les besoins
- Application créative des opérations de répétition

### 🔍 **Erreurs communes à éviter**

#### **Pièges classiques**
- ❌ **Dimensions incompatibles** : Erreurs de concaténation
- ❌ **Copies inutiles** : Utilisation de `flatten()` au lieu de `ravel()`
- ❌ **Confusion d'axes** : Erreurs dans les opérations multidimensionnelles
- ❌ **Mémoire gaspillée** : Copies au lieu de vues quand possible

#### **Bonnes pratiques à adopter**
- ✅ **Vérifier les shapes** avant les opérations de transformation
- ✅ **Préférer les vues** pour économiser la mémoire
- ✅ **Utiliser les fonctions spécialisées** plutôt que reshape manuel
- ✅ **Documenter les transformations** pour la maintenabilité

### 🎓 **Conseils pour la suite de l'apprentissage**

#### **Approche méthodique**
1. **Visualisation mentale** : Imaginer la structure des données avant transformation
2. **Tests progressifs** : Vérifier les dimensions à chaque étape
3. **Optimisation itérative** : Améliorer les performances pas à pas
4. **Cas d'usage réels** : Appliquer sur des problèmes concrets

#### **Outils avancés**
- **Broadcasting complexe** : Règles avancées de diffusion automatique
- **Masques booléens** : Sélections conditionnelles sophistiquées
- **Indexation fancy** : Accès non contigu aux éléments
- **Memory mapping** : Gestion de fichiers volumineux

### ✨ **Conclusion du chapitre**

Le **Chapitre 7** vous a doté des **compétences transformationnelles essentielles** pour modeler vos données selon vos besoins. Vous maîtrisez désormais :

- **L'art du reshape** pour adapter les structures de données
- **Les techniques d'assemblage** pour combiner des informations
- **Les méthodes de division** pour séparer stratégiquement
- **La gestion mémoire** à travers vues et copies

**Vous êtes maintenant un sculpteur de données** capable de donner n'importe quelle forme à vos tableaux NumPy ! 🚀

---

**Navigation :** ← [Chapitre 6 : Statistiques et agrégations](chapitre_06_statistiques_agregations.md) | [Chapitre 8 : Algèbre linéaire](chapitre_08_algebre_lineaire.md) →
