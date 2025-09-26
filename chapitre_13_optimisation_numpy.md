# Chapitre 13 : Optimisation avec NumPy

## 13.1 Utilisation des vecteurs

### Comparaison boucles vs vectorisation
```python
import numpy as np
import time

# Données de test
np.random.seed(42)
size = 1000000
a = np.random.rand(size)
b = np.random.rand(size)

print(f"Taille des tableaux: {size:,} éléments")

# Méthode avec boucle Python
def loop_addition(a, b):
    result = np.zeros_like(a)
    for i in range(len(a)):
        result[i] = a[i] + b[i]
    return result

# Mesure temps boucle
start = time.time()
result_loop = loop_addition(a, b)
time_loop = time.time() - start

# Mesure temps vectorisé
start = time.time()
result_vectorized = a + b
time_vectorized = time.time() - start

print(f"Temps avec boucle: {time_loop:.4f}s")
print(f"Temps vectorisé: {time_vectorized:.4f}s")
print(f"Accélération: {time_loop/time_vectorized:.1f}x")

# Vérification résultats identiques
print(f"Résultats identiques: {np.allclose(result_loop, result_vectorized)}")
```

### Opérations vectorielles avancées
```python
# Génération de données
np.random.seed(42)
data = np.random.rand(1000, 100)

# Calcul de statistiques vectorisé
print("=== Statistiques vectorielles ===")

# Moyennes par ligne et colonne
row_means = np.mean(data, axis=1)
col_means = np.mean(data, axis=0)

print(f"Moyenne globale: {np.mean(data):.4f}")
print(f"Moyenne par ligne (5 premières): {row_means[:5]}")
print(f"Moyenne par colonne (5 premières): {col_means[:5]}")

# Normalisation vectorielle
data_normalized = (data - np.mean(data, axis=0)) / np.std(data, axis=0)
print(f"Données normalisées - moyenne: {np.mean(data_normalized, axis=0)[:3]}")
print(f"Données normalisées - écart-type: {np.std(data_normalized, axis=0)[:3]}")

# Calcul de distances vectorisé
def euclidean_distances_vectorized(X):
    """
    Calcul des distances euclidiennes de tous les points
    Version vectorisée optimisée
    """
    # Utilise broadcasting et normes
    X_norm = np.sum(X**2, axis=1, keepdims=True)
    distances = X_norm - 2 * np.dot(X, X.T) + X_norm.T
    # Évite les valeurs négatives dues aux erreurs flottantes
    distances = np.maximum(distances, 0)
    return np.sqrt(distances)

# Test du calcul de distances
X_test = np.random.rand(100, 5)
dist_matrix = euclidean_distances_vectorized(X_test)

print(f"Matrice de distances shape: {dist_matrix.shape}")
print(f"Distance moyenne: {np.mean(dist_matrix):.4f}")
print(f"Distance max: {np.max(dist_matrix):.4f}")
```

### Broadcasting intelligent
```python
# Exemple 1: Centrage des données
np.random.seed(42)
data = np.random.rand(1000, 50)

# Méthode inefficace (boucle)
def center_data_loop(data):
    centered = np.zeros_like(data)
    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            centered[i, j] = data[i, j] - np.mean(data[:, j])
    return centered

# Méthode vectorisée
def center_data_vectorized(data):
    return data - np.mean(data, axis=0)

# Comparaison
start = time.time()
centered_loop = center_data_loop(data)
time_loop = time.time() - start

start = time.time()
centered_vectorized = center_data_vectorized(data)
time_vectorized = time.time() - start

print("Centrage des données:")
print(f"Boucle: {time_loop:.4f}s")
print(f"Vectorisé: {time_vectorized:.4f}s")
print(f"Accélération: {time_loop/time_vectorized:.1f}x")
print(f"Résultats identiques: {np.allclose(centered_loop, centered_vectorized)}")

# Exemple 2: Calcul de matrice de covariance
def covariance_matrix_vectorized(X):
    """
    Calcul de la matrice de covariance de manière vectorisée
    """
    n_samples = X.shape[0]
    # Centrage
    X_centered = X - np.mean(X, axis=0)
    # Matrice de covariance
    cov_matrix = np.dot(X_centered.T, X_centered) / (n_samples - 1)
    return cov_matrix

cov_matrix = covariance_matrix_vectorized(data)
print(f"Matrice de covariance shape: {cov_matrix.shape}")
print(f"Variance de la première variable: {cov_matrix[0,0]:.4f}")
```

## 13.2 Comparaison performances

### Benchmark complet
```python
import timeit

def benchmark_operations():
    """Benchmark complet des opérations NumPy vs Python"""

    np.random.seed(42)
    size = 100000

    # Données de test
    a_np = np.random.rand(size)
    b_np = np.random.rand(size)
    a_list = a_np.tolist()
    b_list = b_np.tolist()

    print(f"=== Benchmark avec {size:,} éléments ===\n")

    # Test 1: Addition
    def python_add():
        return [x + y for x, y in zip(a_list, b_list)]

    numpy_add = lambda: a_np + b_np

    time_python = timeit.timeit(python_add, number=10)
    time_numpy = timeit.timeit(numpy_add, number=10)

    print("Addition:")
    print(f"  Python: {time_python:.4f}s")
    print(f"  NumPy:  {time_numpy:.4f}s")
    print(".1f")

    # Test 2: Calcul de moyenne
    def python_mean():
        return sum(a_list) / len(a_list)

    numpy_mean = lambda: np.mean(a_np)

    time_python = timeit.timeit(python_mean, number=100)
    time_numpy = timeit.timeit(numpy_mean, number=100)

    print("Moyenne:")
    print(f"  Python: {time_python:.4f}s")
    print(f"  NumPy:  {time_numpy:.4f}s")
    print(".1f")

    # Test 3: Produit scalaire
    def python_dot():
        return sum(x * y for x, y in zip(a_list, b_list))

    numpy_dot = lambda: np.dot(a_np, b_np)

    time_python = timeit.timeit(python_dot, number=10)
    time_numpy = timeit.timeit(numpy_dot, number=10)

    print("Produit scalaire:")
    print(f"  Python: {time_python:.4f}s")
    print(f"  NumPy:  {time_numpy:.4f}s")
    print(".1f")

    # Test 4: Tri
    def python_sort():
        return sorted(a_list)

    numpy_sort = lambda: np.sort(a_np)

    time_python = timeit.timeit(python_sort, number=10)
    time_numpy = timeit.timeit(numpy_sort, number=10)

    print("Tri:")
    print(f"  Python: {time_python:.4f}s")
    print(f"  NumPy:  {time_numpy:.4f}s")
    print(".1f")

benchmark_operations()
```

### Optimisations mémoire
```python
# Exemple d'optimisation mémoire
def memory_efficient_operations():
    """Démonstration d'opérations économes en mémoire"""

    print("=== Optimisations mémoire ===\n")

    # 1. Utilisation d'in-place operations
    np.random.seed(42)
    large_array = np.random.rand(1000000)

    # Méthode classique (crée une copie)
    start = time.time()
    result_copy = large_array * 2 + 1
    time_copy = time.time() - start

    # Méthode in-place (modifie l'original)
    large_array_copy = large_array.copy()
    start = time.time()
    large_array_copy *= 2
    large_array_copy += 1
    time_inplace = time.time() - start

    print("Opérations in-place:")
    print(f"  Avec copie: {time_copy:.6f}s")
    print(f"  In-place:   {time_inplace:.6f}s")
    print(".1f")

    # 2. Utilisation de vues au lieu de copies
    matrix = np.random.rand(1000, 1000)

    # Création d'une copie
    start = time.time()
    submatrix_copy = matrix[100:900, 100:900].copy()
    time_copy = time.time() - start

    # Utilisation d'une vue
    start = time.time()
    submatrix_view = matrix[100:900, 100:900]  # Vue, pas de copie
    time_view = time.time() - start

    print("Copies vs vues:")
    print(f"  Copie: {time_copy:.6f}s")
    print(f"  Vue:   {time_view:.6f}s")
    print(".1f")

    # 3. Types de données optimaux
    # Float64 par défaut
    arr_float64 = np.random.rand(1000000)
    memory_float64 = arr_float64.nbytes / 1024 / 1024  # MB

    # Float32 pour économiser mémoire
    arr_float32 = arr_float64.astype(np.float32)
    memory_float32 = arr_float32.nbytes / 1024 / 1024  # MB

    print("Types de données:")
    print(".2f")
    print(".2f")
    print(".1f")

    # Vérification que les calculs sont similaires
    result_64 = np.sum(arr_float64**2)
    result_32 = np.sum(arr_float32**2)
    print(".2e")

memory_efficient_operations()
```

## 13.3 Benchmark avec %timeit

### Utilisation de %timeit dans Jupyter
```python
# Code pour Jupyter notebook
"""
# Comparaison détaillée avec %timeit

import numpy as np

# Données de test
n = 1000000
a = np.random.rand(n)
b = np.random.rand(n)

# Test 1: Addition simple
print("=== Addition ===")
%timeit result = a + b

# Test 2: Fonction mathématique
print("=== Fonction exponentielle ===")
%timeit result = np.exp(a)

# Test 3: Réduction
print("=== Somme ===")
%timeit result = np.sum(a)

# Test 4: Produit matriciel
print("=== Produit matriciel ===")
A = np.random.rand(1000, 1000)
%timeit result = A @ A

# Comparaison avec Python pur
print("=== Comparaison Python vs NumPy ===")
a_list = a.tolist()
b_list = b.tolist()

def python_add():
    return [x + y for x, y in zip(a_list, b_list)]

%timeit python_add()
%timeit a + b
"""
```

### Analyse de performance avancée
```python
import numpy as np
import time

def advanced_performance_analysis():
    """Analyse avancée des performances"""

    print("=== Analyse de performance avancée ===\n")

    # Test avec différentes tailles
    sizes = [1000, 10000, 100000, 1000000]

    for size in sizes:
        print(f"Taille: {size:,}")

        # Données
        a = np.random.rand(size)
        b = np.random.rand(size)

        # Test 1: Addition
        start = time.time()
        for _ in range(10):
            c = a + b
        time_add = (time.time() - start) / 10

        # Test 2: Fonction trigonométrique
        start = time.time()
        for _ in range(10):
            c = np.sin(a) + np.cos(b)
        time_trig = (time.time() - start) / 10

        # Test 3: Réduction
        start = time.time()
        for _ in range(10):
            c = np.sum(a * b)
        time_reduction = (time.time() - start) / 10

        print(".6f")
        print(".6f")
        print(".6f")
        print()

advanced_performance_analysis()
```

### Conseils d'optimisation
```python
def optimization_tips():
    """Conseils pratiques d'optimisation"""

    print("=== Conseils d'optimisation NumPy ===\n")

    tips = [
        "1. Préférez les opérations vectorielles aux boucles",
        "2. Utilisez le broadcasting plutôt que les répétitions manuelles",
        "3. Choisissez le type de données approprié (float32 vs float64)",
        "4. Utilisez des vues (slices) plutôt que des copies quand possible",
        "5. Préférez les opérations in-place (+=, *=, etc.)",
        "6. Utilisez np.einsum pour des produits tensoriels complexes",
        "7. Pour les gros tableaux, considérez la mémoire partagée",
        "8. Profilez votre code avec %timeit et %prun",
        "9. Utilisez numba pour les fonctions critiques",
        "10. Considérez les calculs sur GPU pour très gros volumes"
    ]

    for tip in tips:
        print(f"  {tip}")

    print("\n=== Exemples concrets ===")

    # Exemple 1: Einsum pour produits tensoriels
    np.random.seed(42)
    A = np.random.rand(100, 50)
    B = np.random.rand(50, 200)

    # Méthode classique
    start = time.time()
    C1 = A @ B
    time_classic = time.time() - start

    # Avec einsum
    start = time.time()
    C2 = np.einsum('ij,jk->ik', A, B)
    time_einsum = time.time() - start

    print("Produit matriciel:")
    print(".6f")
    print(".6f")
    print(f"  Résultats identiques: {np.allclose(C1, C2)}")

    # Exemple 2: Types de données
    large_array = np.random.rand(1000000)

    # Float64
    arr_64 = large_array.copy()
    memory_64 = arr_64.nbytes / 1024 / 1024

    # Float32
    arr_32 = large_array.astype(np.float32)
    memory_32 = arr_32.nbytes / 1024 / 1024

    print("Mémoire:")
    print(".2f")
    print(".2f")
    print(".1f")

optimization_tips()
```

## Exercices pratiques

### Exercice 13.1 : Vectorisation
- Identifiez les goulots d'étranglement dans votre code
- Vectorisez toutes les boucles possibles
- Mesurez les améliorations de performance

### Exercice 13.2 : Optimisation mémoire
- Analysez l'utilisation mémoire de vos tableaux
- Utilisez des types de données optimaux
- Implémentez des opérations in-place

### Exercice 13.3 : Benchmarking
- Créez un script de benchmark complet
- Testez différentes configurations matérielles
- Comparez NumPy avec d'autres bibliothèques

### Exercice 13.4 : Profiling avancé
- Utilisez cProfile pour analyser votre code
- Identifiez les fonctions les plus coûteuses
- Optimisez les points critiques

## Points clés à retenir

✅ La vectorisation est 10-100x plus rapide que les boucles Python
✅ Le broadcasting évite les répétitions explicites coûteuses
✅ Les vues économisent mémoire par rapport aux copies
✅ Les types float32 peuvent accélérer les calculs sans perte significative
✅ %timeit est essentiel pour mesurer les performances
✅ np.einsum offre une syntaxe puissante pour les produits tensoriels
✅ L'optimisation mémoire est aussi importante que l'optimisation CPU
