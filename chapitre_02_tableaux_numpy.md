# Chapitre 2 : Les tableaux NumPy (ndarray)

## 2.1 Création de tableaux

### Création à partir de listes
```python
import numpy as np

# Tableau 1D
arr_1d = np.array([1, 2, 3, 4, 5])
print("1D :", arr_1d)

# Tableau 2D
arr_2d = np.array([[1, 2, 3], [4, 5, 6]])
print("2D :", arr_2d)

# Tableau 3D
arr_3d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print("3D :", arr_3d)
```

### Tableaux prédéfinis
```python
# Zéros
zeros_arr = np.zeros((3, 4))
print("Zéros :", zeros_arr)

# Uns
ones_arr = np.ones((2, 3))
print("Uns :", ones_arr)

# Valeur constante
full_arr = np.full((2, 2), 7)
print("Plein de 7 :", full_arr)

# Matrice identité
identity = np.eye(3)
print("Identité :", identity)
```

### Création avec des séquences
```python
# Plage de valeurs
range_arr = np.arange(10)  # [0, 1, 2, ..., 9]
print("arange :", range_arr)

range_step = np.arange(0, 10, 2)  # [0, 2, 4, 6, 8]
print("arange avec pas :", range_step)

# Espacement linéaire
linspace_arr = np.linspace(0, 1, 5)  # [0.0, 0.25, 0.5, 0.75, 1.0]
print("linspace :", linspace_arr)

# Espacement logarithmique
logspace_arr = np.logspace(0, 2, 5)  # [1, 3.16, 10, 31.62, 100]
print("logspace :", logspace_arr)
```

### Nombres aléatoires
```python
# Aléatoire uniforme [0, 1)
random_arr = np.random.random((2, 3))
print("Aléatoire uniforme :", random_arr)

# Aléatoire normal (moyenne=0, écart-type=1)
normal_arr = np.random.randn(3, 3)
print("Aléatoire normal :", normal_arr)

# Entiers aléatoires
randint_arr = np.random.randint(1, 10, (2, 4))  # Entre 1 et 9
print("Entiers aléatoires :", randint_arr)

# Fixer la graine pour reproductibilité
np.random.seed(42)
seeded_arr = np.random.rand(3)
print("Avec graine :", seeded_arr)
```

## 2.2 Différences entre listes et tableaux

### Caractéristiques des listes Python
```python
# Liste Python
python_list = [1, 2, 3, 4, 5]

# Types hétérogènes possibles
mixed_list = [1, "hello", 3.14, True]
print("Liste mixte :", mixed_list)

# Modification dynamique
python_list.append(6)
python_list.insert(0, 0)
print("Liste modifiée :", python_list)
```

### Caractéristiques des tableaux NumPy
```python
# Tableau NumPy
numpy_array = np.array([1, 2, 3, 4, 5])

# Types homogènes
print("Type des éléments :", numpy_array.dtype)

# Forme fixe
print("Forme :", numpy_array.shape)
print("Nombre de dimensions :", numpy_array.ndim)
print("Nombre total d'éléments :", numpy_array.size)

# Opérations vectorielles
doubled = numpy_array * 2
print("Multiplié par 2 :", doubled)
```

### Comparaison détaillée

| Aspect | Liste Python | Tableau NumPy |
|--------|-------------|---------------|
| **Types** | Hétérogènes | Homogènes |
| **Performance** | Lente | Rapide |
| **Mémoire** | Inefficace | Efficace |
| **Opérations** | Boucles nécessaires | Vectorielles |
| **Dimensions** | Dynamique | Fixe |
| **Fonctions intégrées** | Limitées | Riches |

## 2.3 Types de données (dtype)

### Types numériques de base
```python
# Entiers
int8_arr = np.array([1, 2, 3], dtype=np.int8)
int32_arr = np.array([1, 2, 3], dtype=np.int32)
int64_arr = np.array([1, 2, 3], dtype=np.int64)

print("int8 :", int8_arr.dtype)
print("int32 :", int32_arr.dtype)
print("int64 :", int64_arr.dtype)

# Flottants
float32_arr = np.array([1.0, 2.0, 3.0], dtype=np.float32)
float64_arr = np.array([1.0, 2.0, 3.0], dtype=np.float64)

print("float32 :", float32_arr.dtype)
print("float64 :", float64_arr.dtype)
```

### Types spécialisés
```python
# Booléens
bool_arr = np.array([True, False, True], dtype=np.bool_)
print("Booléen :", bool_arr.dtype)

# Complexes
complex_arr = np.array([1+2j, 3+4j], dtype=np.complex128)
print("Complexe :", complex_arr.dtype)

# Chaînes de caractères
string_arr = np.array(['hello', 'world'], dtype='U10')  # Unicode 10 chars
print("Chaîne :", string_arr.dtype)
```

### Conversion de types
```python
# Conversion automatique
original = np.array([1, 2, 3])
print("Original :", original.dtype)

# Conversion explicite
converted = original.astype(np.float32)
print("Convertit :", converted.dtype)

# Conversion avec perte de précision
large_int = np.array([1000], dtype=np.int32)
small_int = large_int.astype(np.int8)  # Overflow possible
print("Overflow :", small_int)
```

### Gestion automatique des types
```python
# Promotion de type automatique
int_arr = np.array([1, 2, 3])
float_arr = np.array([1.0, 2.0, 3.0])

# Addition : int + float = float
result = int_arr + float_arr
print("Résultat :", result.dtype)

# Types mixtes dans la création
mixed = np.array([1, 2.5, True])  # Tous deviennent float
print("Mixte :", mixed.dtype, mixed)
```

## Exercices pratiques

### Exercice 2.1 : Création de tableaux
Créez les tableaux suivants :
- Un tableau de zéros de forme (4, 3)
- Un tableau d'uns de forme (2, 5)
- Un tableau avec les nombres de 0 à 20 par pas de 2
- Un tableau de 10 valeurs espacées linéairement entre 0 et 1

### Exercice 2.2 : Types de données
- Créez un tableau d'entiers et convertissez-le en flottants
- Créez un tableau de flottants et convertissez-le en entiers
- Observez ce qui se passe avec les décimales lors de la conversion

### Exercice 2.3 : Nombres aléatoires
- Générez un tableau 3x3 de nombres aléatoires uniformes
- Générez un tableau 4x4 de nombres aléatoires normaux
- Fixez la graine à 123 et générez deux tableaux identiques

---

## 🎯 RÉSUMÉ COMPLET : LES TABLEAUX NUMPY (NDARRAY)

### 📋 Qu'est-ce qu'un tableau NumPy ?

**Un tableau NumPy (ndarray)** est la structure de données fondamentale de NumPy. C'est un conteneur multidimensionnel homogène qui permet de stocker et manipuler des données numériques de manière extrêmement efficace.

**🎯 Objectif des tableaux NumPy :**
- Fournir une alternative performante aux listes Python
- Supporter les opérations mathématiques vectorielles
- Optimiser l'utilisation mémoire et les calculs
- Servir de base à tout l'écosystème scientifique Python

---

## 🔢 LES 3 FAMILLES DE CRÉATION DE TABLEAUX

### **1️⃣ CRÉATION À PARTIR DE DONNÉES EXISTANTES**
```python
# De listes simples
liste = [1, 2, 3, 4, 5]
arr_1d = np.array(liste)

# De listes imbriquées (matrices)
matrice_liste = [[1, 2, 3], [4, 5, 6]]
arr_2d = np.array(matrice_liste)

# Propriétés importantes
print("Type :", arr_2d.dtype)
print("Shape :", arr_2d.shape)
print("Nombre de dimensions :", arr_2d.ndim)
```

### **2️⃣ CRÉATION DE TABLEAUX PRÉDÉFINIS**
```python
# Zéros (vecteur nul)
zeros_1d = np.zeros(5)
zeros_2d = np.zeros((3, 4))

# Uns (vecteur unitaire)
ones_1d = np.ones(5)
ones_2d = np.ones((3, 4))

# Valeur constante personnalisée
constant = np.full((3, 3), 7)

# Matrice identité
identite = np.eye(4)
```

### **3️⃣ CRÉATION DE SÉQUENCES ET GRILLES**
```python
# arange : séquence arithmétique
sequence = np.arange(10)          # [0 1 2 3 4 5 6 7 8 9]
sequence_pas = np.arange(0, 20, 2) # [0 2 4 6 8 10 12 14 16 18]

# linspace : nombre fixe de points équidistants
lineaire = np.linspace(0, 1, 5)   # [0.   0.25 0.5  0.75 1.  ]

# logspace : progression logarithmique
logarithmique = np.logspace(0, 3, 4) # [1. 10. 100. 1000.]
```

---

## 🎲 GÉNÉRATION DE NOMBRES ALÉATOIRES

```python
# Distributions continues
uniforme = np.random.rand(5)        # Uniforme [0,1)
normale = np.random.randn(5)        # Normale N(0,1)

# Distributions discrètes
entiers = np.random.randint(1, 10, 8) # Entiers [1,9]

# Contrôle de la reproductibilité
np.random.seed(42)
reproductible = np.random.rand(3)   # Même résultat à chaque exécution
```

---

## 📊 COMPARAISON : LISTES PYTHON vs TABLEAUX NUMPY

| Aspect | Liste Python | Tableau NumPy |
|--------|-------------|----------------|
| **Homogénéité** | ❌ Hétérogène | ✅ Homogène |
| **Performance** | ❌ Lente (boucles) | ✅ 10-100x plus rapide |
| **Mémoire** | ❌ Inefficace | ✅ Optimisée |
| **Opérations** | ❌ Boucles explicites | ✅ Vectorielles |
| **Types** | ❌ Dynamiques | ✅ Contrôlés (dtype) |

---

## 🎯 TYPES DE DONNÉES (DTYPE)

```python
# Types entiers
int_8 = np.array([1, 2, 3], dtype=np.int8)    # -128 à 127
int_32 = np.array([1, 2, 3], dtype=np.int32)  # -2B à 2B
int_64 = np.array([1, 2, 3], dtype=np.int64)  # Très grand

# Types flottants
float_32 = np.array([1.5, 2.5], dtype=np.float32) # Simple précision
float_64 = np.array([1.5, 2.5], dtype=np.float64) # Double précision

# Conversion de types
original = np.array([1, 2, 3])
flottant = original.astype(np.float32)
```

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : Confusion de types**
```python
# ❌ Liste Python (lent)
liste = [0] * 1000
for i in range(len(liste)):
    liste[i] = i * 2

# ✅ Tableau NumPy (rapide)
arr = np.arange(1000) * 2
```

### **Erreur #2 : Overflow silencieux**
```python
# ❌ Overflow non détecté
grand_nombre = np.array([300], dtype=np.int8)  # Valeur incorrecte !

# ✅ Utiliser le bon type
grand_nombre_ok = np.array([300], dtype=np.int16)
```

### **Erreur #3 : Copies vs références**
```python
arr = np.array([1, 2, 3, 4, 5])

# ❌ Modification accidentelle
vue = arr[1:4]  # Vue, pas copie
vue[0] = 99     # Modifie arr aussi !

# ✅ Copie explicite
copie = arr[1:4].copy()
copie[0] = 99   # arr inchangé
```

---

## 🚀 APPLICATIONS PRATIQUES

### **Optimisation mémoire :**
```python
# Économie significative avec les bons types
grand_tableau = np.zeros(1000000, dtype=np.float32)  # 4 Mo
grand_tableau_double = np.zeros(1000000, dtype=np.float64)  # 8 Mo
```

### **Création de motifs :**
```python
# Damier 8x8
damier = np.zeros((8, 8), dtype=int)
damier[::2, ::2] = 1
damier[1::2, 1::2] = 1
```

### **Simulation de données :**
```python
# Températures réalistes
temperatures = np.random.normal(20, 5, 1000)  # 20°C moyenne, 5°C écart
```

---

## 🎉 CONCLUSION

**Les tableaux NumPy sont les blocs de construction fondamentaux** de tout calcul scientifique en Python. Leur création maîtrisée permet :

- 🚀 **Performance optimale** grâce à des structures mémoire efficaces
- 🎯 **Flexibilité maximale** avec de nombreuses méthodes de création
- 📊 **Contrôle précis** des types et de la précision
- 🔧 **Évolutivité** pour des datasets de toute taille

**Règle d'or :** Choisissez toujours la méthode de création la plus adaptée à vos besoins spécifiques !

---

## 📋 POINTS CLÉS À RETENIR

### **Création de base :**
✅ **np.array()** : Conversion listes → tableaux
✅ **np.zeros()** : Vecteurs nuls (accumulateurs)
✅ **np.ones()** : Vecteurs unitaires (masques)
✅ **np.full()** : Valeurs constantes personnalisées
✅ **np.eye()** : Matrices identité

### **Création de séquences :**
✅ **np.arange()** : Séquences arithmétiques
✅ **np.linspace()** : Nombre fixe de points équidistants
✅ **np.logspace()** : Progressions logarithmiques
✅ **np.geomspace()** : Progressions géométriques

### **Génération aléatoire :**
✅ **np.random.rand()** : Uniforme [0,1)
✅ **np.random.randn()** : Normale N(0,1)
✅ **np.random.randint()** : Entiers aléatoires
✅ **np.random.seed()** : Reproductibilité

### **Types et optimisation :**
✅ **dtype** : Contrôle précision/mémoire
✅ **Homogénéité** : Performance supérieure
✅ **Memory layout** : Accès optimisé
✅ **Broadcasting** : Opérations intuitives

### **Bonnes pratiques :**
✅ **Choisir le bon dtype** pour optimiser mémoire
✅ **Utiliser les fonctions spécialisées** plutôt que des boucles
✅ **Préférer les vues** aux copies quand possible
✅ **Comprendre broadcasting** pour du code intuitif
✅ **Benchmarker** les performances selon les cas d'usage

---

## 📋 RÉSUMÉ DÉTAILLÉ : Chapitre 2 - Les tableaux NumPy

### 🎯 **Vue d'ensemble du chapitre**

Le **Chapitre 2** constitue le **cœur technique** de votre apprentissage de NumPy. Il explore en profondeur la structure de données fondamentale qui rend NumPy si puissant : le **tableau `ndarray`**. Ce chapitre transforme votre compréhension théorique en **maîtrise pratique** des opérations essentielles.

### 📚 **Contenu principal abordé**

#### **2.1 Création de tableaux**
- **Création basique** : `np.array()` avec listes Python
- **Tableaux prédéfinis** : `zeros()`, `ones()`, `empty()`, `full()`
- **Séquences numériques** : `arange()`, `linspace()`, `logspace()`
- **Génération aléatoire** : Distributions uniformes, normales, entières

#### **2.2 Différences entre listes et tableaux**
- **Performance** : Accélération significative des calculs
- **Mémoire** : Utilisation optimisée et contiguë
- **Fonctionnalités** : Broadcasting et vectorisation avancées
- **Types homogènes** : Cohérence et optimisation

#### **2.3 Types de données (dtype)**
- **Types numériques** : int8, int16, int32, int64, float32, float64
- **Types complexes** : complex64, complex128
- **Types booléens** : bool pour masques et conditions
- **Types chaînes** : U (Unicode) et S (bytes) pour textes

### 🔧 **Concepts techniques maîtrisés**

#### **Architecture du ndarray**
```python
# Structure complète d'un tableau NumPy
import numpy as np

# Création avec différents types
arr_int = np.array([1, 2, 3], dtype=np.int32)
arr_float = np.array([1.0, 2.0, 3.0], dtype=np.float64)
arr_bool = np.array([True, False, True], dtype=bool)

print(f"Shape: {arr_int.shape}")
print(f"Dtype: {arr_int.dtype}")
print(f"Size: {arr_int.size}")
print(f"Ndim: {arr_int.ndim}")
```

#### **Création avancée**
```python
# Méthodes spécialisées
zeros_arr = np.zeros((3, 4))      # Tableau de zéros
ones_arr = np.ones((2, 3))        # Tableau de uns
range_arr = np.arange(0, 10, 2)   # Suite arithmétique
lin_arr = np.linspace(0, 1, 5)    # Répartition uniforme
```

#### **Types de données stratégiques**
- **Précision vs Mémoire** : `float32` (4 octets) vs `float64` (8 octets)
- **Entiers optimisés** : `int8` (-128 à 127) à `int64`
- **Types spécialisés** : `datetime64`, `timedelta64`, `object`

### 💡 **Points clés à retenir**

#### **Avantages du ndarray**
1. **Homogénéité** : Même type pour tous les éléments
2. **Performance** : Opérations vectorielles optimisées
3. **Mémoire** : Stockage contigu et efficace
4. **Multidimensionalité** : Gestion naturelle des matrices et tenseurs

#### **Cas d'usage stratégiques**
- **Matrices de calcul** : Algèbre linéaire et analyse numérique
- **Images numériques** : Représentation matricielle RGB
- **Séries temporelles** : Données séquentielles optimisées
- **Données tabulaires** : Préparation pour pandas et analyses

### 🎯 **Objectifs pédagogiques atteints**

#### **Compréhension technique**
- ✅ **Architecture ndarray** : Structure interne et propriétés
- ✅ **Types de données** : Choix stratégique selon les besoins
- ✅ **Création optimisée** : Méthodes adaptées à chaque cas d'usage

#### **Maîtrise opérationnelle**
- ✅ **Manipulation fluide** : Création, modification, accès
- ✅ **Performance optimale** : Choix des dtypes appropriés
- ✅ **Débogage efficace** : Diagnostic des problèmes courants

### 🚀 **Transition vers les chapitres suivants**

Ce chapitre constitue la **base technique** pour explorer :

#### **Chapitre 3 : Indexation et slicing**
- **Accès multidimensionnel** : Syntaxe `[i, j, k]` pour matrices
- **Slices avancés** : `arr[::2, 1:5]` pour sous-ensembles
- **Indexation booléenne** : `arr[arr > 5]` pour conditions
- **Vues vs Copies** : Gestion mémoire optimisée

#### **Chapitre 4 : Opérations de base**
- **Opérations vectorielles** : `arr1 + arr2`, `arr * scalar`
- **Broadcasting automatique** : Règles de diffusion intelligente
- **Fonctions universelles** : `np.sin()`, `np.exp()` vectorisées
- **Réduction d'axes** : `sum()`, `mean()`, `std()` avec `axis`

#### **Chapitre 5 : Fonctions mathématiques**
- **Trigonométrie complète** : `sin`, `cos`, `tan` et dérivées
- **Exponentielles/logarithmes** : `exp`, `log`, `log10`
- **Arrondis et valeurs absolues** : `round`, `floor`, `abs`
- **Opérations vectorielles** : `diff`, `cumsum`, `convolve`

### 📊 **Évaluation des compétences**

#### **Niveau intermédiaire** ✅
- Création fluide de tableaux multidimensionnels
- Choix éclairé des types de données selon le contexte
- Compréhension des avantages par rapport aux listes Python

#### **Niveau avancé** 🔄
- Optimisation mémoire avec dtypes appropriés
- Utilisation stratégique des fonctions de création
- Gestion efficace des grandes structures de données

### 🔍 **Erreurs communes à éviter**

#### **Pièges fréquents**
- ❌ **Ignorer les dtypes** : Utiliser `float64` par défaut sans réfléchir
- ❌ **Créer des copies inutiles** : Négliger l'impact mémoire
- ❌ **Mélanger les types** : Tentatives de tableaux hétérogènes
- ❌ **Oublier les dimensions** : Confusion entre shape et ndim

#### **Bonnes pratiques à adopter**
- ✅ **Analyser les besoins** avant de choisir le dtype
- ✅ **Préférer les vues** aux copies pour économiser mémoire
- ✅ **Utiliser les fonctions spécialisées** plutôt que des boucles
- ✅ **Vérifier les shapes** systématiquement lors du débogage

### 🎓 **Conseils pour la suite de l'apprentissage**

#### **Approche méthodique**
1. **Expérimentation systématique** : Tester tous les dtypes disponibles
2. **Benchmark comparatif** : Mesurer l'impact des choix sur les performances
3. **Analyse de cas réels** : Adapter les types aux données concrètes
4. **Optimisation itérative** : Ajuster les paramètres selon les contraintes

#### **Outils de développement**
- **Profilers mémoire** : `memory_profiler` pour analyser l'usage
- **Benchmarks automatisés** : Scripts de test de performance
- **Visualiseurs** : Outils graphiques pour comprendre les structures
- **Debuggers spécialisés** : Interfaces pour l'inspection des ndarray

### ✨ **Conclusion du chapitre**

Le **Chapitre 2** vous a doté des **compétences techniques fondamentales** pour travailler efficacement avec NumPy. Vous maîtrisez désormais :

- **L'architecture profonde** des tableaux NumPy et leur optimisation
- **Les stratégies de création** adaptées à chaque situation
- **Le choix stratégique** des types de données selon les contraintes
- **Les bonnes pratiques** pour des performances optimales

**Vous êtes maintenant armé** pour exploiter pleinement la puissance des tableaux NumPy dans vos projets ! 🚀

---

**Navigation :** ← [Chapitre 1 : Introduction](chapitre_01_introduction.md) | [Chapitre 3 : Indexation et slicing](chapitre_03_indexation_slicing.md) →
