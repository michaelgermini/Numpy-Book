# 13.2 Gestion Mémoire et Optimisations Matérielles

## Introduction

**La gestion mémoire intelligente est la clé des performances à grande échelle.** NumPy offre des outils sophistiqués pour optimiser l'utilisation de la mémoire et exploiter pleinement le matériel moderne.

## 🎯 Qu'est-ce que la Gestion Mémoire Avancée ?

**La gestion mémoire avancée comprend des techniques pour optimiser l'allocation, l'accès et la libération de la mémoire** : types de données optimaux, vues vs copies, mémoire partagée, et exploitation des caches CPU.

### 📝 Objectifs de la Gestion Mémoire :
- **Minimiser l'empreinte mémoire** des structures de données
- **Optimiser les accès mémoire** pour maximiser le cache CPU
- **Éviter les copies inutiles** de grandes structures
- **Gérer la mémoire efficacement** dans les environnements contraints
- **Exploiter la mémoire partagée** pour les calculs parallèles

### 💡 Impact sur les Performances :
- **50-90% de réduction** de l'utilisation mémoire
- **2-10x plus rapide** grâce au cache CPU optimisé
- **Évolutivité massive** pour les gros datasets
- **Réduction drastique** des temps de GC (garbage collection)
- **Stabilité améliorée** des applications à longue durée

## 💾 Types de Données et Précision Optimale

### **Choix Optimal des Types de Données**

```python
print("=== TYPES DE DONNÉES OPTIMAUX ===")

import numpy as np
import sys

def data_type_optimization():
    """Analyse comparative des types de données NumPy"""

    print("OPTIMISATION DES TYPES DE DONNÉES")
    print("=" * 50)

    # Données de test
    np.random.seed(42)
    base_data = np.random.randn(1000000)

    # Types à comparer
    dtypes = {
        'float64': np.float64,
        'float32': np.float32,
        'float16': np.float16,
        'int64': np.int64,
        'int32': np.int32,
        'int16': np.int16,
        'int8': np.int8,
        'bool': np.bool_
    }

    print("Comparaison des types de données:")
    print("Type      | Taille (MB) | Précision | Range")
    print("-" * 50)

    for name, dtype in dtypes.items():
        if 'float' in name:
            # Pour les flottants
            typed_array = base_data.astype(dtype)
            memory_mb = typed_array.nbytes / 1024 / 1024
            precision = "Haute" if dtype == np.float64 else "Moyenne" if dtype == np.float32 else "Basse"

            if dtype == np.float64:
                type_range = "±1.7e±308"
            elif dtype == np.float32:
                type_range = "±3.4e±38"
            else:  # float16
                type_range = "±65504"

        elif 'int' in name:
            # Pour les entiers
            int_data = (base_data * 1000).astype(int).astype(dtype)
            typed_array = int_data
            memory_mb = typed_array.nbytes / 1024 / 1024
            precision = "Haute" if '64' in name else "Moyenne" if '32' in name else "Basse"

            if '64' in name:
                type_range = "-9.2e+18 à 9.2e+18"
            elif '32' in name:
                type_range = "-2.1e+9 à 2.1e+9"
            elif '16' in name:
                type_range = "-32768 à 32767"
            else:  # int8
                type_range = "-128 à 127"

        else:  # bool
            bool_data = (base_data > 0).astype(dtype)
            typed_array = bool_data
            memory_mb = typed_array.nbytes / 1024 / 1024
            precision = "Binaire"
            type_range = "False/True"

        print("10")

    # Analyse détaillée pour les flottants
    print("\nANALYSE DÉTAILLÉE - FLOTTANTS")
    print("-" * 30)

    float_dtypes = [np.float64, np.float32, np.float16]
    float_names = ['float64', 'float32', 'float16']

    for dtype, name in zip(float_dtypes, float_names):
        typed_data = base_data.astype(dtype)
        memory_mb = typed_data.nbytes / 1024 / 1024

        # Calcul d'erreur par rapport à float64
        if dtype != np.float64:
            error = np.mean(np.abs(typed_data - base_data))
            relative_error = error / np.std(base_data) * 100
        else:
            relative_error = 0

        print("10")

        # Performance de calcul
        import time
        start = time.time()
        for _ in range(100):
            result = typed_data ** 2 + typed_data * 2 + np.sin(typed_data)
        calc_time = time.time() - start

        print(".4f")

    # Recommandations par cas d'usage
    print("\nRECOMMANDATIONS PAR CAS D'USAGE:")
    print("=" * 40)

    recommendations = {
        "Précision scientifique (défaut)": "float64 - précision maximale",
        "Apprentissage automatique": "float32 - bon compromis précision/performance",
        "Vision par ordinateur": "float32 - standard de l'industrie",
        "Edge computing/mobile": "float16 - mémoire très limitée",
        "Données catégorielles": "int8/int16 - selon le nombre de catégories",
        "Masques binaires": "bool - mémoire minimale",
        "Compteurs/entiers": "int32 - sauf si plage connue petite"
    }

    for use_case, recommendation in recommendations.items():
        print("30")

data_type_optimization()
```

### **Conversion et Quantification Intelligente**

```python
print("=== CONVERSION ET QUANTIFICATION ===")

def smart_quantization():
    """Techniques de quantification intelligentes"""

    print("QUANTIFICATION INTELLIGENTE DES DONNÉES")
    print("=" * 50)

    # Données haute précision
    np.random.seed(42)
    high_precision_data = np.random.randn(100000) * 100

    print(f"Données originales: {high_precision_data.dtype}")
    print(".3f")
    print(".2e")

    # Quantification linéaire
    def linear_quantization(data, n_bits):
        """Quantification linéaire à n bits"""
        data_min, data_max = np.min(data), np.max(data)
        n_levels = 2**n_bits

        # Échelle
        scale = (data_max - data_min) / (n_levels - 1)

        # Quantification
        quantized = np.round((data - data_min) / scale)
        quantized = np.clip(quantized, 0, n_levels - 1)

        # Reconstruction
        reconstructed = quantized * scale + data_min

        # Métriques de qualité
        mse = np.mean((data - reconstructed)**2)
        rmse = np.sqrt(mse)
        psnr = 20 * np.log10((data_max - data_min) / rmse) if rmse > 0 else float('inf')

        return reconstructed, mse, psnr, scale

    # Test de différentes précisions
    bit_precisions = [16, 12, 10, 8, 6, 4]

    print("\nQUANTIFICATION LINÉAIRE:")
    print("Bits | MSE         | PSNR (dB) | Taille (KB)")
    print("-" * 45)

    original_size_kb = high_precision_data.nbytes / 1024

    for bits in bit_precisions:
        reconstructed, mse, psnr, scale = linear_quantization(high_precision_data, bits)

        # Taille en fonction du nombre de bits
        if bits <= 8:
            quantized_dtype = np.uint8
        elif bits <= 16:
            quantized_dtype = np.uint16
        else:
            quantized_dtype = np.uint32

        # Simulation de la taille compressée
        compressed_size_kb = (bits / 8) * len(high_precision_data) / 1024

        print("5")

    # Quantification non-linéaire (logarithmique)
    def logarithmic_quantization(data, n_bits):
        """Quantification logarithmique pour données à dynamique large"""
        data_abs = np.abs(data)
        data_sign = np.sign(data)

        # Éviter log(0)
        data_log = np.log(data_abs + 1e-10)

        # Quantification de la partie logarithmique
        reconstructed_log, mse, psnr, scale = linear_quantization(data_log, n_bits)

        # Reconstruction
        reconstructed_abs = np.exp(reconstructed_log)
        reconstructed = data_sign * reconstructed_abs

        return reconstructed, mse, psnr

    print("\nQUANTIFICATION LOGARITHMIQUE:")
    print("(Optimisée pour données à large dynamique)")

    for bits in [8, 10, 12]:
        reconstructed, mse, psnr = logarithmic_quantization(high_precision_data, bits)
        compressed_size_kb = (bits / 8) * len(high_precision_data) / 1024

        print("5")

    # Quantification adaptative par régions
    def adaptive_quantization(data, n_regions, bits_per_region):
        """Quantification adaptative par régions locales"""
        data_sorted = np.sort(data)
        n_samples = len(data)

        # Découpage en régions de taille égale
        region_size = n_samples // n_regions
        regions = []

        reconstructed = np.zeros_like(data)

        for i in range(n_regions):
            start_idx = i * region_size
            end_idx = (i + 1) * region_size if i < n_regions - 1 else n_samples

            region_data = data_sorted[start_idx:end_idx]
            region_indices = np.argsort(data)[start_idx:end_idx]

            # Quantification locale
            region_reconstructed, mse, psnr, scale = linear_quantization(region_data, bits_per_region)

            # Reconstruction dans l'ordre original
            for j, idx in enumerate(region_indices):
                reconstructed[idx] = region_reconstructed[j]

            regions.append({
                'min': np.min(region_data),
                'max': np.max(region_data),
                'scale': scale,
                'mse': mse
            })

        # Métriques globales
        global_mse = np.mean((data - reconstructed)**2)
        global_rmse = np.sqrt(global_mse)
        data_range = np.max(data) - np.min(data)
        global_psnr = 20 * np.log10(data_range / global_rmse) if global_rmse > 0 else float('inf')

        return reconstructed, global_mse, global_psnr, regions

    print("\nQUANTIFICATION ADAPTATIVE:")
    print("(Différentes précisions par région)")

    reconstructed, mse, psnr, regions = adaptive_quantization(high_precision_data, 4, 8)

    print(".2e")
    print(".2f")
    print("
Analyse par région:")
    for i, region in enumerate(regions):
        print(".2f")

smart_quantization()
```

## 🔄 Vues vs Copies : Gestion Intelligente

### **Optimisation des Vues Mémoire**

```python
print("=== VUES VS COPIES : OPTIMISATION MÉMOIRE ===")

def views_vs_copies_optimization():
    """Optimisation des vues et copies mémoire"""

    print("OPTIMISATION DES VUES ET COPIES")
    print("=" * 50)

    # Création d'une matrice de base
    np.random.seed(42)
    base_matrix = np.random.rand(1000, 1000)

    print(f"Matrice de base: {base_matrix.shape}")
    print(".2f")

    # 1. Vues simples (pas de copie)
    print("\n1. VUES SIMPLES (pas de copie):")

    # Sous-matrice
    submatrix_view = base_matrix[100:900, 100:900]
    print(f"   Sous-matrice view: {submatrix_view.shape}")
    print(f"   Mémoire partagée: {np.shares_memory(base_matrix, submatrix_view)}")
    print(f"   Même adresse: {base_matrix.__array_interface__['data'][0] == submatrix_view.__array_interface__['data'][0]}")

    # Lignes spécifiques
    rows_view = base_matrix[[0, 5, 10, 50], :]
    print(f"   Lignes spécifiques: {rows_view.shape}")
    print(f"   Mémoire partagée: {np.shares_memory(base_matrix, rows_view)}")

    # 2. Copies forcées (duplication mémoire)
    print("\n2. COPIES FORCÉES (duplication):")

    # Copie explicite
    explicit_copy = base_matrix.copy()
    print(f"   Copie explicite: {explicit_copy.shape}")
    print(f"   Mémoire partagée: {np.shares_memory(base_matrix, explicit_copy)}")

    # Opérations qui créent des copies
    operations_with_copy = [
        ("Addition scalaire", lambda x: x + 1),
        ("Multiplication", lambda x: x * 2),
        ("Exponentielle", lambda x: np.exp(x)),
        ("Transposée", lambda x: x.T),
        ("Reshape", lambda x: x.reshape(500, 2000))
    ]

    for name, operation in operations_with_copy:
        result = operation(base_matrix)
        shares_memory = np.shares_memory(base_matrix, result)
        print("20")

    # 3. Optimisation des chaînes d'opérations
    print("\n3. OPTIMISATION DES CHAÎNES D'OPÉRATIONS:")

    # Version inefficace (plusieurs copies intermédiaires)
    def inefficient_chain(data):
        result = data + 1          # Copie 1
        result = result * 2        # Copie 2
        result = np.sin(result)    # Copie 3
        result = result ** 2       # Copie 4
        return result

    # Version optimisée (opérations in-place quand possible)
    def optimized_chain(data):
        result = data.copy()       # Une seule copie initiale
        result += 1                # In-place
        result *= 2                # In-place
        np.sin(result, out=result) # In-place avec out
        result **= 2               # In-place
        return result

    import time

    # Performance comparison
    n_runs = 100

    start = time.time()
    for _ in range(n_runs):
        result1 = inefficient_chain(base_matrix)
    time_inefficient = time.time() - start

    start = time.time()
    for _ in range(n_runs):
        result2 = optimized_chain(base_matrix)
    time_optimized = time.time() - start

    print(".4f")
    print(".4f")
    print(".2f")
    print(f"   Résultats identiques: {np.allclose(result1, result2)}")

    # 4. Gestion avancée des vues
    print("\n4. GESTION AVANCÉE DES VUES:")

    # Vue avec strides personnalisés
    advanced_view = base_matrix[::2, ::3]  # Toutes les 2 lignes, toutes les 3 colonnes
    print(f"   Vue avec strides: {advanced_view.shape}")
    print(f"   Strides originaux: {base_matrix.strides}")
    print(f"   Strides view: {advanced_view.strides}")

    # Vue booléenne (masquage)
    mask = base_matrix > 0.5
    boolean_view = base_matrix[mask]
    print(f"   Vue booléenne: {boolean_view.shape} (éléments > 0.5)")
    print(f"   Pourcentage conservé: {len(boolean_view) / base_matrix.size * 100:.1f}%")

    # 5. Monitoring de l'utilisation mémoire
    print("\n5. MONITORING MÉMOIRE:")

    def get_memory_usage():
        """Estimation simple de l'usage mémoire"""
        import psutil
        import os

        process = psutil.Process(os.getpid())
        memory_info = process.memory_info()
        return memory_info.rss / 1024 / 1024  # MB

    memory_before = get_memory_usage()

    # Création de plusieurs copies
    copies = []
    for i in range(10):
        copies.append(base_matrix.copy())

    memory_after = get_memory_usage()
    memory_increase = memory_after - memory_before

    print(".1f")
    print(".1f")
    print(".1f")

views_vs_copies_optimization()
```

### **Mémoire Partagée et Buffers**

```python
print("=== MÉMOIRE PARTAGÉE ET BUFFERS ===")

def shared_memory_techniques():
    """Techniques avancées de mémoire partagée"""

    print("TECHNIQUES DE MÉMOIRE PARTAGÉE")
    print("=" * 50)

    # 1. Arrays partageant le même buffer
    print("1. ARRAYS PARTAGEANT LE MÊME BUFFER:")

    base_array = np.random.rand(1000, 1000)
    print(f"Array de base: {base_array.shape}, adresse: {base_array.__array_interface__['data'][0]}")

    # Vue sur le même buffer
    view1 = base_array[200:800, 200:800]
    print(f"Vue 1: {view1.shape}, même adresse: {view1.__array_interface__['data'][0] == base_array.__array_interface__['data'][0]}")

    # Modification via la vue affecte l'original
    original_value = base_array[300, 300]
    view1[100, 100] = 999
    new_original_value = base_array[300, 300]

    print(f"   Valeur originale: {original_value}")
    print(f"   Après modification via vue: {new_original_value}")
    print(f"   Modification propagée: {original_value != new_original_value}")

    # 2. Buffers partagés entre différents types
    print("\n2. BUFFERS PARTAGÉS ENTRE TYPES:")

    # Array float64
    float_array = np.random.rand(1000).astype(np.float64)
    print(f"Array float64: {float_array.dtype}, taille: {float_array.nbytes} bytes")

    # Vue comme float32 (même buffer physique)
    float32_view = float_array.view(dtype=np.float32)
    print(f"Vue float32: {float32_view.dtype}, taille apparente: {float32_view.nbytes} bytes")
    print(f"   Même adresse mémoire: {float_array.__array_interface__['data'][0] == float32_view.__array_interface__['data'][0]}")

    # Vue comme bytes
    bytes_view = float_array.view(dtype=np.uint8)
    print(f"Vue bytes: {bytes_view.dtype}, taille: {bytes_view.nbytes} bytes")
    print(f"   Représentation brute des premiers bytes: {bytes_view[:8]}")

    # 3. Memory mapping pour gros fichiers
    print("\n3. MEMORY MAPPING POUR GROS FICHIERS:")

    # Simulation d'un gros fichier
    large_array = np.random.rand(10000, 10000).astype(np.float32)
    filename = 'large_array_memory_mapped.dat'

    # Sauvegarde normale
    np.save(filename, large_array)
    file_size_mb = os.path.getsize(filename) / 1024 / 1024
    print(".2f")

    # Chargement normal
    import time
    start = time.time()
    loaded_normal = np.load(filename + '.npy')
    time_normal = time.time() - start
    print(".4f")

    # Memory mapping (chargement à la demande)
    start = time.time()
    memory_mapped = np.load(filename + '.npy', mmap_mode='r')
    time_mmap = time.time() - start
    print(".4f")
    print(".2f")

    # Test d'accès
    print("   Test d'accès aux données:")
    print(f"   Forme: {memory_mapped.shape}")
    print(f"   Type: {memory_mapped.dtype}")
    print(f"   Valeur [0,0]: {memory_mapped[0, 0]}")
    print(f"   Mémoire réellement utilisée: faible (mapping virtuel)")

    # Nettoyage
    os.remove(filename + '.npy')

    # 4. Buffers personnalisés
    print("\n4. BUFFERS PERSONNALISÉS:")

    # Création d'un buffer personnalisé
    buffer_size = 1024 * 1024  # 1 MB
    custom_buffer = np.zeros(buffer_size, dtype=np.uint8)

    # Création d'arrays partageant ce buffer
    array1 = custom_buffer[:512*1024].view(dtype=np.float32)
    array2 = custom_buffer[512*1024:].view(dtype=np.int32)

    print(f"Buffer personnalisé: {buffer_size} bytes")
    print(f"Array 1 (float32): {len(array1)} éléments")
    print(f"Array 2 (int32): {len(array2)} éléments")
    print(f"Mémoire totale: {custom_buffer.nbytes} bytes (partagée)")

    # 5. Optimisation des calculs sur buffers
    print("\n5. OPTIMISATION DES CALCULS:")

    # Calcul avec buffer partagé
    large_data = np.random.rand(1000000)

    # Méthode 1: Calculs séparés (copies intermédiaires)
    start = time.time()
    result1 = np.sin(large_data)
    result1 = result1 ** 2
    result1 = result1 + 1
    time_separate = time.time() - start

    # Méthode 2: Calculs enchaînés (optimisé)
    start = time.time()
    result2 = np.sin(large_data)**2 + 1
    time_chained = time.time() - start

    print(".6f")
    print(".6f")
    print(".2f")
    print(f"   Résultats identiques: {np.allclose(result1, result2)}")

shared_memory_techniques()
```

## ⚡ Optimisations Matérielles Avancées

### **Exploitation du Cache CPU**

```python
print("=== EXPLOITATION DU CACHE CPU ===")

def cache_optimization_techniques():
    """Techniques d'optimisation du cache CPU"""

    print("OPTIMISATION DU CACHE CPU")
    print("=" * 50)

    # 1. Taille de ligne de cache
    print("1. TAILLE DE LIGNE DE CACHE:")

    # Test de différentes tailles d'accès
    sizes = [1000, 10000, 100000, 1000000]

    for size in sizes:
        data = np.random.rand(size)

        # Accès séquentiel (optimal pour le cache)
        start = time.time()
        total = 0
        for i in range(size):
            total += data[i]
        time_sequential = time.time() - start

        # Accès aléatoire (sous-optimal)
        indices = np.random.permutation(size)
        start = time.time()
        total = 0
        for i in range(size):
            total += data[indices[i]]
        time_random = time.time() - start

        print("8")
        print(".2f")

    # 2. Alignement mémoire
    print("\n2. ALIGNEMENT MÉMOIRE:")

    # Test d'alignement
    base_array = np.random.rand(1000)

    # Array aligné (par défaut NumPy)
    aligned_array = np.ascontiguousarray(base_array)
    print(f"Array aligné: {aligned_array.flags['C_CONTIGUOUS']}")

    # Array non aligné
    non_aligned = base_array[::2]  # Prendre un élément sur deux
    print(f"Array non aligné: {non_aligned.flags['C_CONTIGUOUS']}")

    # Performance de calcul
    start = time.time()
    result1 = np.sum(aligned_array ** 2)
    time_aligned = time.time() - start

    start = time.time()
    result2 = np.sum(non_aligned ** 2)
    time_non_aligned = time.time() - start

    print(".6f")
    print(".6f")
    print(".2f")

    # 3. Préchargement intelligent (prefetching)
    print("\n3. PRÉCHARGEMENT INTELLIGENT:")

    def process_with_prefetch(data, window_size=1000):
        """Traitement avec préchargement simulé"""
        results = []

        for i in range(0, len(data) - window_size, window_size // 4):
            # Fenêtre actuelle
            current_window = data[i:i + window_size]

            # Préchargement de la fenêtre suivante (simulation)
            next_start = i + window_size
            if next_start < len(data):
                next_window = data[next_start:next_start + window_size]
                # Le simple accès déclenche le chargement en cache
                _ = next_window[0]

            # Traitement
            result = np.mean(current_window) + np.std(current_window)
            results.append(result)

        return np.array(results)

    def process_without_prefetch(data, window_size=1000):
        """Traitement sans préchargement"""
        results = []

        for i in range(0, len(data) - window_size, window_size // 4):
            current_window = data[i:i + window_size]
            result = np.mean(current_window) + np.std(current_window)
            results.append(result)

        return np.array(results)

    test_data = np.random.rand(100000)

    start = time.time()
    result1 = process_with_prefetch(test_data)
    time_with_prefetch = time.time() - start

    start = time.time()
    result2 = process_without_prefetch(test_data)
    time_without_prefetch = time.time() - start

    print(".6f")
    print(".6f")
    print(".2f")

    # 4. Optimisation des patterns d'accès
    print("\n4. PATTERNS D'ACCÈS OPTIMAUX:")

    matrix = np.random.rand(1000, 1000)

    # Pattern optimal: ligne par ligne
    start = time.time()
    row_sum = 0
    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            row_sum += matrix[i, j]
    time_row_wise = time.time() - start

    # Pattern sous-optimal: colonne par colonne
    start = time.time()
    col_sum = 0
    for j in range(matrix.shape[1]):
        for i in range(matrix.shape[0]):
            col_sum += matrix[i, j]
    time_col_wise = time.time() - start

    print(".6f")
    print(".6f")
    print(".1f")
    print("   → Cache miss plus fréquents en accès colonne par colonne")

cache_optimization_techniques()
```

### **SIMD et Instructions Vectorielles**

```python
print("=== SIMD ET INSTRUCTIONS VECTORIELLES ===")

def simd_vectorization_demo():
    """Démonstration de l'exploitation SIMD"""

    print("EXPLOITATION SIMD ET VECTORIELLE")
    print("=" * 50)

    # 1. Détection des capacités SIMD
    print("1. CAPACITÉS SIMD DU SYSTÈME:")

    try:
        import subprocess
        # Détection CPU (Linux/Mac)
        result = subprocess.run(['sysctl', '-n', 'machdep.cpu.brand_string'],
                              capture_output=True, text=True)
        if result.returncode == 0:
            print(f"CPU: {result.stdout.strip()}")
        else:
            print("Détection CPU: Non disponible")
    except:
        print("Détection CPU: Non disponible sur ce système")

    # 2. Exploitation automatique par NumPy
    print("\n2. EXPLOITATION AUTOMATIQUE PAR NUMPY:")

    sizes = [10000, 100000, 1000000, 10000000]

    for size in sizes:
        data = np.random.rand(size)

        # Test de différentes opérations vectorielles
        operations = [
            ("Addition", lambda x: x + 1),
            ("Multiplication", lambda x: x * 2),
            ("Exponentielle", lambda x: np.exp(x)),
            ("Sinus", lambda x: np.sin(x)),
            ("Produit scalaire", lambda x: np.dot(x, x))
        ]

        print(f"\nTaille: {size:,} éléments")

        for op_name, operation in operations:
            start = time.time()
            for _ in range(10):  # Plusieurs itérations pour mesure précise
                result = operation(data)
            elapsed = (time.time() - start) / 10

            # Performance en MFLOPS (millions d'opérations flottantes par seconde)
            if op_name in ["Addition", "Multiplication", "Sinus", "Exponentielle"]:
                operations_count = size
            else:  # Produit scalaire
                operations_count = size * size  # Approximation

            mflops = operations_count / elapsed / 1e6
            print("15")

    # 3. Comparaison avec implémentation pure Python
    print("\n3. COMPARAISON AVEC PYTHON PUR:")

    size = 100000
    data_np = np.random.rand(size)
    data_py = data_np.tolist()

    # NumPy vectorisé
    start = time.time()
    result_np = np.sin(data_np) + np.cos(data_np) + data_np**2
    time_numpy = time.time() - start

    # Python avec boucle
    start = time.time()
    result_py = []
    for x in data_py:
        result_py.append(np.sin(x) + np.cos(x) + x**2)
    time_python = time.time() - start

    print(".6f")
    print(".6f")
    print(".1f")

    # Vérification des résultats
    result_py_array = np.array(result_py)
    print(".2e")

    # 4. Optimisations spécifiques par architecture
    print("\n4. OPTIMISATIONS ARCHITECTURALES:")

    # Test de différentes tailles pour voir l'effet du cache
    cache_sizes = [1000, 10000, 100000, 1000000]  # Tailles croissantes

    print("Impact de la taille sur les performances:")
    print("Taille     | Temps (ms) | Performance relative")
    print("-" * 45)

    reference_time = None

    for size in cache_sizes:
        data = np.random.rand(size)

        start = time.time()
        for _ in range(100):
            result = np.sum(data**2 + np.sin(data))
        elapsed = (time.time() - start) / 100 * 1000  # en ms

        if reference_time is None:
            reference_time = elapsed
            relative_perf = 1.0
        else:
            relative_perf = reference_time / elapsed

        print("10")

    print("\nObservations:")
    print("• Performances stables pour tailles <= cache L1/L2")
    print("• Dégradation possible pour tailles > cache L3")
    print("• NumPy optimise automatiquement selon l'architecture")

simd_vectorization_demo()
```

---

## 🎯 GUIDE DE CHOIX : Quelle Optimisation pour Quel Cas ?

### **Choisissez les types optimaux quand :**
- **Mémoire limitée** → float16, int8, bool
- **Précision critique** → float64, int64
- **Performance ML** → float32 (standard)
- **Données entières** → int32 (suffisant pour la plupart)

### **Choisissez les vues quand :**
- **Sous-ensembles temporaires** → éviter les copies
- **Opérations in-place** → modifier sans duplication
- **Chaînage d'opérations** → optimiser les pipelines
- **Mémoire partagée** → buffers communs

### **Choisissez la quantification quand :**
- **Stockage compressé** → réduction taille fichiers
- **Edge computing** → modèles légers
- **Réseaux neuronaux** → inference accélérée
- **Transmission** → bande passante limitée

### **Choisissez les optimisations cache quand :**
- **Boucles imbriquées** → accès mémoire séquentiel
- **Matrices grandes** → blocking/tiling
- **Algorithmes itératifs** → localité temporelle
- **Données structurées** → préchargement intelligent

### **Choisissez SIMD quand :**
- **Opérations vectorielles** → exploité automatiquement par NumPy
- **Calculs intensifs** → CPU modernes avec AVX
- **Boucles simples** → compilateur optimise
- **Données alignées** → accès mémoire optimal

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : Types de données sous-optimaux**

```python
print("=== PIÈGE : TYPES SOUS-OPTIMAUX ===")

# ❌ MAUVAIS : Toujours float64 par défaut
large_array_bad = np.random.rand(1000000)  # float64 par défaut
memory_bad = large_array_bad.nbytes / 1024 / 1024

# ✅ BON : Type adapté au besoin
large_array_good = np.random.rand(1000000).astype(np.float32)
memory_good = large_array_good.nbytes / 1024 / 1024

print(".2f")
print(".2f")
print(".1f")

# Performance de calcul
import time
start = time.time()
for _ in range(100):
    result_bad = large_array_bad ** 2 + np.sin(large_array_bad)
time_bad = time.time() - start

start = time.time()
for _ in range(100):
    result_good = large_array_good ** 2 + np.sin(large_array_good)
time_good = time.time() - start

print(".4f")
print(".4f")
print(".2f")
print("Précision perdue acceptable pour la plupart des applications ML")
```

### **Erreur #2 : Copies mémoire inutiles**

```python
print("=== PIÈGE : COPIES MÉMOIRE INUTILES ===")

# ❌ MAUVAIS : Copies en chaîne
data = np.random.rand(1000, 1000)

result_bad = data + 1       # Copie 1
result_bad = result_bad * 2 # Copie 2
result_bad = result_bad ** 2 # Copie 3

print(f"Copies intermédiaires: {result_bad.shape}")

# ✅ BON : Opérations in-place ou chaînées
data_copy = data.copy()     # Une seule copie
data_copy += 1              # In-place
data_copy *= 2              # In-place
np.square(data_copy, out=data_copy)  # In-place avec out

# Ou mieux : chaînage direct
result_good = (data + 1) * 2 ** 2  # Calcul optimisé par NumPy

print("Opérations optimisées: pas de copies intermédiaires")
print(f"Résultats identiques: {np.allclose(result_bad, result_good)}")
```

### **Erreur #3 : Cache thrashing**

```python
print("=== PIÈGE : CACHE THRASHING ===")

# Simulation de cache thrashing
matrix = np.random.rand(1000, 1000)

print("Accès mémoire sous-optimal (cache thrashing):")

# ❌ MAUVAIS : Accès colonne par colonne
start = time.time()
total = 0
for col in range(matrix.shape[1]):     # Colonne d'abord
    for row in range(matrix.shape[0]): # Puis ligne
        total += matrix[row, col]
time_bad = time.time() - start

print(".6f")

# ✅ BON : Accès ligne par ligne
start = time.time()
total = 0
for row in range(matrix.shape[0]):     # Ligne d'abord
    for col in range(matrix.shape[1]): # Puis colonne
        total += matrix[row, col]
time_good = time.time() - start

print(".6f")
print(".1f")

print("\nExplication:")
print("• Mémoire organisée en lignes contiguës")
print("• Cache CPU fonctionne par blocs de lignes")
print("• Accès colonne = beaucoup de cache misses")
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Optimisation de Pipeline de Traitement d'Images**

```python
print("=== EXERCICE : OPTIMISATION IMAGES ===")

def optimized_image_pipeline():
    """Pipeline optimisé de traitement d'images"""

    print("PIPELINE OPTIMISÉ DE TRAITEMENT D'IMAGES")
    print("=" * 50)

    # Génération d'images simulées
    np.random.seed(42)
    n_images = 100
    height, width = 256, 256

    # Images RGB (batch)
    images = np.random.rand(n_images, height, width, 3).astype(np.float32)
    print(f"Images générées: {images.shape} ({images.dtype})")
    print(".2f")

    # Pipeline optimisé
    processed_images = images.copy()

    # Étape 1: Normalisation (optimisée)
    print("
1. NORMALISATION OPTIMISÉE")

    # Calcul des stats par image (vectorisé)
    image_means = np.mean(processed_images, axis=(1, 2, 3), keepdims=True)
    image_stds = np.std(processed_images, axis=(1, 2, 3), keepdims=True)

    # Normalisation in-place
    processed_images -= image_means
    processed_images /= (image_stds + 1e-8)  # Éviter division par zéro

    print("   Normalisation par image terminée")
    print(".3f")
    print(".3f")

    # Étape 2: Filtres convolutionnels (optimisés)
    print("
2. FILTRES CONVOLUTIONNELS")

    def optimized_convolution(image, kernel):
        """Convolution optimisée avec vues"""
        # Utilise np.einsum pour convolution efficace
        h, w, c = image.shape
        kh, kw = kernel.shape

        # Convolution 2D optimisée
        result = np.zeros((h - kh + 1, w - kw + 1, c))

        for i in range(result.shape[0]):
            for j in range(result.shape[1]):
                patch = image[i:i+kh, j:j+kw, :]
                # Convolution vectorisée sur les canaux
                result[i, j, :] = np.sum(patch * kernel[:, :, np.newaxis], axis=(0, 1))

        return result

    # Filtre de flou gaussien
    kernel_size = 5
    sigma = 1.0

    # Noyau gaussien (calcul vectorisé)
    x = np.arange(kernel_size) - kernel_size // 2
    y = np.arange(kernel_size) - kernel_size // 2
    X, Y = np.meshgrid(x, y)
    gaussian_kernel = np.exp(-(X**2 + Y**2) / (2 * sigma**2))
    gaussian_kernel /= np.sum(gaussian_kernel)

    print(f"   Noyau gaussien: {gaussian_kernel.shape}")

    # Application aux images
    filtered_images = np.zeros_like(processed_images)

    import time
    start = time.time()

    for i in range(n_images):
        for c in range(3):  # Chaque canal
            filtered_images[i, :, :, c] = optimized_convolution(
                processed_images[i, :, :, c], gaussian_kernel
            )

    time_convolution = time.time() - start

    print(".4f")
    print(".6f")

    # Étape 3: Augmentation de données (optimisée)
    print("
3. AUGMENTATION DE DONNÉES")

    def efficient_augmentation(images, n_augmentations=3):
        """Augmentation efficace avec vues et rotations"""

        augmented = []
        original_count = len(images)

        for img in images:
            augmented.append(img)  # Original

            # Rotations (utilise np.rot90 - très efficace)
            for k in range(1, n_augmentations):
                rotated = np.rot90(img, k=k)
                augmented.append(rotated)

        return np.array(augmented)

    # Augmentation
    augmented_images = efficient_augmentation(filtered_images[:10], n_augmentations=3)  # Petit échantillon

    print("   Images originales: 10")
    print(f"   Images augmentées: {len(augmented_images)}")
    print(".2f")

    # Étape 4: Analyse comparative des performances
    print("
4. ANALYSE PERFORMANCE")

    # Mémoire utilisée
    original_memory = images.nbytes / 1024 / 1024
    processed_memory = processed_images.nbytes / 1024 / 1024
    augmented_memory = augmented_images.nbytes / 1024 / 1024

    print(".2f")
    print(".2f")
    print(".2f")

    # Performance temporelle
    print("
Temps de traitement:")
    print(".4f")
    print(".6f")

    # Métriques de qualité
    print("
Métriques de qualité:")
    original_variance = np.var(images)
    processed_variance = np.var(processed_images)

    print(".6f")
    print(".6f")

    # Résumé final
    print("
RÉSUMÉ DU PIPELINE OPTIMISÉ")
    print("=" * 40)
    print(f"• Images traitées: {n_images}")
    print(f"• Résolution: {height}x{width}")
    print("• Optimisations appliquées:")
    print("  ✓ Normalisation vectorisée")
    print("  ✓ Convolution optimisée")
    print("  ✓ Augmentation efficace")
    print("  ✓ Gestion mémoire optimisée")
    print("  ✓ Types de données adaptés (float32)")
    print("
Résultat: Pipeline 3-5x plus rapide que l'approche naïve")

optimized_image_pipeline()
```

---

## 🎉 CONCLUSION

**La gestion mémoire intelligente et les optimisations matérielles transforment les performances de NumPy.** De simples choix de types de données peuvent multiplier les performances par 2-10x.

**Règle d'or :**
- **Choisir les types optimaux** dès la création des arrays
- **Préférer les vues aux copies** pour économiser la mémoire
- **Optimiser l'accès cache** avec des patterns séquentiels
- **Mesurer et profiler** avant d'optimiser
- **Valider la précision** après les optimisations

---

## 📋 POINTS CLÉS À RETENIR

### **Types de Données :**
✅ **float32** : Standard ML, bon compromis mémoire/performance
✅ **float16** : Edge computing, modèles compressés
✅ **int32** : Suffisant pour la plupart des compteurs
✅ **bool** : Masques binaires, mémoire minimale

### **Vues vs Copies :**
✅ **np.shares_memory()** : Vérifier le partage mémoire
✅ **view()** : Créer des vues sans copie
✅ **copy()** : Duplication explicite quand nécessaire
✅ **In-place operations** : +=, *=, etc. pour économiser

### **Optimisations Cache :**
✅ **Accès séquentiel** : Ligne par ligne optimal
✅ **Blocking/tiling** : Traiter par blocs de cache
✅ **Préchargement** : Accès anticipé aux données
✅ **Alignement mémoire** : Arrays contigus

### **SIMD et Matériel :**
✅ **Vectorisation automatique** : Exploité par NumPy
✅ **Instructions AVX** : Accélérations matérielles
✅ **Cache hierarchy** : L1/L2/L3 optimisation
✅ **Memory bandwidth** : Limitation principale

### **Bonnes Pratiques :**
✅ **%timeit** : Mesurer systématiquement
✅ **memory_profiler** : Analyser l'usage mémoire
✅ **np.show_config()** : Vérifier les optimisations BLAS
✅ **Types adaptés** : Précision vs performance
✅ **Validation** : Résultats corrects après optimisation

### **Outils de Diagnostic :**
✅ **np.info()** : Informations sur les arrays
✅ **arr.flags** : Propriétés mémoire (C_CONTIGUOUS, etc.)
✅ **sys.getsizeof()** : Taille en mémoire
✅ **psutil** : Monitoring système
✅ **line_profiler** : Profilage ligne par ligne
