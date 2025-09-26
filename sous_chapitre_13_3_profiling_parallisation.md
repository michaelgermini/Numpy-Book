# 13.3 Profiling, Parallélisation et Calculs Distribués

## Introduction

**Le profiling et la parallélisation permettent d'optimiser les performances à l'échelle.** NumPy offre des outils sophistiqués pour analyser les goulots d'étranglement et exploiter le parallélisme moderne.

## 🎯 Qu'est-ce que le Profiling Avancé ?

**Le profiling avancé comprend des techniques pour mesurer, analyser et optimiser les performances** : profiling temporel et mémoire, parallélisation CPU/GPU, calculs distribués, et optimisation des algorithmes.

### 📝 Objectifs du Profiling :
- **Identifier les goulots** d'étranglement (bottlenecks)
- **Mesurer précisément** les performances
- **Optimiser les hotspots** critiques
- **Valider les améliorations** apportées
- **Comprendre les limitations** matérielles

### 💡 Techniques de Parallélisation :
- **Multithreading** : Threads CPU multiples
- **Multiprocessing** : Processus séparés
- **Vectorisation SIMD** : Instructions vectorielles
- **GPU computing** : Accélération graphique
- **Calcul distribué** : Clusters et cloud

## 📊 Profiling Temporel et Mémoire

### **Profiling avec cProfile et timeit**

```python
print("=== PROFILING AVEC CPROFILE ET TIMEIT ===")

import cProfile
import pstats
import io
from functools import wraps
import time

def profiling_decorators():
    """Décorateurs et outils de profiling"""

    print("OUTILS DE PROFILING PYTHON/NUMPY")
    print("=" * 50)

    # Décorateur de profiling
    def profile_function(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            pr = cProfile.Profile()
            pr.enable()
            result = func(*args, **kwargs)
            pr.disable()

            s = io.StringIO()
            sortby = 'cumulative'
            ps = pstats.Stats(pr, stream=s).sort_stats(sortby)
            ps.print_stats()
            print(f"\n--- PROFILING DE {func.__name__} ---")
            print(s.getvalue()[:1000])  # Premiers 1000 caractères
            return result
        return wrapper

    # Fonction de test
    @profile_function
    def matrix_operations_test(n=500):
        """Fonction de test pour profiling"""
        A = np.random.rand(n, n)
        B = np.random.rand(n, n)

        # Opérations matricielles
        C = A @ B
        D = np.linalg.inv(C + np.eye(n) * 0.1)
        E = np.sin(D) + np.cos(D)

        return np.sum(E)

    print("Test de profiling sur opérations matricielles:")
    result = matrix_operations_test(200)

    print(f"\nRésultat: {result:.2f}")

    # Profiling comparatif
    def compare_implementations():
        """Comparaison d'implémentations différentes"""

        np.random.seed(42)
        n = 1000
        A = np.random.rand(n, n)
        B = np.random.rand(n, n)

        # Implémentation NumPy
        start = time.time()
        result_numpy = A @ B
        time_numpy = time.time() - start

        # Implémentation boucle (très lente)
        def matrix_mult_loop(A, B):
            n = A.shape[0]
            C = np.zeros((n, n))
            for i in range(n):
                for j in range(n):
                    for k in range(n):
                        C[i, j] += A[i, k] * B[k, j]
            return C

        start = time.time()
        result_loop = matrix_mult_loop(A[:50, :50], B[:50, :50])  # Petit échantillon
        time_loop = time.time() - start * (n/50)**3  # Extrapolation

        print("
Comparaison d'implémentations:")
        print(".6f")
        print(".6f")
        print(".1f")

        return result_numpy, result_loop

    compare_implementations()

profiling_decorators()
```

### **Profiling Mémoire avec memory_profiler**

```python
print("=== PROFILING MÉMOIRE ===")

def memory_profiling():
    """Profiling de l'utilisation mémoire"""

    print("PROFILING DE LA MÉMOIRE")
    print("=" * 50)

    try:
        from memory_profiler import profile, memory_usage
    except ImportError:
        print("memory_profiler non installé. Installation: pip install memory_profiler")
        print("Utilisation d'une approche alternative...")

        # Approche alternative simple
        import psutil
        import os

        def simple_memory_monitor(func):
            def wrapper(*args, **kwargs):
                process = psutil.Process(os.getpid())
                memory_before = process.memory_info().rss / 1024 / 1024  # MB

                result = func(*args, **kwargs)

                memory_after = process.memory_info().rss / 1024 / 1024  # MB
                memory_used = memory_after - memory_before

                print(".2f")
                return result
            return wrapper

        @simple_memory_monitor
        def memory_intensive_function():
            # Création de gros arrays
            arrays = []
            for i in range(10):
                arrays.append(np.random.rand(1000, 1000))

            # Opérations sur les arrays
            result = sum(arrays) / len(arrays)
            return result

        result = memory_intensive_function()

        # Profiling manuel
        def manual_memory_analysis():
            """Analyse manuelle de l'usage mémoire"""

            print("\nANALYSE MANUELLE DE LA MÉMOIRE:")

            # Test de différentes tailles
            sizes = [1000, 5000, 10000]

            for size in range(sizes):
                # Création d'array
                arr = np.random.rand(size, size)

                # Informations mémoire
                memory_bytes = arr.nbytes
                memory_mb = memory_bytes / 1024 / 1024

                print("8")

                # Test d'opérations
                start = time.time()
                result = arr ** 2 + np.sin(arr)
                time_operation = time.time() - start

                print(".6f")

        manual_memory_analysis()

        return

    # Profiling avec memory_profiler (si disponible)
    @profile
    def memory_intensive_computation():
        """Fonction gourmande en mémoire"""

        # Création progressive de gros arrays
        arrays = []
        for i in range(5):
            arrays.append(np.random.rand(1000, 1000))
            time.sleep(0.1)  # Pour voir l'évolution

        # Opération combinée
        combined = np.stack(arrays)
        result = np.mean(combined, axis=0)

        return result

    print("Profiling mémoire détaillé:")
    result = memory_intensive_computation()

    # Analyse de l'usage mémoire
    def memory_usage_analysis():
        """Analyse de l'usage mémoire pour différentes opérations"""

        print("\nANALYSE DE L'USAGE MÉMOIRE:")

        # Test 1: Copies vs vues
        large_array = np.random.rand(2000, 2000)

        # Fonction avec copies
        def with_copies():
            a = large_array.copy()
            b = a + 1
            c = b * 2
            return c

        # Fonction avec vues (optimisée)
        def with_views():
            a = large_array  # Pas de copie
            b = a + 1        # Broadcasting, pas de copie
            c = b * 2        # Broadcasting, pas de copie
            return c

        # Mesure d'usage mémoire
        mem_usage_copies = memory_usage(with_copies, interval=0.01)
        mem_usage_views = memory_usage(with_views, interval=0.01)

        print(".2f")
        print(".2f")
        print(".2f")

        return mem_usage_copies, mem_usage_views

    memory_usage_analysis()

memory_profiling()
```

## ⚡ Parallélisation CPU et GPU

### **Multiprocessing avec NumPy**

```python
print("=== MULTIPROCESSING AVEC NUMPY ===")

import multiprocessing as mp
from multiprocessing import Pool, cpu_count
import os

def multiprocessing_numpy():
    """Utilisation du multiprocessing avec NumPy"""

    print("MULTIPROCESSING ET NUMPY")
    print("=" * 50)

    n_cores = cpu_count()
    print(f"Cœurs CPU disponibles: {n_cores}")

    # Fonction à paralléliser
    def process_chunk(chunk_data):
        """Traitement d'un chunk de données"""
        # Simulation de calcul intensif
        result = np.sin(chunk_data) + np.cos(chunk_data)
        result = result ** 2 + np.sqrt(np.abs(result))
        return np.sum(result)

    # Génération de données
    np.random.seed(42)
    large_data = np.random.rand(1000000)

    # Division en chunks
    chunk_size = len(large_data) // n_cores
    chunks = [large_data[i:i + chunk_size] for i in range(0, len(large_data), chunk_size)]

    print(f"Données divisées en {len(chunks)} chunks")

    # Traitement séquentiel (référence)
    start = time.time()
    sequential_result = sum(process_chunk(chunk) for chunk in chunks)
    time_sequential = time.time() - start

    print(".6f")

    # Traitement parallèle
    start = time.time()
    with Pool(processes=n_cores) as pool:
        parallel_results = pool.map(process_chunk, chunks)
    parallel_result = sum(parallel_results)
    time_parallel = time.time() - start

    print(".6f")
    print(".2f")
    print(f"Résultats identiques: {abs(sequential_result - parallel_result) < 1e-10}")

    # Scalabilité
    print("
ANALYSE DE SCALABILITÉ:")

    # Test avec différents nombres de processus
    process_counts = [1, 2, 4, min(8, n_cores)]

    scalability_results = []

    for n_proc in process_counts:
        chunks_proc = [large_data[i::n_proc] for i in range(n_proc)]

        start = time.time()
        with Pool(processes=n_proc) as pool:
            results = pool.map(process_chunk, chunks_proc)
        total_time = time.time() - start

        scalability_results.append({
            'processes': n_proc,
            'time': total_time,
            'speedup': time_sequential / total_time,
            'efficiency': (time_sequential / total_time) / n_proc
        })

        print("5")

    # Loi d'Amdahl
    print("
LOI D'AMDAHL:")
    print("Speedup maximum théorique avec parallélisation parfaite:")
    print("Speedup(N) = 1 / ((1-P) + P/N)")
    print("Où P = fraction parallélisable, N = nombre de processeurs")

    # Estimation de P (fraction parallélisable)
    if len(scalability_results) > 1:
        measured_speedup = scalability_results[-1]['speedup']
        n_proc_max = scalability_results[-1]['processes']
        estimated_p = (measured_speedup - 1) / (measured_speedup - 1/n_proc_max + (n_proc_max - 1)/n_proc_max)
        print(".3f")
        print("Plus P est proche de 1, plus la parallélisation est efficace")

multiprocessing_numpy()
```

### **GPU Computing avec CuPy**

```python
print("=== GPU COMPUTING AVEC CUPY ===")

def gpu_computing_demo():
    """Démonstration du calcul GPU avec CuPy"""

    print("CALCUL GPU AVEC CUPY")
    print("=" * 50)

    try:
        import cupy as cp
        cupy_available = True
        print("CuPy détecté - GPU computing disponible")
    except ImportError:
        cupy_available = False
        print("CuPy non installé - Simulation CPU uniquement")
        print("Installation: pip install cupy-cuda11x (pour CUDA 11.x)")
        cp = np  # Fallback vers NumPy

    if cupy_available:
        # Test GPU disponible
        try:
            gpu_info = cp.cuda.runtime.getDeviceProperties(0)
            print(f"GPU: {gpu_info['name'].decode()}")
            print(f"Mémoire GPU: {gpu_info['totalGlobalMem'] / 1024**3:.1f} GB")
        except:
            print("GPU non détecté - utilisation CPU")

    # Benchmark CPU vs GPU
    def benchmark_cpu_gpu():
        """Comparaison CPU vs GPU"""

        sizes = [1000, 2000, 5000]

        for size in sizes:
            print(f"\nTaille matrice: {size}x{size}")

            # Données
            if cupy_available:
                A_cpu = np.random.rand(size, size).astype(np.float32)
                B_cpu = np.random.rand(size, size).astype(np.float32)
                A_gpu = cp.asarray(A_cpu)
                B_gpu = cp.asarray(B_cpu)
            else:
                A_cpu = np.random.rand(size, size).astype(np.float32)
                B_cpu = np.random.rand(size, size).astype(np.float32)

            # CPU computation
            start = time.time()
            C_cpu = A_cpu @ B_cpu
            time_cpu = time.time() - start

            print(".6f")

            # GPU computation (si disponible)
            if cupy_available:
                # Transfert CPU -> GPU
                start = time.time()
                C_gpu = A_gpu @ B_gpu
                cp.cuda.Stream.null.synchronize()  # Synchronisation
                time_gpu = time.time() - start

                # Transfert GPU -> CPU (si nécessaire)
                start = time.time()
                C_gpu_cpu = cp.asnumpy(C_gpu)
                time_transfer = time.time() - start

                print(".6f")
                print(".6f")
                print(".2f")

                # Vérification
                max_diff = np.max(np.abs(C_cpu - C_gpu_cpu))
                print(".2e")

                if size <= 2000:  # Matrices plus petites
                    gpu_speedup = time_cpu / (time_gpu + time_transfer)
                    print(".2f")
                else:
                    print("Matrices grandes: transfert mémoire peut être limitant")

            else:
                print("GPU non disponible - test CPU uniquement")

    benchmark_cpu_gpu()

    # Opérations GPU avancées
    def gpu_advanced_operations():
        """Opérations avancées sur GPU"""

        print("
OPÉRATIONS GPU AVANCÉES:")

        if not cupy_available:
            print("CuPy non disponible - opérations simulées")
            return

        size = 2000

        # Matrices GPU
        A_gpu = cp.random.rand(size, size, dtype=cp.float32)
        B_gpu = cp.random.rand(size, size, dtype=cp.float32)

        print(f"Matrices GPU: {size}x{size} (float32)")

        # Opérations élément par élément (très parallèles)
        start = time.time()
        C1 = cp.sin(A_gpu) + cp.cos(B_gpu)
        C2 = cp.exp(A_gpu) * cp.log(B_gpu + 1)
        C3 = cp.sqrt(cp.abs(A_gpu)) + B_gpu**2
        cp.cuda.Stream.null.synchronize()
        time_elementwise = time.time() - start

        print(".6f")

        # Opérations de réduction
        start = time.time()
        sum_all = cp.sum(A_gpu)
        mean_all = cp.mean(A_gpu)
        std_all = cp.std(A_gpu)
        max_val = cp.max(A_gpu)
        cp.cuda.Stream.null.synchronize()
        time_reductions = time.time() - start

        print(".6f")

        # Opérations matricielles
        start = time.time()
        C_matmul = A_gpu @ B_gpu
        C_inv = cp.linalg.inv(A_gpu[:100, :100] + cp.eye(100) * 0.1)  # Petit système
        cp.cuda.Stream.null.synchronize()
        time_matrix = time.time() - start

        print(".6f")

        print("
Avantages GPU:")
        print("• Excellente pour calculs massivement parallèles")
        print("• Opérations élément par élément ultra-rapides")
        print("• Multiplication matricielle optimisée")
        print("• Idéal pour réseaux de neurones")

        print("
Limites GPU:")
        print("• Transferts CPU↔GPU coûteux")
        print("• Pas optimal pour algorithmes séquentiels")
        print("• Gestion mémoire GPU complexe")
        print("• Débogage plus difficile")

    gpu_advanced_operations()

gpu_computing_demo()
```

## 🌐 Calculs Distribués et Big Data

### **Dask pour Calculs Distribués**

```python
print("=== CALCULS DISTRIBUÉS AVEC DASK ===")

def dask_distributed_computing():
    """Calculs distribués avec Dask"""

    print("CALCULS DISTRIBUÉS AVEC DASK")
    print("=" * 50)

    try:
        import dask.array as da
        from dask.diagnostics import ProgressBar
        dask_available = True
        print("Dask détecté - calculs distribués disponibles")
    except ImportError:
        dask_available = False
        print("Dask non installé - Simulation avec NumPy")
        print("Installation: pip install dask")
        da = None

    if dask_available:
        # Configuration Dask
        from dask import delayed

        # Array distribué
        print("Création d'arrays distribués:")

        # Simulation de gros dataset
        np.random.seed(42)
        large_array_cpu = np.random.rand(5000, 5000)

        # Conversion en array Dask
        large_array_dask = da.from_array(large_array_cpu, chunks=(1000, 1000))

        print(f"Array Dask: {large_array_dask.shape}")
        print(f"Chunks: {large_array_dask.chunks}")
        print(f"Taille chunks: {large_array_dask.npartitions}")

        # Opérations distribuées
        print("
Opérations distribuées:")

        # Calcul séquentiel (pour comparaison)
        start = time.time()
        result_cpu = np.sin(large_array_cpu) + np.cos(large_array_cpu)
        result_cpu = result_cpu ** 2
        result_cpu = np.sum(result_cpu)
        time_cpu = time.time() - start

        print(".6f")

        # Calcul distribué
        start = time.time()
        with ProgressBar():
            result_dask = da.sin(large_array_dask) + da.cos(large_array_dask)
            result_dask = result_dask ** 2
            result_dask = da.sum(result_dask)
            final_result = result_dask.compute()
        time_dask = time.time() - start

        print(".6f")
        print(".2f")
        print(f"Résultats identiques: {abs(result_cpu - final_result) < 1e-10}")

        # Mémoire distribuée
        print("
Analyse mémoire:")
        print(".2f")
        print(".2f")
        print(".1f")

        # Opérations avancées
        def distributed_matrix_operations():
            """Opérations matricielles distribuées"""

            print("
Opérations matricielles distribuées:")

            # Matrices distribuées
            A_dask = da.random.random((3000, 3000), chunks=(1000, 1000))
            B_dask = da.random.random((3000, 3000), chunks=(1000, 1000))

            # Multiplication matricielle distribuée
            start = time.time()
            C_dask = da.matmul(A_dask, B_dask)
            result_distributed = C_dask.sum().compute()
            time_distributed = time.time() - start

            print(".6f")

            # Comparaison avec CPU (échantillon réduit)
            A_cpu_small = np.random.rand(1000, 1000)
            B_cpu_small = np.random.rand(1000, 1000)

            start = time.time()
            C_cpu_small = A_cpu_small @ B_cpu_small
            result_cpu_small = np.sum(C_cpu_small)
            time_cpu_small = time.time() - start

            print(".6f")

            # Scaling estimation
            estimated_cpu_full = time_cpu_small * (3000/1000)**3
            print(".6f")
            print(".2f")

        distributed_matrix_operations()

        # Visualisation du graphe de calcul
        print("
Visualisation du graphe de calcul:")
        try:
            # Graphe simple
            x = da.ones((10, 10), chunks=(5, 5))
            y = x + 1
            z = y * 2
            result = z.sum()

            print("Graphe de calcul généré")
            print("• Chaque nœud = opération")
            print("• Arêtes = dépendances")
            print("• Exécution optimisée automatiquement")

        except Exception as e:
            print(f"Erreur visualisation graphe: {e}")

    else:
        # Simulation avec NumPy
        print("Simulation de calculs distribués avec NumPy:")

        # Simulation de gros calcul
        large_data = np.random.rand(2000, 2000)

        # Division en chunks (simulation de distribution)
        n_chunks = 4
        chunk_size = large_data.shape[0] // n_chunks

        print(f"Simulation: {n_chunks} chunks de {chunk_size}x{chunk_size}")

        # Traitement par chunks
        start = time.time()
        results = []

        for i in range(n_chunks):
            for j in range(n_chunks):
                chunk = large_data[i*chunk_size:(i+1)*chunk_size,
                                 j*chunk_size:(j+1)*chunk_size]
                # Simulation d'opération lourde
                processed = np.sin(chunk) + np.cos(chunk)
                results.append(np.sum(processed))

        total_result = sum(results)
        time_simulated = time.time() - start

        print(".6f")
        print("Note: Dans un environnement réel distribué,")
        print("      chaque chunk serait traité sur un nœud différent")

dask_distributed_computing()
```

### **Optimisation d'Algorithmes à Grande Échelle**

```python
print("=== OPTIMISATION ALGORITHMIQUE À GRANDE ÉCHELLE ===")

def large_scale_optimization():
    """Optimisations pour algorithmes à grande échelle"""

    print("OPTIMISATION À GRANDE ÉCHELLE")
    print("=" * 50)

    # Exemple 1: K-means optimisé pour gros datasets
    def optimized_kmeans(X, k=5, max_iter=10, batch_size=None):
        """K-means optimisé avec mini-batchs"""

        n_samples, n_features = X.shape

        if batch_size is None:
            batch_size = min(1000, n_samples // 10)

        print(f"K-means optimisé: {n_samples} échantillons, k={k}, batch_size={batch_size}")

        # Initialisation des centroïdes (méthode k-means++)
        centroids = X[np.random.choice(n_samples, k, replace=False)]

        for iteration in range(max_iter):
            # Mini-batch processing
            batch_indices = np.random.choice(n_samples, batch_size, replace=False)
            batch = X[batch_indices]

            # Calcul des distances (vectorisé)
            distances = np.sqrt(((batch[:, np.newaxis, :] - centroids[np.newaxis, :, :]) ** 2).sum(axis=2))

            # Assignation des clusters
            labels = np.argmin(distances, axis=1)

            # Mise à jour des centroïdes (avec momentum pour stabilité)
            learning_rate = 0.1

            for i in range(k):
                cluster_points = batch[labels == i]
                if len(cluster_points) > 0:
                    # Mise à jour incrémentale
                    centroids[i] = (1 - learning_rate) * centroids[i] + \
                                 learning_rate * np.mean(cluster_points, axis=0)

            if iteration % 5 == 0:
                # Calcul de l'inertie (coût)
                all_distances = np.sqrt(((X[:, np.newaxis, :] - centroids[np.newaxis, :, :]) ** 2).sum(axis=2))
                inertia = np.sum(np.min(all_distances, axis=1))
                print(".6f")

        return centroids, labels

    # Test avec données simulées
    np.random.seed(42)

    # Gros dataset
    n_samples_large = 50000
    n_features = 10

    # Génération de clusters
    centers = np.random.rand(5, n_features) * 10
    X_large = np.vstack([
        centers[i] + np.random.randn(n_samples_large//5, n_features) * 0.5
        for i in range(5)
    ])

    print(f"Dataset généré: {X_large.shape}")

    # K-means optimisé
    centroids_optimized, labels_optimized = optimized_kmeans(X_large, k=5, max_iter=20, batch_size=1000)

    print(f"Clustering terminé: {len(np.unique(labels_optimized))} clusters trouvés")

    # Analyse des résultats
    for i in range(5):
        cluster_size = np.sum(labels_optimized == i)
        print(".1f")

    # Exemple 2: Régression linéaire avec descente de gradient stochastique
    def sgd_linear_regression(X, y, learning_rate=0.01, n_epochs=100, batch_size=100):
        """Régression linéaire optimisée avec SGD"""

        n_samples, n_features = X.shape

        # Initialisation
        weights = np.random.randn(n_features) * 0.01
        bias = 0.0

        print(f"SGD Regression: {n_samples} échantillons, {n_features} features")
        print(f"Batch size: {batch_size}, Epochs: {n_epochs}")

        for epoch in range(n_epochs):
            # Mélange des données
            indices = np.random.permutation(n_samples)

            for start_idx in range(0, n_samples, batch_size):
                end_idx = min(start_idx + batch_size, n_samples)
                batch_indices = indices[start_idx:end_idx]

                X_batch = X[batch_indices]
                y_batch = y[batch_indices]

                # Prédictions
                y_pred = X_batch @ weights + bias

                # Gradient
                error = y_pred - y_batch
                grad_weights = (X_batch.T @ error) / len(X_batch)
                grad_bias = np.mean(error)

                # Mise à jour
                weights -= learning_rate * grad_weights
                bias -= learning_rate * grad_bias

            # Métrique de progression
            if epoch % 10 == 0:
                y_full_pred = X @ weights + bias
                mse = np.mean((y_full_pred - y)**2)
                print(".6f")

        return weights, bias

    # Test de régression
    X_reg = X_large[:, :5]  # 5 features
    y_reg = X_large[:, 0] * 2 + X_large[:, 1] * -1 + np.random.randn(n_samples_large) * 0.1

    weights_sgd, bias_sgd = sgd_linear_regression(X_reg, y_reg, learning_rate=0.01,
                                                 n_epochs=50, batch_size=1000)

    print("
Régression terminée:")
    print(f"Coefficients: {weights_sgd}")
    print(".3f")

    # Prédictions finales
    y_pred_final = X_reg @ weights_sgd + bias_sgd
    final_mse = np.mean((y_pred_final - y_reg)**2)
    r_squared = 1 - np.var(y_reg - y_pred_final) / np.var(y_reg)

    print(".6f")
    print(".3f")

large_scale_optimization()
```

---

## 🎯 GUIDE DE CHOIX : Quelle Technique pour Quel Cas ?

### **Choisissez le Profiling quand :**
- **%timeit** : Mesures simples et rapides
- **cProfile** : Analyse détaillée des fonctions
- **memory_profiler** : Problèmes de mémoire
- **line_profiler** : Optimisation ligne par ligne

### **Choisissez le Multiprocessing quand :**
- **Tâches indépendantes** : Pas de communication intensive
- **Calculs CPU-bound** : Limité par le processeur
- **Données partitionnables** : Peu de dépendances
- **Scalabilité horizontale** : Ajout de CPUs

### **Choisissez le GPU Computing quand :**
- **Calculs massivement parallèles** : SIMD-friendly
- **Matrices grandes** : Multiplication, convolution
- **Réseaux de neurones** : Training/inference
- **Transferts amortis** : Calculs longs

### **Choisissez les Calculs Distribués quand :**
- **Données > RAM** : Ne tiennent pas en mémoire
- **Scalabilité extrême** : Clusters, cloud
- **Tolérance aux pannes** : Calculs redondants
- **Traitement temps réel** : Latence distribuée

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : GIL (Global Interpreter Lock)**

```python
print("=== PIÈGE : GIL EN PYTHON ===")

# ❌ MAUVAIS : GIL bloque le parallélisme CPU
import threading

def gil_problem():
    """Problème du GIL avec threading"""

    def cpu_intensive_task():
        total = 0
        for i in range(1000000):
            total += i ** 2
        return total

    print("Threading avec GIL (pas de parallélisation CPU):")

    threads = []
    start = time.time()

    for i in range(4):
        t = threading.Thread(target=cpu_intensive_task)
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    time_threading = time.time() - start
    print(".4f")

    # ✅ BON : Multiprocessing contourne le GIL
    print("Multiprocessing (vrai parallélisme CPU):")

    start = time.time()

    with mp.Pool(processes=4) as pool:
        results = pool.map(cpu_intensive_task, range(4))

    time_multiprocessing = time.time() - start
    print(".4f")
    print(".2f")

print("Le GIL empêche le parallélisme CPU avec threading")
print("Utilisez multiprocessing pour contourner cette limitation")
```

### **Erreur #2 : Transferts CPU-GPU Coûteux**

```python
print("=== PIÈGE : TRANSFERTS CPU-GPU ===")

# ❌ MAUVAIS : Transferts fréquents
def bad_gpu_usage():
    """Mauvaise utilisation GPU avec transferts fréquents"""

    if 'cp' not in globals():
        print("CuPy non disponible - simulation")
        return

    # Transferts répétés (COÛTEUX)
    for i in range(100):
        # Transfert CPU -> GPU
        data_gpu = cp.random.rand(1000, 1000)

        # Petit calcul
        result_gpu = cp.sin(data_gpu) + cp.cos(data_gpu)

        # Transfert GPU -> CPU (COÛTEUX)
        result_cpu = cp.asnumpy(result_gpu)

        # Petit traitement CPU
        final = np.sum(result_cpu)

    return final

# ✅ BON : Minimiser les transferts
def good_gpu_usage():
    """Bonne utilisation GPU avec transferts minimisés"""

    if 'cp' not in globals():
        print("CuPy non disponible - simulation")
        return

    # Un seul transfert massif
    data_gpu = cp.random.rand(1000, 1000)

    # Tous les calculs sur GPU
    for i in range(100):
        data_gpu = cp.sin(data_gpu) + cp.cos(data_gpu)

    # Un seul transfert final
    final_result = cp.asnumpy(data_gpu)
    result = np.sum(final_result)

    return result

print("Règle d'or GPU:")
print("• Transférer une fois au début")
print("• Calculer autant que possible sur GPU")
print("• Transférer une fois à la fin")
print("• Les transferts sont 10-100x plus lents que les calculs GPU")
```

### **Erreur #3 : Surcharge de Communication**

```python
print("=== PIÈGE : SURCHARGE COMMUNICATION ===")

# ❌ MAUVAIS : Communication intensive
def bad_distributed_processing(data_chunks):
    """Mauvaise distribution avec communication intensive"""

    results = []

    for chunk in data_chunks:
        # Calcul local
        partial_result = np.sum(chunk**2)

        # Communication à chaque itération (COÛTEUX)
        # send_to_master(partial_result)

        results.append(partial_result)

    # Agrégation finale seulement
    final_result = sum(results)
    return final_result

# ✅ BON : Communication optimisée
def good_distributed_processing(data_chunks):
    """Bonne distribution avec communication minimisée"""

    # Traitement local complet
    local_results = []

    for chunk in data_chunks:
        # Calculs locaux exhaustifs
        processed_chunk = np.sin(chunk) + np.cos(chunk)
        processed_chunk = processed_chunk ** 2
        partial_sum = np.sum(processed_chunk)

        local_results.append(partial_sum)

    # Communication unique à la fin
    final_result = sum(local_results)
    return final_result

print("Stratégies de communication distribuée:")
print("• Calculer localement autant que possible")
print("• Minimiser les échanges inter-processus")
print("• Utiliser des protocoles de communication efficaces")
print("• Préférer les algorithmes embarrassingly parallel")
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Pipeline de Machine Learning Distribué**

```python
print("=== EXERCICE : PIPELINE ML DISTRIBUÉ ===")

def distributed_ml_pipeline():
    """Pipeline complet de machine learning distribué"""

    print("PIPELINE MACHINE LEARNING DISTRIBUÉ")
    print("=" * 50)

    # Simulation de gros dataset
    np.random.seed(42)
    n_samples = 50000
    n_features = 20

    print(f"Dataset simulé: {n_samples} échantillons, {n_features} features")

    # Génération de données réalistes
    X = np.random.randn(n_samples, n_features)

    # Ajout de structure (clusters)
    centers = np.random.rand(5, n_features) * 5
    for i in range(5):
        mask = (np.arange(n_samples) % 5) == i
        X[mask] += centers[i]

    # Variable cible avec relation non-linéaire
    y = (X[:, 0] * X[:, 1] + np.sin(X[:, 2]) +
         np.exp(X[:, 3] * 0.1) + np.random.randn(n_samples) * 0.1)

    print(f"Target généré avec relation complexe")

    # Split train/test distribué
    train_size = int(0.8 * n_samples)
    indices = np.random.permutation(n_samples)

    X_train = X[indices[:train_size]]
    y_train = y[indices[:train_size]]
    X_test = X[indices[train_size:]]
    y_test = y[indices[train_size:]]

    print(f"Split: {len(X_train)} train, {len(X_test)} test")

    # 1. Prétraitement distribué
    print("
1. PRÉTRAITEMENT DISTRIBUÉ")

    def distributed_preprocessing(X, y):
        """Prétraitement distribué"""

        # Division en chunks pour simulation de distribution
        n_chunks = min(8, len(X) // 1000)
        chunk_size = len(X) // n_chunks

        processed_chunks = []

        for i in range(n_chunks):
            start_idx = i * chunk_size
            end_idx = (i + 1) * chunk_size if i < n_chunks - 1 else len(X)

            X_chunk = X[start_idx:end_idx]
            y_chunk = y[start_idx:end_idx]

            # Prétraitement local
            # Standardisation
            X_chunk_scaled = (X_chunk - np.mean(X_chunk, axis=0)) / (np.std(X_chunk, axis=0) + 1e-8)

            # Feature engineering simple
            X_chunk_enhanced = np.column_stack([
                X_chunk_scaled,
                X_chunk_scaled[:, 0] * X_chunk_scaled[:, 1],  # Interaction
                X_chunk_scaled[:, 0] ** 2,                    # Polynômial
                np.sin(X_chunk_scaled[:, 1])                  # Transformation
            ])

            processed_chunks.append((X_chunk_enhanced, y_chunk))

        # Reconstruction (dans la réalité: réduction distribuée)
        X_processed = np.vstack([chunk[0] for chunk in processed_chunks])
        y_processed = np.concatenate([chunk[1] for chunk in processed_chunks])

        return X_processed, y_processed

    X_train_processed, y_train_processed = distributed_preprocessing(X_train, y_train)
    X_test_processed, y_test_processed = distributed_preprocessing(X_test, y_test)

    print(f"Features après preprocessing: {X_train_processed.shape[1]}")
    print("  • Features originales standardisées"
    print("  • Feature d'interaction ajoutée"
    print("  • Feature polynômiale ajoutée"
    print("  • Feature sinusoïdale ajoutée"

    # 2. Entraînement distribué (simulation)
    print("
2. ENTRAÎNEMENT DISTRIBUÉ")

    def distributed_training(X, y, n_workers=4):
        """Simulation d'entraînement distribué"""

        # Division des données
        chunk_size = len(X) // n_workers
        worker_chunks = []

        for i in range(n_workers):
            start_idx = i * chunk_size
            end_idx = (i + 1) * chunk_size if i < n_workers - 1 else len(X)

            worker_chunks.append((X[start_idx:end_idx], y[start_idx:end_idx]))

        # Entraînement local sur chaque worker
        worker_models = []

        for i, (X_worker, y_worker) in enumerate(worker_chunks):
            print(f"  Worker {i+1}: entraînement sur {len(X_worker)} échantillons")

            # Régression linéaire simple (dans la réalité: modèle complexe)
            X_with_bias = np.column_stack([np.ones(len(X_worker)), X_worker])

            # Résolution des moindres carrés
            weights = np.linalg.pinv(X_with_bias.T @ X_with_bias) @ X_with_bias.T @ y_worker
            worker_models.append(weights)

            # Métriques locales
            y_pred_worker = X_with_bias @ weights
            mse_worker = np.mean((y_pred_worker - y_worker)**2)
            r2_worker = 1 - np.var(y_worker - y_pred_worker) / np.var(y_worker)

            print(".6f")

        # Agrégation des modèles (moyenne simple)
        aggregated_weights = np.mean(worker_models, axis=0)

        print(f"  Agrégation: {len(worker_models)} modèles combinés")
        return aggregated_weights

    # Entraînement
    final_weights = distributed_training(X_train_processed, y_train_processed, n_workers=4)

    # 3. Évaluation distribuée
    print("
3. ÉVALUATION DISTRIBUÉE")

    def distributed_evaluation(X, y, weights, n_workers=4):
        """Évaluation distribuée"""

        # Division des données de test
        chunk_size = len(X) // n_workers
        evaluation_chunks = []

        for i in range(n_workers):
            start_idx = i * chunk_size
            end_idx = (i + 1) * chunk_size if i < n_workers - 1 else len(X)

            evaluation_chunks.append((X[start_idx:end_idx], y[start_idx:end_idx]))

        # Évaluation locale
        local_metrics = []

        for i, (X_chunk, y_chunk) in enumerate(evaluation_chunks):
            X_chunk_bias = np.column_stack([np.ones(len(X_chunk)), X_chunk])
            y_pred_chunk = X_chunk_bias @ weights

            # Métriques
            mse_chunk = np.mean((y_pred_chunk - y_chunk)**2)
            mae_chunk = np.mean(np.abs(y_pred_chunk - y_chunk))
            r2_chunk = 1 - np.var(y_chunk - y_pred_chunk) / np.var(y_chunk)

            local_metrics.append({
                'mse': mse_chunk,
                'mae': mae_chunk,
                'r2': r2_chunk,
                'n_samples': len(y_chunk)
            })

            print(f"  Worker {i+1}: R² = {r2_chunk:.3f}, MSE = {mse_chunk:.4f}")

        # Agrégation des métriques (moyenne pondérée)
        total_samples = sum(m['n_samples'] for m in local_metrics)

        weighted_mse = sum(m['mse'] * m['n_samples'] for m in local_metrics) / total_samples
        weighted_mae = sum(m['mae'] * m['n_samples'] for m in local_metrics) / total_samples
        weighted_r2 = sum(m['r2'] * m['n_samples'] for m in local_metrics) / total_samples

        return {
            'mse': weighted_mse,
            'mae': weighted_mae,
            'r2': weighted_r2,
            'total_samples': total_samples
        }

    # Évaluation
    test_metrics = distributed_evaluation(X_test_processed, y_test_processed, final_weights, n_workers=4)

    print("
MÉTRIQUES GLOBALES:")
    print(".6f")
    print(".6f")
    print(".3f")
    print(f"  Total échantillons testés: {test_metrics['total_samples']}")

    # 4. Analyse de scalabilité
    print("
4. ANALYSE DE SCALABILITÉ")

    scalability_workers = [1, 2, 4, 8]
    scalability_times = []

    for n_workers in scalability_workers:
        start_time = time.time()
        _ = distributed_training(X_train_processed[:5000], y_train_processed[:5000], n_workers=n_workers)
        elapsed = time.time() - start_time
        scalability_times.append(elapsed)

        print("5")

    # Calcul de l'efficacité
    base_time = scalability_times[0]
    for i, (workers, time_taken) in enumerate(zip(scalability_workers, scalability_times)):
        if i > 0:
            speedup = base_time / time_taken
            efficiency = speedup / workers
            print(".2f")

    print("
CONCLUSION:")
    print("• Pipeline ML distribué opérationnel")
    print("• Scalabilité démontrée")
    print("• Métriques de performance collectées")
    print("• Architecture prête pour déploiement à grande échelle")

distributed_ml_pipeline()
```

---

## 🎉 CONCLUSION

**Le profiling et la parallélisation transforment les performances de NumPy à l'échelle.** Des techniques appropriées peuvent multiplier les performances par 10-1000x selon les cas d'usage.

**Règle d'or :**
- **Profilez toujours** avant d'optimiser (mesurez, n'estimez pas)
- **Choisissez la parallélisation** adaptée à votre problème
- **Minimisez les transferts** dans les calculs GPU/distribués
- **Validez les résultats** après optimisation
- **Documentez vos choix** d'architecture

---

## 📋 POINTS CLÉS À RETENIR

### **Profiling :**
✅ **%timeit** : Mesures précises, répétées
✅ **cProfile** : Analyse détaillée des fonctions
✅ **memory_profiler** : Suivi de l'utilisation mémoire
✅ **line_profiler** : Optimisation ligne par ligne

### **Multiprocessing :**
✅ **Pool.map()** : Distribution automatique des tâches
✅ **cpu_count()** : Détection du nombre de cœurs
✅ **Chunks** : Division intelligente des données
✅ **Synchronisation** : Gestion des dépendances

### **GPU Computing :**
✅ **CuPy** : API NumPy-compatible pour GPU
✅ **Transferts** : Minimiser CPU↔GPU
✅ **Kernels** : Optimisations spécifiques GPU
✅ **Streams** : Exécution asynchrone

### **Calculs Distribués :**
✅ **Dask** : Scalabilité automatique
✅ **Lazy evaluation** : Optimisation des graphes
✅ **Chunks** : Traitement par blocs
✅ **Dashboard** : Monitoring en temps réel

### **Optimisations Algorithmiques :**
✅ **Mini-batch** : Traitement par lots
✅ **Incremental** : Apprentissage progressif
✅ **Approximations** : Échange précision/vitesse
✅ **Cache-friendly** : Accès mémoire optimaux

### **Bonnes Pratiques :**
✅ **Benchmarking** : Comparaisons systématiques
✅ **Scalabilité** : Test de différentes tailles
✅ **Robustesse** : Gestion d'erreurs et timeouts
✅ **Monitoring** : Métriques de performance
✅ **Reproductibilité** : Seeds et configurations fixes
