# Annexe A : Cheatsheet NumPy

## Création de tableaux

### Tableaux de base
```python
import numpy as np

# Tableau 1D
arr = np.array([1, 2, 3, 4, 5])

# Tableau 2D
matrix = np.array([[1, 2, 3], [4, 5, 6]])

# Types de données
arr_int = np.array([1, 2, 3], dtype=np.int32)
arr_float = np.array([1.0, 2.0, 3.0], dtype=np.float64)
```

### Tableaux prédéfinis
```python
# Zéros et uns
zeros = np.zeros((3, 4))          # Tableau de zéros
ones = np.ones((2, 3))            # Tableau d'uns
full = np.full((2, 2), 7)         # Tableau rempli de 7
eye = np.eye(3)                   # Matrice identité

# Séquence
arange = np.arange(10)            # [0, 1, 2, ..., 9]
arange_step = np.arange(0, 10, 2) # [0, 2, 4, 6, 8]
linspace = np.linspace(0, 1, 5)   # 5 points entre 0 et 1
logspace = np.logspace(0, 2, 5)   # Progression logarithmique
```

### Nombres aléatoires
```python
# Générateurs de base
rand_uniform = np.random.rand(3, 3)        # Uniforme [0, 1)
rand_normal = np.random.randn(100)         # Normale N(0, 1)
rand_int = np.random.randint(1, 10, 5)    # Entiers [1, 9]

# Graine pour reproductibilité
np.random.seed(42)
reproducible = np.random.rand(5)
```

## Indexation et slicing

### Indexation de base
```python
arr = np.array([10, 20, 30, 40, 50])

# Accès par indice
first = arr[0]           # Premier élément
last = arr[-1]           # Dernier élément
third = arr[2]           # Troisième élément

# Indexation 2D
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
element = matrix[1, 2]   # Ligne 1, colonne 2
row = matrix[0]          # Première ligne
col = matrix[:, 1]       # Deuxième colonne
```

### Slicing avancé
```python
arr = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])

# Syntaxe générale : arr[début:fin:pas]
first_five = arr[:5]           # [0, 1, 2, 3, 4]
last_three = arr[-3:]          # [7, 8, 9]
every_other = arr[::2]         # [0, 2, 4, 6, 8]
reverse = arr[::-1]            # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]

# Slicing 2D
matrix = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
sub_matrix = matrix[1:3, 1:3]  # [[6, 7], [10, 11]]
```

### Indexation booléenne
```python
arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

# Masque booléen
mask = arr > 5
filtered = arr[mask]           # [6, 7, 8, 9, 10]

# Conditions multiples
mask_complex = (arr >= 3) & (arr <= 7)
filtered_complex = arr[mask_complex]  # [3, 4, 5, 6, 7]

# Modification conditionnelle
arr_copy = arr.copy()
arr_copy[arr_copy % 2 == 0] = -1  # Remplacer pairs par -1
```

## Opérations mathématiques

### Opérations élément par élément
```python
a = np.array([1, 2, 3, 4])
b = np.array([5, 6, 7, 8])

# Arithmétiques
addition = a + b              # [6, 8, 10, 12]
soustraction = a - b          # [-4, -4, -4, -4]
multiplication = a * b        # [5, 12, 21, 32]
division = a / b              # [0.2, 0.333..., 0.428..., 0.5]
puissance = a ** 2            # [1, 4, 9, 16]
modulo = b % a                # [0, 0, 1, 0]
```

### Fonctions mathématiques
```python
x = np.array([0, np.pi/4, np.pi/2, np.pi])

# Trigonométriques
sin_x = np.sin(x)
cos_x = np.cos(x)
tan_x = np.tan(x)

# Exponentielles et logarithmiques
exp_x = np.exp(x)
log_x = np.log(x + 1)        # +1 pour éviter log(0)
log10_x = np.log10(x + 1)
sqrt_x = np.sqrt(x)

# Arrondis
floor_x = np.floor(x)
ceil_x = np.ceil(x)
round_x = np.round(x, 2)
```

### Produit matriciel
```python
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

# Produit matriciel
C1 = A @ B                   # Opérateur @ (recommandé)
C2 = np.dot(A, B)            # Fonction dot
C3 = np.matmul(A, B)         # matmul (similaire à @)

# Produit élément par élément
C_element = A * B            # [[5, 12], [21, 32]]
```

## Broadcasting

### Règles de base
```python
# Dimensions compatibles : (3,) + (1,) = (3,)
a = np.array([1, 2, 3])      # Shape (3,)
b = np.array([10])           # Shape (1,)
result = a + b               # [11, 12, 13]

# Broadcasting automatique
matrix = np.array([[1, 2, 3], [4, 5, 6]])  # Shape (2, 3)
vector = np.array([10, 20, 30])             # Shape (3,)
result = matrix + vector     # Broadcasting par ligne

# Ajout d'une dimension
scalar = 5
result = matrix + scalar     # Broadcasting du scalaire
```

## Manipulation de tableaux

### Reshape et dimensions
```python
arr = np.arange(12)          # [0, 1, 2, ..., 11]

# Reshape
matrix = arr.reshape(3, 4)   # Shape (3, 4)
matrix2 = arr.reshape(2, -1) # -1 = dimension automatique

# Aplatir
flat = matrix.flatten()      # Copie 1D
ravel = matrix.ravel()       # Vue 1D (plus efficace)

# Transposer
transpose = matrix.T         # Transposée
```

### Concaténation et split
```python
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

# Concaténation
concat = np.concatenate([a, b])    # [1, 2, 3, 4, 5, 6]

# 2D
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

vstack = np.vstack([A, B])   # Concaténation verticale
hstack = np.hstack([A, B])   # Concaténation horizontale

# Split
arr = np.arange(10)
split_2 = np.split(arr, 2)   # 2 parties égales
split_idx = np.split(arr, [3, 7])  # Split aux indices 3 et 7
```

## Statistiques et agrégations

### Mesures de tendance centrale
```python
data = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

mean = np.mean(data)         # Moyenne
median = np.median(data)     # Médiane
std = np.std(data)           # Écart-type
var = np.var(data)           # Variance

# Sur matrices
matrix = np.random.rand(5, 3)
mean_cols = np.mean(matrix, axis=0)    # Moyenne par colonne
mean_rows = np.mean(matrix, axis=1)    # Moyenne par ligne
```

### Mesures de dispersion
```python
data = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

min_val = np.min(data)       # Minimum
max_val = np.max(data)       # Maximum
range_val = max_val - min_val # Étendue

# Percentiles
q25 = np.percentile(data, 25)  # 1er quartile
q75 = np.percentile(data, 75)  # 3ème quartile
iqr = q75 - q25                # Écart interquartile
```

### Autres fonctions statistiques
```python
data = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

# Somme et produit
total = np.sum(data)
product = np.prod(data)

# Somme cumulative
cumsum = np.cumsum(data)     # [1, 3, 6, 10, 15, 21, 28, 36, 45, 55]

# Argmin/Argmax
min_idx = np.argmin(data)    # Indice du minimum
max_idx = np.argmax(data)    # Indice du maximum
```

## Algèbre linéaire

### Opérations de base
```python
A = np.array([[4, 2], [3, 1]])
B = np.array([[5, 6], [7, 8]])

# Déterminant
det_A = np.linalg.det(A)

# Inverse
A_inv = np.linalg.inv(A)

# Transposée
A_T = A.T

# Trace
trace_A = np.trace(A)        # Somme des éléments diagonaux
```

### Valeurs propres et vecteurs propres
```python
A = np.array([[4, -2], [1, 1]])

# Valeurs et vecteurs propres
eigenvals, eigenvecs = np.linalg.eig(A)

# Vérification : A @ v = λ * v
lambda1, v1 = eigenvals[0], eigenvecs[:, 0]
check = A @ v1 - lambda1 * v1  # Devrait être proche de zéro
```

### Décompositions matricielles
```python
A = np.random.rand(5, 3)

# Décomposition SVD
U, s, Vt = np.linalg.svd(A)

# Décomposition QR
Q, R = np.linalg.qr(A)
```

## Entrées/Sorties

### Sauvegarde et chargement
```python
data = np.random.rand(100, 50)

# Sauvegarde binaire
np.save('data.npy', data)
np.savez('data.npz', array1=data, array2=data*2)
np.savez_compressed('data_compressed.npz', data=data)

# Chargement
loaded = np.load('data.npy')
loaded_multi = np.load('data.npz')
```

### Format texte
```python
matrix = np.array([[1, 2, 3], [4, 5, 6]])

# Sauvegarde texte
np.savetxt('matrix.txt', matrix, delimiter=',', fmt='%.2f')

# Chargement texte
loaded_txt = np.loadtxt('matrix.txt', delimiter=',')

# Format CSV avancé
loaded_csv = np.genfromtxt('data.csv', delimiter=',', skip_header=1)
```

## Fonctions utiles

### Recherche et tri
```python
arr = np.array([3, 1, 4, 1, 5, 9, 2, 6])

# Tri
sorted_arr = np.sort(arr)          # Tri croissant
sorted_indices = np.argsort(arr)   # Indices pour trier

# Recherche
where_five = np.where(arr == 5)    # Indices où arr == 5
first_greater_3 = np.argmax(arr > 3)  # Premier élément > 3
```

### Ensembles et unicité
```python
arr = np.array([1, 2, 2, 3, 3, 3, 4, 4, 4, 4])

# Valeurs uniques
unique_vals = np.unique(arr)

# Comptage des occurrences
unique, counts = np.unique(arr, return_counts=True)

# Test d'appartenance
is_in_array = np.isin([2, 5], arr)  # [True, False]
```

### Manipulation de formes
```python
arr = np.array([[1, 2, 3], [4, 5, 6]])

# Dimensions
shape = arr.shape          # (2, 3)
size = arr.size            # 6 éléments
ndim = arr.ndim            # 2 dimensions
dtype = arr.dtype          # Type des données

# Changement de forme
flattened = arr.flatten()  # 1D
reshaped = arr.reshape(3, 2)  # Nouvelle forme

# Ajout/suppression de dimensions
expanded = np.expand_dims(arr, axis=0)  # Ajoute dimension
squeezed = np.squeeze(expanded)          # Supprime dimensions de taille 1
```

## Constantes et utilitaires

### Constantes mathématiques
```python
pi = np.pi                  # 3.14159...
e = np.e                    # 2.71828...
inf = np.inf                # Infini
nan = np.nan                # Not a Number
```

### Vérifications
```python
arr = np.array([1, 2, np.nan, 4, np.inf])

# Tests
is_nan = np.isnan(arr)       # [False, False, True, False, False]
is_inf = np.isinf(arr)      # [False, False, False, False, True]
is_finite = np.isfinite(arr) # [True, True, False, True, False]

# Comparaisons avec tolérance
a = 0.1 + 0.2               # 0.30000000000000004
b = 0.3
close = np.isclose(a, b)    # True (avec tolérance par défaut)
close_custom = np.isclose(a, b, rtol=1e-15)  # False (tolérance stricte)
```

---

*Cette cheatsheet couvre les opérations NumPy les plus courantes. Pour une référence complète, consultez la documentation officielle : https://numpy.org/doc/*
