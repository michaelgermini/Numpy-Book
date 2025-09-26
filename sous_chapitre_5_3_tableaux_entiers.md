# 5.3 Travailler sur des tableaux entiers d'un coup

## Fonctions universelles (ufuncs)

### Concept des ufuncs
```python
import numpy as np

# Les ufuncs appliquent une fonction à chaque élément du tableau
arr = np.array([1, 2, 3, 4, 5])

print("Tableau :", arr)
print("Carré (élément par élément) :", np.square(arr))
print("Racine carrée :", np.sqrt(arr))
print("Exponentielle :", np.exp(arr))

# Vectorisation automatique
print("Tous les calculs sont vectorisés (pas de boucle explicite)")
```

### Types d'ufuncs

#### Ufuncs unaires (1 entrée)
```python
x = np.array([0, 1, 2, 3, 4])

print("x =", x)

# Mathématiques
print("sin(x) =", np.sin(x))
print("cos(x) =", np.cos(x))
print("exp(x) =", np.exp(x))
print("log(x+1) =", np.log(x + 1))
print("sqrt(x) =", np.sqrt(x))

# Manipulations
print("abs(x) =", np.abs(x))
print("square(x) =", np.square(x))
print("sign(x) =", np.sign(x))
```

#### Ufuncs binaires (2 entrées)
```python
x = np.array([1, 2, 3, 4])
y = np.array([5, 6, 7, 8])

print("x =", x)
print("y =", y)

# Arithmétiques
print("x + y =", np.add(x, y))
print("x - y =", np.subtract(x, y))
print("x * y =", np.multiply(x, y))
print("x / y =", np.divide(x, y))
print("x // y =", np.floor_divide(x, y))
print("x % y =", np.mod(x, y))
print("x ** y =", np.power(x, y))
```

### Avantages des ufuncs

#### Performance
```python
import time

size = 1000000
x = np.random.rand(size)
y = np.random.rand(size)

# Méthode 1: Boucle Python
def loop_add(a, b):
    result = np.zeros_like(a)
    for i in range(len(a)):
        result[i] = a[i] + b[i]
    return result

# Méthode 2: Ufunc
def ufunc_add(a, b):
    return np.add(a, b)

# Performance
start = time.time()
result_loop = loop_add(x, y)
time_loop = time.time() - start

start = time.time()
result_ufunc = ufunc_add(x, y)
time_ufunc = time.time() - start

print("Addition de", size, "éléments :")
print(".4f")
print(".4f")
print("Ufunc est", time_loop / time_ufunc, "fois plus rapide")
print("Résultats identiques :", np.allclose(result_loop, result_ufunc))
```

#### Mémoire et vectorisation
```python
x = np.array([1, 2, 3, 4, 5])

# Sans ufunc (boucle)
result_manual = []
for val in x:
    result_manual.append(val ** 2)
result_manual = np.array(result_manual)

# Avec ufunc
result_ufunc = np.power(x, 2)

print("Résultat manuel :", result_manual)
print("Résultat ufunc :", result_ufunc)
print("Identiques :", np.array_equal(result_manual, result_ufunc))

# Mémoire : ufunc crée directement le résultat optimisé
print("Ufunc utilise la vectorisation SIMD (Single Instruction, Multiple Data)")
```

## Broadcasting avancé

### Règles de broadcasting
```python
print("=== Règles de broadcasting ===")

# Règle 1: Dimensions compatibles ou égales à 1
a = np.array([1, 2, 3])        # Shape (3,)
b = np.array([[10], [20]])     # Shape (2, 1)
print("a shape:", a.shape, "b shape:", b.shape)

result = a + b  # Broadcasting: (3,) + (2, 1) = (2, 3)
print("a + b shape:", result.shape)
print("a + b :")
print(result)

# Règle 2: Broadcasting de droite à gauche
c = np.array([1, 2, 3, 4])     # Shape (4,)
d = np.array([[10, 20, 30]])   # Shape (1, 3)

try:
    result2 = c + d  # Impossible: dimensions incompatibles
    print("c + d réussi")
except ValueError as e:
    print("c + d impossible:", e)
```

### Exemples pratiques de broadcasting
```python
# Centrage des données
data = np.random.rand(100, 5)
means = np.mean(data, axis=0)  # Moyenne par colonne

# Broadcasting automatique
centered_data = data - means
print("Centrage - shape original:", data.shape)
print("Centrage - shape résultat:", centered_data.shape)
print("Moyennes après centrage:", np.mean(centered_data, axis=0))

# Normalisation
stds = np.std(data, axis=0)
normalized_data = (data - means) / stds
print("Données normalisées - moyennes:", np.mean(normalized_data, axis=0))
print("Données normalisées - écarts-types:", np.std(normalized_data, axis=0))
```

## Opérations sur tableaux multidimensionnels

### Application le long d'axes
```python
arr_2d = np.arange(12).reshape(3, 4)
print("Tableau 2D :")
print(arr_2d)

# Opérations globales
print("Somme totale :", np.sum(arr_2d))
print("Moyenne totale :", np.mean(arr_2d))

# Opérations par axe
print("Somme par ligne :", np.sum(arr_2d, axis=1))
print("Somme par colonne :", np.sum(arr_2d, axis=0))
print("Moyenne par ligne :", np.mean(arr_2d, axis=1))
print("Moyenne par colonne :", np.mean(arr_2d, axis=0))
```

### Fonctions d'agrégation avancées
```python
data = np.random.rand(100, 50)

# Statistiques de base
print("=== Statistiques de base ===")
print("Minimum global :", np.min(data))
print("Maximum global :", np.max(data))
print("Somme globale :", np.sum(data))
print("Moyenne globale :", np.mean(data))

# Statistiques par axe
print("=== Statistiques par axe ===")
print("Minimum par colonne :", np.min(data, axis=0)[:5])  # 5 premiers
print("Maximum par ligne :", np.max(data, axis=1)[:5])    # 5 premières

# Percentiles
print("=== Percentiles ===")
print("Médiane globale :", np.median(data))
print("25ème percentile :", np.percentile(data, 25))
print("75ème percentile :", np.percentile(data, 75))

# Écart-type et variance
print("=== Dispersion ===")
print("Écart-type global :", np.std(data))
print("Variance globale :", np.var(data))
print("Écart-type par colonne :", np.std(data, axis=0)[:5])
```

## Chaînage d'opérations

### Pipeline de traitement
```python
# Simulation de données brutes
raw_data = np.random.normal(100, 15, (1000, 10)) + np.random.rand(1000, 10) * 50

print("Données brutes - shape:", raw_data.shape)
print("Données brutes - stats:", np.mean(raw_data, axis=0)[:3])

# Pipeline de traitement en une seule ligne
processed_data = (
    raw_data
    .clip(0, 200)  # Limitation des valeurs
    .round(1)      # Arrondi à 1 décimale
    * 1.1          # Augmentation de 10%
    + 5            # Ajout d'un offset
)

print("Données traitées - shape:", processed_data.shape)
print("Données traitées - stats:", np.mean(processed_data, axis=0)[:3])

# Vérification du chaînage
step1 = raw_data.clip(0, 200)
step2 = step1.round(1)
step3 = step2 * 1.1
step4 = step3 + 5

print("Chaînage équivalent étape par étape :", np.allclose(processed_data, step4))
```

### Optimisation de performance
```python
import time

large_data = np.random.rand(10000, 1000)

# Méthode 1: Étape par étape (crée des tableaux intermédiaires)
start = time.time()
temp1 = np.log(large_data + 1)
temp2 = np.exp(temp1)
temp3 = temp2 ** 0.5
result_step_by_step = np.sin(temp3)
time_step_by_step = time.time() - start

# Méthode 2: Chaînage (optimisé par NumPy)
start = time.time()
result_chained = np.sin(np.sqrt(np.exp(np.log(large_data + 1))))
time_chained = time.time() - start

print("Performance :")
print(".6f")
print(".6f")
print("Chaînage est", time_step_by_step / time_chained, "fois plus rapide")
print("Résultats identiques :", np.allclose(result_step_by_step, result_chained))
```

## Applications pratiques

### Traitement d'images vectoriel
```python
# Simulation d'une image RGB
image = np.random.randint(0, 256, (100, 100, 3), dtype=np.uint8)

print("Image shape:", image.shape)

# Conversion en niveaux de gris (vectorielle)
gray = np.dot(image, [0.2989, 0.5870, 0.1140]).astype(np.uint8)
print("Image grise shape:", gray.shape)

# Normalisation [0, 1]
normalized = image.astype(np.float32) / 255.0
print("Image normalisée - range:", normalized.min(), "à", normalized.max())

# Seuillage automatique
threshold = np.mean(image)
binary = (image > threshold).astype(np.uint8)
print("Image binaire - pixels blancs:", np.sum(binary))
```

### Analyse de séries temporelles
```python
# Simulation de données temporelles
time_series = np.random.rand(1000) + 0.5 * np.sin(np.linspace(0, 4*np.pi, 1000))

# Calculs vectoriels sur fenêtres glissantes
window_size = 50
means = np.zeros(len(time_series) - window_size + 1)
stds = np.zeros(len(time_series) - window_size + 1)

for i in range(len(means)):
    window = time_series[i:i+window_size]
    means[i] = np.mean(window)
    stds[i] = np.std(window)

print("Analyse glissante terminée")
print("Moyenne des moyennes:", np.mean(means))
print("Moyenne des écarts-types:", np.mean(stds))
```

## Points clés à retenir

✅ **Ufuncs** : Fonctions universelles vectorielles optimisées
✅ **Broadcasting** : Opérations entre tableaux de formes différentes
✅ **Axes** : Contrôle des dimensions pour les opérations
✅ **Chaînage** : Combinaison efficace d'opérations
✅ **Performance** : Vectorisation 10-100x plus rapide que les boucles
✅ **Mémoire** : Pas de tableaux intermédiaires inutiles
✅ Applications : traitement d'images, analyse de données, calculs scientifiques
✅ **Syntaxe concise** : Code plus lisible et maintenable
