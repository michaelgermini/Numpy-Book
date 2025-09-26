# 9.1 Sauvegarde de Données : Stratégies de Persistance

## Introduction

La **sauvegarde de données** est essentielle pour préserver les résultats des calculs NumPy et permettre leur réutilisation. NumPy offre plusieurs formats de sauvegarde optimisés pour différents cas d'usage, allant du format binaire rapide au format texte lisible.

## 🎯 Les Formats de Sauvegarde NumPy

### **Format .npy : Sauvegarde Binaire Simple**

```python
import numpy as np
import os

# Données à sauvegarder
data = np.random.rand(100, 50)
large_array = np.arange(1000)

print("=== SAUVEGARDE BINAIRE .NPY ===")
print(f"Data shape: {data.shape}")
print(f"Large array shape: {large_array.shape}")

# Sauvegarde binaire
np.save('data.npy', data)
np.save('large_array.npy', large_array)

# Vérification
print(f"\nFichiers créés:")
print(f"data.npy existe: {os.path.exists('data.npy')}")
print(f"large_array.npy existe: {os.path.exists('large_array.npy')}")

# Informations sur les fichiers
print(f"Taille data.npy: {os.path.getsize('data.npy')} bytes")
print(f"Taille large_array.npy: {os.path.getsize('large_array.npy')} bytes")

# Métadonnées du fichier
file_info = os.stat('data.npy')
print(f"Date de création: {file_info.st_ctime}")
print(f"Date de modification: {file_info.st_mtime}")
```

**Avantages du format .npy :**
- ✅ **Rapidité** : sauvegarde et chargement très rapides
- ✅ **Précision** : préserve exactement les types de données
- ✅ **Taille** : format compact
- ✅ **Métadonnées** : conserve shape, dtype automatiquement

### **Format .npz : Archives Multi-tableaux**

```python
# Plusieurs tableaux dans un seul fichier
array1 = np.array([1, 2, 3, 4, 5])
array2 = np.random.rand(10, 10)
array3 = np.linspace(0, 1, 50)

print("=== ARCHIVE MULTI-TABLEAUX .NPZ ===")
print(f"Array1 shape: {array1.shape}")
print(f"Array2 shape: {array2.shape}")
print(f"Array3 shape: {array3.shape}")

# Sauvegarde dans une archive
np.savez('multiple_arrays.npz',
         arr1=array1,
         arr2=array2,
         matrice=array3)

print(f"\nArchive créée: {os.path.getsize('multiple_arrays.npz')} bytes")

# Structure de l'archive
archive = np.load('multiple_arrays.npz')
print(f"Clés dans l'archive: {list(archive.keys())}")

# Informations détaillées
for key in archive.keys():
    array = archive[key]
    print(f"{key}: shape={array.shape}, dtype={array.dtype}, size={array.nbytes} bytes")
```

**Cas d'usage du format .npz :**
- ✅ **Datasets multiples** : features, labels, métadonnées
- ✅ **États intermédiaires** : sauvegarde de calculs longs
- ✅ **Configurations** : paramètres et données associées
- ✅ **Backup complet** : tout l'état d'un programme

### **Format Compressé .npz : Optimisation Espace**

```python
# Données avec répétitions (bonnes candidates à la compression)
repeated_data = np.zeros((1000, 1000))
repeated_data[100:900, 100:900] = 1  # Carré au centre

sparse_data = np.zeros((500, 500))
sparse_data[::10, ::10] = np.random.rand(50, 50)  # Points épars

print("=== COMPRESSION AUTOMATIQUE ===")
print(f"Données répétitives shape: {repeated_data.shape}")
print(f"Données éparses shape: {sparse_data.shape}")

# Sauvegarde normale
np.savez('normal_repeated.npz', data=repeated_data)
np.savez('normal_sparse.npz', data=sparse_data)

# Sauvegarde compressée
np.savez_compressed('compressed_repeated.npz', data=repeated_data)
np.savez_compressed('compressed_sparse.npz', data=sparse_data)

# Comparaison des tailles
normal_repeated_size = os.path.getsize('normal_repeated.npz')
compressed_repeated_size = os.path.getsize('compressed_repeated.npz')
normal_sparse_size = os.path.getsize('normal_sparse.npz')
compressed_sparse_size = os.path.getsize('compressed_sparse.npz')

print(f"\nTaille données répétitives:")
print(f"  Normal: {normal_repeated_size} bytes")
print(f"  Compressé: {compressed_repeated_size} bytes")
print(f"  Ratio: {normal_repeated_size/compressed_repeated_size:.1f}x")

print(f"\nTaille données éparses:")
print(f"  Normal: {normal_sparse_size} bytes")
print(f"  Compressé: {compressed_sparse_size} bytes")
print(f"  Ratio: {normal_sparse_size/compressed_sparse_size:.1f}x")
```

## 📊 Comparaison des Formats

| Format | Extension | Avantages | Inconvénients | Usage recommandé |
|--------|-----------|-----------|---------------|------------------|
| **.npy** | .npy | Ultra rapide, compact | Un seul tableau | Données simples |
| **.npz** | .npz | Multi-tableaux, organisé | Taille | Datasets complexes |
| **.npz compressed** | .npz | Très compact | CPU pour compression | Gros volumes |
| **.txt** | .txt | Lisible, portable | Lent, volumineux | Échange, debug |

### **Benchmark de Performance**

```python
import time

# Données de test
test_data = np.random.rand(1000, 1000)

print("=== BENCHMARK SAUVEGARDE ===")

# Test .npy
start = time.time()
for _ in range(10):
    np.save('benchmark.npy', test_data)
time_npy = time.time() - start

# Test .npz
start = time.time()
for _ in range(10):
    np.savez('benchmark.npz', data=test_data)
time_npz = time.time() - start

# Test .npz compressé
start = time.time()
for _ in range(10):
    np.savez_compressed('benchmark_compressed.npz', data=test_data)
time_compressed = time.time() - start

print(".4f")
print(".4f")
print(".4f")
print(".2f")
print(".1f")
```

## 🔧 Format Texte : np.savetxt()

### **Sauvegarde en Format Lisible**

```python
# Matrices de différentes formes
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
vector = np.array([10, 20, 30, 40])

print("=== FORMAT TEXTE LISIBLE ===")
print(f"Matrice à sauvegarder:")
print(matrix)

# Sauvegarde avec format personnalisé
np.savetxt('matrix.txt', matrix, fmt='%d', delimiter=',')
np.savetxt('vector.txt', vector, fmt='%.2f', delimiter=' ')

print(f"\nFichiers texte créés")
print(f"Taille matrix.txt: {os.path.getsize('matrix.txt')} bytes")
print(f"Taille vector.txt: {os.path.getsize('vector.txt')} bytes")

# Avec en-tête et commentaires
np.savetxt('matrix_with_header.txt', matrix,
           fmt='%d',
           delimiter=',',
           header='Matrice 3x3 créée le ' + time.strftime('%Y-%m-%d'),
           comments='# ')

print(f"Fichier avec en-tête créé: {os.path.getsize('matrix_with_header.txt')} bytes")
```

### **Options Avancées de Formatage**

```python
# Données scientifiques
scientific_data = np.array([
    [1.23456789, 2.34567890, 3.45678901],
    [4.56789012, 5.67890123, 6.78901234],
    [7.89012345, 8.90123456, 9.01234567]
])

print("=== OPTIONS DE FORMATAGE AVANCÉ ===")

# Format scientifique
np.savetxt('scientific.txt', scientific_data,
           fmt='%.2e',
           delimiter='\t',
           header='Données scientifiques')

# Format avec précision fixe
np.savetxt('fixed_precision.txt', scientific_data,
           fmt='%.4f',
           delimiter=' | ',
           header='Précision fixe')

# Format mixte pour différentes colonnes
mixed_data = np.array([
    [1, 1.23456, True],
    [2, 2.34567, False],
    [3, 3.45678, True]
])

# Sauvegarde avec format par colonne
np.savetxt('mixed_format.txt', mixed_data,
           fmt=['%d', '%.2f', '%s'],  # Format par colonne
           delimiter=',',
           header='Colonne1(int), Colonne2(float), Colonne3(bool)')

print("Fichiers avec formatage avancé créés")
```

## 🎯 Applications Pratiques

### **1️⃣ Pipeline de Machine Learning**

```python
def save_ml_pipeline(model_weights, training_data, validation_results, filename_prefix):
    """Sauvegarde complète d'un pipeline ML"""

    print("=== SAUVEGARDE PIPELINE ML ===")

    # Poids du modèle
    np.savez(f'{filename_prefix}_weights.npz', **model_weights)

    # Données d'entraînement (sous-échantillonnage pour économie)
    if training_data['X'].shape[0] > 10000:
        indices = np.random.choice(training_data['X'].shape[0], 10000, replace=False)
        training_sample = {
            'X': training_data['X'][indices],
            'y': training_data['y'][indices]
        }
        np.savez(f'{filename_prefix}_training_sample.npz', **training_sample)
    else:
        np.savez(f'{filename_prefix}_training.npz', **training_data)

    # Résultats de validation
    np.savez(f'{filename_prefix}_validation.npz', **validation_results)

    # Métadonnées
    metadata = {
        'model_type': 'NeuralNetwork',
        'training_samples': training_data['X'].shape[0],
        'validation_samples': validation_results['predictions'].shape[0],
        'timestamp': time.time(),
        'version': '1.0'
    }

    # Sauvegarde des métadonnées en texte
    with open(f'{filename_prefix}_metadata.txt', 'w') as f:
        for key, value in metadata.items():
            f.write(f"{key}: {value}\n")

    print(f"Pipeline sauvegardé avec préfixe: {filename_prefix}")

# Exemple d'utilisation
model_weights = {
    'layer1_weights': np.random.rand(784, 128),
    'layer1_bias': np.random.rand(128),
    'layer2_weights': np.random.rand(128, 10),
    'layer2_bias': np.random.rand(10)
}

training_data = {
    'X': np.random.rand(50000, 784),
    'y': np.random.randint(0, 10, 50000)
}

validation_results = {
    'predictions': np.random.rand(10000, 10),
    'true_labels': np.random.randint(0, 10, 10000),
    'accuracy': 0.95,
    'loss': 0.15
}

save_ml_pipeline(model_weights, training_data, validation_results, 'ml_model_v1')
```

### **2️⃣ Sauvegarde de Simulations Scientifiques**

```python
def save_simulation_state(time_steps, positions, velocities, energies, metadata):
    """Sauvegarde l'état d'une simulation physique"""

    print("=== SAUVEGARDE SIMULATION PHYSIQUE ===")

    # Données principales
    simulation_data = {
        'time_steps': time_steps,
        'positions': positions,
        'velocities': velocities,
        'energies': energies
    }

    # Sauvegarde binaire pour performance
    np.savez_compressed('simulation_state.npz', **simulation_data)

    # Statistiques calculées
    stats = {
        'mean_position': np.mean(positions, axis=0),
        'std_position': np.std(positions, axis=0),
        'total_energy': np.sum(energies),
        'mean_energy': np.mean(energies),
        'energy_conservation': np.std(energies) / np.mean(energies)
    }

    # Sauvegarde des statistiques
    np.savez('simulation_stats.npz', **stats)

    # Métadonnées lisibles
    metadata_text = f"""Simulation Parameters:
- Time steps: {len(time_steps)}
- Number of particles: {positions.shape[1] if len(positions.shape) > 1 else 1}
- Dimensions: {positions.shape[-1] if len(positions.shape) > 1 else 1}
- Total energy: {stats['total_energy']:.6f}
- Energy conservation: {stats['energy_conservation']:.6f}
- Saved at: {time.strftime('%Y-%m-%d %H:%M:%S')}
"""

    with open('simulation_metadata.txt', 'w') as f:
        f.write(metadata_text)

    # Taille des fichiers
    state_size = os.path.getsize('simulation_state.npz')
    stats_size = os.path.getsize('simulation_stats.npz')
    meta_size = os.path.getsize('simulation_metadata.txt')

    print(f"Fichiers créés:")
    print(f"  État: {state_size} bytes (compressé)")
    print(f"  Stats: {stats_size} bytes")
    print(f"  Métadonnées: {meta_size} bytes")
    print(f"  Total: {state_size + stats_size + meta_size} bytes")

# Exemple de simulation
np.random.seed(42)
n_particles = 1000
n_steps = 500
n_dimensions = 3

# Données simulées
time_steps = np.linspace(0, 10, n_steps)
positions = np.random.rand(n_steps, n_particles, n_dimensions) * 10
velocities = np.random.randn(n_steps, n_particles, n_dimensions) * 2
energies = np.random.rand(n_steps) * 1000 + 5000  # Énergie totale

metadata = {
    'simulation_type': 'Molecular Dynamics',
    'temperature': 300,
    'timestep': 0.001
}

save_simulation_state(time_steps, positions, velocities, energies, metadata)
```

### **3️⃣ Système de Versioning de Datasets**

```python
import hashlib

def create_dataset_version(data, labels, description, base_filename):
    """Crée une nouvelle version d'un dataset avec hash"""

    print("=== VERSIONING DE DATASET ===")

    # Calcul du hash des données pour l'intégrité
    data_hash = hashlib.md5(data.tobytes()).hexdigest()
    labels_hash = hashlib.md5(labels.tobytes()).hexdigest()

    # Informations de version
    version_info = {
        'timestamp': time.time(),
        'data_shape': data.shape,
        'labels_shape': labels.shape if labels is not None else None,
        'data_hash': data_hash,
        'labels_hash': labels_hash,
        'description': description
    }

    # Nom de fichier avec timestamp
    timestamp = time.strftime('%Y%m%d_%H%M%S')
    version_filename = f"{base_filename}_v_{timestamp}"

    # Sauvegarde des données
    if labels is not None:
        np.savez_compressed(f"{version_filename}.npz",
                          data=data,
                          labels=labels,
                          **version_info)
    else:
        np.savez_compressed(f"{version_filename}.npz",
                          data=data,
                          **version_info)

    # Fichier de métadonnées lisible
    metadata_content = f"""Dataset Version: {version_filename}
Created: {time.strftime('%Y-%m-%d %H:%M:%S')}
Description: {description}

Data shape: {data.shape}
Data hash: {data_hash}

{f"Labels shape: {labels.shape}" if labels is not None else "No labels"}
{f"Labels hash: {labels_hash}" if labels is not None else ""}
"""

    with open(f"{version_filename}_metadata.txt", 'w') as f:
        f.write(metadata_content)

    # Liste des versions (mise à jour)
    try:
        with open(f"{base_filename}_versions.txt", 'r') as f:
            existing_versions = f.read().splitlines()
    except FileNotFoundError:
        existing_versions = []

    existing_versions.append(version_filename)

    with open(f"{base_filename}_versions.txt", 'w') as f:
        for version in existing_versions:
            f.write(version + '\n')

    print(f"Version créée: {version_filename}")
    print(f"Hash des données: {data_hash[:8]}...")
    print(f"Nombre total de versions: {len(existing_versions)}")

    return version_filename

# Exemple d'utilisation
np.random.seed(42)

# Dataset d'images
images = np.random.rand(1000, 28, 28, 1)  # 1000 images 28x28 grayscale
labels = np.random.randint(0, 10, 1000)    # 10 classes

# Création de versions
v1 = create_dataset_version(images, labels,
                          "Dataset MNIST-like initial",
                          "mnist_dataset")

# Modification des données
images_v2 = images + np.random.normal(0, 0.1, images.shape)
v2 = create_dataset_version(images_v2, labels,
                          "Dataset avec bruit ajouté",
                          "mnist_dataset")

print(f"\nVersions créées: {v1}, {v2}")
```

## ⚠️ Bonnes Pratiques et Pièges

### **Gestion de la Mémoire**

```python
# Problème : sauvegarde de gros tableaux
large_array = np.random.rand(10000, 10000)  # ~800MB

print("=== GESTION MÉMOIRE ===")

# Vérification de la mémoire disponible
import psutil
memory = psutil.virtual_memory()
print(f"Mémoire disponible: {memory.available / 1024**3:.1f} GB")
print(f"Array size: {large_array.nbytes / 1024**3:.1f} GB")

# Solution : sauvegarde par chunks
def save_large_array_chunked(array, filename, chunk_size=1000):
    """Sauvegarde par chunks pour économiser la mémoire"""

    n_chunks = array.shape[0] // chunk_size + 1
    chunk_files = []

    for i in range(n_chunks):
        start_idx = i * chunk_size
        end_idx = min((i + 1) * chunk_size, array.shape[0])

        chunk = array[start_idx:end_idx]
        chunk_filename = f"{filename}_chunk_{i:03d}.npy"
        np.save(chunk_filename, chunk)
        chunk_files.append(chunk_filename)

    # Sauvegarde de l'index
    index_data = {
        'original_shape': array.shape,
        'chunk_size': chunk_size,
        'n_chunks': n_chunks,
        'chunk_files': chunk_files
    }

    np.savez(f"{filename}_index.npz", **index_data)
    return chunk_files

# Test avec array plus petit pour la démo
test_array = np.random.rand(5000, 1000)
chunk_files = save_large_array_chunked(test_array, 'large_array')

print(f"Array découpé en {len(chunk_files)} chunks")
print(f"Index sauvegardé: large_array_index.npz")
```

### **Sécurité et Intégrité**

```python
import hashlib

def save_with_integrity_check(data, filename):
    """Sauvegarde avec vérification d'intégrité"""

    # Calcul du hash avant sauvegarde
    data_hash = hashlib.sha256(data.tobytes()).hexdigest()

    # Sauvegarde des données
    np.savez_compressed(filename,
                       data=data,
                       hash=data_hash,
                       timestamp=time.time())

    print(f"Données sauvegardées avec hash: {data_hash[:16]}...")

    return data_hash

def load_with_integrity_check(filename):
    """Chargement avec vérification d'intégrité"""

    archive = np.load(filename)
    data = archive['data']
    saved_hash = archive['hash'].item()

    # Vérification du hash
    current_hash = hashlib.sha256(data.tobytes()).hexdigest()

    if current_hash == saved_hash:
        print("✅ Intégrité vérifiée")
        return data
    else:
        raise ValueError("❌ Intégrité compromise!")

# Test
test_data = np.random.rand(100, 100)
filename = 'secure_data.npz'

saved_hash = save_with_integrity_check(test_data, filename)
loaded_data = load_with_integrity_check(filename)

print("Sauvegarde et chargement sécurisés réussis")
```

## 🚀 Optimisations Avancées

### **Format Custom pour Données Spécialisées**

```python
class NumpyDataset:
    """Classe pour gérer des datasets NumPy avec métadonnées"""

    def __init__(self, data, labels=None, metadata=None):
        self.data = data
        self.labels = labels
        self.metadata = metadata or {}

    def save(self, filename):
        """Sauvegarde intelligente selon le type de données"""

        # Analyse des données pour optimisation
        data_info = {
            'shape': self.data.shape,
            'dtype': str(self.data.dtype),
            'range': [float(np.min(self.data)), float(np.max(self.data))],
            'sparsity': float(np.count_nonzero(self.data) / self.data.size),
            'compression_recommended': self._should_compress()
        }

        # Choix du format
        if self._should_compress():
            save_func = np.savez_compressed
            extension = '_compressed.npz'
        elif self.labels is not None:
            save_func = np.savez
            extension = '.npz'
        else:
            save_func = np.save
            extension = '.npy'

        # Préparation des données à sauvegarder
        save_data = {'data': self.data, 'data_info': str(data_info)}
        if self.labels is not None:
            save_data['labels'] = self.labels
        if self.metadata:
            save_data['metadata'] = str(self.metadata)

        # Sauvegarde
        full_filename = filename + extension
        save_func(full_filename, **save_data)

        # Fichier d'index lisible
        index_content = f"""Dataset: {filename}
Created: {time.strftime('%Y-%m-%d %H:%M:%S')}
Format: {extension}
Shape: {self.data.shape}
Dtype: {self.data.dtype}
Size: {self.data.nbytes} bytes
Compression: {'Yes' if self._should_compress() else 'No'}
{f"Labels: {self.labels.shape}" if self.labels is not None else "No labels"}
{f"Metadata: {self.metadata}" if self.metadata else "No metadata"}
"""

        with open(filename + '_index.txt', 'w') as f:
            f.write(index_content)

        print(f"Dataset sauvegardé: {full_filename}")
        print(f"Index créé: {filename}_index.txt")

    def _should_compress(self):
        """Détermine si la compression est recommandée"""
        sparsity = np.count_nonzero(self.data) / self.data.size
        has_zeros = np.any(self.data == 0)
        is_large = self.data.nbytes > 10**6  # > 1MB

        return (sparsity < 0.5 and has_zeros) or is_large

# Exemple d'utilisation
dataset = NumpyDataset(
    data=np.random.rand(1000, 1000),
    labels=np.random.randint(0, 10, 1000),
    metadata={'source': 'simulation', 'version': '1.0'}
)

dataset.save('advanced_dataset')
```

---

## 🎯 GUIDE DE CHOIX : Quel Format Utiliser ?

### **Choisissez .npy si :**
- Un seul tableau à sauvegarder
- Performance maximale souhaitée
- Précision exacte requise
- Pas de métadonnées complexes

### **Choisissez .npz si :**
- Plusieurs tableaux liés
- Métadonnées à sauvegarder
- Organisation logique des données
- Flexibilité dans la structure

### **Choisissez .npz compressé si :**
- Données répétitives ou éparses
- Contrainte d'espace disque
- Transfert réseau prévu
- Archive à long terme

### **Choisissez .txt si :**
- Lisibilité humaine importante
- Échange avec autres outils
- Debugging et inspection
- Petite taille de données

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : Perte de précision**

```python
# Problème de précision avec dtype
original = np.array([1.23456789012345])
print("Original:", original[0])

# Sauvegarde avec précision limitée
np.save('low_precision.npy', original.astype(np.float32))
loaded = np.load('low_precision.npy')
print("Chargé float32:", loaded[0])  # Précision perdue !

# Solution : conserver le dtype original
np.save('high_precision.npy', original)
loaded_precise = np.load('high_precision.npy')
print("Chargé précis:", loaded_precise[0])  # Précision conservée
```

### **Erreur #2 : Fichiers corrompus**

```python
# Problème : interruption pendant la sauvegarde
try:
    large_data = np.random.rand(10000, 10000)
    # Simulation d'interruption
    raise KeyboardInterrupt("Sauvegarde interrompue")
    np.save('large_file.npy', large_data)
except KeyboardInterrupt:
    print("Sauvegarde interrompue - fichier peut être corrompu")

# Solution : sauvegarde temporaire puis renommage
import tempfile
import os

def safe_save(data, filename):
    """Sauvegarde sécurisée"""
    # Sauvegarde temporaire
    temp_fd, temp_path = tempfile.mkstemp(suffix='.npy')
    try:
        np.save(temp_path, data)
        # Renommage atomique
        os.rename(temp_path, filename)
        print("Sauvegarde sécurisée réussie")
    except Exception as e:
        os.close(temp_fd)
        os.unlink(temp_path)
        raise e

safe_save(np.random.rand(100, 100), 'safe_file.npy')
```

### **Erreur #3 : Encodage texte incorrect**

```python
# Problème avec caractères spéciaux
data_with_unicode = np.array(['café', 'naïve', 'piñata'])
np.savetxt('unicode.txt', data_with_unicode, fmt='%s')

# Solution : spécifier l'encodage
with open('unicode_utf8.txt', 'w', encoding='utf-8') as f:
    for item in data_with_unicode:
        f.write(item + '\n')

print("Sauvegarde Unicode réussie")
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Système de Cache Intelligent**

```python
import pickle
import os

class NumpyCache:
    """Système de cache pour calculs NumPy"""

    def __init__(self, cache_dir='numpy_cache'):
        self.cache_dir = cache_dir
        os.makedirs(cache_dir, exist_ok=True)

    def _get_cache_key(self, func_name, args_hash):
        """Génère une clé de cache unique"""
        return f"{func_name}_{args_hash}.pkl"

    def _compute_args_hash(self, *args, **kwargs):
        """Calcule un hash des arguments"""
        args_str = pickle.dumps((args, kwargs))
        return hashlib.md5(args_str).hexdigest()[:16]

    def cached_compute(self, func_name, compute_func, *args, **kwargs):
        """Calcule ou récupère depuis le cache"""

        args_hash = self._compute_args_hash(*args, **kwargs)
        cache_key = self._get_cache_key(func_name, args_hash)
        cache_path = os.path.join(self.cache_dir, cache_key)

        # Vérifier si résultat en cache
        if os.path.exists(cache_path):
            with open(cache_path, 'rb') as f:
                result = pickle.load(f)
            print(f"✅ Résultat chargé depuis cache: {cache_path}")
            return result

        # Calculer le résultat
        print(f"🔄 Calcul en cours: {func_name}")
        result = compute_func(*args, **kwargs)

        # Sauvegarder en cache
        with open(cache_path, 'wb') as f:
            pickle.dump(result, f)

        print(f"💾 Résultat sauvegardé en cache: {cache_path}")
        return result

    def clear_cache(self):
        """Vide le cache"""
        for filename in os.listdir(self.cache_dir):
            filepath = os.path.join(self.cache_dir, filename)
            os.unlink(filepath)
        print("Cache vidé")

# Fonctions de test
def expensive_computation(matrix_size, n_iterations):
    """Simulation d'un calcul coûteux"""
    result = np.random.rand(matrix_size, matrix_size)
    for _ in range(n_iterations):
        result = np.dot(result, result.T)
    return result

# Test du système de cache
cache = NumpyCache()

# Premier appel (calcul)
print("=== PREMIER APPEL ===")
result1 = cache.cached_compute(
    'matrix_power',
    expensive_computation,
    matrix_size=50,
    n_iterations=10
)

# Deuxième appel (cache)
print("\n=== DEUXIÈME APPEL ===")
result2 = cache.cached_compute(
    'matrix_power',
    expensive_computation,
    matrix_size=50,
    n_iterations=10
)

print(f"Résultats identiques: {np.allclose(result1, result2)}")
```

### **Exercice 2 : Pipeline de Traitement de Données**

```python
class DataProcessingPipeline:
    """Pipeline de traitement avec sauvegarde intermédiaire"""

    def __init__(self, pipeline_name):
        self.pipeline_name = pipeline_name
        self.steps = []
        os.makedirs(f'pipeline_{pipeline_name}', exist_ok=True)

    def add_step(self, step_name, processing_func):
        """Ajoute une étape au pipeline"""
        self.steps.append({
            'name': step_name,
            'function': processing_func,
            'input_hash': None,
            'output_hash': None
        })

    def run_pipeline(self, initial_data):
        """Exécute le pipeline complet"""

        current_data = initial_data
        pipeline_log = []

        for i, step in enumerate(self.steps):
            step_name = step['name']
            print(f"\n=== ÉTAPE {i+1}: {step_name} ===")

            # Calcul du hash d'entrée
            input_hash = hashlib.md5(current_data.tobytes()).hexdigest()
            step['input_hash'] = input_hash

            # Vérifier si étape déjà calculée
            step_file = f'pipeline_{self.pipeline_name}/step_{i}_{step_name}.npz'

            if os.path.exists(step_file):
                archive = np.load(step_file)
                saved_input_hash = archive['input_hash'].item()
                saved_output_hash = archive['output_hash'].item()

                if saved_input_hash == input_hash:
                    # Charger le résultat sauvegardé
                    current_data = archive['output_data']
                    step['output_hash'] = saved_output_hash
                    print(f"✅ Étape chargée depuis cache")
                    continue

            # Exécuter l'étape
            start_time = time.time()
            current_data = step['function'](current_data)
            processing_time = time.time() - start_time

            # Calcul du hash de sortie
            output_hash = hashlib.md5(current_data.tobytes()).hexdigest()
            step['output_hash'] = output_hash

            # Sauvegarde de l'étape
            np.savez_compressed(step_file,
                              input_hash=input_hash,
                              output_hash=output_hash,
                              output_data=current_data,
                              processing_time=processing_time,
                              step_name=step_name)

            print(".4f")
            print(f"📁 Étape sauvegardée: {step_file}")

            pipeline_log.append({
                'step': step_name,
                'input_shape': initial_data.shape if i == 0 else None,
                'output_shape': current_data.shape,
                'processing_time': processing_time,
                'saved_at': time.time()
            })

        # Sauvegarde du log du pipeline
        np.savez(f'pipeline_{self.pipeline_name}/pipeline_log.npz',
                log=pipeline_log,
                total_steps=len(self.steps),
                final_shape=current_data.shape)

        return current_data

# Définition des étapes de traitement
def normalize_data(data):
    """Normalisation Z-score"""
    return (data - np.mean(data, axis=0)) / np.std(data, axis=0)

def remove_outliers(data, threshold=3):
    """Suppression des outliers"""
    z_scores = np.abs((data - np.mean(data, axis=0)) / np.std(data, axis=0))
    mask = np.all(z_scores < threshold, axis=1)
    return data[mask]

def apply_pca(data, n_components=10):
    """Réduction de dimension PCA"""
    # Centrage
    data_centered = data - np.mean(data, axis=0)

    # Matrice de covariance
    cov_matrix = np.cov(data_centered.T)

    # Valeurs propres
    eigenvalues, eigenvectors = np.linalg.eig(cov_matrix)

    # Tri et sélection
    sorted_idx = np.argsort(eigenvalues)[::-1]
    eigenvectors = eigenvectors[:, sorted_idx[:n_components]]

    # Projection
    return np.dot(data_centered, eigenvectors)

# Test du pipeline
pipeline = DataProcessingPipeline('ml_preprocessing')

# Ajout des étapes
pipeline.add_step('normalization', normalize_data)
pipeline.add_step('outlier_removal', remove_outliers)
pipeline.add_step('pca_reduction', lambda x: apply_pca(x, n_components=5))

# Données de test
np.random.seed(42)
raw_data = np.random.randn(1000, 20) + np.random.randn(20) * 3  # Avec outliers

print("=== TEST PIPELINE DE TRAITEMENT ===")
print(f"Données brutes shape: {raw_data.shape}")

# Exécution du pipeline
processed_data = pipeline.run_pipeline(raw_data)

print(f"\nDonnées finales shape: {processed_data.shape}")
print("Pipeline exécuté avec succès !")
```

---

## 🎉 CONCLUSION

**La sauvegarde de données NumPy est un art** qui nécessite de comprendre les formats disponibles et leurs cas d'usage. Le choix du bon format peut faire la différence entre un stockage efficace et des problèmes de performance.

**Règle d'or :**
- **.npy** pour la performance pure
- **.npz** pour l'organisation
- **compressé** pour l'espace
- **texte** pour la lisibilité

---

## 📋 POINTS CLÉS À RETENIR

### **Formats de base :**
✅ **.npy** : Ultra rapide, un tableau, préserve tout
✅ **.npz** : Multi-tableaux, organisé, flexible
✅ **.npz compressé** : Économique, automatique, transparent
✅ **.txt** : Lisible, portable, avec formatage

### **Choix du format :**
✅ **Performance** : .npy pour calculs intensifs
✅ **Organisation** : .npz pour datasets complexes
✅ **Espace** : compressé pour gros volumes
✅ **Lisibilité** : texte pour debug/échange

### **Bonnes pratiques :**
✅ **Vérifier l'espace disque** avant sauvegarde
✅ **Utiliser compression** pour données répétitives
✅ **Sauvegarder métadonnées** séparément
✅ **Implémenter vérification d'intégrité**
✅ **Gérer versions** pour évolutivité

### **Optimisations :**
✅ **Sauvegarde par chunks** pour gros fichiers
✅ **Format mixte** (binaire + texte) pour métadonnées
✅ **Cache intelligent** pour calculs répétitifs
✅ **Pipeline de traitement** avec états intermédiaires
