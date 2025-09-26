# 9.2 Chargement de Données : Récupération et Validation

## Introduction

Le **chargement de données** est l'opération inverse de la sauvegarde. NumPy offre des fonctions puissantes pour charger des données depuis différents formats, avec des options avancées de validation et de gestion d'erreurs.

## 🎯 Chargement Binaire : np.load()

### **Chargement Simple .npy**

```python
import numpy as np
import os

# Supposons que nous avons sauvegardé des données précédemment
# np.save('data.npy', np.random.rand(100, 50))

print("=== CHARGEMENT BINAIRE .NPY ===")

# Chargement simple
try:
    loaded_data = np.load('data.npy')
    print(f"✅ Données chargées avec succès")
    print(f"Shape: {loaded_data.shape}")
    print(f"Dtype: {loaded_data.dtype}")
    print(f"Premier élément: {loaded_data[0, 0]}")
except FileNotFoundError:
    print("❌ Fichier data.npy non trouvé")
    # Création de données de test
    test_data = np.random.rand(100, 50)
    np.save('data.npy', test_data)
    loaded_data = np.load('data.npy')
    print("Données de test créées et chargées")

# Vérification de l'intégrité
original_data = np.random.rand(100, 50)
np.save('verification.npy', original_data)
loaded_verification = np.load('verification.npy')

print(f"\nIntégrité des données:")
print(f"Shapes identiques: {loaded_verification.shape == original_data.shape}")
print(f"Types identiques: {loaded_verification.dtype == original_data.dtype}")
print(f"Valeurs identiques: {np.array_equal(loaded_verification, original_data)}")
```

### **Chargement d'Archives .npz**

```python
# Chargement d'une archive multi-tableaux
print("=== CHARGEMENT ARCHIVE .NPZ ===")

# Création d'une archive de test
array1 = np.array([1, 2, 3, 4, 5])
array2 = np.random.rand(10, 10)
array3 = np.linspace(0, 1, 50)

np.savez('test_archive.npz',
         arr1=array1,
         arr2=array2,
         matrice=array3)

# Chargement de l'archive
archive = np.load('test_archive.npz')
print(f"Clés disponibles: {list(archive.keys())}")

# Accès aux tableaux individuels
arr1_loaded = archive['arr1']
arr2_loaded = archive['arr2']
matrice_loaded = archive['matrice']

print(f"\nTableau arr1: shape={arr1_loaded.shape}, valeurs={arr1_loaded}")
print(f"Tableau arr2: shape={arr2_loaded.shape}, dtype={arr2_loaded.dtype}")
print(f"Matrice: shape={matrice_loaded.shape}, min={matrice_loaded.min():.3f}, max={matrice_loaded.max():.3f}")

# Fermeture de l'archive (libère la mémoire)
archive.close()
print("Archive fermée")
```

### **Chargement avec Contexte Manager**

```python
# Utilisation sécurisée avec contexte manager
print("=== CHARGEMENT SÉCURISÉ ===")

def load_archive_safely(filename):
    """Charge une archive .npz de manière sécurisée"""
    try:
        with np.load(filename) as archive:
            print(f"Archive ouverte: {filename}")

            # Lister le contenu
            keys = list(archive.keys())
            print(f"Contenu: {keys}")

            # Charger tous les tableaux
            data = {key: archive[key] for key in keys}

            print("Données chargées avec succès"
            return data

    except FileNotFoundError:
        print(f"❌ Fichier {filename} non trouvé")
        return None
    except Exception as e:
        print(f"❌ Erreur lors du chargement: {e}")
        return None

# Test
data_loaded = load_archive_safely('test_archive.npz')
if data_loaded:
    print(f"Nombre de tableaux chargés: {len(data_loaded)}")
    for key, array in data_loaded.items():
        print(f"  {key}: {array.shape}")
```

## 📊 Chargement Texte : np.loadtxt() et np.genfromtxt()

### **Chargement Simple avec np.loadtxt()**

```python
# Création d'un fichier texte de test
matrix_data = """1 2 3 4
5 6 7 8
9 10 11 12"""

with open('matrix_simple.txt', 'w') as f:
    f.write(matrix_data)

print("=== CHARGEMENT TEXTE SIMPLE ===")

# Chargement simple
matrix_loaded = np.loadtxt('matrix_simple.txt')
print(f"Matrice chargée:")
print(matrix_loaded)
print(f"Shape: {matrix_loaded.shape}, dtype: {matrix_loaded.dtype}")

# Avec dtype spécifique
matrix_int = np.loadtxt('matrix_simple.txt', dtype=int)
print(f"\nMatrice entière: {matrix_int.dtype}")

# Avec dtype float explicite
matrix_float = np.loadtxt('matrix_simple.txt', dtype=float)
print(f"Matrice flottante: {matrix_float.dtype}")
```

### **Options Avancées de np.loadtxt()**

```python
# Fichier avec commentaires et en-tête
advanced_data = """# Ceci est un fichier de données
# Créé le: 2024-01-01
# Colonnes: x, y, z

1.0 2.0 3.0
4.0 5.0 6.0
7.0 8.0 9.0
10.0 11.0 12.0"""

with open('advanced_data.txt', 'w') as f:
    f.write(advanced_data)

print("=== OPTIONS AVANCÉES LOADTXT ===")

# Chargement avec skiprows pour ignorer les commentaires
data_skipped = np.loadtxt('advanced_data.txt', skiprows=3)
print("Données avec skiprows=3:")
print(data_skipped)

# Chargement avec usecols pour sélectionner des colonnes
data_cols = np.loadtxt('advanced_data.txt', skiprows=3, usecols=(0, 2))
print("
Colonnes 0 et 2 seulement:")
print(data_cols)

# Avec unpack pour séparer les colonnes
x, y, z = np.loadtxt('advanced_data.txt', skiprows=3, unpack=True)
print(f"\nColonnes séparées:")
print(f"X: {x}")
print(f"Y: {y}")
print(f"Z: {z}")
```

### **np.genfromtxt() : Le Chargeur Universel**

```python
# Fichier CSV complexe avec valeurs manquantes
csv_complex = """# Données expérimentales avec valeurs manquantes
nom,age,taille,poids
Alice,25,165.5,60.2
Bob,,170.0,75.5
Charlie,30,175.2,
Diana,28,160.8,55.0
Eve,32,,62.3"""

with open('complex_data.csv', 'w') as f:
    f.write(csv_complex)

print("=== GENTXT LE CHARGEUR UNIVERSEL ===")

# Chargement avec gestion automatique des types
data_gen = np.genfromtxt('complex_data.csv',
                        delimiter=',',
                        skip_header=1,
                        dtype=None,
                        encoding=None)

print("Données chargées avec genfromtxt:")
print(data_gen)
print(f"Shape: {data_gen.shape}")
print(f"Dtypes: {[data_gen.dtype[i] for i in range(len(data_gen.dtype))]}")

# Avec noms de colonnes
data_named = np.genfromtxt('complex_data.csv',
                          delimiter=',',
                          skip_header=1,
                          dtype=None,
                          names=['nom', 'age', 'taille', 'poids'],
                          encoding=None)

print("
Données avec noms de colonnes:")
print(data_named)
print(f"Noms des colonnes: {data_named.dtype.names}")

# Accès par nom de colonne
print(f"\nNoms: {data_named['nom']}")
print(f"Âges moyens: {np.nanmean(data_named['age'])}")
```

### **Gestion des Valeurs Manquantes**

```python
# Fichier avec diverses représentations de valeurs manquantes
missing_data = """x,y,z
1.0,2.0,3.0
4.0,,6.0
7.0,8.0,
,10.0,11.0
12.0,13.0,NaN
inf,-inf,14.0"""

with open('missing_values.txt', 'w') as f:
    f.write(missing_data)

print("=== GESTION DES VALEURS MANQUANTES ===")

# Chargement avec filling_values
data_filled = np.genfromtxt('missing_values.txt',
                           delimiter=',',
                           skip_header=1,
                           filling_values=-999)

print("Données avec filling_values=-999:")
print(data_filled)

# Avec gestion des NaN et inf
data_nan = np.genfromtxt('missing_values.txt',
                        delimiter=',',
                        skip_header=1,
                        missing_values=['', 'NaN', 'inf', '-inf'],
                        filling_values=np.nan)

print("
Données avec NaN:")
print(data_nan)

# Statistiques avec gestion des NaN
print(f"\nStatistiques (ignorant NaN):")
print(f"Moyenne X: {np.nanmean(data_nan[:, 0]):.2f}")
print(f"Moyenne Y: {np.nanmean(data_nan[:, 1]):.2f}")
print(f"Moyenne Z: {np.nanmean(data_nan[:, 2]):.2f}")

# Comptage des valeurs manquantes
nan_count = np.sum(np.isnan(data_nan))
print(f"Nombre de valeurs NaN: {nan_count}")
```

## 🎯 Applications Pratiques

### **1️⃣ Chargement de Datasets ML**

```python
def load_ml_dataset(filename):
    """Charge un dataset ML avec validation"""

    print(f"=== CHARGEMENT DATASET ML: {filename} ===")

    try:
        # Chargement des données
        data = np.load(filename)
        print(f"✅ Dataset chargé: {data.shape}")

        # Validation de base
        if data.size == 0:
            raise ValueError("Dataset vide")

        # Analyse des caractéristiques
        print(f"Type de données: {data.dtype}")
        print(f"Shape: {data.shape}")
        print(f"Valeurs manquantes: {np.sum(np.isnan(data))}")

        # Statistiques descriptives
        if data.dtype.kind in 'fc':  # Float ou complex
            print(f"Valeurs: min={np.nanmin(data):.3f}, max={np.nanmax(data):.3f}")
            print(f"Moyenne: {np.nanmean(data):.3f}, Écart-type: {np.nanstd(data):.3f}")

        return data

    except FileNotFoundError:
        print(f"❌ Fichier {filename} non trouvé")
        return None
    except Exception as e:
        print(f"❌ Erreur lors du chargement: {e}")
        return None

# Test avec données simulées
np.random.seed(42)
ml_data = np.random.rand(1000, 20)
np.save('ml_dataset.npy', ml_data)

loaded_ml = load_ml_dataset('ml_dataset.npy')
```

### **2️⃣ Chargement Progressif de Gros Fichiers**

```python
def load_large_file_chunked(filename, chunk_size=1000):
    """Charge un gros fichier par chunks"""

    print(f"=== CHARGEMENT PROGRESSIF: {filename} ===")

    chunks = []

    try:
        with open(filename, 'rb') as f:
            # Lecture de l'en-tête pour connaître la structure
            version = np.lib.format.read_magic(f)
            shape, fortran_order, dtype = np.lib.format.read_array_header_1_0(f)

            print(f"Structure détectée: shape={shape}, dtype={dtype}")
            print(f"Ordre Fortran: {fortran_order}")

            # Calcul des paramètres de chunking
            total_elements = np.prod(shape)
            elements_per_chunk = chunk_size * (shape[1] if len(shape) > 1 else 1)

            print(f"Éléments totaux: {total_elements}")
            print(f"Éléments par chunk: {elements_per_chunk}")

            # Chargement par chunks
            bytes_per_element = dtype.itemsize
            chunk_bytes = elements_per_chunk * bytes_per_element

            remaining = total_elements
            chunk_idx = 0

            while remaining > 0:
                # Lire un chunk
                to_read = min(chunk_bytes, remaining * bytes_per_element)
                chunk_data = f.read(to_read)

                if not chunk_data:
                    break

                # Convertir en array
                chunk_array = np.frombuffer(chunk_data, dtype=dtype)

                if len(shape) > 1:
                    # Reshaper selon la structure
                    chunk_rows = len(chunk_array) // shape[1]
                    chunk_array = chunk_array[:chunk_rows * shape[1]].reshape(chunk_rows, shape[1])

                chunks.append(chunk_array)
                remaining -= len(chunk_array)
                chunk_idx += 1

                print(f"Chunk {chunk_idx}: {chunk_array.shape}, éléments restants: {remaining}")

            print(f"✅ Chargement terminé: {len(chunks)} chunks")

            return chunks, shape, dtype

    except Exception as e:
        print(f"❌ Erreur lors du chargement: {e}")
        return None, None, None

# Test avec un fichier volumineux
large_data = np.random.rand(5000, 1000)
np.save('large_test.npy', large_data)

chunks, original_shape, original_dtype = load_large_file_chunked('large_test.npy', chunk_size=1000)

if chunks:
    print(f"\nVérification:")
    print(f"Shape original: {original_shape}")
    print(f"Shape reconstituée: {sum(len(c) for c in chunks)} x {chunks[0].shape[1]}")
```

### **3️⃣ Système de Cache Intelligent**

```python
import hashlib
import pickle
import time

class NumpyDataCache:
    """Système de cache pour données NumPy"""

    def __init__(self, cache_dir='numpy_cache'):
        self.cache_dir = cache_dir
        os.makedirs(cache_dir, exist_ok=True)

    def _compute_data_hash(self, data):
        """Calcule le hash des données"""
        return hashlib.md5(data.tobytes()).hexdigest()

    def save_to_cache(self, data, key, metadata=None):
        """Sauvegarde des données en cache"""

        data_hash = self._compute_data_hash(data)
        cache_file = os.path.join(self.cache_dir, f"{key}_{data_hash[:8]}.npz")

        # Sauvegarde avec métadonnées
        save_dict = {'data': data, 'hash': data_hash, 'timestamp': time.time()}
        if metadata:
            save_dict['metadata'] = metadata

        np.savez_compressed(cache_file, **save_dict)

        print(f"💾 Données cachées: {cache_file}")
        return cache_file

    def load_from_cache(self, key, expected_hash=None):
        """Charge des données depuis le cache"""

        # Chercher le fichier de cache correspondant
        cache_files = [f for f in os.listdir(self.cache_dir)
                      if f.startswith(f"{key}_") and f.endswith('.npz')]

        if not cache_files:
            print(f"❌ Pas de cache trouvé pour: {key}")
            return None

        # Prendre le plus récent
        cache_files.sort(key=lambda x: os.path.getmtime(os.path.join(self.cache_dir, x)))
        cache_file = os.path.join(self.cache_dir, cache_files[-1])

        try:
            archive = np.load(cache_file)
            data = archive['data']
            saved_hash = archive['hash'].item()

            # Vérification d'intégrité
            current_hash = self._compute_data_hash(data)

            if current_hash == saved_hash:
                if expected_hash and expected_hash != saved_hash:
                    print("⚠️  Hash différent de celui attendu")
                    return None

                print(f"✅ Données chargées depuis cache: {cache_file}")
                print(f"  Hash vérifié: {saved_hash[:8]}...")
                print(f"  Shape: {data.shape}, dtype: {data.dtype}")

                if 'timestamp' in archive:
                    timestamp = archive['timestamp'].item()
                    age_hours = (time.time() - timestamp) / 3600
                    print(".1f")

                return data
            else:
                print("❌ Intégrité du cache compromise")
                return None

        except Exception as e:
            print(f"❌ Erreur lors du chargement du cache: {e}")
            return None

# Test du système de cache
cache = NumpyDataCache()

# Données de test
test_data = np.random.rand(1000, 100)

# Sauvegarde en cache
cache_key = 'test_dataset'
cache.save_to_cache(test_data, cache_key, metadata={'source': 'simulation'})

# Chargement depuis le cache
loaded_data = cache.load_from_cache(cache_key)

if loaded_data is not None:
    print(f"Données identiques: {np.array_equal(test_data, loaded_data)}")
```

## ⚠️ Gestion d'Erreurs et Validation

### **Validation de l'Intégrité des Données**

```python
def load_with_validation(filename, expected_shape=None, expected_dtype=None):
    """Chargement avec validation stricte"""

    print(f"=== VALIDATION CHARGEMENT: {filename} ===")

    try:
        data = np.load(filename)

        # Validation de la shape
        if expected_shape and data.shape != expected_shape:
            print(f"⚠️  Shape inattendue: {data.shape} != {expected_shape}")
            return None

        # Validation du dtype
        if expected_dtype and data.dtype != expected_dtype:
            print(f"⚠️  Dtype inattendu: {data.dtype} != {expected_dtype}")
            return None

        # Validation des valeurs
        if np.any(np.isnan(data)):
            nan_count = np.sum(np.isnan(data))
            print(f"⚠️  {nan_count} valeurs NaN détectées")

        if np.any(np.isinf(data)):
            inf_count = np.sum(np.isinf(data))
            print(f"⚠️  {inf_count} valeurs infinies détectées")

        # Validation du range
        if data.dtype.kind in 'fc':  # Float ou complex
            data_min, data_max = np.nanmin(data), np.nanmax(data)
            if data_min < -1e10 or data_max > 1e10:
                print(f"⚠️  Valeurs extrêmes détectées: [{data_min}, {data_max}]")

        print("✅ Données validées et chargées")
        return data

    except FileNotFoundError:
        print(f"❌ Fichier {filename} non trouvé")
        return None
    except Exception as e:
        print(f"❌ Erreur lors du chargement: {e}")
        return None

# Test de validation
test_data = np.random.rand(100, 50)
np.save('validation_test.npy', test_data)

# Chargement avec validation
loaded_validated = load_with_validation('validation_test.npy',
                                       expected_shape=(100, 50),
                                       expected_dtype=float)
```

### **Récupération d'Erreurs de Chargement**

```python
def robust_load(filename, fallback_value=None):
    """Chargement robuste avec stratégies de récupération"""

    strategies = [
        ('load_direct', lambda: np.load(filename)),
        ('load_allow_pickle', lambda: np.load(filename, allow_pickle=True)),
        ('load_mmap', lambda: np.load(filename, mmap_mode='r')),
    ]

    for strategy_name, load_func in strategies:
        try:
            print(f"Tentative avec stratégie: {strategy_name}")
            data = load_func()

            print(f"✅ Chargement réussi avec {strategy_name}")
            print(f"Shape: {data.shape}, dtype: {data.dtype}")

            return data

        except Exception as e:
            print(f"❌ Échec {strategy_name}: {e}")
            continue

    print("❌ Toutes les stratégies ont échoué")
    return fallback_value

# Test de récupération
np.save('robust_test.npy', np.random.rand(100, 100))
loaded_robust = robust_load('robust_test.npy')
```

## 🚀 Optimisations Avancées

### **Chargement Mémoire-Efficient**

```python
def memory_efficient_load(filename, target_dtype=None):
    """Chargement optimisé pour la mémoire"""

    print(f"=== CHARGEMENT MÉMOIRE-EFFICIENT: {filename} ===")

    # Obtenir les informations sans charger
    with open(filename, 'rb') as f:
        version = np.lib.format.read_magic(f)
        shape, fortran_order, dtype = np.lib.format.read_array_header_1_0(f)

    print(f"Métadonnées: shape={shape}, dtype={dtype}, fortran_order={fortran_order}")

    # Calcul de la taille mémoire
    original_size = np.prod(shape) * dtype.itemsize
    print(".1f")

    # Optimisation du dtype si demandé
    if target_dtype:
        target_size = np.prod(shape) * np.dtype(target_dtype).itemsize
        print(".1f")
        print(".1f")

    # Chargement avec mmap pour gros fichiers
    if original_size > 100 * 1024 * 1024:  # > 100MB
        print("Utilisation de mmap pour gros fichier")
        data = np.load(filename, mmap_mode='r')

        # Conversion si nécessaire
        if target_dtype and data.dtype != target_dtype:
            print(f"Conversion vers {target_dtype}")
            data = data.astype(target_dtype)

        return data
    else:
        # Chargement normal
        data = np.load(filename)

        if target_dtype and data.dtype != target_dtype:
            data = data.astype(target_dtype)

        return data

# Test
large_data = np.random.rand(1000, 1000).astype(np.float32)
np.save('memory_test.npy', large_data)

loaded_efficient = memory_efficient_load('memory_test.npy', target_dtype=np.float16)
print(f"Chargement efficient réussi: {loaded_efficient.shape}, {loaded_efficient.dtype}")
```

### **Chargement Parallèle**

```python
import concurrent.futures

def parallel_load(file_list):
    """Charge plusieurs fichiers en parallèle"""

    def load_single_file(filename):
        try:
            data = np.load(filename)
            return filename, data, None  # (nom, données, erreur)
        except Exception as e:
            return filename, None, str(e)

    print(f"Chargement parallèle de {len(file_list)} fichiers")

    with concurrent.futures.ThreadPoolExecutor() as executor:
        results = list(executor.map(load_single_file, file_list))

    successful_loads = []
    failed_loads = []

    for filename, data, error in results:
        if error:
            failed_loads.append((filename, error))
        else:
            successful_loads.append((filename, data))

    print(f"✅ {len(successful_loads)} fichiers chargés avec succès")
    if failed_loads:
        print(f"❌ {len(failed_loads)} fichiers en échec")

    return successful_loads, failed_loads

# Test avec plusieurs fichiers
file_names = []
for i in range(5):
    data = np.random.rand(100, 100)
    filename = f'parallel_test_{i}.npy'
    np.save(filename, data)
    file_names.append(filename)

successful, failed = parallel_load(file_names)

print(f"Fichiers chargés: {len(successful)}")
print(f"Fichiers échoués: {len(failed)}")
```

---

## 🎯 GUIDE DE CHOIX : Quelle Fonction Utiliser ?

### **Choisissez np.load() si :**
- Fichier .npy ou .npz simple
- Performance maximale souhaitée
- Données binaires NumPy natives
- Pas de valeurs manquantes complexes

### **Choisissez np.loadtxt() si :**
- Fichier texte simple et propre
- Format délimité standard
- Toutes les données présentes
- Petit volume de données

### **Choisissez np.genfromtxt() si :**
- Fichier complexe avec valeurs manquantes
- Types de données mixtes
- En-têtes et métadonnées
- Gestion d'erreurs robuste

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : Encodage Incorrect**

```python
# Problème avec l'encodage
data_with_unicode = np.array(['café', 'naïve'])

# Sauvegarde
np.save('unicode.npy', data_with_unicode)

# Chargement avec mauvais encodage
try:
    loaded_bad = np.load('unicode.npy', encoding='ascii')
except UnicodeDecodeError as e:
    print("Erreur d'encodage:", e)

# Solution : laisser NumPy gérer l'encodage
loaded_good = np.load('unicode.npy')
print("Chargement réussi:", loaded_good)
```

### **Erreur #2 : Fichiers .npz non Fermés**

```python
# Problème de mémoire
archives = []
for i in range(100):
    archive = np.load('large_archive.npz')  # Pas fermé !
    archives.append(archive)

print("Archives ouvertes:", len(archives))
# Mémoire gaspillée !

# Solution : utiliser le contexte manager
with np.load('large_archive.npz') as archive:
    data = archive['data']
print("Archive correctement fermée")
```

### **Erreur #3 : Types de Données Perdus**

```python
# Problème de précision perdue
original = np.array([1.23456789012345])
print("Original précision:", original[0])

# Sauvegarde puis chargement
np.save('precision_test.npy', original)
loaded = np.load('precision_test.npy')
print("Après sauvegarde/chargement:", loaded[0])

# La précision peut être perdue selon le dtype
print("Dtypes - Original:", original.dtype, "Chargé:", loaded.dtype)
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Chargeur de Dataset Intelligent**

```python
import os
import glob

class DatasetLoader:
    """Chargeur intelligent de datasets"""

    def __init__(self, data_dir='datasets'):
        self.data_dir = data_dir
        self.supported_formats = ['.npy', '.npz', '.txt', '.csv']

    def discover_datasets(self):
        """Découvre tous les datasets disponibles"""

        datasets = {}
        for ext in self.supported_formats:
            pattern = os.path.join(self.data_dir, f'*{ext}')
            files = glob.glob(pattern)
            datasets[ext] = files

        print("=== DECOUVERTE DE DATASETS ===")
        for ext, files in datasets.items():
            print(f"{ext}: {len(files)} fichiers")
            for f in files[:3]:  # Montrer les 3 premiers
                print(f"  - {os.path.basename(f)}")

        return datasets

    def load_dataset(self, filename, **options):
        """Charge un dataset avec détection automatique du format"""

        if not os.path.exists(filename):
            raise FileNotFoundError(f"Fichier {filename} non trouvé")

        ext = os.path.splitext(filename)[1].lower()

        print(f"Chargement de {filename} (format {ext})")

        try:
            if ext == '.npy':
                data = np.load(filename)
                print(f"✅ .npy chargé: {data.shape}")

            elif ext == '.npz':
                archive = np.load(filename)
                if len(archive) == 1:
                    # Archive simple
                    data = archive[list(archive.keys())[0]]
                else:
                    # Archive multiple
                    data = dict(archive)
                print(f"✅ .npz chargé: {len(archive)} tableaux")

            elif ext in ['.txt', '.csv']:
                delimiter = options.get('delimiter', ',')
                skiprows = options.get('skiprows', 0)
                usecols = options.get('usecols', None)

                data = np.loadtxt(filename,
                                delimiter=delimiter,
                                skiprows=skiprows,
                                usecols=usecols)
                print(f"✅ {ext} chargé: {data.shape}")

            else:
                raise ValueError(f"Format {ext} non supporté")

            # Validation
            self._validate_data(data)

            return data

        except Exception as e:
            print(f"❌ Erreur lors du chargement: {e}")
            return None

    def _validate_data(self, data):
        """Validation basique des données"""

        if isinstance(data, dict):
            # Archive .npz
            for key, array in data.items():
                if array.size == 0:
                    print(f"⚠️  Tableau {key} vide")
                if np.any(np.isnan(array)):
                    nan_count = np.sum(np.isnan(array))
                    print(f"⚠️  {nan_count} NaN dans {key}")
        else:
            # Array simple
            if data.size == 0:
                print("⚠️  Données vides")
            if np.any(np.isnan(data)):
                nan_count = np.sum(np.isnan(data))
                print(f"⚠️  {nan_count} valeurs NaN")

# Test du chargeur
loader = DatasetLoader()

# Création de datasets de test
os.makedirs('datasets', exist_ok=True)

# Dataset .npy
np.save('datasets/test.npy', np.random.rand(100, 50))

# Dataset .npz
np.savez('datasets/test.npz', data=np.random.rand(100, 50), labels=np.random.randint(0, 3, 100))

# Dataset .txt
np.savetxt('datasets/test.txt', np.random.rand(10, 5), delimiter=',')

# Découverte
datasets = loader.discover_datasets()

# Chargement
for ext, files in datasets.items():
    if files:
        loaded = loader.load_dataset(files[0])
        if loaded is not None:
            print(f"Chargement réussi pour {os.path.basename(files[0])}")
```

### **Exercice 2 : Système de Versioning et Rollback**

```python
class DatasetVersionManager:
    """Gestionnaire de versions de datasets"""

    def __init__(self, dataset_name, base_dir='versions'):
        self.dataset_name = dataset_name
        self.base_dir = base_dir
        self.version_dir = os.path.join(base_dir, dataset_name)
        os.makedirs(self.version_dir, exist_ok=True)

    def save_version(self, data, version_name, description=""):
        """Sauvegarde une nouvelle version"""

        # Métadonnées
        metadata = {
            'version_name': version_name,
            'description': description,
            'timestamp': time.time(),
            'shape': data.shape,
            'dtype': str(data.dtype),
            'hash': hashlib.md5(data.tobytes()).hexdigest()
        }

        # Nom du fichier
        version_file = os.path.join(self.version_dir, f"{version_name}.npz")

        # Sauvegarde
        np.savez_compressed(version_file,
                          data=data,
                          **metadata)

        # Mise à jour du registre des versions
        self._update_version_registry(metadata)

        print(f"✅ Version sauvegardée: {version_name}")
        return version_file

    def load_version(self, version_name):
        """Charge une version spécifique"""

        version_file = os.path.join(self.version_dir, f"{version_name}.npz")

        if not os.path.exists(version_file):
            print(f"❌ Version {version_name} non trouvée")
            return None

        try:
            archive = np.load(version_file)
            data = archive['data']

            # Vérification d'intégrité
            saved_hash = archive['hash'].item()
            current_hash = hashlib.md5(data.tobytes()).hexdigest()

            if saved_hash != current_hash:
                print("❌ Intégrité compromise")
                return None

            metadata = {
                'version_name': archive['version_name'].item(),
                'description': archive['description'].item(),
                'timestamp': archive['timestamp'].item(),
                'shape': archive['shape'],
                'dtype': archive['dtype'].item()
            }

            print(f"✅ Version chargée: {version_name}")
            print(f"  Description: {metadata['description']}")
            print(f"  Shape: {metadata['shape']}")
            print(f"  Sauvegardée: {time.strftime('%Y-%m-%d %H:%M', time.localtime(metadata['timestamp']))}")

            return data, metadata

        except Exception as e:
            print(f"❌ Erreur lors du chargement: {e}")
            return None

    def list_versions(self):
        """Liste toutes les versions disponibles"""

        registry_file = os.path.join(self.version_dir, 'registry.txt')

        if not os.path.exists(registry_file):
            print("Aucune version trouvée")
            return []

        versions = []
        with open(registry_file, 'r') as f:
            for line in f:
                if line.strip():
                    versions.append(line.strip())

        print(f"=== VERSIONS DISPONIBLES ({len(versions)}) ===")
        for version in versions:
            print(f"  - {version}")

        return versions

    def _update_version_registry(self, metadata):
        """Met à jour le registre des versions"""

        registry_file = os.path.join(self.version_dir, 'registry.txt')

        # Lire les versions existantes
        existing_versions = []
        if os.path.exists(registry_file):
            with open(registry_file, 'r') as f:
                existing_versions = [line.strip() for line in f if line.strip()]

        # Ajouter la nouvelle version
        version_entry = f"{metadata['version_name']} - {metadata['description']} - {time.strftime('%Y-%m-%d %H:%M', time.localtime(metadata['timestamp']))}"
        existing_versions.append(version_entry)

        # Sauvegarder
        with open(registry_file, 'w') as f:
            for version in existing_versions:
                f.write(version + '\n')

# Test du système de versioning
manager = DatasetVersionManager('ml_dataset')

# Création de versions successives
np.random.seed(42)

# Version 1: données brutes
v1_data = np.random.rand(1000, 20)
manager.save_version(v1_data, 'v1.0', 'Données brutes initiales')

# Version 2: données normalisées
v2_data = (v1_data - np.mean(v1_data, axis=0)) / np.std(v1_data, axis=0)
manager.save_version(v2_data, 'v1.1', 'Données normalisées Z-score')

# Version 3: données avec réduction de bruit
noise = np.random.normal(0, 0.01, v2_data.shape)
v3_data = v2_data + noise
manager.save_version(v3_data, 'v1.2', 'Données avec bruit ajouté')

# Lister les versions
versions = manager.list_versions()

# Charger une version spécifique
loaded_data, metadata = manager.load_version('v1.1')

if loaded_data is not None:
    print("
Version chargée avec succès:")
    print(f"Shape: {loaded_data.shape}")
    print(f"Moyenne: {np.mean(loaded_data):.3f}")
    print(f"Écart-type: {np.std(loaded_data):.3f}")
```

### **Exercice 3 : Pipeline de Validation de Données**

```python
class DataValidator:
    """Validateur de données chargéées"""

    def __init__(self):
        self.validation_rules = []

    def add_rule(self, rule_name, validation_func, error_message=""):
        """Ajoute une règle de validation"""

        self.validation_rules.append({
            'name': rule_name,
            'function': validation_func,
            'error_message': error_message
        })

    def validate(self, data, rules_to_apply=None):
        """Valide les données selon les règles"""

        if rules_to_apply is None:
            rules_to_apply = [rule['name'] for rule in self.validation_rules]

        errors = []
        warnings = []

        print("=== VALIDATION DES DONNÉES ===")

        for rule in self.validation_rules:
            if rule['name'] in rules_to_apply:
                try:
                    result = rule['function'](data)

                    if result is False:
                        errors.append(f"❌ {rule['name']}: {rule['error_message']}")
                    elif result is True:
                        print(f"✅ {rule['name']}")
                    else:
                        # Résultat partiel
                        if isinstance(result, str):
                            warnings.append(f"⚠️  {rule['name']}: {result}")
                        print(f"✅ {rule['name']}: {result}")

                except Exception as e:
                    errors.append(f"❌ {rule['name']}: Erreur d'exécution ({e})")

        # Résumé
        if not errors and not warnings:
            print("\n🎉 Toutes les validations réussies !")
            return True
        else:
            print(f"\n📊 Résumé: {len(errors)} erreurs, {len(warnings)} avertissements")
            for error in errors:
                print(error)
            for warning in warnings:
                print(warning)
            return False

# Définition des règles de validation
validator = DataValidator()

# Règle 1: Vérification de la shape
def check_shape(data):
    expected_min_size = 100
    if data.size < expected_min_size:
        return False
    return f"Size: {data.size} (min: {expected_min_size})"

validator.add_rule('shape_check', check_shape, 'Données trop petites')

# Règle 2: Vérification des NaN
def check_nan(data):
    nan_count = np.sum(np.isnan(data))
    if nan_count > data.size * 0.1:  # Plus de 10% de NaN
        return False
    return f"NaN: {nan_count} ({nan_count/data.size*100:.1f}%)"

validator.add_rule('nan_check', check_nan, 'Trop de valeurs manquantes')

# Règle 3: Vérification du type
def check_dtype(data):
    if data.dtype not in [np.float32, np.float64, np.int32, np.int64]:
        return False
    return f"Type: {data.dtype}"

validator.add_rule('dtype_check', check_dtype, 'Type de données non supporté')

# Règle 4: Vérification du range
def check_range(data):
    if data.dtype.kind in 'fc':  # Float ou complex
        data_min, data_max = np.nanmin(data), np.nanmax(data)
        if data_min < -1e6 or data_max > 1e6:
            return f"Range inhabituel: [{data_min:.2e}, {data_max:.2e}]"
        return f"Range: [{data_min:.3f}, {data_max:.3f}]"
    return True

validator.add_rule('range_check', check_range, 'Range de valeurs inhabituel')

# Test de validation
test_data_good = np.random.rand(1000, 50)
test_data_bad = np.full((10, 10), np.nan)  # Données problématiques

print("Validation de bonnes données:")
validator.validate(test_data_good)

print("\nValidation de mauvaises données:")
validator.validate(test_data_bad)
```

---

## 🎉 CONCLUSION

**Le chargement de données est l'opération inverse de la sauvegarde**, mais avec des défis supplémentaires liés à la validation et à la robustesse. NumPy offre des outils puissants pour gérer tous les cas d'usage courants.

**Règle d'or :**
- **np.load()** pour les données NumPy natives
- **np.genfromtxt()** pour les données complexes
- **Validation systématique** avant utilisation
- **Gestion d'erreurs** robuste

---

## 📋 POINTS CLÉS À RETENIR

### **Chargement Binaire :**
✅ **np.load()** : Ultra rapide pour .npy/.npz
✅ **Contexte manager** : Gestion mémoire propre
✅ **Archives multiples** : Organisation logique
✅ **Vérification d'intégrité** : Hash et métadonnées

### **Chargement Texte :**
✅ **np.loadtxt()** : Simple et rapide
✅ **np.genfromtxt()** : Gestion valeurs manquantes
✅ **Options avancées** : skiprows, usecols, dtype
✅ **Gestion NaN** : filling_values et missing_values

### **Validation :**
✅ **Shape et dtype** : Cohérence attendue
✅ **Valeurs manquantes** : NaN et infinity
✅ **Range de valeurs** : Détection anomalies
✅ **Intégrité** : Hash et checksums

### **Optimisations :**
✅ **Chargement progressif** : Pour gros fichiers
✅ **Parallélisation** : ThreadPoolExecutor
✅ **Memory mapping** : mmap pour fichiers volumineux
✅ **Cache intelligent** : Évite rechargements

### **Bonnes pratiques :**
✅ **Validation systématique** : Toujours vérifier les données
✅ **Gestion d'erreurs** : Try/except robuste
✅ **Métadonnées** : Sauvegarder le contexte
✅ **Versioning** : Traçabilité des changements
✅ **Compression** : Pour transferts/réseau

### **Cas d'usage :**
✅ **Datasets ML** : Validation et preprocessing
✅ **Simulation scientifique** : États intermédiaires
✅ **Time series** : Chargement fenêtré
✅ **Images** : Validation format et qualité
✅ **Big data** : Chargement distribué
