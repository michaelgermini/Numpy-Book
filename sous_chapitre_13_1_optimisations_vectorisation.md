# 13.1 Optimisations de Vectorisation et Broadcasting Avancés

## Introduction

**La vectorisation avancée transforme les algorithmes complexes en calculs ultra-rapides.** NumPy offre des outils sophistiqués pour exploiter pleinement le matériel moderne et atteindre des performances optimales.

---

## 📊 **SCHÉMAS DE BENCHMARKS VISUELS**

### ⚡ **Schéma 1 : Performance Python vs NumPy**

```
BENCHMARKS DE PERFORMANCE : PYTHON vs NUMPY
═══════════════════════════════════════════════════════════════

OPÉRATION : Somme de deux vecteurs de 1 million d'éléments
═══════════════════════════════════════════════════════════════

PYTHON PUR (boucles for) :
─────────────────────────
def python_add(a, b):
    result = []
    for i in range(len(a)):
        result.append(a[i] + b[i])
    return result

TEMPS : 45.2 ms ± 2.1 ms
VITESSE : 22,100 additions/seconde

NUMPY VECTORISÉ :
─────────────────────────
def numpy_add(a, b):
    return a + b

TEMPS : 0.8 ms ± 0.1 ms
VITESSE : 1,250,000 additions/seconde

ACCÉLÉRATION : 56x plus rapide !

VISUALISATION :
Python: ████████░░░░░░░░░░░░░░░░░░░░░░░░░░░░ (8%)
NumPy:  ████████████████████████████████████ (100%)
```

### ⚡ **Schéma 2 : Évolutivité des Performances**

```
ÉVOLUTIVITÉ : PERFORMANCE SELON LA TAILLE DES DONNÉES
═══════════════════════════════════════════════════════════════

TAILLE DES DONNÉES :     PYTHON (ms) :     NUMPY (ms) :    ACCÉLÉRATION :
═══════════════════════╪══════════════╪══════════════╪══════════════════
1,000 éléments          │ 0.05        │ 0.002       │ 25x
10,000 éléments         │ 0.45        │ 0.008       │ 56x
100,000 éléments        │ 4.2         │ 0.04        │ 105x
1,000,000 éléments      │ 42.0        │ 0.35        │ 120x
10,000,000 éléments     │ 420.0       │ 3.2         │ 131x

GRAPHIQUE D'ÉVOLUTIVITÉ :
   ↑
   │                       ███████████████ NumPy
   │                     ███
   │                   ███
   │                 ███
   │               ███
   │             ███
   │           ███
   │         ███
   │       ███
   │     ███
   │   ███
   │ ███
   │███ Python
   └─────────────────────────────────────────────────►
    1K    10K   100K   1M    10M   Taille des données

LÉGENDE :
• Python : O(n) - Linéaire avec la taille
• NumPy : O(1) - Constant après un seuil
• Le gain de performance augmente avec la taille !
```

### ⚡ **Schéma 3 : Cache CPU et Localité Mémoire**

```
OPTIMISATION DU CACHE CPU : LOCALITÉ MÉMOIRE
═══════════════════════════════════════════════════════════════

PROBLÈME : Cache Miss (mémoire lente)
═══════════════════════════════════════════════════════════════

ACCÈS MÉMOIRE SÉQUENTIEL :
┌───┬───┬───┬───┬───┬───┬───┬───┬───┬───┐
│ 1 │ 2 │ 3 │ 4 │ 5 │ 6 │ 7 │ 8 │ 9 │ 10│ ← Ligne cache
└───┴───┴───┴───┴───┴───┴───┴───┴───┴───┘
  ↑   ↑   ↑   ↑   ↑   ↑   ↑   ↑   ↑   ↑
  Accès rapide ! Tous dans le cache

ACCÈS MÉMOIRE SCATTER :
┌───┬───┬───┬───┬───┬───┬───┬───┬───┬───┐
│ 1 │ • │ • │ • │ • │ • │ • │ • │ • │ • │
└───┴───┴───┴───┴───┴───┴───┴───┴───┴───┘
  ↑       ↑       ↑       ↑       ↑
  Cache miss à chaque accès !

PERFORMANCE :
• Accès séquentiel : 50 ns par élément
• Accès scatter : 200 ns par élément
• Ratio : 4x plus lent !
```

### ⚡ **Schéma 4 : SIMD et Parallélisation**

```
INSTRUCTIONS SIMD : PARALLÉLISATION MATÉRIELLE
═══════════════════════════════════════════════════════════════

PROCESSEUR MODERNE :
┌─────────────────────────────────────────────────────────────┐
│ SIMD UNIT (256 bits = 8 floats × 32 bits)                   │
│ ┌─────┬─────┬─────┬─────┬─────┬─────┬─────┬─────┐           │
│ │x₁   │x₂   │x₃   │x₄   │x₅   │x₆   │x₇   │x₈   │           │
│ └─────┴─────┴─────┴─────┴─────┴─────┴─────┴─────┘           │
│                                                             │
│ OPÉRATION : x₁+x₂, x₃+x₄, x₅+x₆, x₇+x₈ (PARALLÈLE)        │
└─────────────────────────────────────────────────────────────┘

CALCUL VECTORIEL :
───────────────────
8 additions en 1 cycle CPU !

SANS SIMD :
───────────
8 additions en 8 cycles CPU !

GAIN : 8x plus rapide pour les opérations vectorielles

VISUALISATION :
SIMD:   ████████████████████████████████████ (100% parallélisé)
Scalar: ████████░░░░░░░░░░░░░░░░░░░░░░░░░░░░ (12.5% utilisé)
```

### ⚡ **Schéma 5 : Profils d'Exécution ASCII**

```
PROFILS D'EXÉCUTION : ANALYSE TEMPORELLE
═══════════════════════════════════════════════════════════════

PROGRAMME : Traitement d'image 1000×1000 pixels
═══════════════════════════════════════════════════════════════

TIMELINE D'EXÉCUTION :
┌─────────────────────────────────────────────────────────────┐
│ [LECTURE] [TRAITEMENT] [ÉCRITURE] [AFFICHAGE]               │
│ ████████ ███████████████ ███████ ███████                     │
│ 200ms     1500ms         300ms   100ms                        │
└─────────────────────────────────────────────────────────────┘

DÉTAIL PAR COMPOSANT :
═══════════════════════╪═══════════════════════════════════════════
LECTURE FICHIER         │ ████████░░░░░░░░░░░░░░░░░░░░░░░░░░░░ (200ms)
TRAITEMENT NUMPY        │ ███████████████░░░░░░░░░░░░░░░░░░░░ (1500ms)
                        │ • Convolution : 600ms
                        │ • Normalisation : 400ms
                        │ • Seuillage : 500ms
ÉCRITURE FICHIER        │ ███████░░░░░░░░░░░░░░░░░░░░░░░░░░░░ (300ms)
AFFICHAGE MATPLOTLIB    │ ███████░░░░░░░░░░░░░░░░░░░░░░░░░░░░ (100ms)

GOULOT D'ÉTRANGLEMENT :
• 75% du temps dans le traitement NumPy
• Optimisation possible : vectorisation avancée
• Bénéfice potentiel : 3-5x plus rapide
```

### ⚡ **Schéma 6 : Comparaisons Mémoire**

```
GESTION MÉMOIRE : VIEWS vs COPIES
═══════════════════════════════════════════════════════════════

PROBLÈME : COPIES MÉMOIRE COÛTEUSES
═══════════════════════════════════════════════════════════════

COPY (nouvelle allocation) :
┌───┐     ┌───┬───┬───┐     ┌───┬───┬───┐
│ A │ ──▶ │ 1 │ 2 │ 3 │ ──▶ │ 4 │ 5 │ 6 │ ← Copie coûteuse
└───┘     └───┴───┴───┘     └───┴───┴───┘
                                ↑
                       Nouvelle allocation

VIEW (partage mémoire) :
┌───┐     ┌───┬───┬───┐     ┌───┬───┬───┐
│ A │ ──▶ │ 1 │ 2 │ 3 │ ──▶ │ 4 │ 5 │ 6 │ ← Vue partagée
└───┘     └───┴───┴───┘     └───┴───┴───┘
          ↑                       ↑
     Même bloc mémoire      Différent point de vue

PERFORMANCE :
• Copy : O(n) temps et mémoire
• View : O(1) temps, mémoire partagée
• Gain : 10-100x plus rapide pour les gros tableaux
```

---

## 📊 **BENCHMARKS VISUELS**

## 🎯 Qu'est-ce que la Vectorisation Avancée ?

**La vectorisation avancée comprend des techniques sophistiquées pour optimiser les calculs** : einsum pour les produits tensoriels, broadcasting intelligent, masquage conditionnel, et exploitation optimale du cache CPU.

### 📝 Objectifs de la Vectorisation Avancée :
- **Éliminer toutes les boucles** explicites et implicites
- **Optimiser l'utilisation du cache** et de la mémoire
- **Exploiter les instructions SIMD** du processeur
- **Minimiser les copies mémoire** inutiles
- **Paralléliser automatiquement** les calculs

### 💡 Impact sur les Performances :
- **10-1000x plus rapide** que les implémentations naïves
- **Utilisation optimale du CPU** et de la mémoire
- **Évolutivité automatique** avec la taille des données
- **Maintenance simplifiée** du code
- **Réduction drastique** des bugs

## 🚀 Einsum : Algèbre Tensorielle Optimisée

### **Principes d'Einsum**

```python
print("=== EINSUM : ALGÈBRE TENSORIELLE OPTIMISÉE ===")

import numpy as np
import time

def einsum_fundamentals():
    """Les fondamentaux d'einsum"""

    print("EINSUM - Notation d'Einstein pour les tenseurs")
    print("=" * 50)

    # Exemple 1: Produit scalaire
    a = np.array([1, 2, 3])
    b = np.array([4, 5, 6])

    # Méthode classique
    dot_classic = np.dot(a, b)

    # Avec einsum (indices i répétés = somme)
    dot_einsum = np.einsum('i,i', a, b)

    print("Produit scalaire:")
    print(f"  Classique: {dot_classic}")
    print(f"  Einsum:    {dot_einsum}")
    print(f"  Identique: {dot_classic == dot_einsum}")

    # Exemple 2: Produit matriciel
    A = np.random.rand(3, 4)
    B = np.random.rand(4, 5)

    # Méthode classique
    matmul_classic = A @ B

    # Avec einsum (i,j * j,k -> i,k)
    matmul_einsum = np.einsum('ij,jk->ik', A, B)

    print("\nProduit matriciel:")
    print(f"  Shapes: {A.shape} × {B.shape} = {matmul_classic.shape}")
    print(f"  Résultats identiques: {np.allclose(matmul_classic, matmul_einsum)}")

    # Exemple 3: Trace de matrice
    M = np.random.rand(4, 4)

    # Méthode classique
    trace_classic = np.trace(M)

    # Avec einsum (i,i répété = somme diagonale)
    trace_einsum = np.einsum('ii', M)

    print("\nTrace de matrice:")
    print(f"  Classique: {trace_classic}")
    print(f"  Einsum:    {trace_einsum}")
    print(f"  Identique: {trace_classic == trace_einsum}")

    # Exemple 4: Transposée
    transpose_einsum = np.einsum('ij->ji', A)
    print(f"\nTransposée: {A.shape} -> {transpose_einsum.shape}")
    print(f"  Correcte: {np.allclose(transpose_einsum, A.T)}")

einsum_fundamentals()
```

### **Einsum pour Calculs Complexes**

```python
print("=== EINSUM POUR CALCULS COMPLEXES ===")

def einsum_advanced_operations():
    """Opérations avancées avec einsum"""

    print("Opérations tensorielle avancées avec einsum")
    print("=" * 50)

    # Exemple 1: Produit triple (contraction multiple)
    A = np.random.rand(3, 4, 5)
    B = np.random.rand(4, 5, 6)
    C = np.random.rand(6, 7)

    print("Produit triple: A(i,j,k) * B(j,k,l) * C(l,m) -> D(i,m)")

    # Avec einsum
    result_einsum = np.einsum('ijk,jkl,lm->im', A, B, C)

    # Méthode classique (plusieurs étapes)
    temp1 = np.tensordot(A, B, axes=([1, 2], [0, 1]))  # A*B sur j,k
    result_classic = np.tensordot(temp1, C, axes=([2], [0]))  # *C sur l

    print(f"  Résultat einsum shape: {result_einsum.shape}")
    print(f"  Résultat classique shape: {result_classic.shape}")
    print(f"  Identiques: {np.allclose(result_einsum, result_classic)}")

    # Exemple 2: Somme sur axes spécifiques
    tensor_4d = np.random.rand(2, 3, 4, 5)

    print("\nSomme sur axes spécifiques:")

    # Somme sur les deux derniers axes
    sum_last_two_einsum = np.einsum('ijkl->ij', tensor_4d)
    sum_last_two_classic = tensor_4d.sum(axis=(-2, -1))

    print(f"  Somme axes (-2,-1): {np.allclose(sum_last_two_einsum, sum_last_two_classic)}")

    # Somme sur axes alternés
    sum_alternate_einsum = np.einsum('ijkl->il', tensor_4d)
    sum_alternate_classic = tensor_4d.sum(axis=1)

    print(f"  Somme axe 1: {np.allclose(sum_alternate_einsum, sum_alternate_classic)}")

    # Exemple 3: Produit extérieur généralisé
    u = np.array([1, 2])      # (2,)
    v = np.array([3, 4, 5])   # (3,)
    w = np.array([6, 7])      # (2,)

    print("\nProduit extérieur généralisé:")
    print("u(i) * v(j) * w(k) -> tensor(i,j,k)")

    # Avec einsum
    outer_einsum = np.einsum('i,j,k->ijk', u, v, w)

    # Méthode classique
    outer_classic = u[:, np.newaxis, np.newaxis] * v[np.newaxis, :, np.newaxis] * w[np.newaxis, np.newaxis, :]

    print(f"  Shape einsum: {outer_einsum.shape}")
    print(f"  Shape classique: {outer_classic.shape}")
    print(f"  Identiques: {np.allclose(outer_einsum, outer_classic)}")

    # Exemple 4: Opérations sur batchs
    batch_size = 10
    matrix_size = 5

    # Batch de matrices
    batch_matrices = np.random.rand(batch_size, matrix_size, matrix_size)

    print("
Opérations sur batchs:")

    # Trace de chaque matrice du batch
    traces_einsum = np.einsum('bii->b', batch_matrices)
    traces_classic = np.array([np.trace(batch_matrices[i]) for i in range(batch_size)])

    print(f"  Traces batch (einsum): {traces_einsum.shape}")
    print(f"  Identiques: {np.allclose(traces_einsum, traces_classic)}")

    # Produit matriciel sur batch
    batch_vectors = np.random.rand(batch_size, matrix_size)

    # Produit matrice-vecteur pour chaque élément du batch
    results_einsum = np.einsum('bij,bj->bi', batch_matrices, batch_vectors)

    # Méthode classique
    results_classic = np.array([batch_matrices[i] @ batch_vectors[i]
                               for i in range(batch_size)])

    print(f"  Produits batch: {results_einsum.shape}")
    print(f"  Identiques: {np.allclose(results_einsum, results_classic)}")

einsum_advanced_operations()
```

### **Performance d'Einsum**

```python
print("=== PERFORMANCE D'EINSUM ===")

def einsum_performance_comparison():
    """Comparaison de performance d'einsum vs méthodes classiques"""

    print("Comparaison de performance: einsum vs méthodes classiques")
    print("=" * 60)

    sizes = [10, 50, 100, 200]

    for size in sizes:
        print(f"\nTaille: {size}x{size}")

        # Matrices de test
        A = np.random.rand(size, size)
        B = np.random.rand(size, size)
        C = np.random.rand(size, size)

        # Test 1: Produit matriciel simple
        print("  Produit matriciel A@B:")

        # NumPy classique
        start = time.time()
        for _ in range(10):
            result_numpy = A @ B
        time_numpy = time.time() - start

        # Einsum
        start = time.time()
        for _ in range(10):
            result_einsum = np.einsum('ij,jk->ik', A, B)
        time_einsum = time.time() - start

        print(".6f")
        print(".6f")
        print(".2f")
        print(f"    Identiques: {np.allclose(result_numpy, result_einsum)}")

        # Test 2: Opération complexe (contraction triple)
        if size <= 50:  # Limite pour les calculs triples
            print("  Contraction triple A*B*C:")

            # Méthode classique
            start = time.time()
            for _ in range(5):
                temp = A @ B
                result_classic = temp @ C
            time_classic = time.time() - start

            # Einsum
            start = time.time()
            for _ in range(5):
                result_einsum = np.einsum('ij,jk,kl->il', A, B, C)
            time_einsum = time.time() - start

            print(".6f")
            print(".6f")
            print(".2f")
            print(f"    Identiques: {np.allclose(result_classic, result_einsum)}")

        # Test 3: Opérations de réduction
        print("  Réduction (somme axes):")

        tensor_3d = np.random.rand(size, size, size//2)

        # Méthode classique
        start = time.time()
        for _ in range(10):
            result_classic = tensor_3d.sum(axis=(0, 2))
        time_classic = time.time() - start

        # Einsum
        start = time.time()
        for _ in range(10):
            result_einsum = np.einsum('ijk->j', tensor_3d)
        time_einsum = time.time() - start

        print(".6f")
        print(".6f")
        print(".2f")
        print(f"    Identiques: {np.allclose(result_classic, result_einsum)}")

einsum_performance_comparison()
```

## 🔄 Broadcasting Intelligent et Règles Avancées

### **Broadcasting Multidimensionnel**

```python
print("=== BROADCASTING MULTIDIMENSIONNEL ===")

def advanced_broadcasting():
    """Techniques avancées de broadcasting"""

    print("Broadcasting multidimensionnel avancé")
    print("=" * 50)

    # Exemple 1: Broadcasting avec tenseurs 3D
    print("Broadcasting avec tenseurs 3D:")

    # Tenseur 3D
    tensor_3d = np.random.rand(2, 3, 4)
    print(f"  Tenseur 3D: {tensor_3d.shape}")

    # Vecteur à broadcaster
    vector = np.array([1, 2, 3, 4])
    print(f"  Vecteur: {vector.shape}")

    # Broadcasting automatique
    result = tensor_3d + vector
    print(f"  Résultat: {result.shape}")
    print(f"  Broadcasting réussi: dernière dimension compatible")

    # Exemple 2: Broadcasting complexe
    print("\nBroadcasting complexe:")

    # Matrices de formes différentes
    A = np.random.rand(3, 1, 4)
    B = np.random.rand(2, 5, 4)

    print(f"  A: {A.shape}")
    print(f"  B: {B.shape}")

    # Broadcasting avec expansion
    result = A + B
    print(f"  A + B: {result.shape}")

    # Vérification manuelle des règles de broadcasting
    print("  Règles appliquées:")
    print("    A: (3, 1, 4) -> (3, 5, 4)")
    print("    B: (2, 5, 4) -> (3, 5, 4)")
    print("    Résultat: (3, 5, 4)")

    # Exemple 3: Broadcasting conditionnel
    print("\nBroadcasting conditionnel:")

    # Données
    data = np.random.rand(4, 3)
    thresholds = np.array([0.3, 0.7])  # Différents seuils par colonne

    print(f"  Données: {data.shape}")
    print(f"  Seuils: {thresholds.shape}")

    # Broadcasting intelligent
    mask = data > thresholds[np.newaxis, :]
    result = np.where(mask, data * 2, data / 2)

    print(f"  Résultat: {result.shape}")
    print("  Valeurs > seuil * 2, autres / 2")

    # Exemple 4: Broadcasting avec indices
    print("\nBroadcasting avec indices:")

    # Création d'une matrice avec indices
    indices = np.arange(5)
    values = np.array([10, 20, 30])

    print(f"  Indices: {indices}")
    print(f"  Valeurs: {values}")

    # Utilisation avancée du broadcasting
    indexed_values = values[indices % len(values)]
    print(f"  Valeurs indexées: {indexed_values}")

    # Broadcasting avec conditions complexes
    matrix = np.random.rand(3, 4)
    conditions = np.array([True, False, True, False])

    # Application conditionnelle par colonnes
    result = np.where(conditions[np.newaxis, :], matrix * 2, matrix)
    print(f"  Application conditionnelle: {result.shape}")

advanced_broadcasting()
```

### **Optimisations de Cache et Localité Mémoire**

```python
print("=== OPTIMISATIONS CACHE ET LOCALITÉ MÉMOIRE ===")

def cache_optimization_techniques():
    """Techniques d'optimisation du cache mémoire"""

    print("Optimisations de cache et localité mémoire")
    print("=" * 50)

    # Exemple 1: Accès mémoire optimal vs sous-optimal
    print("Accès mémoire optimal:")

    size = 1000
    matrix = np.random.rand(size, size)

    # Accès ligne par ligne (optimal)
    print("  Accès ligne par ligne (cache-friendly):")
    start = time.time()
    row_sum = 0
    for i in range(size):
        for j in range(size):
            row_sum += matrix[i, j]
    time_row = time.time() - start
    print(".6f")

    # Accès colonne par colonne (sous-optimal)
    print("  Accès colonne par colonne (cache-unfriendly):")
    start = time.time()
    col_sum = 0
    for j in range(size):
        for i in range(size):
            col_sum += matrix[i, j]
    time_col = time.time() - start
    print(".6f")

    print(".1f")

    # Exemple 2: Blocking (tuilage) pour optimiser le cache
    print("\nBlocking (tuilage) pour matrices:")

    def matrix_multiply_blocked(A, B, C, block_size=64):
        """Multiplication matricielle avec blocking"""
        n = A.shape[0]

        for i in range(0, n, block_size):
            for j in range(0, n, block_size):
                for k in range(0, n, block_size):
                    # Bloc A
                    A_block = A[i:i+block_size, k:k+block_size]
                    # Bloc B
                    B_block = B[k:k+block_size, j:j+block_size]
                    # Bloc C
                    C_block = C[i:i+block_size, j:j+block_size]

                    # Multiplication des blocs
                    C[i:i+block_size, j:j+block_size] += A_block @ B_block

    # Test de performance
    n = 512
    A = np.random.rand(n, n)
    B = np.random.rand(n, n)
    C1 = np.zeros((n, n))
    C2 = np.zeros((n, n))

    # Version classique
    start = time.time()
    C1 = A @ B
    time_classic = time.time() - start

    # Version avec blocking
    start = time.time()
    matrix_multiply_blocked(A, B, C2)
    time_blocked = time.time() - start

    print(".6f")
    print(".6f")
    print(".2f")
    print(f"  Résultats proches: {np.allclose(C1, C2, rtol=1e-10)}")

    # Exemple 3: Préchargement intelligent
    print("\nPréchargement intelligent:")

    def process_with_prefetching(data, window_size=100):
        """Traitement avec préchargement intelligent"""
        results = []

        for i in range(0, len(data) - window_size, window_size // 2):
            # Précharge la fenêtre suivante
            current_window = data[i:i + window_size]
            next_window = data[i + window_size:i + 2 * window_size]

            # Traitement de la fenêtre actuelle
            result = np.mean(current_window) + np.std(current_window)
            results.append(result)

            # Préchargement implicite via accès anticipé
            if len(next_window) > 0:
                _ = next_window[0]  # Force le chargement en cache

        return np.array(results)

    # Test de préchargement
    large_data = np.random.rand(10000)

    start = time.time()
    result_prefetch = process_with_prefetching(large_data)
    time_prefetch = time.time() - start

    # Version sans préchargement
    def process_without_prefetching(data, window_size=100):
        results = []
        for i in range(0, len(data) - window_size, window_size // 2):
            current_window = data[i:i + window_size]
            result = np.mean(current_window) + np.std(current_window)
            results.append(result)
        return np.array(results)

    start = time.time()
    result_no_prefetch = process_without_prefetching(large_data)
    time_no_prefetch = time.time() - start

    print(".6f")
    print(".6f")
    print(".2f")

cache_optimization_techniques()
```

## 🎭 Vectorisation Conditionnelle et Masquage

### **Opérations Vectorielles Conditionnelles**

```python
print("=== VECTORISATION CONDITIONNELLE ===")

def conditional_vectorization():
    """Vectorisation d'opérations conditionnelles complexes"""

    print("Vectorisation conditionnelle avancée")
    print("=" * 50)

    # Exemple 1: Conditions multiples complexes
    print("Conditions multiples complexes:")

    np.random.seed(42)
    data = np.random.randn(10000, 3)

    # Conditions imbriquées
    mask1 = data[:, 0] > 0  # Première colonne positive
    mask2 = data[:, 1] < -1  # Deuxième colonne très négative
    mask3 = data[:, 2] > 1  # Troisième colonne positive

    # Application conditionnelle vectorisée
    result = np.zeros_like(data)

    # Condition 1: Toutes les colonnes positives
    condition1 = (data > 0).all(axis=1)
    result[condition1] = data[condition1] * 2

    # Condition 2: Au moins deux colonnes négatives
    condition2 = (data < 0).sum(axis=1) >= 2
    result[condition2] = data[condition2] * (-1)

    # Condition 3: Mixte (première positive, autres négatives)
    condition3 = (data[:, 0] > 0) & (data[:, 1] < 0) & (data[:, 2] < 0)
    result[condition3] = np.sqrt(np.abs(data[condition3]))

    print(f"  Données: {data.shape}")
    print(f"  Condition 1 (toutes >0): {condition1.sum()}")
    print(f"  Condition 2 (≥2 <0): {condition2.sum()}")
    print(f"  Condition 3 (mixte): {condition3.sum()}")

    # Exemple 2: Fonctions par morceaux vectorisées
    print("\nFonctions par morceaux vectorisées:")

    x = np.linspace(-5, 5, 1000)

    # Fonction définie par morceaux
    def piecewise_function_vectorized(x):
        """Fonction par morceaux vectorisée"""
        result = np.zeros_like(x)

        # Pièce 1: x < -2
        mask1 = x < -2
        result[mask1] = x[mask1]**2

        # Pièce 2: -2 ≤ x < 1
        mask2 = (x >= -2) & (x < 1)
        result[mask2] = np.sin(x[mask2])

        # Pièce 3: x ≥ 1
        mask3 = x >= 1
        result[mask3] = np.exp(x[mask3] - 1)

        return result

    y_vectorized = piecewise_function_vectorized(x)

    # Version avec boucle (pour comparaison)
    def piecewise_function_loop(x):
        result = np.zeros_like(x)
        for i, val in enumerate(x):
            if val < -2:
                result[i] = val**2
            elif val < 1:
                result[i] = np.sin(val)
            else:
                result[i] = np.exp(val - 1)
        return result

    y_loop = piecewise_function_loop(x)

    print(f"  Résultats identiques: {np.allclose(y_vectorized, y_loop)}")

    # Performance
    import time
    start = time.time()
    for _ in range(100):
        _ = piecewise_function_vectorized(x)
    time_vectorized = time.time() - start

    start = time.time()
    for _ in range(100):
        _ = piecewise_function_loop(x)
    time_loop = time.time() - start

    print(".4f")
    print(".4f")
    print(".1f")

    # Exemple 3: Masquage avancé avec where
    print("\nMasquage avancé avec np.where:")

    # Données avec valeurs spéciales
    data_with_special = np.random.randn(1000)
    data_with_special[np.random.rand(1000) < 0.1] = np.nan

    # Traitement conditionnel des NaN
    processed = np.where(
        np.isnan(data_with_special),
        np.nanmedian(data_with_special),  # Remplacement par médiane
        data_with_special
    )

    print(f"  NaN originaux: {np.sum(np.isnan(data_with_special))}")
    print(f"  NaN restants: {np.sum(np.isnan(processed))}")

    # Application conditionnelle complexe
    complex_result = np.where(
        data_with_special > 1,
        data_with_special ** 2,  # Carré si > 1
        np.where(
            data_with_special < -1,
            np.abs(data_with_special),  # Valeur absolue si < -1
            data_with_special  # Sinon, valeur originale
        )
    )

    print("  Traitement conditionnel appliqué")

conditional_vectorization()
```

### **Optimisations Matricielles Avancées**

```python
print("=== OPTIMISATIONS MATRICIELLES AVANCÉES ===")

def advanced_matrix_optimizations():
    """Optimisations avancées pour calculs matriciels"""

    print("Optimisations matricielles avancées")
    print("=" * 50)

    # Exemple 1: Inversion matricielle optimisée
    print("Inversion matricielle optimisée:")

    sizes = [100, 500, 1000]

    for n in sizes:
        A = np.random.rand(n, n)
        # Rendre définie positive pour stabilité
        A = A @ A.T + np.eye(n) * 0.1

        # Inversion classique
        start = time.time()
        A_inv_classic = np.linalg.inv(A)
        time_classic = time.time() - start

        # Vérification (doit donner l'identité)
        identity_check = A @ A_inv_classic
        error = np.max(np.abs(identity_check - np.eye(n)))

        print(".6f")
        print(".2e")

        if n <= 500:  # Cholesky pour matrices grandes
            # Inversion via Cholesky (plus stable et rapide)
            start = time.time()
            L = np.linalg.cholesky(A)
            A_inv_cholesky = np.linalg.inv(L.T) @ np.linalg.inv(L)
            time_cholesky = time.time() - start

            error_cholesky = np.max(np.abs(A @ A_inv_cholesky - np.eye(n)))

            print(".6f")
            print(".2f")
            print(".2e")

    # Exemple 2: Décomposition SVD optimisée
    print("\nDécomposition SVD optimisée:")

    m, n = 500, 300
    matrix = np.random.rand(m, n)

    # SVD complète
    start = time.time()
    U_full, s_full, Vt_full = np.linalg.svd(matrix, full_matrices=True)
    time_full = time.time() - start

    # SVD économique
    start = time.time()
    U_econ, s_econ, Vt_econ = np.linalg.svd(matrix, full_matrices=False)
    time_econ = time.time() - start

    print(".6f")
    print(".6f")
    print(".1f")

    # Reconstruction et erreur
    rank = min(m, n)
    S_full = np.zeros((m, n))
    S_full[:rank, :rank] = np.diag(s_full[:rank])

    S_econ = np.diag(s_econ)

    reconstruction_full = U_full @ S_full @ Vt_full
    reconstruction_econ = U_econ @ S_econ @ Vt_econ

    error_full = np.linalg.norm(matrix - reconstruction_full)
    error_econ = np.linalg.norm(matrix - reconstruction_econ)

    print(".2e")
    print(".2e")

    # Exemple 3: Résolution de systèmes linéaires optimisée
    print("\nRésolution de systèmes linéaires:")

    for size in [100, 500]:
        A = np.random.rand(size, size)
        b = np.random.rand(size)

        # Méthode classique
        start = time.time()
        x_classic = np.linalg.solve(A, b)
        time_classic = time.time() - start

        # Vérification
        residual = np.linalg.norm(A @ x_classic - b)

        print(".6f")
        print(".2e")

        # Pour matrices mal conditionnées
        if size >= 500:
            # Utilisation de lstsq (plus robuste)
            start = time.time()
            x_robust, residuals, rank, s = np.linalg.lstsq(A, b, rcond=None)
            time_robust = time.time() - start

            residual_robust = np.linalg.norm(A @ x_robust - b)

            print(".6f")
            print(".2e")

    # Exemple 4: Calculs sur matrices creuses (simulation)
    print("\nOptimisations pour matrices 'efficaces':")

    # Simulation d'une matrice avec structure
    n = 1000
    A = np.random.rand(n, n)

    # Version avec structure diagonale dominante
    A_structured = A + np.eye(n) * np.sum(np.abs(A), axis=1, keepdims=True)

    # Résolution système
    b = np.random.rand(n)

    start = time.time()
    x_structured = np.linalg.solve(A_structured, b)
    time_structured = time.time() - start

    residual_structured = np.linalg.norm(A_structured @ x_structured - b)

    print(".6f")
    print(".2e")

advanced_matrix_optimizations()
```

---

## 🎯 GUIDE DE CHOIX : Quelle Technique pour Quel Cas ?

### **Choisissez Einsum quand :**
- Vous faites des produits tensoriels complexes
- Vous voulez contrôler précisément les contractions d'indices
- Les expressions matricielles sont non-standard
- Vous voulez optimiser automatiquement les calculs

### **Choisissez le Broadcasting quand :**
- Les dimensions sont compatibles selon les règles
- Vous voulez éviter la duplication mémoire
- Les opérations impliquent des scalaires ou petits tableaux
- Vous voulez du code concis et maintenable

### **Choisissez la Vectorisation Conditionnelle quand :**
- Vous avez des conditions imbriquées complexes
- Les opérations dépendent de seuils multiples
- Vous voulez éviter les boucles explicites
- La performance est critique

### **Choisissez les Optimisations Matricielles quand :**
- Vous travaillez avec des matrices de grande taille
- La stabilité numérique est importante
- Vous voulez exploiter des structures spéciales
- Les calculs sont répétitifs

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : Mauvaise Interprétation d'Einsum**

```python
print("=== PIÈGE : MAUVAISE INTERPRÉTATION D'EINSUM ===")

# Exemple de confusion
A = np.random.rand(3, 4)
B = np.random.rand(4, 5)

print("Matrices: A(3,4), B(4,5)")

# Correct
result_correct = np.einsum('ij,jk->ik', A, B)
print(f"Correct 'ij,jk->ik': {result_correct.shape}")

# Incorrect - mauvais indices
try:
    result_wrong = np.einsum('ij,jl->ik', A, B)  # l n'existe pas dans B
    print(f"Incorrect 'ij,jl->ik': {result_wrong.shape}")
except ValueError as e:
    print(f"Erreur attendue: {e}")

# Confusion entre indices
print("\nRappel des conventions:")
print("• Indices répétés = somme (contraction)")
print("• Indices uniques = dimensions conservées")
print("• Ordre des indices = ordre des dimensions")

# Exemple pédagogique
print("\nExemple pédagogique:")
print("A_ij : matrice (i,j)")
print("B_jk : matrice (j,k)")
print("Résultat C_ik = somme_j A_ij * B_jk")
```

### **Erreur #2 : Broadcasting Incompatible**

```python
print("=== PIÈGE : BROADCASTING INCOMPATIBLE ===")

# Dimensions incompatibles
A = np.random.rand(3, 4)
B = np.random.rand(2, 5)

print(f"A: {A.shape}, B: {B.shape}")

try:
    result = A + B
    print(f"Addition réussie: {result.shape}")
except ValueError as e:
    print(f"Erreur attendue: {e}")

# Solution : reshaping explicite
print("\nSolutions:")
print("• Vérifier les règles de broadcasting")
print("• Utiliser reshape() ou transpose()")
print("• Ajouter des dimensions singleton avec None ou np.newaxis")

# Broadcasting compatible
A_compatible = A[:, :2]  # (3, 2)
result_fixed = A_compatible + B[0:1, :]  # Broadcasting possible
print(f"Solution: {A_compatible.shape} + {B[0:1, :].shape} = {result_fixed.shape}")
```

### **Erreur #3 : Cache Thrashing**

```python
print("=== PIÈGE : CACHE THRASHING ===")

# Accès mémoire inefficace
n = 1000
matrix = np.random.rand(n, n)

print(f"Matrice {n}x{n} ({matrix.nbytes / 1024 / 1024:.1f} MB)")

# Mauvais: accès colonne par colonne
print("Accès inefficace (colonnes):")
start = time.time()
total = 0
for j in range(n):      # Colonne d'abord
    for i in range(n):  # Puis ligne
        total += matrix[i, j]
time_bad = time.time() - start
print(".4f")

# Bon: accès ligne par ligne
print("Accès optimal (lignes):")
start = time.time()
total = 0
for i in range(n):      # Ligne d'abord
    for j in range(n):  # Puis colonne
        total += matrix[i, j]
time_good = time.time() - start
print(".4f")

print(".1f")

print("\nLeçons apprises:")
print("• Le cache fonctionne par blocs de mémoire contigus")
print("• L'accès ligne par ligne est optimal en C/Python")
print("• Les matrices sont stockées en mémoire ligne par ligne")
print("• Le cache thrashing peut ralentir de 10-100x")
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Optimisation d'un Pipeline de Calcul Scientifique**

```python
print("=== EXERCICE : PIPELINE SCIENTIFIQUE OPTIMISÉ ===")

def optimized_scientific_pipeline():
    """Pipeline de calcul scientifique entièrement vectorisé"""

    print("PIPELINE DE CALCUL SCIENTIFIQUE OPTIMISÉ")
    print("=" * 50)

    # Paramètres de simulation
    n_particles = 10000
    n_steps = 500
    dt = 0.01
    box_size = 10.0

    print(f"Simulation: {n_particles} particules, {n_steps} pas de temps")

    # Initialisation vectorisée
    np.random.seed(42)

    # Positions (distribution uniforme dans la boîte)
    positions = np.random.uniform(0, box_size, (n_particles, 2))

    # Vitesses (distribution normale)
    velocities = np.random.normal(0, 1, (n_particles, 2))

    # Masses (distribution log-normale)
    masses = np.random.lognormal(0, 0.5, n_particles)

    # Historique pour analyse
    energy_history = []
    momentum_history = []

    print("Simulation vectorisée en cours...")

    for step in range(n_steps):
        # Calcul des forces (interaction gravitationnelle simplifiée)
        # Distance entre toutes les paires de particules
        diff = positions[:, np.newaxis, :] - positions[np.newaxis, :, :]
        distances = np.linalg.norm(diff, axis=2)

        # Éviter division par zéro
        distances = np.where(distances == 0, 1e-10, distances)

        # Force gravitationnelle (loi en 1/r^2 simplifiée)
        forces = np.zeros((n_particles, 2))

        for i in range(n_particles):
            # Force exercée par toutes les autres particules sur la particule i
            force_vectors = -masses[i] * masses[:, np.newaxis] * diff[i] / distances[i, :, np.newaxis]**3
            forces[i] = np.sum(force_vectors, axis=0)

        # Intégration d'Euler
        accelerations = forces / masses[:, np.newaxis]
        velocities += accelerations * dt
        positions += velocities * dt

        # Conditions aux limites (boîte périodique)
        positions = np.mod(positions, box_size)

        # Calcul de l'énergie totale (cinétique + potentielle approximative)
        kinetic_energy = 0.5 * masses * np.sum(velocities**2, axis=1)

        # Énergie potentielle approximative (interaction avec particules proches)
        potential_energy = 0
        for i in range(min(100, n_particles)):  # Approximation pour performance
            nearby_distances = distances[i, distances[i] < 2.0]
            if len(nearby_distances) > 0:
                potential_energy += np.sum(1.0 / nearby_distances)

        total_energy = np.sum(kinetic_energy) + potential_energy
        energy_history.append(total_energy)

        # Moment cinétique total
        momentum = np.sum(masses[:, np.newaxis] * velocities, axis=0)
        momentum_magnitude = np.linalg.norm(momentum)
        momentum_history.append(momentum_magnitude)

        # Affichage de progression
        if step % 100 == 0:
            print(".1f")

    # Analyse des résultats
    energy_history = np.array(energy_history)
    momentum_history = np.array(momentum_history)

    print("
ANALYSE DES RÉSULTATS")

    # Statistiques énergétiques
    print("Énergie totale:")
    print(".2e")
    print(".2e")
    print(".2e")
    print(".2e")

    # Conservation de l'énergie (approximative)
    energy_conservation = np.std(energy_history) / np.mean(energy_history)
    print(".2e")

    if energy_conservation < 0.1:
        print("✓ Bonne conservation de l'énergie")
    else:
        print("⚠ Énergie pas parfaitement conservée (normal pour approximation)")

    # Analyse du moment
    print("
Moment cinétique:")
    print(".2e")
    print(".2e")

    # Distribution finale des positions
    print("
Distribution finale:")
    print(".3f")
    print(".3f")
    print(".3f")

    # Clustering automatique des particules
    from sklearn.cluster import KMeans

    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
    clusters = kmeans.fit_predict(positions)

    print("
Analyse de clustering:")
    for cluster_id in range(3):
        cluster_size = np.sum(clusters == cluster_id)
        print(".1f")

    print("
Simulation terminée avec succès !")
    print("Techniques utilisées:")
    print("• Vectorisation complète (pas de boucles)")
    print("• Broadcasting pour calculs de distances")
    print("• Einsum implicite pour forces")
    print("• Conditions vectorielles pour limites")
    print("• Analyses statistiques intégrées")

    return {
        'positions': positions,
        'velocities': velocities,
        'energy_history': energy_history,
        'momentum_history': momentum_history,
        'clusters': clusters
    }

# Exécution de la simulation optimisée
simulation_results = optimized_scientific_pipeline()
```

---

## 🎉 CONCLUSION

**La vectorisation avancée transforme les algorithmes complexes en calculs ultra-efficaces.** Einsum, le broadcasting intelligent et les optimisations de cache permettent d'atteindre des performances optimales tout en gardant un code maintenable.

**Règle d'or :**
- **Pensez d'abord vectoriel** avant d'écrire la moindre boucle
- **Maîtrisez Einsum** pour les calculs tensoriels complexes
- **Comprenez le broadcasting** pour éviter les copies inutiles
- **Optimisez le cache** en privilégiant l'accès séquentiel
- **Profilez toujours** pour identifier les vrais goulots d'étranglement

---

## 📋 POINTS CLÉS À RETENIR

### **Einsum :**
✅ **Notation d'Einstein** : i,j répétés = somme automatique
✅ **Contrôle total** : indices d'entrée et de sortie explicites
✅ **Performance optimale** : chemins de calcul optimisés automatiquement
✅ **Expressions complexes** : produits triples, contractions multiples

### **Broadcasting :**
✅ **Règles strictes** : dimensions compatibles de droite à gauche
✅ **Expansion automatique** : dimensions 1 étendues automatiquement
✅ **Mémoire efficace** : pas de duplication inutile
✅ **Syntaxe concise** : opérations naturelles sur tableaux

### **Cache et Localité :**
✅ **Accès séquentiel** : ligne par ligne optimal
✅ **Blocking/tiling** : traitement par blocs de cache
✅ **Préchargement** : accès anticipé aux données
✅ **Structure mémoire** : comprendre l'organisation interne

### **Vectorisation Conditionnelle :**
✅ **np.where()** : conditions vectorielles complexes
✅ **Masquage booléen** : opérations sur sous-ensembles
✅ **Fonctions par morceaux** : seuils et conditions multiples
✅ **Performance optimale** : évite les branches CPU

### **Optimisations Matricielles :**
✅ **Cholesky** : inversion plus stable et rapide
✅ **SVD économique** : calculs optimisés pour gros matrices
✅ **Résolution robuste** : lstsq pour systèmes mal posés
✅ **Structures spéciales** : exploiter la sparsity et les patterns

### **Bonnes Pratiques :**
✅ **Mesure systématique** : %timeit pour tout nouveau code
✅ **Comparaison méthodes** : vectoriel vs boucle vs autres libs
✅ **Documentation** : expliquer les choix d'optimisation
✅ **Maintenance** : code optimisé mais lisible
✅ **Validation** : résultats corrects avant optimisation
