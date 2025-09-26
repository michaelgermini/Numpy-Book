# 9.3 Lecture CSV : Gestion des Données Tabularisées

## Introduction

**Les fichiers CSV (Comma-Separated Values)** sont l'un des formats les plus courants pour échanger des données tabulaires. NumPy offre des outils puissants pour lire et traiter ces fichiers, avec gestion automatique des types de données et des valeurs manquantes.

## 🎯 Qu'est-ce qu'un Fichier CSV ?

**Un fichier CSV stocke des données tabulaires** où chaque ligne représente un enregistrement et les colonnes sont séparées par un délimiteur (virgule, point-virgule, etc.).

### 📝 Structure Typique :
```csv
nom,age,ville,salaire
Alice,25,Paris,45000
Bob,30,Lyon,52000
Charlie,35,Marseille,48000
```

### 💡 Exemples Fondamentaux :

```python
import numpy as np

# Création d'un fichier CSV d'exemple
csv_content = """nom,age,ville,salaire
Alice,25,Paris,45000
Bob,30,Lyon,52000
Charlie,35,Marseille,48000
Diana,28,Toulouse,55000
Eve,32,Nice,47000"""

with open('employes.csv', 'w') as f:
    f.write(csv_content)

print("=== STRUCTURE CSV DE BASE ===")
print("Fichier CSV créé avec succès")
```

## 🔧 Lecture CSV avec np.genfromtxt()

### **Lecture Simple**

```python
print("=== LECTURE CSV SIMPLE ===")

# Lecture basique
data = np.genfromtxt('employes.csv',
                    delimiter=',',
                    skip_header=1,
                    dtype=None,
                    encoding=None)

print("Données chargées :")
print(data)
print(f"Shape : {data.shape}")
print(f"Dtypes : {[data.dtype[i] for i in range(len(data.dtype))]}")
```

### **Lecture avec Noms de Colonnes**

```python
# Lecture avec noms de colonnes structurés
print("=== LECTURE AVEC NOMS DE COLONNES ===")

data_structured = np.genfromtxt('employes.csv',
                               delimiter=',',
                               skip_header=1,
                               dtype=None,
                               names=['nom', 'age', 'ville', 'salaire'],
                               encoding=None)

print("Données structurées :")
print(data_structured)
print(f"Noms des champs : {data_structured.dtype.names}")

# Accès par nom de colonne
print(f"\nNoms : {data_structured['nom']}")
print(f"Âges : {data_structured['age']}")
print(f"Moyenne âge : {np.mean(data_structured['age'])}")
print(f"Salaire max : {np.max(data_structured['salaire'])}")
```

### **Gestion des Types de Données**

```python
# Spécification explicite des types
print("=== GESTION DES TYPES DE DONNÉES ===")

dtype_spec = np.dtype([('nom', 'U10'),     # Unicode string 10 chars
                       ('age', 'i4'),      # Integer 32-bit
                       ('ville', 'U15'),   # Unicode string 15 chars
                       ('salaire', 'f8')]) # Float 64-bit

data_typed = np.genfromtxt('employes.csv',
                          delimiter=',',
                          skip_header=1,
                          dtype=dtype_spec,
                          encoding=None)

print("Types spécifiés :")
for name in dtype_spec.names:
    print(f"  {name}: {dtype_spec[name]}")

print(f"\nVérification :")
print(f"Type de age : {data_typed['age'].dtype}")
print(f"Type de salaire : {data_typed['salaire'].dtype}")
print(f"Valeur salaire : {data_typed['salaire'][0]}")
```

## 🎯 Gestion des Valeurs Manquantes

### **CSV avec Données Manquantes**

```python
# Création d'un CSV avec valeurs manquantes
csv_missing = """nom,age,ville,salaire
Alice,25,Paris,45000
Bob,,Lyon,52000
Charlie,35,,48000
Diana,28,Toulouse,
Eve,32,Nice,47000"""

with open('employes_missing.csv', 'w') as f:
    f.write(csv_missing)

print("=== GESTION DES VALEURS MANQUANTES ===")

# Lecture avec gestion automatique des valeurs manquantes
data_missing = np.genfromtxt('employes_missing.csv',
                            delimiter=',',
                            skip_header=1,
                            dtype=None,
                            encoding=None)

print("Données avec valeurs manquantes :")
print(data_missing)

# Les valeurs manquantes deviennent des strings vides ou des NaN
for i, row in enumerate(data_missing):
    print(f"Ligne {i+1} : {row}")
```

### **Remplacement des Valeurs Manquantes**

```python
# Remplacement automatique des valeurs manquantes
print("=== REMPLACEMENT AUTOMATIQUE ===")

# Avec filling_values pour les valeurs manquantes
data_filled = np.genfromtxt('employes_missing.csv',
                           delimiter=',',
                           skip_header=1,
                           dtype=None,
                           filling_values=-999,
                           encoding=None)

print("Données avec remplissage (-999 pour manquant) :")
print(data_filled)

# Avec gestion spécifique par colonne
data_advanced = np.genfromtxt('employes_missing.csv',
                             delimiter=',',
                             skip_header=1,
                             dtype=[('nom', 'U10'),
                                    ('age', 'f8'),
                                    ('ville', 'U15'),
                                    ('salaire', 'f8')],
                             missing_values=['', 'NaN'],
                             filling_values=[('', -1), ('', -1)],
                             usemask=True,
                             encoding=None)

print("\nDonnées avec masque :")
print("Données :", data_advanced.data)
print("Masque :", data_advanced.mask)
```

### **Nettoyage et Validation**

```python
def clean_csv_data(data, missing_threshold=0.5):
    """Nettoie et valide les données CSV chargées"""

    print("=== NETTOYAGE DES DONNÉES ===")

    if hasattr(data, 'mask'):
        # Données avec masque
        missing_by_row = np.mean(data.mask, axis=1)
        missing_by_col = np.mean(data.mask, axis=0)

        print(f"Pourcentage manquant par ligne : {missing_by_row}")
        print(f"Pourcentage manquant par colonne : {missing_by_col}")

        # Suppression des lignes trop incomplètes
        valid_rows = missing_by_row < missing_threshold
        data_cleaned = data[valid_rows]

        print(f"Lignes gardées : {np.sum(valid_rows)}/{len(valid_rows)}")

    else:
        # Données sans masque explicite
        if data.dtype.kind in 'U':  # String data
            # Détection des valeurs vides
            empty_mask = np.array([[cell == '' for cell in row] for row in data])
        else:
            # Pour données numériques
            empty_mask = np.isnan(data)

        missing_by_row = np.mean(empty_mask, axis=1)
        valid_rows = missing_by_row < missing_threshold
        data_cleaned = data[valid_rows]

    return data_cleaned

# Test du nettoyage
cleaned_data = clean_csv_data(data_advanced)
print(f"\nDonnées nettoyées shape : {cleaned_data.shape}")
```

## 🚀 Lecture CSV Avancée

### **Fichiers CSV Complexes**

```python
# CSV avec commentaires et métadonnées
csv_complex = """# Fichier de données employés
# Créé le : 2024-01-01
# Source : Base RH
# Notes : Salaires en euros

nom,age,ville,salaire,departement
# Commentaires ignorés
Alice,25,Paris,45000,IT
Bob,30,Lyon,52000,Ventes
# Cette ligne sera ignorée
Charlie,35,Marseille,48000,IT
Diana,28,Toulouse,55000,Finance
Eve,32,Nice,47000,Marketing"""

with open('employes_complex.csv', 'w') as f:
    f.write(csv_complex)

print("=== LECTURE CSV COMPLEXE ===")

# Lecture avec gestion des commentaires
data_complex = np.genfromtxt('employes_complex.csv',
                            delimiter=',',
                            skip_header=5,  # Sauter les 5 premières lignes
                            comments='#',  # Ignorer les lignes commençant par #
                            dtype=None,
                            encoding=None)

print("Données complexes chargées :")
print(data_complex)
print(f"Shape : {data_complex.shape}")
```

### **CSV Multi-Delimiteurs**

```python
# CSV avec différents délimiteurs
csv_mixed = """nom;age;ville
Alice;25;Paris
Bob;30;Lyon;Extra
Charlie;35;Marseille"""

with open('mixed_delimiters.csv', 'w') as f:
    f.write(csv_mixed)

print("=== GESTION DÉLIMITEURS MIXTES ===")

# Tentative avec délimiteur unique (échoue partiellement)
try:
    data_mixed = np.genfromtxt('mixed_delimiters.csv',
                              delimiter=';',
                              skip_header=1,
                              dtype=None,
                              encoding=None)
    print("Lecture avec ; :")
    print(data_mixed)
except Exception as e:
    print(f"Erreur avec délimiteur unique : {e}")

# Solution : preprocessing manuel
def smart_csv_read(filename):
    """Lecture CSV avec détection automatique du délimiteur"""

    with open(filename, 'r') as f:
        lines = f.readlines()

    # Détection du délimiteur le plus fréquent
    first_data_line = lines[1]  # Première ligne de données
    delimiters = [';', ',', '\t', '|']

    best_delimiter = ','
    max_count = 0

    for delim in delimiters:
        count = first_data_line.count(delim)
        if count > max_count:
            max_count = count
            best_delimiter = delim

    print(f"Délimiteur détecté : '{best_delimiter}' (apparait {max_count} fois)")

    # Lecture avec le bon délimiteur
    data = np.genfromtxt(filename,
                        delimiter=best_delimiter,
                        skip_header=1,
                        dtype=None,
                        encoding=None)

    return data

smart_data = smart_csv_read('mixed_delimiters.csv')
print("Données avec délimiteur détecté :")
print(smart_data)
```

### **Traitement par Blocs**

```python
def process_large_csv(filename, chunk_size=1000):
    """Traite un gros fichier CSV par blocs"""

    print("=== TRAITEMENT PAR BLOC ===")

    # Lecture ligne par ligne pour économiser la mémoire
    with open(filename, 'r') as f:
        # Lecture de l'en-tête
        header = f.readline().strip()
        print(f"En-tête : {header}")

        chunk_data = []
        chunk_count = 0

        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if line:  # Ignorer les lignes vides
                chunk_data.append(line)

            # Traitement par bloc
            if len(chunk_data) >= chunk_size:
                # Conversion en array
                chunk_array = np.genfromtxt(chunk_data,
                                          delimiter=',',
                                          dtype=None,
                                          encoding=None)

                print(f"Bloc {chunk_count + 1} : {chunk_array.shape} lignes")

                # Traitement du bloc (exemple : calcul de statistiques)
                if chunk_array.size > 0:
                    if chunk_array.dtype.names:
                        # Données structurées
                        numeric_cols = [name for name in chunk_array.dtype.names
                                      if chunk_array[name].dtype.kind in 'ifc']
                        if numeric_cols:
                            means = [np.nanmean(chunk_array[col]) for col in numeric_cols]
                            print(f"  Moyennes : {dict(zip(numeric_cols, means))}")

                chunk_data = []
                chunk_count += 1

        # Dernier bloc
        if chunk_data:
            chunk_array = np.genfromtxt(chunk_data,
                                      delimiter=',',
                                      dtype=None,
                                      encoding=None)
            print(f"Dernier bloc : {chunk_array.shape} lignes")

    print(f"Total de blocs traités : {chunk_count + 1}")

# Création d'un gros fichier CSV pour test
large_csv = "id,valeur1,valeur2\n"
for i in range(2500):
    large_csv += f"{i},{np.random.rand():.4f},{np.random.rand():.4f}\n"

with open('large_dataset.csv', 'w') as f:
    f.write(large_csv)

process_large_csv('large_dataset.csv', chunk_size=1000)
```

## 📊 Applications Pratiques

### **1️⃣ Analyse de Données Clients**

```python
# Simulation d'un dataset clients
client_csv = """client_id,age,revenu,score_credit,categorie
001,25,45000,750,premium
002,30,52000,680,standard
003,35,48000,720,premium
004,28,55000,690,standard
005,32,47000,710,premium
006,45,75000,800,vip
007,38,62000,740,premium
008,29,41000,670,standard"""

with open('clients.csv', 'w') as f:
    f.write(client_csv)

print("=== ANALYSE DE DONNÉES CLIENTS ===")

# Chargement et analyse
clients = np.genfromtxt('clients.csv',
                       delimiter=',',
                       skip_header=1,
                       dtype=[('id', 'U10'),
                              ('age', 'i4'),
                              ('revenu', 'f8'),
                              ('score', 'i4'),
                              ('categorie', 'U10')],
                       encoding=None)

print("Dataset clients chargé :")
print(f"Nombre de clients : {len(clients)}")

# Analyses statistiques
print(f"\nStatistiques :")
print(f"Âge moyen : {np.mean(clients['age']):.1f} ans")
print(f"Revenu moyen : {np.mean(clients['revenu']):.0f} €")
print(f"Score moyen : {np.mean(clients['score']):.0f}")

# Analyse par catégorie
categories = np.unique(clients['categorie'])
for cat in categories:
    mask = clients['categorie'] == cat
    clients_cat = clients[mask]
    print(f"\nCatégorie {cat.upper()} :")
    print(f"  Nombre : {len(clients_cat)}")
    print(f"  Revenu moyen : {np.mean(clients_cat['revenu']):.0f} €")
    print(f"  Score moyen : {np.mean(clients_cat['score']):.0f}")
```

### **2️⃣ Traitement de Données Temps-Réel**

```python
import time

def monitor_csv_file(filename, check_interval=2.0):
    """Surveillance d'un fichier CSV en temps réel"""

    print(f"Surveillance du fichier : {filename}")
    print("Appuyez sur Ctrl+C pour arrêter")

    last_modification = 0

    try:
        while True:
            if os.path.exists(filename):
                current_modification = os.path.getmtime(filename)

                if current_modification > last_modification:
                    print(f"\n[{time.strftime('%H:%M:%S')}] Fichier modifié, rechargement...")

                    # Chargement des nouvelles données
                    try:
                        data = np.genfromtxt(filename,
                                           delimiter=',',
                                           skip_header=1,
                                           dtype=None,
                                           encoding=None)

                        print(f"Données rechargées : {data.shape}")

                        # Analyse rapide
                        if data.size > 0:
                            if hasattr(data, 'dtype') and hasattr(data.dtype, 'names'):
                                # Données structurées
                                print(f"Colonnes : {data.dtype.names}")
                            else:
                                # Données simples
                                print(f"Moyenne : {np.mean(data):.3f}")

                    except Exception as e:
                        print(f"Erreur de chargement : {e}")

                    last_modification = current_modification

            time.sleep(check_interval)

    except KeyboardInterrupt:
        print("\nSurveillance arrêtée")

# Test de surveillance (fichier à créer/modifier manuellement)
# monitor_csv_file('data_stream.csv')
```

### **3️⃣ Intégration avec Pandas**

```python
import pandas as pd

# Comparaison NumPy vs Pandas
print("=== COMPARAISON NUMPY VS PANDAS ===")

# Chargement avec NumPy
numpy_data = np.genfromtxt('clients.csv',
                          delimiter=',',
                          skip_header=1,
                          dtype=None,
                          names=['id', 'age', 'revenu', 'score', 'categorie'],
                          encoding=None)

# Chargement avec Pandas
pandas_data = pd.read_csv('clients.csv')

print("NumPy data :")
print(f"Type : {type(numpy_data)}")
print(f"Shape : {numpy_data.shape}")
print(f"Memory usage : {numpy_data.nbytes} bytes")

print("\nPandas DataFrame :")
print(f"Type : {type(pandas_data)}")
print(f"Shape : {pandas_data.shape}")
print(f"Memory usage : {pandas_data.memory_usage(deep=True).sum()} bytes")

# Conversion Pandas → NumPy
numpy_from_pandas = pandas_data.values
print(f"\nConversion Pandas→NumPy shape : {numpy_from_pandas.shape}")

# Avantages respectifs
print("
Avantages NumPy :")
print("  - Performance pure pour calculs")
print("  - Mémoire optimisée")
print("  - Intégration avec écosystème scientifique")

print("\nAvantages Pandas :")
print("  - Manipulation de données facile")
print("  - Gestion automatique des types")
print("  - Outils d'analyse intégrés")
```

## ⚠️ Gestion d'Erreurs et Robustesse

### **Validation de Données CSV**

```python
def validate_csv_content(filename, required_columns=None, data_types=None):
    """Validation complète d'un fichier CSV"""

    print(f"=== VALIDATION CSV: {filename} ===")

    errors = []
    warnings = []

    try:
        # Test de lecture basique
        data = np.genfromtxt(filename,
                           delimiter=',',
                           skip_header=1,
                           dtype=None,
                           encoding=None)

        print(f"✅ Lecture basique réussie: {data.shape}")

        # Validation de la structure
        if data.size == 0:
            errors.append("Fichier vide")
            return False, errors, warnings

        # Lecture de l'en-tête
        with open(filename, 'r') as f:
            header_line = f.readline().strip()
            headers = [h.strip() for h in header_line.split(',')]

        print(f"En-têtes détectés: {headers}")

        # Validation des colonnes requises
        if required_columns:
            missing_cols = set(required_columns) - set(headers)
            if missing_cols:
                errors.append(f"Colonnes manquantes: {missing_cols}")

        # Validation des types de données
        if data_types and len(headers) == len(data.dtype):
            for i, (header, expected_type) in enumerate(zip(headers, data_types)):
                actual_type = data.dtype[i] if hasattr(data.dtype, '__getitem__') else data.dtype

                if expected_type and actual_type != expected_type:
                    warnings.append(f"Type de {header}: attendu {expected_type}, trouvé {actual_type}")

        # Validation de l'intégrité des données
        if hasattr(data, 'dtype') and hasattr(data.dtype, 'names'):
            # Données structurées
            for name in data.dtype.names:
                col_data = data[name]
                nan_count = np.sum(np.isnan(col_data)) if col_data.dtype.kind == 'f' else 0
                if nan_count > 0:
                    warnings.append(f"Colonne {name}: {nan_count} valeurs NaN")

        # Validation des valeurs aberrantes
        if data.dtype.kind in 'ifc':  # Numérique
            data_min, data_max = np.nanmin(data), np.nanmax(data)
            if data_min < -1e10 or data_max > 1e10:
                warnings.append(f"Valeurs extrêmes détectées: [{data_min}, {data_max}]")

        # Résumé
        if not errors:
            print(f"✅ Validation réussie")
            if warnings:
                print(f"⚠️  {len(warnings)} avertissements")
        else:
            print(f"❌ {len(errors)} erreurs trouvées")

        return len(errors) == 0, errors, warnings

    except Exception as e:
        errors.append(f"Erreur de lecture: {e}")
        return False, errors, []

# Test de validation
is_valid, errors, warnings = validate_csv_content('clients.csv',
                                                 required_columns=['client_id', 'age', 'revenu'],
                                                 data_types=['U10', 'i4', 'f8', 'i4', 'U10'])

print(f"\nValidation globale: {'RÉUSSIE' if is_valid else 'ÉCHOUÉE'}")
if errors:
    print("Erreurs:", errors)
if warnings:
    print("Avertissements:", warnings)
```

### **Récupération d'Erreurs**

```python
def robust_csv_load(filename, fallback_strategies=None):
    """Chargement CSV avec stratégies de récupération"""

    if fallback_strategies is None:
        fallback_strategies = [
            {'name': 'standard', 'params': {'dtype': None, 'encoding': None}},
            {'name': 'utf8_explicit', 'params': {'dtype': None, 'encoding': 'utf-8'}},
            {'name': 'latin1', 'params': {'dtype': None, 'encoding': 'latin-1'}},
            {'name': 'no_encoding', 'params': {'dtype': None}},
            {'name': 'simple_types', 'params': {'dtype': float}},
        ]

    print(f"=== CHARGEMENT ROBUSTE: {filename} ===")

    for strategy in fallback_strategies:
        try:
            print(f"Tentative avec stratégie: {strategy['name']}")

            params = {
                'delimiter': ',',
                'skip_header': 1,
            }
            params.update(strategy['params'])

            data = np.genfromtxt(filename, **params)

            print(f"✅ Succès avec {strategy['name']}")
            print(f"Shape: {data.shape}, dtype: {data.dtype}")

            return data

        except Exception as e:
            print(f"❌ Échec {strategy['name']}: {e}")

    print("❌ Toutes les stratégies ont échoué")
    return None

# Test avec fichier problématique
problematic_csv = """name,age,city
Alice,25,Paris
Bob,30,Lyon
Charlie,35,Marseille"""

with open('test_robust.csv', 'w', encoding='utf-8') as f:
    f.write(problematic_csv)

robust_data = robust_csv_load('test_robust.csv')
if robust_data is not None:
    print("Chargement robuste réussi")
```

## 🚀 Optimisations Avancées

### **Chargement Asynchrone**

```python
import concurrent.futures
import threading

def load_multiple_csv_files(file_list, max_workers=4):
    """Chargement parallèle de plusieurs fichiers CSV"""

    print(f"=== CHARGEMENT PARALLÈLE DE {len(file_list)} FICHIERS ===")

    def load_single_csv(filename):
        """Charge un seul fichier CSV"""
        try:
            data = np.genfromtxt(filename,
                               delimiter=',',
                               skip_header=1,
                               dtype=None,
                               encoding=None)

            return {
                'filename': filename,
                'data': data,
                'shape': data.shape if hasattr(data, 'shape') else None,
                'success': True,
                'error': None
            }
        except Exception as e:
            return {
                'filename': filename,
                'data': None,
                'shape': None,
                'success': False,
                'error': str(e)
            }

    # Chargement parallèle
    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        future_to_file = {executor.submit(load_single_csv, f): f for f in file_list}
        for future in concurrent.futures.as_completed(future_to_file):
            result = future.result()
            results.append(result)

    # Analyse des résultats
    successful_loads = [r for r in results if r['success']]
    failed_loads = [r for r in results if not r['success']]

    print(f"✅ {len(successful_loads)} fichiers chargés avec succès")
    if failed_loads:
        print(f"❌ {len(failed_loads)} fichiers en échec")

    for result in successful_loads[:3]:  # Montrer les 3 premiers
        print(f"  {os.path.basename(result['filename'])}: {result['shape']}")

    for result in failed_loads[:3]:  # Montrer les 3 premiers échecs
        print(f"  {os.path.basename(result['filename'])}: {result['error']}")

    return results

# Test avec plusieurs fichiers
csv_files = []
for i in range(5):
    filename = f'test_parallel_{i}.csv'
    content = f"id,value\n{i*100},{np.random.rand():.4f}\n{(i+1)*100},{np.random.rand():.4f}\n"
    with open(filename, 'w') as f:
        f.write(content)
    csv_files.append(filename)

parallel_results = load_multiple_csv_files(csv_files, max_workers=2)
```

### **Pipeline de Traitement CSV**

```python
class CSVPipeline:
    """Pipeline de traitement pour fichiers CSV"""

    def __init__(self):
        self.steps = []

    def add_step(self, name, function, **params):
        """Ajoute une étape au pipeline"""
        self.steps.append({
            'name': name,
            'function': function,
            'params': params
        })

    def process_file(self, filename):
        """Traite un fichier CSV complet"""

        print(f"=== TRAITEMENT PIPELINE: {filename} ===")

        # Chargement initial
        try:
            data = np.genfromtxt(filename,
                               delimiter=',',
                               skip_header=1,
                               dtype=None,
                               encoding=None)
            print(f"✅ Données chargées: {data.shape}")
        except Exception as e:
            print(f"❌ Erreur de chargement: {e}")
            return None

        # Application des étapes
        for step in self.steps:
            try:
                print(f"Étape: {step['name']}")

                # Application de l'étape
                result = step['function'](data, **step['params'])

                if result is not None:
                    data = result
                    print(f"  ✅ Shape après étape: {data.shape}")
                else:
                    print(f"  ⚠️  Étape {step['name']} a retourné None")

            except Exception as e:
                print(f"  ❌ Erreur dans {step['name']}: {e}")
                return None

        print(f"🎉 Pipeline terminé avec succès")
        return data

# Fonctions d'étape
def remove_missing_rows(data, threshold=0.5):
    """Supprime les lignes avec trop de valeurs manquantes"""
    if not hasattr(data, 'mask'):
        return data

    missing_ratio = np.mean(data.mask, axis=1)
    valid_rows = missing_ratio < threshold

    return data[valid_rows]

def normalize_numeric_columns(data):
    """Normalise les colonnes numériques"""
    if not hasattr(data, 'dtype') or not hasattr(data.dtype, 'names'):
        return data

    normalized_data = data.copy()

    for name in data.dtype.names:
        col_data = data[name]
        if col_data.dtype.kind in 'ifc':  # Numérique
            mean_val = np.nanmean(col_data)
            std_val = np.nanstd(col_data)
            if std_val > 0:
                normalized_data[name] = (col_data - mean_val) / std_val

    return normalized_data

def add_statistics_columns(data):
    """Ajoute des colonnes de statistiques"""
    if not hasattr(data, 'dtype') or not hasattr(data.dtype, 'names'):
        return data

    # Trouver les colonnes numériques
    numeric_cols = [name for name in data.dtype.names
                   if data[name].dtype.kind in 'ifc']

    if not numeric_cols:
        return data

    # Calculer des statistiques simples
    stats_data = np.zeros(len(data), dtype=[(f'{col}_normalized', 'f8') for col in numeric_cols])

    for col in numeric_cols:
        col_data = data[col]
        if np.std(col_data) > 0:
            stats_data[f'{col}_normalized'] = (col_data - np.mean(col_data)) / np.std(col_data)

    # Concaténation (simplifiée)
    return data  # Dans un vrai cas, on retournerait la concaténation

# Test du pipeline
pipeline = CSVPipeline()
pipeline.add_step('remove_missing', remove_missing_rows, threshold=0.3)
pipeline.add_step('normalize', normalize_numeric_columns)
pipeline.add_step('add_stats', add_statistics_columns)

# Fichier de test
test_pipeline_csv = """name,age,income,score
Alice,25,45000,75
Bob,,52000,80
Charlie,35,48000,
Diana,28,55000,85
Eve,32,,70"""

with open('pipeline_test.csv', 'w') as f:
    f.write(test_pipeline_csv)

processed_data = pipeline.process_file('pipeline_test.csv')
if processed_data is not None:
    print(f"Résultat final shape: {processed_data.shape}")
```

---

## 🎯 GUIDE DE CHOIX : Quelle Fonction Utiliser ?

### **Choisissez np.genfromtxt() si :**
- Fichier CSV complexe avec valeurs manquantes
- Types de données mixtes (string + numérique)
- En-têtes et métadonnées à gérer
- Données structurées avec noms de colonnes
- Gestion d'erreurs robuste nécessaire

### **Choisissez np.loadtxt() si :**
- Fichier CSV simple et propre
- Toutes les données sont présentes
- Types de données homogènes
- Performance maximale souhaitée
- Petit volume de données

### **Choisissez pandas.read_csv() si :**
- Manipulation de données complexe
- Analyse exploratoire
- Jointures et fusions de données
- Interface utilisateur interactive
- Écosystème d'analyse de données

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : Mauvais Encodage**

```python
# Problème d'encodage
data_utf8 = np.array(['café', 'naïve', 'piñata'])
np.savetxt('utf8_data.csv', data_utf8, delimiter=',', fmt='%s')

# Chargement avec mauvais encodage
try:
    loaded_bad = np.genfromtxt('utf8_data.csv',
                              delimiter=',',
                              dtype=str,
                              encoding='ascii')  # Mauvais encodage
    print("Erreur d'encodage évitée")
except UnicodeDecodeError as e:
    print(f"Erreur d'encodage capturée: {e}")

# Solution : détecter l'encodage automatiquement
import chardet

def detect_encoding(filename):
    with open(filename, 'rb') as f:
        raw_data = f.read(10000)  # Lire les premiers bytes
    result = chardet.detect(raw_data)
    return result['encoding']

detected_encoding = detect_encoding('utf8_data.csv')
print(f"Encodage détecté: {detected_encoding}")

loaded_good = np.genfromtxt('utf8_data.csv',
                           delimiter=',',
                           dtype=str,
                           encoding=detected_encoding)
print("Chargement réussi avec encodage détecté")
```

### **Erreur #2 : Délimiteur Incorrect**

```python
# CSV avec point-virgule
semicolon_csv = """name;age;city
Alice;25;Paris
Bob;30;Lyon"""

with open('semicolon.csv', 'w') as f:
    f.write(semicolon_csv)

# Tentative avec virgule (échoue)
try:
    wrong_load = np.genfromtxt('semicolon.csv',
                              delimiter=',',
                              skip_header=1,
                              dtype=None,
                              encoding=None)
    print("Chargement avec mauvais délimiteur:")
    print(wrong_load)  # Résultat incorrect
except Exception as e:
    print(f"Erreur détectée: {e}")

# Solution : détecter le délimiteur
def detect_delimiter(filename, candidates=[',', ';', '\t', '|']):
    """Détecte automatiquement le délimiteur"""

    with open(filename, 'r') as f:
        first_line = f.readline()

    best_delim = ','
    max_count = 0

    for delim in candidates:
        count = first_line.count(delim)
        if count > max_count:
            max_count = count
            best_delim = delim

    return best_delim

auto_delim = detect_delimiter('semicolon.csv')
print(f"Délimiteur détecté: '{auto_delim}'")

correct_load = np.genfromtxt('semicolon.csv',
                            delimiter=auto_delim,
                            skip_header=1,
                            dtype=None,
                            encoding=None)
print("Chargement réussi avec délimiteur détecté:")
print(correct_load)
```

### **Erreur #3 : Types de Données Incorrects**

```python
# Données mixtes causant des problèmes
mixed_csv = """id,name,value
001,Alice,45.67
002,Bob,invalid_data
003,Charlie,78.90"""

with open('mixed_types.csv', 'w') as f:
    f.write(mixed_csv)

# Chargement qui peut échouer
try:
    data_mixed = np.genfromtxt('mixed_types.csv',
                              delimiter=',',
                              skip_header=1,
                              dtype=None,
                              encoding=None)
    print("Données mixtes chargées:")
    print(data_mixed)
except Exception as e:
    print(f"Erreur avec types mixtes: {e}")

# Solution : charger comme strings puis convertir
data_strings = np.genfromtxt('mixed_types.csv',
                            delimiter=',',
                            skip_header=1,
                            dtype=str,
                            encoding=None)

print("Données chargées comme strings:")
print(data_strings)

# Conversion manuelle des colonnes
ids = data_strings[:, 0].astype(int)
names = data_strings[:, 1]
values = []

for val_str in data_strings[:, 2]:
    try:
        values.append(float(val_str))
    except ValueError:
        values.append(np.nan)  # Valeur invalide

values = np.array(values)
print(f"Conversion réussie: {len(ids)} IDs, {len(names)} noms, {np.sum(~np.isnan(values))} valeurs valides")
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Analyseur CSV Intelligent**

```python
class SmartCSVAnalyzer:
    """Analyseur intelligent de fichiers CSV"""

    def __init__(self):
        self.analysis_results = {}

    def analyze_file(self, filename):
        """Analyse complète d'un fichier CSV"""

        print(f"=== ANALYSE CSV INTELLIGENTE: {filename} ===")

        # 1. Analyse de base
        try:
            with open(filename, 'r') as f:
                lines = f.readlines()

            if not lines:
                print("❌ Fichier vide")
                return None

            # En-tête
            header = lines[0].strip()
            headers = [h.strip() for h in header.split(',')]
            print(f"En-têtes détectés: {headers}")

            # Échantillon de données
            sample_lines = lines[1:min(6, len(lines))]  # 5 premières lignes de données

        except Exception as e:
            print(f"❌ Erreur de lecture: {e}")
            return None

        # 2. Détection du délimiteur
        delimiters = [',', ';', '\t', '|', ' ']
        delimiter_counts = {}

        for delim in delimiters:
            counts = [line.count(delim) for line in sample_lines]
            if counts and all(c == counts[0] for c in counts):
                delimiter_counts[delim] = counts[0]

        best_delimiter = max(delimiter_counts, key=delimiter_counts.get)
        print(f"Délimiteur détecté: '{best_delimiter}'")

        # 3. Chargement avec paramètres optimaux
        try:
            data = np.genfromtxt(filename,
                               delimiter=best_delimiter,
                               skip_header=1,
                               dtype=None,
                               encoding=None,
                               invalid_raise=False)

            if data.size == 0:
                print("❌ Aucune donnée chargée")
                return None

            print(f"✅ Données chargées: {data.shape}")

        except Exception as e:
            print(f"❌ Erreur de chargement: {e}")
            return None

        # 4. Analyse des colonnes
        column_analysis = {}

        if hasattr(data, 'dtype') and hasattr(data.dtype, 'names'):
            # Données structurées
            for name in data.dtype.names:
                col_data = data[name]
                analysis = {
                    'dtype': col_data.dtype,
                    'n_unique': len(np.unique(col_data)),
                    'n_missing': np.sum(col_data == '') if col_data.dtype.kind in 'U' else 0,
                    'sample_values': col_data[:3] if len(col_data) >= 3 else col_data
                }

                if col_data.dtype.kind in 'ifc':  # Numérique
                    analysis.update({
                        'mean': np.nanmean(col_data),
                        'std': np.nanstd(col_data),
                        'min': np.nanmin(col_data),
                        'max': np.nanmax(col_data)
                    })

                column_analysis[name] = analysis

        # 5. Recommandations
        recommendations = []

        # Vérifier les colonnes avec beaucoup de valeurs manquantes
        for name, analysis in column_analysis.items():
            missing_ratio = analysis['n_missing'] / len(data)
            if missing_ratio > 0.5:
                recommendations.append(f"Colonne '{name}': {missing_ratio:.1%} de valeurs manquantes")

        # Vérifier les types potentiellement incorrects
        for name, analysis in column_analysis.items():
            if analysis['dtype'].kind in 'U':  # String
                # Essayer de voir si c'est numérique
                try:
                    numeric_sample = pd.to_numeric(data[name][:10], errors='coerce')
                    if not pd.isna(numeric_sample).all():
                        recommendations.append(f"Colonne '{name}': possiblement numérique")
                except:
                    pass

        # Résumé
        self.analysis_results[filename] = {
            'headers': headers,
            'delimiter': best_delimiter,
            'shape': data.shape,
            'column_analysis': column_analysis,
            'recommendations': recommendations
        }

        print(f"\n📊 RÉSUMÉ:")
        print(f"  Shape: {data.shape}")
        print(f"  Colonnes: {len(headers)}")
        print(f"  Délimiteur: '{best_delimiter}'")

        if recommendations:
            print(f"  💡 Recommandations ({len(recommendations)}):")
            for rec in recommendations:
                print(f"    - {rec}")

        return data

# Test de l'analyseur
analyzer = SmartCSVAnalyzer()

# CSV de test
test_csv = """id,name,age,salary,department,score
001,Alice,25,45000.5,IT,85.5
002,Bob,30,52000.0,Ventes,78.2
003,Charlie,35,48000.8,IT,92.1
004,,28,55000.2,Finance,88.9
005,Eve,32,47000.9,Marketing,76.4
006,Frank,45,,IT,91.3"""

with open('smart_analysis.csv', 'w') as f:
    f.write(test_csv)

analyzed_data = analyzer.analyze_file('smart_analysis.csv')
```

### **Exercice 2 : Pipeline de Nettoyage de Données**

```python
def create_data_cleaning_pipeline():
    """Crée un pipeline complet de nettoyage de données CSV"""

    class DataCleaningPipeline:
        def __init__(self):
            self.steps = []
            self.logs = []

        def add_step(self, name, func, **params):
            self.steps.append({'name': name, 'func': func, 'params': params})

        def log(self, message):
            timestamp = time.strftime('%H:%M:%S')
            self.logs.append(f"[{timestamp}] {message}")
            print(message)

        def execute(self, data):
            """Exécute le pipeline complet"""

            self.log("🚀 DÉMARRAGE DU PIPELINE DE NETTOYAGE")
            self.log(f"Données initiales: {data.shape}")

            current_data = data.copy()

            for i, step in enumerate(self.steps, 1):
                step_name = step['name']
                step_func = step['func']
                step_params = step['params']

                self.log(f"\n📋 ÉTAPE {i}: {step_name}")

                try:
                    # Exécution de l'étape
                    start_time = time.time()
                    result = step_func(current_data, **step_params)
                    execution_time = time.time() - start_time

                    if result is not None:
                        current_data = result
                        self.log(f"✅ Succès en {execution_time:.3f}s")
                        self.log(f"   Shape après étape: {current_data.shape}")
                    else:
                        self.log("⚠️  Étape a retourné None (pas de modification)")

                except Exception as e:
                    self.log(f"❌ ERREUR dans {step_name}: {e}")
                    return None

            self.log(f"\n🎉 PIPELINE TERMINÉ AVEC SUCCÈS")
            self.log(f"Shape final: {current_data.shape}")

            return current_data

    return DataCleaningPipeline()

# Fonctions de nettoyage
def detect_and_handle_missing_values(data, strategy='mean'):
    """Détecte et traite les valeurs manquantes"""

    if not hasattr(data, 'dtype') or not hasattr(data.dtype, 'names'):
        return data

    cleaned_data = data.copy()

    for name in data.dtype.names:
        col_data = data[name]

        if col_data.dtype.kind in 'U':  # String
            missing_mask = col_data == ''
        else:  # Numérique
            missing_mask = np.isnan(col_data)

        n_missing = np.sum(missing_mask)

        if n_missing > 0:
            print(f"   Colonne '{name}': {n_missing} valeurs manquantes")

            if strategy == 'mean' and col_data.dtype.kind in 'ifc':
                mean_val = np.nanmean(col_data)
                cleaned_data[name][missing_mask] = mean_val
                print(f"     → Remplacées par la moyenne: {mean_val}")

            elif strategy == 'median' and col_data.dtype.kind in 'ifc':
                median_val = np.nanmedian(col_data)
                cleaned_data[name][missing_mask] = median_val
                print(f"     → Remplacées par la médiane: {median_val}")

            elif strategy == 'drop':
                # Pour simplifier, on ne supprime pas les lignes ici
                print("     → Stratégie 'drop' non implémentée pour colonnes individuelles")

    return cleaned_data

def detect_outliers(data, method='iqr', threshold=1.5):
    """Détecte les valeurs aberrantes"""

    if not hasattr(data, 'dtype') or not hasattr(data.dtype, 'names'):
        return data

    for name in data.dtype.names:
        col_data = data[name]

        if col_data.dtype.kind in 'ifc':  # Numérique
            if method == 'iqr':
                Q1, Q3 = np.percentile(col_data, [25, 75])
                IQR = Q3 - Q1
                lower_bound = Q1 - threshold * IQR
                upper_bound = Q3 + threshold * IQR

                outliers = (col_data < lower_bound) | (col_data > upper_bound)
                n_outliers = np.sum(outliers)

                if n_outliers > 0:
                    print(f"   Colonne '{name}': {n_outliers} outliers détectés")
                    print(f"     Bounds: [{lower_bound:.2f}, {upper_bound:.2f}]")

    return data  # Pas de modification pour cet exemple

def normalize_columns(data, method='zscore'):
    """Normalise les colonnes numériques"""

    if not hasattr(data, 'dtype') or not hasattr(data.dtype, 'names'):
        return data

    normalized_data = data.copy()

    for name in data.dtype.names:
        col_data = data[name]

        if col_data.dtype.kind in 'ifc':  # Numérique
            if method == 'zscore':
                mean_val = np.nanmean(col_data)
                std_val = np.nanstd(col_data)

                if std_val > 0:
                    normalized_data[name] = (col_data - mean_val) / std_val
                    print(f"   Colonne '{name}': normalisée (μ={mean_val:.2f}, σ={std_val:.2f})")

            elif method == 'minmax':
                min_val = np.nanmin(col_data)
                max_val = np.nanmax(col_data)

                if max_val > min_val:
                    normalized_data[name] = (col_data - min_val) / (max_val - min_val)
                    print(f"   Colonne '{name}': normalisée minmax [{min_val:.2f}, {max_val:.2f}]")

    return normalized_data

# Test du pipeline
pipeline = create_data_cleaning_pipeline()

# Ajout des étapes
pipeline.add_step('missing_values', detect_and_handle_missing_values, strategy='mean')
pipeline.add_step('outliers', detect_outliers, method='iqr', threshold=1.5)
pipeline.add_step('normalization', normalize_columns, method='zscore')

# Données de test avec problèmes
test_data = np.array([
    (1, 'Alice', 25.0, 45000.0, 85.0),
    (2, 'Bob', np.nan, 52000.0, 78.0),
    (3, 'Charlie', 35.0, np.nan, 92.0),
    (4, '', 28.0, 55000.0, np.nan),
    (5, 'Eve', 32.0, 47000.0, 76.0),
    (6, 'Frank', 150.0, 60000.0, 88.0)  # Outlier âge
], dtype=[('id', 'i4'), ('name', 'U10'), ('age', 'f8'),
         ('salary', 'f8'), ('score', 'f8')])

print("=== TEST PIPELINE DE NETTOYAGE ===")
print("Données brutes:")
for row in test_data:
    print(f"  {row}")

# Exécution du pipeline
clean_data = pipeline.execute(test_data)

if clean_data is not None:
    print("\nDonnées nettoyées:")
    for row in clean_data:
        print(f"  {row}")

    print("
Logs du pipeline:")
    for log_entry in pipeline.logs[-10:]:  # Derniers 10 logs
        print(f"  {log_entry}")
```

---

## 🎉 CONCLUSION

**La lecture CSV avec NumPy est un équilibre délicat** entre puissance, flexibilité et robustesse. np.genfromtxt() offre les fonctionnalités les plus complètes pour gérer les cas réels complexes.

**Règle d'or :**
- **np.genfromtxt()** pour les données réelles complexes
- **Validation systématique** avant traitement
- **Gestion d'erreurs** robuste et informative
- **Optimisation** selon les contraintes de performance

---

## 📋 POINTS CLÉS À RETENIR

### **np.genfromtxt() :**
✅ **Gestion automatique** des valeurs manquantes
✅ **Types mixtes** avec spécification dtype
✅ **Noms de colonnes** pour données structurées
✅ **Options avancées** : skiprows, usecols, comments
✅ **Robustesse** face aux données réelles

### **Gestion des données manquantes :**
✅ **filling_values** pour remplacer les valeurs manquantes
✅ **missing_values** pour détecter différents formats
✅ **usemask=True** pour tracking des valeurs manquantes
✅ **np.isnan()** pour détecter les NaN

### **Optimisations :**
✅ **skip_header** pour ignorer les en-têtes
✅ **usecols** pour sélectionner des colonnes
✅ **dtype=None** pour inférence automatique des types
✅ **Chargement par chunks** pour gros fichiers

### **Bonnes pratiques :**
✅ **Validation systématique** des données chargées
✅ **Détection automatique** des délimiteurs et encodages
✅ **Gestion d'erreurs** avec try/except robuste
✅ **Logging** des opérations de chargement
✅ **Tests unitaires** pour les pipelines de données

### **Cas d'usage courants :**
✅ **Datasets ML** : features, labels, métadonnées
✅ **Données temporelles** : séries avec timestamps
✅ **Données clients** : profils avec valeurs manquantes
✅ **Capteurs IoT** : streams avec données irrégulières
✅ **Logs système** : fichiers avec formats variables
