# 14.1 Interopérabilité Avancée avec Pandas

## Introduction

**L'interopérabilité entre NumPy et Pandas permet de combiner la puissance des deux écosystèmes.** NumPy excelle dans les calculs vectorisés tandis que Pandas offre une manipulation de données tabulaires riche.

## 🎯 Qu'est-ce que l'Interopérabilité Avancée NumPy/Pandas ?

**L'interopérabilité avancée comprend des techniques sophistiquées pour échanger efficacement des données** : conversions optimisées, opérations mixtes, gestion des types hétérogènes, et pipelines intégrés.

### 📝 Objectifs de l'Interopérabilité :
- **Convertir efficacement** entre DataFrames et arrays
- **Combiner les forces** de chaque bibliothèque
- **Optimiser les performances** des échanges
- **Gérer les types complexes** et les données manquantes
- **Créer des pipelines** intégrés et maintenables

### 💡 Avantages de la Combinaison :
- **Pandas** : Manipulation tabulaire, indexation, groupby
- **NumPy** : Calculs vectorisés, algèbre linéaire, statistiques
- **Performance optimale** : Chaque outil pour sa spécialité
- **Flexibilité maximale** : Choix du meilleur outil par tâche
- **Écosystème complet** : Toutes les fonctionnalités disponibles

## 🔄 Conversions Avancées entre NumPy et Pandas

### **Conversions Optimisées et Gestion Mémoire**

```python
print("=== CONVERSIONS AVANCÉES NUMPY ↔ PANDAS ===")

import numpy as np
import pandas as pd
import time

def advanced_conversions():
    """Conversions avancées avec optimisation mémoire"""

    print("CONVERSIONS OPTIMISÉES NUMPY ↔ PANDAS")
    print("=" * 50)

    # 1. Conversion basique avec monitoring mémoire
    np.random.seed(42)
    large_array = np.random.rand(100000, 10)

    print(f"Array NumPy: {large_array.shape}, {large_array.dtype}")
    print(".2f")

    # Conversion avec colonnes nommées
    columns = [f'feature_{i}' for i in range(10)]
    df_from_numpy = pd.DataFrame(large_array, columns=columns)

    print(f"DataFrame Pandas: {df_from_numpy.shape}")
    print(".2f")

    # 2. Conversion avec types spécifiques
    print("\nCONVERSION AVEC TYPES SPÉCIFIQUES:")

    # Données mixtes simulées
    mixed_data = np.column_stack([
        np.random.rand(1000),                    # Float64
        np.random.randint(0, 100, 1000),         # Int32
        np.random.choice(['A', 'B', 'C'], 1000), # String
        np.random.choice([True, False], 1000)    # Bool
    ])

    # Dictionnaire de types pour conversion optimisée
    dtype_dict = {
        'col_0': 'float32',     # Réduction précision float
        'col_1': 'int16',       # Réduction précision int
        'col_2': 'category',    # Catégoriel pour strings répétés
        'col_3': 'bool'         # Bool optimisé
    }

    df_mixed = pd.DataFrame(mixed_data, columns=['col_0', 'col_1', 'col_2', 'col_3'])

    # Application des types optimisés
    for col, dtype in dtype_dict.items():
        if dtype == 'category' and df_mixed[col].dtype == 'object':
            df_mixed[col] = df_mixed[col].astype('category')
        else:
            df_mixed[col] = df_mixed[col].astype(dtype)

    print("Types optimisés appliqués:")
    print(df_mixed.dtypes)
    print(".2f")

    # 3. Conversion avec index personnalisé
    print("\nCONVERSION AVEC INDEX PERSONNALISÉ:")

    # Index temporel
    dates = pd.date_range('2023-01-01', periods=1000, freq='D')
    df_with_index = pd.DataFrame(large_array[:1000, :5],
                                index=dates,
                                columns=['A', 'B', 'C', 'D', 'E'])

    print(f"DataFrame avec index temporel: {df_with_index.shape}")
    print(f"Index type: {type(df_with_index.index)}")
    print(f"Période: {df_with_index.index[0]} à {df_with_index.index[-1]}")

    # 4. Conversion partielle (sous-ensemble)
    print("\nCONVERSION PARTIELLE:")

    # Sélection de colonnes spécifiques
    selected_columns = ['feature_0', 'feature_2', 'feature_4']
    partial_df = df_from_numpy[selected_columns]

    # Conversion partielle vers NumPy
    partial_array = partial_df.values

    print(f"Conversion partielle: {len(selected_columns)} colonnes")
    print(f"Shape original: {df_from_numpy.shape}")
    print(f"Shape partiel: {partial_array.shape}")

    # 5. Conversion avec préservation des NaN
    print("\nCONVERSION AVEC VALEURS MANQUANTES:")

    # Simulation de données avec NaN
    data_with_nan = large_array.copy()
    nan_mask = np.random.rand(*data_with_nan.shape) < 0.05  # 5% NaN
    data_with_nan[nan_mask] = np.nan

    df_with_nan = pd.DataFrame(data_with_nan, columns=columns)

    # Conversion retour avec gestion NaN
    array_back = df_with_nan.values  # Préserve les NaN

    nan_count_original = np.sum(np.isnan(data_with_nan))
    nan_count_converted = np.sum(np.isnan(array_back))

    print("Gestion des valeurs manquantes:")
    print(f"  NaN originaux: {nan_count_original}")
    print(f"  NaN après conversion: {nan_count_converted}")
    print(f"  NaN préservés: {nan_count_original == nan_count_converted}")

    # 6. Benchmark des méthodes de conversion
    print("\nBENCHMARK DES CONVERSIONS:")

    sizes = [10000, 50000, 100000]

    for size in sizes:
        test_array = np.random.rand(size, 5)

        # Méthode 1: Conversion directe
        start = time.time()
        test_df = pd.DataFrame(test_array)
        time_direct = time.time() - start

        # Méthode 2: Conversion avec types spécifiés
        start = time.time()
        test_df_typed = pd.DataFrame(test_array).astype(np.float32)
        time_typed = time.time() - start

        # Méthode 3: Conversion avec colonnes nommées
        start = time.time()
        test_df_named = pd.DataFrame(test_array,
                                   columns=[f'col_{i}' for i in range(5)])
        time_named = time.time() - start

        print("7")
        print(".6f")
        print(".6f")
        print(".6f")

advanced_conversions()
```

### **Gestion des Types de Données Hétérogènes**

```python
print("=== GESTION DES TYPES HÉTÉROGÈNES ===")

def heterogeneous_data_handling():
    """Gestion avancée des types de données mixtes"""

    print("GESTION DES DONNÉES HÉTÉROGÈNES")
    print("=" * 50)

    # 1. DataFrame avec types mixtes
    print("DATAFRAME AVEC TYPES MIXTES:")

    # Simulation de données réalistes
    np.random.seed(42)
    n_samples = 5000

    # Données hétérogènes
    data_dict = {
        'id': np.arange(n_samples),                                    # Int64
        'timestamp': pd.date_range('2023-01-01', periods=n_samples), # Datetime
        'category': np.random.choice(['A', 'B', 'C', 'D'], n_samples), # Category
        'score': np.random.rand(n_samples),                          # Float64
        'count': np.random.poisson(5, n_samples),                   # Int32
        'flag': np.random.choice([True, False], n_samples),         # Bool
        'text': [f'text_{i}' for i in range(n_samples)]             # String
    }

    df_heterogeneous = pd.DataFrame(data_dict)

    print("Types de données hétérogènes:")
    print(df_heterogeneous.dtypes)
    print(".2f")

    # 2. Optimisation des types
    print("\nOPTIMISATION DES TYPES:")

    # Analyse de la distribution des valeurs
    print("Analyse des catégories:")
    category_counts = df_heterogeneous['category'].value_counts()
    print(category_counts)

    # Conversion en category (mémoire optimisée)
    df_optimized = df_heterogeneous.copy()
    df_optimized['category'] = df_optimized['category'].astype('category')

    # Optimisation des numériques
    df_optimized['score'] = df_optimized['score'].astype(np.float32)
    df_optimized['count'] = df_optimized['count'].astype(np.int16)
    df_optimized['id'] = df_optimized['id'].astype(np.int32)

    print("Types après optimisation:")
    print(df_optimized.dtypes)
    print(".2f")

    memory_reduction = (df_heterogeneous.memory_usage(deep=True).sum() -
                       df_optimized.memory_usage(deep=True).sum())
    memory_reduction_mb = memory_reduction / 1024 / 1024

    print(".2f")

    # 3. Conversion sélective vers NumPy
    print("\nCONVERSION SÉLECTIVE VERS NUMPY:")

    # Sélection des colonnes numériques
    numeric_columns = df_optimized.select_dtypes(include=[np.number]).columns
    categorical_columns = df_optimized.select_dtypes(include=['category']).columns

    print(f"Colonnes numériques: {list(numeric_columns)}")
    print(f"Colonnes catégorielles: {list(categorical_columns)}")

    # Conversion des numériques
    numeric_array = df_optimized[numeric_columns].values
    print(f"Array numérique: {numeric_array.shape}, {numeric_array.dtype}")

    # Encodage des catégorielles (One-hot ou Label)
    if len(categorical_columns) > 0:
        # Label encoding simple
        from sklearn.preprocessing import LabelEncoder
        le = LabelEncoder()
        categorical_encoded = le.fit_transform(df_optimized['category'])
        categorical_array = categorical_encoded.reshape(-1, 1)

        print(f"Array catégoriel encodé: {categorical_array.shape}")

        # Concaténation
        full_array = np.hstack([numeric_array, categorical_array])
        print(f"Array complet: {full_array.shape}")

    # 4. Gestion des dates et timestamps
    print("\nGESTION DES DATES ET TIMESTAMPS:")

    # Extraction de features temporelles
    df_temporal = df_optimized.copy()

    # Features temporelles NumPy
    timestamps = df_temporal['timestamp'].values.astype('datetime64[ns]')
    timestamps_np = timestamps.view('int64')

    # Extraction de features
    df_temporal['hour'] = df_temporal['timestamp'].dt.hour
    df_temporal['day_of_week'] = df_temporal['timestamp'].dt.dayofweek
    df_temporal['month'] = df_temporal['timestamp'].dt.month

    # Conversion en array NumPy
    temporal_features = df_temporal[['hour', 'day_of_week', 'month']].values
    print(f"Features temporelles: {temporal_features.shape}")

    # 5. Gestion des strings et textes
    print("\nGESTION DES STRINGS ET TEXTES:")

    # Analyse des textes
    text_lengths = df_optimized['text'].str.len()
    print(f"Longueurs de texte - Min: {text_lengths.min()}, Max: {text_lengths.max()}, Moy: {text_lengths.mean():.1f}")

    # Encodage simple des textes (longueur ou hash)
    df_text = df_optimized.copy()
    df_text['text_length'] = text_lengths
    df_text['text_hash'] = df_text['text'].apply(hash)

    # Conversion vers NumPy
    text_features = df_text[['text_length', 'text_hash']].values
    print(f"Features textuelles: {text_features.shape}, {text_features.dtype}")

heterogeneous_data_handling()
```

## 🎭 Opérations Mixtes Optimisées NumPy/Pandas

### **Pipelines de Traitement Intégrés**

```python
print("=== PIPELINES DE TRAITEMENT INTÉGRÉS ===")

def integrated_processing_pipelines():
    """Pipelines intégrés combinant NumPy et Pandas"""

    print("PIPELINES INTÉGRÉS NUMPY/PANDAS")
    print("=" * 50)

    # 1. Pipeline de prétraitement complet
    print("PIPELINE DE PRÉTRAITEMENT COMPLET:")

    # Génération de données réalistes
    np.random.seed(42)
    n_samples = 10000

    # Données brutes simulées
    raw_data = {
        'age': np.random.normal(35, 10, n_samples).clip(18, 80),
        'income': np.random.exponential(50000, n_samples),
        'score': np.random.beta(2, 2, n_samples) * 100,
        'category': np.random.choice(['Low', 'Medium', 'High'], n_samples),
        'flag': np.random.choice([0, 1], n_samples)
    }

    df_raw = pd.DataFrame(raw_data)

    # Ajout de bruit et NaN
    nan_mask = np.random.rand(n_samples, len(raw_data)) < 0.03
    for i, col in enumerate(df_raw.columns):
        if df_raw[col].dtype in ['float64', 'int64']:
            df_raw.loc[nan_mask[:, i], col] = np.nan

    print(f"Données brutes: {df_raw.shape}")
    print(".1f")

    # Pipeline intégré
    def preprocessing_pipeline(df):
        """Pipeline complet de prétraitement"""

        df_processed = df.copy()
        processing_steps = []

        # Étape 1: Gestion des NaN (Pandas)
        nan_before = df_processed.isnull().sum().sum()

        for col in df_processed.columns:
            if df_processed[col].dtype in ['float64', 'int64']:
                # Imputation par médiane (robuste)
                median_val = df_processed[col].median()
                df_processed[col].fillna(median_val, inplace=True)

        nan_after = df_processed.isnull().sum().sum()
        processing_steps.append(f"NaN traités: {nan_before} → {nan_after}")

        # Étape 2: Encodage catégoriel (Pandas)
        categorical_cols = df_processed.select_dtypes(include=['object']).columns

        for col in categorical_cols:
            # Label encoding simple
            unique_vals = df_processed[col].unique()
            mapping = {val: idx for idx, val in enumerate(unique_vals)}
            df_processed[col] = df_processed[col].map(mapping)

        if categorical_cols:
            processing_steps.append(f"Catégorielles encodées: {list(categorical_cols)}")

        # Étape 3: Normalisation (NumPy)
        numeric_cols = df_processed.select_dtypes(include=[np.number]).columns

        if len(numeric_cols) > 0:
            # Extraction NumPy pour calculs vectorisés
            numeric_data = df_processed[numeric_cols].values

            # Standardisation Z-score
            means = np.mean(numeric_data, axis=0)
            stds = np.std(numeric_data, axis=0)

            # Évite division par zéro
            stds = np.where(stds == 0, 1, stds)

            normalized_data = (numeric_data - means) / stds

            # Remise dans DataFrame
            df_processed[numeric_cols] = normalized_data

            processing_steps.append(f"Normalisation: {len(numeric_cols)} colonnes")

        # Étape 4: Feature engineering (mixte)
        # Ajout d'interactions (NumPy)
        if 'age' in df_processed.columns and 'income' in df_processed.columns:
            age_income_interaction = (df_processed['age'].values *
                                    df_processed['income'].values)
            df_processed['age_income_interaction'] = age_income_interaction
            processing_steps.append("Feature engineering: interaction âge×revenus")

        # Ajout de statistiques glissantes (Pandas + NumPy)
        if len(df_processed) > 10:
            # Tri par âge pour analyse
            df_sorted = df_processed.sort_values('age')

            # Moyenne glissante (Pandas)
            df_sorted['score_rolling_mean'] = df_sorted['score'].rolling(10).mean()

            # Remplissage des NaN initiaux
            df_sorted['score_rolling_mean'].fillna(method='bfill', inplace=True)

            df_processed = df_sorted
            processing_steps.append("Statistiques glissantes ajoutées")

        return df_processed, processing_steps

    # Application du pipeline
    df_processed, steps = preprocessing_pipeline(df_raw)

    print("Pipeline appliqué avec succès:")
    for step in steps:
        print(f"  ✓ {step}")

    print(".2f")
    print(f"Shape final: {df_processed.shape}")

    # 2. Pipeline d'analyse statistique
    print("\nPIPELINE D'ANALYSE STATISTIQUE:")

    def statistical_analysis_pipeline(df):
        """Pipeline d'analyse statistique intégré"""

        results = {}

        # Analyse univariée (Pandas + NumPy)
        numeric_cols = df.select_dtypes(include=[np.number]).columns

        univariate_stats = {}
        for col in numeric_cols:
            data = df[col].values
            stats_dict = {
                'mean': np.mean(data),
                'std': np.std(data),
                'min': np.min(data),
                'max': np.max(data),
                'skewness': float(pd.Series(data).skew()),
                'kurtosis': float(pd.Series(data).kurtosis())
            }
            univariate_stats[col] = stats_dict

        results['univariate'] = univariate_stats

        # Analyse bivariée (NumPy)
        if len(numeric_cols) > 1:
            correlation_matrix = np.corrcoef(df[numeric_cols].values.T)

            # Identifier les corrélations fortes
            strong_correlations = []
            for i in range(len(numeric_cols)):
                for j in range(i+1, len(numeric_cols)):
                    corr = correlation_matrix[i, j]
                    if abs(corr) > 0.5:
                        strong_correlations.append({
                            'var1': numeric_cols[i],
                            'var2': numeric_cols[j],
                            'correlation': corr
                        })

            results['correlations'] = strong_correlations

        # Analyse par groupes (Pandas)
        if 'category' in df.columns:
            group_stats = df.groupby('category').agg({
                'age': ['mean', 'std'],
                'income': ['mean', 'std', 'count'],
                'score': ['mean', 'min', 'max']
            })

            results['group_analysis'] = group_stats

        return results

    # Application de l'analyse
    analysis_results = statistical_analysis_pipeline(df_processed)

    print("Analyse statistique terminée:")
    print(f"  Variables analysées: {len(analysis_results['univariate'])}")
    print(f"  Corrélations fortes trouvées: {len(analysis_results.get('correlations', []))}")

    if 'correlations' in analysis_results and analysis_results['correlations']:
        print("  Principales corrélations:")
        for corr in analysis_results['correlations'][:3]:
            print("6")

    # 3. Pipeline de validation
    print("\nPIPELINE DE VALIDATION:")

    def validation_pipeline(original_df, processed_df):
        """Validation des transformations"""

        validation_results = {}

        # Vérification des dimensions
        shape_preserved = original_df.shape[0] == processed_df.shape[0]
        validation_results['shape_preserved'] = shape_preserved

        # Vérification des types
        original_numeric = len(original_df.select_dtypes(include=[np.number]).columns)
        processed_numeric = len(processed_df.select_dtypes(include=[np.number]).columns)

        types_consistent = original_numeric <= processed_numeric
        validation_results['types_consistent'] = types_consistent

        # Vérification des NaN
        original_nan = original_df.isnull().sum().sum()
        processed_nan = processed_df.isnull().sum().sum()

        nan_handled = processed_nan == 0
        validation_results['nan_handled'] = nan_handled

        # Tests statistiques de base
        if len(processed_df.select_dtypes(include=[np.number]).columns) > 0:
            sample_col = processed_df.select_dtypes(include=[np.number]).columns[0]
            data = processed_df[sample_col].values

            # Test de normalité approximatif
            mean_val = np.mean(data)
            std_val = np.std(data)

            # Pour données normalisées, moyenne ~0, écart-type ~1
            normalization_check = abs(mean_val) < 0.1 and abs(std_val - 1) < 0.1
            validation_results['normalization_check'] = normalization_check

        return validation_results

    # Validation
    validation_results = validation_pipeline(df_raw, df_processed)

    print("Validation des transformations:")
    for check, result in validation_results.items():
        status = "✅" if result else "❌"
        print(f"  {status} {check.replace('_', ' ').title()}")

integrated_processing_pipelines()
```

### **Optimisation des Performances Mixtes**

```python
print("=== OPTIMISATION DES PERFORMANCES MIXTES ===")

def performance_optimization():
    """Optimisation des performances dans les workflows mixtes"""

    print("OPTIMISATION PERFORMANCES NUMPY/PANDAS")
    print("=" * 50)

    # 1. Benchmark des opérations courantes
    print("BENCHMARK DES OPÉRATIONS COURANTES:")

    sizes = [10000, 50000, 100000]

    for size in sizes:
        print(f"\nTaille: {size:,} lignes")

        # Données de test
        df_test = pd.DataFrame({
            'A': np.random.rand(size),
            'B': np.random.rand(size),
            'C': np.random.rand(size),
            'group': np.random.choice(['X', 'Y', 'Z'], size)
        })

        # Test 1: Addition simple
        # Méthode Pandas
        start = time.time()
        result_pandas = df_test['A'] + df_test['B']
        time_pandas = time.time() - start

        # Méthode NumPy
        start = time.time()
        result_numpy = df_test[['A', 'B']].values.sum(axis=1)
        time_numpy = time.time() - start

        print("Addition A+B:")
        print(".6f")
        print(".6f")
        print(".2f")

        # Test 2: Opération conditionnelle
        # Méthode Pandas
        start = time.time()
        result_pandas_cond = df_test['A'].where(df_test['A'] > 0.5, df_test['B'])
        time_pandas_cond = time.time() - start

        # Méthode NumPy
        start = time.time()
        data_np = df_test[['A', 'B']].values
        result_numpy_cond = np.where(data_np[:, 0] > 0.5, data_np[:, 0], data_np[:, 1])
        time_numpy_cond = time.time() - start

        print("Opération conditionnelle:")
        print(".6f")
        print(".6f")
        print(".2f")

        # Test 3: Groupby et agrégation
        # Méthode Pandas (native)
        start = time.time()
        result_groupby = df_test.groupby('group')['A'].mean()
        time_groupby = time.time() - start

        # Méthode NumPy (manuelle)
        start = time.time()
        groups = df_test['group'].values
        values = df_test['A'].values

        unique_groups = np.unique(groups)
        means_numpy = []

        for group in unique_groups:
            mask = groups == group
            means_numpy.append(np.mean(values[mask]))

        result_numpy_groupby = dict(zip(unique_groups, means_numpy))
        time_numpy_groupby = time.time() - start

        print("Groupby mean:")
        print(".6f")
        print(".6f")
        print(".2f")

    # 2. Optimisations spécifiques
    print("\nOPTIMISATIONS SPÉCIFIQUES:")

    # Optimisation 1: Conversion intelligente
    large_df = pd.DataFrame(np.random.rand(50000, 5), columns=['A', 'B', 'C', 'D', 'E'])

    print("Optimisation des conversions:")

    # Conversion standard
    start = time.time()
    array_std = large_df.values
    time_std = time.time() - start

    # Conversion optimisée (si applicable)
    start = time.time()
    if hasattr(large_df, '_mgr'):  # Version Pandas récente
        array_opt = large_df.to_numpy()  # Méthode optimisée
    else:
        array_opt = large_df.values
    time_opt = time.time() - start

    print(".6f")
    print(".6f")
    print(".2f")

    # Optimisation 2: Évite les copies inutiles
    print("
Évitement des copies:")

    # Mauvaise approche (copies multiples)
    start = time.time()
    result_bad = large_df.copy()
    result_bad['F'] = result_bad['A'] * 2
    result_bad['G'] = result_bad['B'] + result_bad['C']
    result_bad = result_bad[['F', 'G']]  # Nouvelle copie
    time_bad = time.time() - start

    # Bonne approche (opérations in-place quand possible)
    start = time.time()
    # Utilise eval() pour opérations vectorisées sans copies intermédiaires
    result_good = large_df.eval('F = A * 2').eval('G = B + C')[['F', 'G']]
    time_good = time.time() - start

    print("Opérations multiples:")
    print(".6f")
    print(".6f")
    print(".2f")

    # Optimisation 3: Indexation optimisée
    print("
Indexation optimisée:")

    # Indexation Pandas standard
    start = time.time()
    subset_pandas = large_df.loc[large_df['A'] > 0.5, ['A', 'B', 'C']]
    time_pandas_idx = time.time() - start

    # Indexation NumPy + reconstruction
    start = time.time()
    data_np = large_df[['A', 'B', 'C']].values
    mask = data_np[:, 0] > 0.5
    subset_numpy = pd.DataFrame(data_np[mask], columns=['A', 'B', 'C'])
    time_numpy_idx = time.time() - start

    print("Indexation conditionnelle:")
    print(".6f")
    print(".6f")
    print(".2f")

    # 3. Recommandations par scénario
    print("\nRECOMMANDATIONS PAR SCÉNARIO:")
    print("=" * 40)

    scenarios = {
        "Calculs vectorisés simples": "NumPy pur (2-10x plus rapide)",
        "Manipulations tabulaires": "Pandas natif (plus expressif)",
        "Groupby complexes": "Pandas (optimisé pour ces opérations)",
        "Algèbre linéaire": "NumPy (fonctions BLAS/LAPACK)",
        "Séries temporelles": "Pandas (index temporel optimisé)",
        "Données hétérogènes": "Pandas (types mixtes gérés)",
        "Big Data": "Dask (extension distribuée)",
        "Machine Learning": "NumPy pour features, Pandas pour preprocessing"
    }

    for scenario, recommendation in scenarios.items():
        print("35")

performance_optimization()
```

---

## 🎯 GUIDE DE CHOIX : Quand Utiliser Quelle Approche ?

### **Choisissez Pandas quand :**
- **Données tabulaires** avec index et colonnes nommées
- **Opérations groupby** et agrégations complexes
- **Séries temporelles** avec index datetime
- **Données manquantes** à gérer élégamment
- **Types hétérogènes** (string, numeric, categorical)
- **Exploration interactive** des données

### **Choisissez NumPy quand :**
- **Calculs vectorisés** massivement parallèles
- **Algèbre linéaire** et matrices denses
- **Statistiques** sur arrays homogènes
- **Performance critique** et optimisation mémoire
- **Intégration** avec bibliothèques scientifiques
- **Données numériques** pures sans métadonnées

### **Choisissez l'approche mixte quand :**
- **Pipelines complexes** combinant exploration et calcul
- **Prétraitement** suivi d'algorithmes numériques
- **Validation** nécessitant visualisation et calculs
- **Prototypage rapide** avant optimisation
- **Équilibre** entre expressivité et performance

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : Conversions Inutiles**

```python
print("=== PIÈGE : CONVERSIONS INUTILES ===")

# ❌ MAUVAIS : Conversions aller-retour inutiles
df = pd.DataFrame(np.random.rand(1000, 5), columns=['A', 'B', 'C', 'D', 'E'])

for i in range(100):
    # Conversion Pandas -> NumPy
    data_np = df.values

    # Calcul simple
    result_np = data_np ** 2 + np.sin(data_np)

    # Conversion NumPy -> Pandas (inutile!)
    df = pd.DataFrame(result_np, columns=df.columns)

print("Conversions inutiles créent des copies mémoire coûteuses")

# ✅ BON : Travaille dans le même écosystème
df = pd.DataFrame(np.random.rand(1000, 5), columns=['A', 'B', 'C', 'D', 'E'])

# Utilise les méthodes Pandas pour les opérations simples
df_result = df ** 2 + np.sin(df)  # Broadcasting automatique

# Conversion uniquement si nécessaire pour algorithmes NumPy
if need_numpy_algorithm:
    data_np = df_result.values
    final_result = numpy_algorithm(data_np)

print("Minimise les conversions entre écosystèmes")
```

### **Erreur #2 : Types Non Optimisés**

```python
print("=== PIÈGE : TYPES NON OPTIMISÉS ===")

# ❌ MAUVAIS : Types par défaut non optimisés
df_bad = pd.DataFrame({
    'id': list(range(100000)),              # Liste Python (lent)
    'score': [1.0] * 100000,               # Liste Python (lent)
    'category': ['A'] * 50000 + ['B'] * 50000  # String répétés
})

print("Types inefficaces:")
print(df_bad.dtypes)
print(".2f")

# ✅ BON : Types optimisés dès la création
df_good = pd.DataFrame({
    'id': np.arange(100000, dtype=np.int32),                    # NumPy array
    'score': np.ones(100000, dtype=np.float32),                # Float32
    'category': pd.Categorical(['A'] * 50000 + ['B'] * 50000)   # Catégoriel
})

print("Types optimisés:")
print(df_good.dtypes)
print(".2f")

memory_saving = (df_bad.memory_usage(deep=True).sum() -
                df_good.memory_usage(deep=True).sum()) / 1024 / 1024

print(".2f")
```

### **Erreur #3 : Indexation Inefficace**

```python
print("=== PIÈGE : INDEXATION INEFFICACE ===")

df = pd.DataFrame(np.random.rand(10000, 3), columns=['A', 'B', 'C'])

# ❌ MAUVAIS : Boucles explicites lentes
result_bad = []
for i in range(len(df)):
    if df.iloc[i, 0] > 0.5:  # Accès scalaire lent
        result_bad.append(df.iloc[i, 1] + df.iloc[i, 2])

result_bad = pd.Series(result_bad)

# ✅ BON : Opérations vectorielles
mask = df['A'] > 0.5                    # Masque vectoriel
result_good = df.loc[mask, 'B'] + df.loc[mask, 'C']  # Opération vectorielle

print("Indexation inefficace vs vectorielle:")
print(f"  Longueur résultat: {len(result_bad)}")

# Performance
import time
start = time.time()
for _ in range(100):
    mask = df['A'] > 0.5
    result = df.loc[mask, 'B'] + df.loc[mask, 'C']
time_good = time.time() - start

print(".4f")
print("Évite les boucles explicites sur DataFrames")
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Pipeline de Machine Learning Complet**

```python
print("=== EXERCICE : PIPELINE ML COMPLET ===")

def complete_ml_pipeline():
    """Pipeline complet de machine learning avec NumPy/Pandas"""

    print("PIPELINE MACHINE LEARNING COMPLET")
    print("=" * 50)

    # 1. Génération de données réalistes
    np.random.seed(42)
    n_samples = 10000

    # Features
    age = np.random.normal(35, 10, n_samples).clip(18, 70)
    income = np.random.exponential(40000, n_samples) + age * 500
    education_years = np.random.normal(12, 3, n_samples).clip(0, 20)
    experience_years = np.random.normal(10, 5, n_samples).clip(0, 40)

    # Variable cible (salaire prédit)
    true_coefficients = np.array([800, 2.5, 1500, 1200])
    noise = np.random.normal(0, 5000, n_samples)

    salary = (true_coefficients[0] +
             true_coefficients[1] * age +
             true_coefficients[2] * education_years +
             true_coefficients[3] * experience_years + noise)

    # Création DataFrame
    df_data = pd.DataFrame({
        'age': age,
        'income': income,
        'education_years': education_years,
        'experience_years': experience_years,
        'salary': salary
    })

    # Ajout de variables catégorielles
    df_data['education_level'] = pd.cut(df_data['education_years'],
                                       bins=[0, 9, 12, 16, 20],
                                       labels=['Primaire', 'Secondaire', 'Bac+3', 'Bac+5'])

    df_data['income_bracket'] = pd.qcut(df_data['income'],
                                       q=3,
                                       labels=['Faible', 'Moyen', 'Élevé'])

    print(f"Dataset généré: {df_data.shape}")
    print(".2f")

    # 2. Prétraitement avancé (Pandas + NumPy)
    print("
2. PRÉTRAITEMENT AVANCÉ")

    def advanced_preprocessing(df):
        """Prétraitement avancé combinant Pandas et NumPy"""

        df_processed = df.copy()

        # Gestion des valeurs aberrantes (NumPy)
        numeric_cols = ['age', 'income', 'education_years', 'experience_years', 'salary']

        for col in numeric_cols:
            data = df_processed[col].values

            # Détection d'outliers avec IQR
            Q1, Q3 = np.percentile(data, [25, 75])
            IQR = Q3 - Q1
            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR

            # Winsorisation
            df_processed[col] = np.clip(data, lower_bound, upper_bound)

        # Encodage des catégorielles (Pandas)
        categorical_cols = ['education_level', 'income_bracket']

        for col in categorical_cols:
            # One-hot encoding avec gestion des NaN
            dummies = pd.get_dummies(df_processed[col], prefix=col, dummy_na=True)
            df_processed = pd.concat([df_processed, dummies], axis=1)
            df_processed.drop(col, axis=1, inplace=True)

        # Feature engineering (mixte)
        # Interactions polynomiales (NumPy)
        age_edu = df_processed['age'].values * df_processed['education_years'].values
        exp_income = df_processed['experience_years'].values / (df_processed['income'].values + 1)

        df_processed['age_education_interaction'] = age_edu
        df_processed['experience_income_ratio'] = exp_income

        # Statistiques dérivées (Pandas)
        df_processed['education_zscore'] = (df_processed['education_years'] -
                                          df_processed['education_years'].mean()) / df_processed['education_years'].std()

        # Normalisation (NumPy)
        features_to_scale = ['age', 'income', 'education_years', 'experience_years',
                           'age_education_interaction', 'experience_income_ratio']

        for col in features_to_scale:
            if col in df_processed.columns:
                data = df_processed[col].values
                df_processed[col] = (data - np.mean(data)) / (np.std(data) + 1e-8)

        return df_processed

    # Application du prétraitement
    df_processed = advanced_preprocessing(df_data)

    print(f"Après prétraitement: {df_processed.shape}")
    print(".2f")

    # 3. Modèle de régression (NumPy)
    print("
3. MODÈLE DE RÉGRESSION")

    def numpy_linear_regression(X, y, learning_rate=0.01, n_epochs=1000):
        """Régression linéaire implémentée avec NumPy"""

        # Ajout du biais
        X_bias = np.column_stack([np.ones(len(X)), X])

        # Initialisation
        n_features = X_bias.shape[1]
        weights = np.random.randn(n_features) * 0.01

        # Historique pour monitoring
        losses = []

        for epoch in range(n_epochs):
            # Prédictions
            y_pred = X_bias @ weights

            # Erreur
            error = y_pred - y

            # Gradient
            gradient = (X_bias.T @ error) / len(X)

            # Mise à jour
            weights -= learning_rate * gradient

            # Loss (MSE)
            loss = np.mean(error ** 2)
            losses.append(loss)

            if epoch % 100 == 0:
                print(".6f")

        return weights, losses

    # Préparation des données pour le modèle
    target_col = 'salary'
    feature_cols = [col for col in df_processed.columns
                   if col != target_col and df_processed[col].dtype in ['float64', 'int64', 'uint8']]

    X_model = df_processed[feature_cols].values
    y_model = df_processed[target_col].values

    print(f"Features pour le modèle: {len(feature_cols)}")
    print(f"Shape X: {X_model.shape}, y: {y_model.shape}")

    # Entraînement
    weights, losses = numpy_linear_regression(X_model, y_model,
                                            learning_rate=0.001,
                                            n_epochs=500)

    print("
Modèle entraîné:")
    print(f"  Poids trouvés: {weights[:5]}... (total: {len(weights)})")
    print(".6f")

    # 4. Évaluation et analyse (mixte)
    print("
4. ÉVALUATION ET ANALYSE")

    def model_evaluation(X, y, weights):
        """Évaluation complète du modèle"""

        # Prédictions
        X_bias = np.column_stack([np.ones(len(X)), X])
        y_pred = X_bias @ weights

        # Métriques (NumPy)
        mse = np.mean((y_pred - y) ** 2)
        rmse = np.sqrt(mse)
        mae = np.mean(np.abs(y_pred - y))
        r2 = 1 - np.var(y - y_pred) / np.var(y)

        # Analyse des résidus (Pandas)
        residuals = y - y_pred
        df_residuals = pd.DataFrame({
            'residuals': residuals,
            'predictions': y_pred,
            'actual': y
        })

        # Statistiques des résidus
        residual_stats = {
            'mean': np.mean(residuals),
            'std': np.std(residuals),
            'skewness': float(pd.Series(residuals).skew()),
            'kurtosis': float(pd.Series(residuals).kurtosis())
        }

        return {
            'mse': mse,
            'rmse': rmse,
            'mae': mae,
            'r2': r2,
            'residual_stats': residual_stats,
            'predictions': y_pred,
            'residuals': residuals
        }

    # Évaluation
    evaluation_results = model_evaluation(X_model, y_model, weights)

    print("Métriques de performance:")
    print(".6f")
    print(".6f")
    print(".6f")
    print(".3f")

    print("
Analyse des résidus:")
    res_stats = evaluation_results['residual_stats']
    print(".6f")
    print(".6f")

    # 5. Validation croisée (Pandas + NumPy)
    print("
5. VALIDATION CROISÉE")

    def cross_validation_numpy(X, y, k_folds=5, **model_params):
        """Validation croisée avec NumPy"""

        n_samples = len(X)
        fold_size = n_samples // k_folds

        scores = []

        for fold in range(k_folds):
            # Indices pour ce fold
            test_start = fold * fold_size
            test_end = (fold + 1) * fold_size if fold < k_folds - 1 else n_samples

            # Split
            test_indices = np.arange(test_start, test_end)
            train_indices = np.concatenate([
                np.arange(0, test_start),
                np.arange(test_end, n_samples)
            ])

            X_train_fold = X[train_indices]
            y_train_fold = y[train_indices]
            X_test_fold = X[test_indices]
            y_test_fold = y[test_indices]

            # Entraînement sur ce fold
            weights_fold, _ = numpy_linear_regression(X_train_fold, y_train_fold,
                                                    **model_params)

            # Évaluation
            X_test_bias = np.column_stack([np.ones(len(X_test_fold)), X_test_fold])
            y_pred_fold = X_test_bias @ weights_fold

            fold_r2 = 1 - np.var(y_test_fold - y_pred_fold) / np.var(y_test_fold)
            scores.append(fold_r2)

            print(".3f")

        return np.array(scores)

    # Validation croisée
    cv_scores = cross_validation_numpy(X_model, y_model,
                                     k_folds=5,
                                     learning_rate=0.001,
                                     n_epochs=200)

    print("
Validation croisée:")
    print(".3f")
    print(".3f")

    # 6. Rapport final
    print("
RAPPORT FINAL")
    print("=" * 30)
    print("Pipeline ML complet terminé avec succès !")
    print("
Composants utilisés:")
    print("• Pandas: Manipulation tabulaire, encodage catégoriel")
    print("• NumPy: Calculs vectorisés, algèbre linéaire, statistiques")
    print("• Combinaison: Prétraitement avancé, feature engineering")
    print("• Résultats: Modèle entraîné, évalué et validé")

    print("
Points clés:")
    print(f"• Dataset: {df_data.shape} → {df_processed.shape}")
    print(f"• Features créées: {len(feature_cols)}")
    print(".3f")
    print(".3f")

complete_ml_pipeline()
```

---

## 🎉 CONCLUSION

**L'interopérabilité avancée entre NumPy et Pandas permet de créer des workflows complets** combinant la puissance de manipulation de données de Pandas avec les performances de calcul de NumPy.

**Règle d'or :**
- **Choisis l'outil approprié** pour chaque tâche
- **Minimise les conversions** entre écosystèmes
- **Optimise les types** dès la création des structures
- **Utilise les opérations vectorielles** quand possible
- **Profile régulièrement** pour identifier les goulots

---

## 📋 POINTS CLÉS À RETENIR

### **Conversions :**
✅ **DataFrame.values** : Conversion rapide vers NumPy
✅ **pd.DataFrame(array)** : Construction optimisée
✅ **Types préservés** : Gestion des NaN et types spéciaux
✅ **Index personnalisé** : Conservation des métadonnées
✅ **Conversion partielle** : Sous-ensembles efficaces

### **Types Hétérogènes :**
✅ **Catégoriels** : Mémoire optimisée pour strings répétés
✅ **Types mixtes** : Gestion élégante des données variées
✅ **Encodage intelligent** : One-hot, label, target encoding
✅ **Optimisation mémoire** : Types adaptés aux données
✅ **Validation** : Cohérence des transformations

### **Pipelines Intégrés :**
✅ **Prétraitement** : Nettoyage, encodage, normalisation
✅ **Feature engineering** : Interactions, transformations
✅ **Validation** : Tests et métriques de qualité
✅ **Performance** : Optimisations spécifiques
✅ **Maintenabilité** : Code modulaire et réutilisable

### **Optimisations :**
✅ **Évite les copies** : Opérations in-place quand possible
✅ **Types optimisés** : float32, int16, category
✅ **Indexation efficace** : Masques vectoriels
✅ **Memory mapping** : Pour gros fichiers
✅ **Parallélisation** : Multiprocessing intégré

### **Bonnes Pratiques :**
✅ **Workflows mixtes** : Pandas pour exploration, NumPy pour calculs
✅ **Benchmarking** : Mesure systématique des performances
✅ **Documentation** : Transformations et conversions tracées
✅ **Validation** : Résultats cohérents entre bibliothèques
✅ **Maintenance** : Code adaptable aux changements de données
