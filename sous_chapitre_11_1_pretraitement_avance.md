# 11.1 Prétraitement Avancé des Données avec NumPy

## Introduction

**Le prétraitement avancé des données transforme des données brutes en données exploitables pour l'analyse et le machine learning.** NumPy offre des outils puissants pour nettoyer, normaliser et préparer les données de manière efficace et robuste.

## 🎯 Qu'est-ce que le Prétraitement Avancé ?

**Le prétraitement avancé comprend des techniques sophistiquées pour nettoyer et préparer les données** : gestion intelligente des valeurs manquantes, détection robuste d'outliers, encodage avancé des catégories, et normalisation adaptative.

### 📝 Objectifs du Prétraitement :
- **Nettoyer** : Supprimer ou corriger les données erronées
- **Normaliser** : Harmoniser les échelles des variables
- **Encoder** : Transformer les données catégorielles en numériques
- **Robustifier** : Rendre les traitements résistants aux outliers
- **Optimiser** : Préparer les données pour les algorithmes

### 💡 Importance en Data Science :
- **Qualité des données** : 80% du travail d'un data scientist
- **Performance des modèles** : Données bien préparées = meilleurs résultats
- **Robustesse** : Résistance aux données bruitées ou manquantes
- **Interprétabilité** : Données compréhensibles et analysables

## 🧹 Gestion Avancée des Valeurs Manquantes

### **Stratégies de Remplissage Intelligentes**

```python
print("=== STRATÉGIES AVANCÉES POUR VALEURS MANQUANTES ===")

import numpy as np
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# Génération de données de test avec différents patterns de NaN
np.random.seed(42)
n_samples, n_features = 1000, 5

# Données de base
data = np.random.randn(n_samples, n_features)

# Pattern 1: NaN complètement aléatoires (MCAR)
missing_mask = np.random.rand(n_samples, n_features) < 0.1
data[missing_mask] = np.nan

# Pattern 2: NaN dépendant d'autres variables (MAR)
income = np.random.exponential(50000, n_samples)
age = np.random.normal(35, 10, n_samples)
# Les jeunes ont plus de chances d'avoir des données manquantes
young_mask = age < 25
missing_work = np.random.rand(n_samples) < 0.3
data[young_mask & missing_work, 2] = np.nan  # Variable liée au travail

# Pattern 3: NaN systématiques (MNAR)
# Les personnes avec revenus très élevés ne déclarent pas
high_income_mask = income > 100000
data[high_income_mask, 3] = np.nan

print("Données générées avec patterns de NaN :")
print(f"Shape: {data.shape}")
print(f"NaN par colonne: {np.sum(np.isnan(data), axis=0)}")
print(".1f")

# Fonction de remplissage avancé
def advanced_imputation(data, method='iterative', max_iter=10):
    """Imputation avancée avec plusieurs stratégies"""

    data_filled = data.copy()
    missing_patterns = {}

    for col in range(data.shape[1]):
        missing_mask = np.isnan(data[:, col])

        if not np.any(missing_mask):
            continue

        missing_rate = np.mean(missing_mask)
        missing_patterns[col] = {
            'rate': missing_rate,
            'method_used': method,
            'n_missing': np.sum(missing_mask)
        }

        if method == 'mean':
            fill_value = np.nanmean(data[:, col])
            data_filled[missing_mask, col] = fill_value

        elif method == 'median':
            fill_value = np.nanmedian(data[:, col])
            data_filled[missing_mask, col] = fill_value

        elif method == 'mode':
            # Mode pour données discrètes
            values, counts = np.unique(data[~missing_mask, col], return_counts=True)
            fill_value = values[np.argmax(counts)]
            data_filled[missing_mask, col] = fill_value

        elif method == 'linear_interpolation':
            # Interpolation linéaire (utile pour séries temporelles)
            valid_indices = ~missing_mask
            if np.sum(valid_indices) > 1:
                data_filled[:, col] = np.interp(np.arange(len(data)),
                                              np.where(valid_indices)[0],
                                              data[valid_indices, col])
            else:
                data_filled[missing_mask, col] = np.nanmean(data[:, col])

        elif method == 'knn':
            # Imputation par k-plus proches voisins (simplifié)
            from sklearn.metrics.pairwise import euclidean_distances

            # Calculer distances avec autres colonnes
            other_cols = np.delete(data, col, axis=1)
            valid_rows = ~np.any(np.isnan(other_cols), axis=1)

            if np.sum(valid_rows) > 0:
                distances = euclidean_distances(other_cols[valid_rows], other_cols)

                for idx in np.where(missing_mask)[0]:
                    if np.any(valid_rows):
                        # Trouver le plus proche voisin valide
                        row_distances = distances[idx]
                        valid_distances = row_distances[valid_rows]

                        if len(valid_distances) > 0:
                            nearest_idx = np.argmin(valid_distances)
                            nearest_row = np.where(valid_rows)[0][nearest_idx]
                            data_filled[idx, col] = data[nearest_row, col]
                        else:
                            data_filled[idx, col] = np.nanmean(data[:, col])
                    else:
                        data_filled[idx, col] = np.nanmean(data[:, col])

        elif method == 'iterative':
            # Imputation itérative simple
            for iteration in range(max_iter):
                for col_iter in range(data.shape[1]):
                    if col_iter != col:  # Ne pas s'imputer soi-même
                        missing_col_mask = np.isnan(data_filled[:, col])
                        if np.any(missing_col_mask):
                            # Utiliser corrélation avec autre colonne
                            other_col = data_filled[:, col_iter]
                            if not np.any(np.isnan(other_col)):
                                # Régression linéaire simple
                                valid_mask = ~missing_col_mask
                                slope, intercept = np.polyfit(other_col[valid_mask],
                                                            data_filled[valid_mask, col], 1)
                                predicted = slope * other_col[missing_col_mask] + intercept
                                data_filled[missing_col_mask, col] = predicted

    return data_filled, missing_patterns

# Test des différentes méthodes
methods = ['mean', 'median', 'linear_interpolation', 'knn', 'iterative']

results = {}
for method in methods:
    try:
        filled_data, patterns = advanced_imputation(data, method=method)
        remaining_nan = np.sum(np.isnan(filled_data))
        results[method] = {
            'remaining_nan': remaining_nan,
            'patterns': patterns
        }
        print("6")
    except Exception as e:
        print(f"Erreur avec {method}: {e}")
        results[method] = {'remaining_nan': np.sum(np.isnan(data)), 'error': str(e)}

# Analyse comparative
print("
Analyse comparative des méthodes d'imputation :")
for method, result in results.items():
    if 'error' not in result:
        print("8")
```

### **Détection de Patterns dans les Valeurs Manquantes**

```python
print("=== ANALYSE DES PATTERNS DE VALEURS MANQUANTES ===")

def analyze_missing_patterns(data):
    """Analyse complète des patterns de données manquantes"""

    n_samples, n_features = data.shape
    missing_matrix = np.isnan(data)

    print("ANALYSE DES PATTERNS DE VALEURS MANQUANTES")
    print("=" * 50)

    # Statistiques générales
    total_missing = np.sum(missing_matrix)
    missing_rate = total_missing / (n_samples * n_features)

    print("Statistiques générales :")
    print(".1f")
    print(".1f")

    # Analyse par colonne
    print("
Analyse par colonne :")
    col_missing_rates = np.mean(missing_matrix, axis=0)
    for i, rate in enumerate(col_missing_rates):
        status = "CRITIQUE" if rate > 0.5 else "ÉLEVÉ" if rate > 0.2 else "ACCEPTABLE" if rate > 0.05 else "BON"
        print("6")

    # Analyse par ligne
    row_missing_counts = np.sum(missing_matrix, axis=1)
    print("
Analyse par ligne :")
    print(f"Lignes complètes: {np.sum(row_missing_counts == 0)}")
    print(f"Lignes avec ≥1 NaN: {np.sum(row_missing_counts > 0)}")
    print(f"Ligne la plus incomplète: {np.max(row_missing_counts)} NaN")

    # Patterns de corrélation
    print("
Corrélations entre variables manquantes :")
    missing_corr = np.corrcoef(missing_matrix.T)
    for i in range(n_features):
        for j in range(i+1, n_features):
            if abs(missing_corr[i, j]) > 0.3:  # Corrélation significative
                print(".3f")

    # Détection de patterns MAR (Missing At Random)
    print("
Analyse des dépendances (MAR) :")
    for col in range(n_features):
        missing_col = missing_matrix[:, col]
        if np.any(missing_col):
            # Tester corrélation avec autres colonnes
            for other_col in range(n_features):
                if other_col != col:
                    other_values = data[:, other_col]
                    if not np.any(np.isnan(other_values)):
                        # Test de différence de moyennes
                        missing_mean = np.mean(other_values[missing_col])
                        complete_mean = np.mean(other_values[~missing_col])

                        if abs(missing_mean - complete_mean) > np.std(other_values):
                            print("6")

    # Recommandations
    print("
RECOMMANDATIONS :")
    if missing_rate > 0.3:
        print("❌ Taux de valeurs manquantes CRITIQUE (>30%)")
        print("   → Considérer la recolte de nouvelles données")
    elif missing_rate > 0.1:
        print("⚠️  Taux de valeurs manquantes ÉLEVÉ (>10%)")
        print("   → Utiliser des méthodes d'imputation sophistiquées")
    else:
        print("✅ Taux de valeurs manquantes ACCEPTABLE")
        print("   → Imputation simple (moyenne/médiane) suffisante")

    # Stratégie recommandée
    if np.any(col_missing_rates > 0.5):
        print("   → Supprimer les colonnes avec >50% de NaN")
    if np.mean(row_missing_counts) > n_features * 0.3:
        print("   → Supprimer les lignes très incomplètes")
    else:
        print("   → Conserver toutes les lignes, utiliser imputation")

# Test de l'analyse
analyze_missing_patterns(data)
```

## 🎯 Détection et Traitement Avancés des Outliers

### **Méthodes Multivariées de Détection d'Outliers**

```python
print("=== DÉTECTION MULTIVARIÉE D'OUTLIERS ===")

def multivariate_outlier_detection(data, method='mahalanobis', threshold=None):
    """Détection d'outliers multivariés"""

    # Supprimer les lignes avec NaN pour l'analyse
    valid_rows = ~np.any(np.isnan(data), axis=1)
    clean_data = data[valid_rows]

    if clean_data.shape[0] < 10:
        print("Pas assez de données valides pour l'analyse multivariée")
        return np.zeros(data.shape[0], dtype=bool)

    n_samples, n_features = clean_data.shape

    if method == 'mahalanobis':
        # Distance de Mahalanobis
        mean = np.mean(clean_data, axis=0)
        cov = np.cov(clean_data.T)
        inv_cov = np.linalg.inv(cov)

        diff = clean_data - mean
        mahal_dist = np.sqrt(np.sum(diff @ inv_cov * diff, axis=1))

        # Seuil basé sur chi-carré
        if threshold is None:
            threshold = stats.chi2.ppf(0.95, n_features)

        outlier_mask = mahal_dist > threshold

    elif method == 'isolation_forest':
        # Approximation simple d'Isolation Forest
        # (version simplifiée pour démonstration)

        def isolation_score(point, data, n_trees=10, subsample_size=0.6):
            """Score d'isolement simplifié"""
            scores = []

            for _ in range(n_trees):
                # Sous-échantillonnage
                indices = np.random.choice(len(data),
                                         size=int(subsample_size * len(data)),
                                         replace=False)
                subsample = data[indices]

                # Trouver la profondeur de séparation
                depth = 0
                current_data = subsample.copy()

                while len(current_data) > 1:
                    # Séparation aléatoire sur une dimension
                    dim = np.random.randint(n_features)
                    split_val = np.random.uniform(np.min(current_data[:, dim]),
                                                np.max(current_data[:, dim]))

                    left_mask = current_data[:, dim] <= split_val
                    right_mask = ~left_mask

                    # Vérifier si le point est dans la séparation
                    if point[dim] <= split_val:
                        current_data = current_data[left_mask]
                    else:
                        current_data = current_data[right_mask]

                    depth += 1

                    if len(current_data) == 1:
                        break

                scores.append(depth)

            return np.mean(scores)

        # Calcul des scores pour toutes les données
        isolation_scores = np.array([isolation_score(point, clean_data)
                                   for point in clean_data])

        # Normalisation et seuil
        if threshold is None:
            threshold = np.percentile(isolation_scores, 95)

        outlier_mask = isolation_scores > threshold

    elif method == 'local_outlier_factor':
        # LOF simplifié (Local Outlier Factor)
        def local_density(point, data, k=5):
            """Densité locale approximative"""
            distances = np.sqrt(np.sum((data - point)**2, axis=1))
            k_nearest_indices = np.argsort(distances)[1:k+1]  # Exclure soi-même
            k_distance = distances[k_nearest_indices[-1]]

            # Densité locale
            local_density = k / (np.sum(distances[k_nearest_indices]) / k)

            return local_density, k_distance

        densities = []
        k_distances = []

        for point in clean_data:
            density, k_dist = local_density(point, clean_data)
            densities.append(density)
            k_distances.append(k_dist)

        densities = np.array(densities)

        # LOF score
        lof_scores = []
        for i, point in enumerate(clean_data):
            density_i = densities[i]
            distances = np.sqrt(np.sum((clean_data - point)**2, axis=1))
            k_nearest_indices = np.argsort(distances)[1:6]  # k=5

            lof = np.mean(densities[k_nearest_indices]) / density_i
            lof_scores.append(lof)

        lof_scores = np.array(lof_scores)

        if threshold is None:
            threshold = np.percentile(lof_scores, 95)

        outlier_mask = lof_scores > threshold

    # Reconstruction du masque pour toutes les données
    full_outlier_mask = np.zeros(data.shape[0], dtype=bool)
    full_outlier_mask[valid_rows] = outlier_mask

    return full_outlier_mask

# Test des méthodes
print("Test des méthodes de détection d'outliers multivariés :")

# Données de test avec outliers
np.random.seed(42)
normal_data = np.random.multivariate_normal([0, 0], [[1, 0.5], [0.5, 1]], 200)
outliers = np.random.uniform(-5, 5, (10, 2))  # Outliers dans les coins
test_data = np.vstack([normal_data, outliers])

methods = ['mahalanobis', 'isolation_forest', 'local_outlier_factor']

for method in methods:
    try:
        outlier_mask = multivariate_outlier_detection(test_data, method=method)
        n_outliers = np.sum(outlier_mask)
        print("6")
    except Exception as e:
        print(f"Erreur avec {method}: {e}")
```

### **Traitement Robuste des Outliers**

```python
print("=== TRAITEMENT ROBUSTE DES OUTLIERS ===")

def robust_outlier_treatment(data, outlier_mask, method='winsorize'):
    """Traitement robuste des outliers détectés"""

    treated_data = data.copy()

    if method == 'winsorize':
        # Winsorisation : remplacer par percentiles
        for col in range(data.shape[1]):
            col_data = data[:, col]
            outlier_col_mask = outlier_mask

            if np.any(outlier_col_mask):
                # Calculer percentiles sur données non-outliers
                valid_data = col_data[~outlier_col_mask]
                p5, p95 = np.percentile(valid_data, [5, 95])

                # Remplacer outliers
                treated_data[outlier_col_mask & (col_data < p5), col] = p5
                treated_data[outlier_col_mask & (col_data > p95), col] = p95

    elif method == 'trim':
        # Suppression pure et simple
        treated_data = data[~outlier_mask]

    elif method == 'impute':
        # Imputation par valeurs robustes
        for col in range(data.shape[1]):
            col_mask = outlier_mask
            if np.any(col_mask):
                # Imputation par médiane des valeurs non-outliers
                valid_values = data[~col_mask, col]
                median_val = np.median(valid_values)
                treated_data[col_mask, col] = median_val

    elif method == 'robust_scale':
        # Mise à l'échelle robuste
        for col in range(data.shape[1]):
            col_data = data[:, col]
            col_mask = outlier_mask

            # Calcul de statistiques robustes
            valid_data = col_data[~col_mask]
            median_val = np.median(valid_data)
            mad = np.median(np.abs(valid_data - median_val))  # Median Absolute Deviation

            # Transformation robuste
            treated_data[:, col] = (col_data - median_val) / (1.4826 * mad)

    return treated_data

# Test des méthodes de traitement
print("Test des méthodes de traitement d'outliers :")

# Génération de données avec outliers connus
np.random.seed(42)
clean_data = np.random.normal(50, 10, (200, 3))
outliers = np.array([[200, 10, 50], [0, 150, 30], [60, 70, 300]])  # Outliers extrêmes
test_data_with_outliers = np.vstack([clean_data, outliers])

# Détection d'outliers
outlier_mask = multivariate_outlier_detection(test_data_with_outliers, method='mahalanobis')
print(f"Outliers détectés: {np.sum(outlier_mask)} (attendus: {len(outliers)})")

# Test des traitements
treatments = ['winsorize', 'impute', 'robust_scale']

for treatment in treatments:
    try:
        treated = robust_outlier_treatment(test_data_with_outliers, outlier_mask,
                                         method=treatment)

        print(f"\nTraitement: {treatment}")
        print(f"Shape: {treated.shape}")
        print(f"Statistiques après traitement:")

        for col in range(treated.shape[1]):
            col_data = treated[:, col]
            print("6")

    except Exception as e:
        print(f"Erreur avec {treatment}: {e}")
```

## 🔢 Encodage Avancé des Variables Catégorielles

### **Encodage par Fréquence et Target**

```python
print("=== ENCODAGE AVANCÉ DES CATÉGORIELLES ===")

def advanced_categorical_encoding(data, categorical_cols, target=None, method='frequency'):
    """Encodage avancé des variables catégorielles"""

    encoded_data = data.copy() if isinstance(data, np.ndarray) else np.array(data)

    for col_idx in categorical_cols:
        if col_idx >= encoded_data.shape[1]:
            continue

        col_data = encoded_data[:, col_idx]
        unique_values = np.unique(col_data[~pd.isna(col_data)])  # Gérer NaN

        if method == 'frequency':
            # Encodage par fréquence
            value_counts = {}
            for val in unique_values:
                value_counts[val] = np.sum(col_data == val)

            total_count = len(col_data)
            encoded_col = np.array([value_counts.get(val, 0) / total_count for val in col_data])

        elif method == 'ordinal':
            # Encodage ordinal (préservation d'ordre)
            sorted_values = np.sort(unique_values)
            value_map = {val: idx for idx, val in enumerate(sorted_values)}
            encoded_col = np.array([value_map.get(val, -1) for val in col_data])

        elif method == 'target' and target is not None:
            # Encodage par moyenne cible (pour classification/régression)
            target_values = np.array(target)
            encoded_col = np.zeros(len(col_data))

            for val in unique_values:
                mask = col_data == val
                if np.any(mask):
                    mean_target = np.mean(target_values[mask])
                    encoded_col[mask] = mean_target

        elif method == 'binary':
            # Encodage binaire (one-hot simplifié pour 2 catégories)
            if len(unique_values) == 2:
                val1, val2 = unique_values
                encoded_col = np.array([1 if val == val1 else 0 for val in col_data])
            else:
                print(f"Encodage binaire ignoré pour colonne {col_idx} (plus de 2 catégories)")
                continue

        elif method == 'hashing':
            # Encodage par hash (pour beaucoup de catégories)
            def simple_hash(val, n_bins=10):
                return hash(str(val)) % n_bins

            encoded_col = np.array([simple_hash(val) for val in col_data])

        # Remplacement dans les données
        if encoded_col is not None:
            encoded_data[:, col_idx] = encoded_col

    return encoded_data

# Test des méthodes d'encodage
print("Test des méthodes d'encodage catégoriel :")

# Données de test
np.random.seed(42)
n_samples = 500

# Variables catégorielles simulées
categories_small = np.random.choice(['A', 'B', 'C'], n_samples, p=[0.5, 0.3, 0.2])
categories_large = np.random.choice([f'Cat_{i}' for i in range(20)], n_samples)
ordinal_data = np.random.choice(['Faible', 'Moyen', 'Élevé'], n_samples, p=[0.3, 0.4, 0.3])

# Target pour encodage supervisé
target = np.random.normal(50, 10, n_samples) + \
         10 * (categories_small == 'A') + \
         5 * (ordinal_data == 'Élevé')

test_data = np.column_stack([categories_small, categories_large, ordinal_data])

methods = ['frequency', 'ordinal', 'target', 'hashing']

for method in methods:
    try:
        if method == 'target':
            encoded = advanced_categorical_encoding(test_data,
                                                  categorical_cols=[0, 1, 2],
                                                  target=target, method=method)
        else:
            encoded = advanced_categorical_encoding(test_data,
                                                  categorical_cols=[0, 1, 2],
                                                  method=method)

        print("6")

        # Analyse des résultats
        for col in range(encoded.shape[1]):
            unique_vals = len(np.unique(encoded[:, col]))
            print("6")

    except Exception as e:
        print(f"Erreur avec {method}: {e}")
```

### **Encodage One-Hot et Feature Hashing**

```python
print("=== ONE-HOT ENCODING ET FEATURE HASHING ===")

def one_hot_encoding(data, categorical_cols, max_categories=None):
    """One-hot encoding optimisé"""

    encoded_cols = []

    for col_idx in range(data.shape[1]):
        if col_idx in categorical_cols:
            col_data = data[:, col_idx]
            unique_values = np.unique(col_data)

            # Limitation du nombre de catégories
            if max_categories and len(unique_values) > max_categories:
                # Garder les plus fréquentes
                value_counts = {}
                for val in unique_values:
                    value_counts[val] = np.sum(col_data == val)

                sorted_values = sorted(value_counts.items(), key=lambda x: x[1], reverse=True)
                unique_values = [val for val, count in sorted_values[:max_categories]]

            # Création des colonnes one-hot
            for val in unique_values:
                one_hot_col = (col_data == val).astype(int)
                encoded_cols.append(one_hot_col.reshape(-1, 1))
        else:
            # Conserver les colonnes numériques
            encoded_cols.append(data[:, col_idx].reshape(-1, 1))

    # Concaténation horizontale
    if encoded_cols:
        result = np.hstack(encoded_cols)
    else:
        result = data

    return result

def feature_hashing(data, categorical_cols, n_features=100):
    """Feature hashing pour données catégorielles à haute cardinalité"""

    n_samples = data.shape[0]
    hashed_features = np.zeros((n_samples, n_features))

    for col_idx in categorical_cols:
        if col_idx < data.shape[1]:
            col_data = data[:, col_idx]

            for i, val in enumerate(col_data):
                # Hash de la valeur
                hash_val = hash(str(val)) % n_features

                # Mise à jour de la feature (simple accumulation)
                hashed_features[i, hash_val] += 1

    # Concaténation avec features originales (si numériques)
    numeric_cols = [i for i in range(data.shape[1]) if i not in categorical_cols]

    if numeric_cols:
        numeric_data = data[:, numeric_cols]
        result = np.hstack([numeric_data, hashed_features])
    else:
        result = hashed_features

    return result

# Test des encodages avancés
print("Comparaison des méthodes d'encodage avancées :")

# Données avec catégories nombreuses
np.random.seed(42)
large_categories = np.random.choice([f'Cat_{i}' for i in range(50)], 300)
small_categories = np.random.choice(['A', 'B', 'C', 'D'], 300)
numeric_data = np.random.randn(300, 2)

test_data_large = np.column_stack([large_categories, small_categories, numeric_data])

# One-hot encoding
print("One-hot encoding :")
one_hot_result = one_hot_encoding(test_data_large, categorical_cols=[0, 1], max_categories=10)
print(f"Shape originale: {test_data_large.shape}")
print(f"Shape après one-hot: {one_hot_result.shape}")

# Feature hashing
print("\nFeature hashing :")
for n_feat in [50, 100, 200]:
    hashed_result = feature_hashing(test_data_large, categorical_cols=[0, 1], n_features=n_feat)
    print(f"Hashing avec {n_feat} features: {hashed_result.shape}")

print("\nComparaison des méthodes :")
print("• One-hot: Exact mais gourmand en mémoire")
print("• Hashing: Approximatif mais scalable")
print("• Choix dépend de la cardinalité et des ressources")
```

## 📏 Normalisation et Standardisation Avancées

### **Normalisation Adaptative**

```python
print("=== NORMALISATION ADAPTATIVE ===")

def adaptive_scaling(data, method='adaptive', outlier_threshold=3.0):
    """Normalisation adaptative basée sur la distribution des données"""

    scaled_data = data.copy()
    scaling_params = {}

    for col in range(data.shape[1]):
        col_data = data[:, col]

        # Détection d'outliers pour cette colonne
        median = np.median(col_data)
        mad = np.median(np.abs(col_data - median))  # Median Absolute Deviation

        # Seuil adaptatif basé sur MAD
        if mad > 0:
            z_scores = 0.6745 * (col_data - median) / mad  # Approximation normale
            outlier_mask = np.abs(z_scores) > outlier_threshold
        else:
            outlier_mask = np.zeros(len(col_data), dtype=bool)

        # Données robustes (sans outliers)
        robust_data = col_data[~outlier_mask]

        if len(robust_data) < 10:
            # Pas assez de données, utiliser toutes les données
            robust_data = col_data

        if method == 'adaptive':
            # Choix automatique de la méthode
            skewness = stats.skew(robust_data)
            kurtosis = stats.kurtosis(robust_data)

            if abs(skewness) > 1 or abs(kurtosis) > 1:
                # Distribution asymétrique → Robust scaling
                scale_method = 'robust'
            else:
                # Distribution normale → Standard scaling
                scale_method = 'standard'

        else:
            scale_method = method

        # Application du scaling
        if scale_method == 'standard':
            mean_val = np.mean(robust_data)
            std_val = np.std(robust_data)
            scaled_col = (col_data - mean_val) / std_val

        elif scale_method == 'robust':
            median_val = np.median(robust_data)
            mad_val = np.median(np.abs(robust_data - median_val))
            if mad_val > 0:
                scaled_col = 0.6745 * (col_data - median_val) / mad_val
            else:
                scaled_col = col_data - median_val

        elif scale_method == 'minmax':
            min_val = np.min(robust_data)
            max_val = np.max(robust_data)
            if max_val > min_val:
                scaled_col = (col_data - min_val) / (max_val - min_val)
            else:
                scaled_col = np.zeros_like(col_data)

        elif scale_method == 'log':
            # Transformation log pour données positives
            min_val = np.min(col_data)
            if min_val <= 0:
                # Translation pour rendre positif
                scaled_col = np.log(col_data - min_val + 1)
            else:
                scaled_col = np.log(col_data)

        else:
            scaled_col = col_data

        scaled_data[:, col] = scaled_col

        scaling_params[col] = {
            'method': scale_method,
            'outliers_detected': np.sum(outlier_mask),
            'original_mean': np.mean(col_data),
            'original_std': np.std(col_data),
            'scaled_mean': np.mean(scaled_col),
            'scaled_std': np.std(scaled_col)
        }

    return scaled_data, scaling_params

# Test de la normalisation adaptative
print("Test de la normalisation adaptative :")

# Données avec différentes distributions
np.random.seed(42)
mixed_data = np.column_stack([
    np.random.normal(50, 10, 500),      # Normale
    np.random.exponential(2, 500),       # Exponentielle (asymétrique)
    np.random.uniform(0, 100, 500),      # Uniforme
    np.random.normal(100, 20, 500)       # Normale avec outliers
])

# Ajout d'outliers
mixed_data = np.vstack([mixed_data, [[200, 10, 50, 300], [0, 20, 150, -50]]])

print(f"Données de test: {mixed_data.shape}")

# Application de la normalisation adaptative
scaled_data, params = adaptive_scaling(mixed_data, method='adaptive')

print("\nRésultats de la normalisation adaptative :")
for col in range(mixed_data.shape[1]):
    param = params[col]
    print(f"\nColonne {col} :")
    print(f"  Méthode choisie: {param['method']}")
    print(f"  Outliers détectés: {param['outliers_detected']}")
    print("6")
    print("6")
```

### **Validation et Métriques de Qualité**

```python
print("=== VALIDATION ET MÉTRIQUES DE QUALITÉ ===")

def validate_preprocessing(original_data, processed_data, preprocessing_steps):
    """Validation complète du prétraitement"""

    validation_results = {}

    print("VALIDATION DU PRÉTRAITEMENT")
    print("=" * 40)

    # 1. Contrôle des dimensions
    shape_preserved = original_data.shape[0] == processed_data.shape[0]
    validation_results['shape_preserved'] = shape_preserved
    print(f"Dimensions préservées: {shape_preserved}")
    print(f"  Original: {original_data.shape}")
    print(f"  Traité: {processed_data.shape}")

    # 2. Contrôle des NaN
    original_nan = np.sum(np.isnan(original_data))
    processed_nan = np.sum(np.isnan(processed_data))
    nan_handled = processed_nan <= original_nan
    validation_results['nan_handled'] = nan_handled
    print(f"NaN gérés correctement: {nan_handled}")
    print(f"  NaN originaux: {original_nan}")
    print(f"  NaN traités: {processed_nan}")

    # 3. Contrôle des statistiques par colonne
    print("
Contrôle statistique par colonne :")
    stats_preserved = True

    for col in range(min(original_data.shape[1], processed_data.shape[1])):
        orig_col = original_data[:, col]
        proc_col = processed_data[:, col]

        # Statistiques de base (si pas de NaN)
        if not np.any(np.isnan(orig_col)) and not np.any(np.isnan(proc_col)):
            orig_mean, orig_std = np.mean(orig_col), np.std(orig_col)
            proc_mean, proc_std = np.mean(proc_col), np.std(proc_col)

            print("6")

            # Alerte si changement trop important
            if abs(proc_mean) > 10 * abs(orig_mean) or abs(proc_std) > 10 * abs(orig_std):
                stats_preserved = False
        else:
            print(f"  Colonne {col}: Statistiques non calculables (NaN présents)")

    validation_results['stats_reasonable'] = stats_preserved

    # 4. Test de réversibilité (si applicable)
    reversible = True
    if 'scaling_params' in preprocessing_steps:
        # Test de réversibilité pour le scaling
        try:
            # Reconstruction approximative
            reconstructed = processed_data.copy()
            for col, params in preprocessing_steps['scaling_params'].items():
                if params['method'] == 'standard':
                    reconstructed[:, col] = (processed_data[:, col] * params['original_std'] +
                                           params['original_mean'])
                elif params['method'] == 'minmax':
                    # Nécessiterait les params min/max sauvegardés
                    pass

            reconstruction_error = np.mean(np.abs(original_data - reconstructed))
            print(".6f")

            if reconstruction_error > np.std(original_data):
                reversible = False

        except Exception as e:
            print(f"Erreur de réversibilité: {e}")
            reversible = False

    validation_results['reversible'] = reversible

    # 5. Analyse de la distribution
    print("
Analyse de la distribution :")
    distribution_preserved = True

    for col in range(min(original_data.shape[1], processed_data.shape[1])):
        orig_col = original_data[:, col]
        proc_col = processed_data[:, col]

        if not np.any(np.isnan(orig_col)) and not np.any(np.isnan(proc_col)):
            # Test de normalité
            try:
                orig_skew = stats.skew(orig_col)
                proc_skew = stats.skew(proc_col)

                if abs(orig_skew - proc_skew) > 2:  # Changement significatif
                    distribution_preserved = False
                    print(f"  ⚠️  Colonne {col}: Distribution modifiée (skewness)")
            except:
                pass

    validation_results['distribution_preserved'] = distribution_preserved

    # Résumé final
    all_checks_passed = all(validation_results.values())

    print("
RÉSUMÉ DE VALIDATION :")
    print(f"✅ Tous les contrôles passés: {all_checks_passed}")

    for check, result in validation_results.items():
        status = "✅" if result else "❌"
        print(f"  {status} {check.replace('_', ' ').title()}")

    return validation_results

# Test de validation
print("Test de validation du prétraitement :")

# Simulation de données avant/après prétraitement
np.random.seed(42)
original_test = np.random.randn(1000, 3)
original_test[np.random.rand(*original_test.shape) < 0.05] = np.nan  # Ajout de NaN

# Simulation de prétraitement
processed_test = original_test.copy()
# Remplacement des NaN par médiane
for col in range(processed_test.shape[1]):
    col_data = processed_test[:, col]
    nan_mask = np.isnan(col_data)
    if np.any(nan_mask):
        median_val = np.nanmedian(col_data)
        processed_test[nan_mask, col] = median_val

# Validation
validation_results = validate_preprocessing(original_test, processed_test,
                                          preprocessing_steps={'imputation': 'median'})

print("
Validation terminée avec succès!")
```

---

## 🎯 GUIDE DE CHOIX : Quelle Méthode pour Quel Cas ?

### **Pour les Valeurs Manquantes :**
- **< 5% de NaN** → Suppression simple ou moyenne
- **5-20% de NaN** → Imputation par KNN ou régression
- **> 20% de NaN** → Analyse du pattern et méthodes avancées
- **Pattern MAR** → Imputation conditionnelle
- **Pattern MNAR** → Modèles de missing data

### **Pour les Outliers :**
- **Univarié** → IQR, Z-score, Isolation Forest
- **Multivarié** → Mahalanobis, LOF, One-Class SVM
- **Grand volume** → Approches approximatives
- **Temps réel** → Méthodes incrémentales

### **Pour l'Encodage Catégoriel :**
- **< 10 catégories** → One-hot encoding
- **10-100 catégories** → Target encoding, frequency encoding
- **> 100 catégories** → Feature hashing, embedding
- **Ordinal** → Encodage ordinal préservant l'ordre

### **Pour la Normalisation :**
- **Données normales** → Standardisation Z-score
- **Présence d'outliers** → Robust scaling (median/IQR)
- **Algorithmes sensibles à l'échelle** → Min-Max [0,1]
- **Données asymétriques** → Transformation log ou Box-Cox

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : Data Leakage dans le Prétraitement**

```python
print("=== PIÈGE : DATA LEAKAGE ===")

# ❌ MAUVAIS : Calcul des stats sur TOUTES les données
def bad_preprocessing(X_train, X_test):
    # Calcul sur TOUTES les données (leakage!)
    all_data = np.vstack([X_train, X_test])
    mean = np.mean(all_data, axis=0)
    std = np.std(all_data, axis=0)

    X_train_scaled = (X_train - mean) / std
    X_test_scaled = (X_test - mean) / std  # Leakage!

    return X_train_scaled, X_test_scaled

# ✅ BON : Calcul uniquement sur les données d'entraînement
def good_preprocessing(X_train, X_test):
    # Calcul uniquement sur train
    mean = np.mean(X_train, axis=0)
    std = np.std(X_train, axis=0)

    X_train_scaled = (X_train - mean) / std
    X_test_scaled = (X_test - mean) / std  # Aucune fuite

    return X_train_scaled, X_test_scaled

print("Data leakage évité !")
print("• Calculer stats uniquement sur données d'entraînement")
print("• Appliquer mêmes transformations au test")
print("• Pas de recalcul sur données futures")
```

### **Erreur #2 : Suppression Excessive de Données**

```python
print("=== PIÈGE : SUPPRESSION EXCESSIVE ===")

# Simulation de données avec différents taux de NaN
np.random.seed(42)
data_heavy_nan = np.random.randn(1000, 5)

# Ajout de NaN de manière réaliste
for col in range(data_heavy_nan.shape[1]):
    nan_rate = [0.05, 0.15, 0.25, 0.35, 0.45][col]  # Taux croissants
    nan_mask = np.random.rand(1000) < nan_rate
    data_heavy_nan[nan_mask, col] = np.nan

print("Analyse de l'impact de la suppression :")
original_size = data_heavy_nan.shape[0]

# Suppression de lignes avec AU MOINS un NaN
clean_rows = data_heavy_nan[~np.any(np.isnan(data_heavy_nan), axis=1)]
remaining_pct = len(clean_rows) / original_size * 100

print(".1f")
print(".1f")

if remaining_pct < 50:
    print("❌ SUPPRESSION TROP AGRESSIVE")
    print("   → Perte de plus de 50% des données")
    print("   → Considérer l'imputation à la place")
else:
    print("✅ Suppression acceptable")

print("\nStratégie recommandée :")
print("• Imputation plutôt que suppression quand possible")
print("• Évaluer l'impact sur la taille de l'échantillon")
print("• Considérer le compromis biais/variance")
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Pipeline de Prétraitement Complet**

```python
print("=== EXERCICE : PIPELINE COMPLET ===")

def complete_preprocessing_pipeline(data, target=None, config=None):
    """
    Pipeline complet de prétraitement avec validation

    Parameters:
    data : array-like, données brutes
    target : array-like, variable cible (optionnel)
    config : dict, configuration du prétraitement
    """

    if config is None:
        config = {
            'missing_threshold': 0.3,      # Seuil pour suppression colonne
            'outlier_method': 'iqr',       # Méthode de détection outliers
            'scaling_method': 'adaptive',  # Méthode de scaling
            'categorical_encoding': 'auto' # Encodage automatique
        }

    print("PIPELINE DE PRÉTRAITEMENT COMPLET")
    print("=" * 50)
    print(f"Données d'entrée: {data.shape}")

    processed_data = data.copy()
    preprocessing_report = {
        'original_shape': data.shape,
        'steps_applied': [],
        'transformations': {}
    }

    # Étape 1: Analyse initiale
    print("
1. ANALYSE INITIALE")
    missing_rates = np.mean(np.isnan(data), axis=0)
    print(f"Taux de valeurs manquantes: {np.mean(missing_rates):.3f}")

    # Étape 2: Gestion des colonnes avec trop de NaN
    cols_to_drop = []
    for col in range(data.shape[1]):
        if missing_rates[col] > config['missing_threshold']:
            cols_to_drop.append(col)
            print(f"   Colonne {col} supprimée (NaN: {missing_rates[col]:.1f})")

    if cols_to_drop:
        processed_data = np.delete(processed_data, cols_to_drop, axis=1)
        preprocessing_report['steps_applied'].append('column_removal')
        preprocessing_report['transformations']['dropped_columns'] = cols_to_drop

    print(f"Shape après suppression colonnes: {processed_data.shape}")

    # Étape 3: Imputation des valeurs manquantes
    print("
2. IMPUTATION DES VALEURS MANQUANTES")
    for col in range(processed_data.shape[1]):
        col_data = processed_data[:, col]
        missing_mask = np.isnan(col_data)

        if np.any(missing_mask):
            # Stratégie adaptative
            missing_rate = np.mean(missing_mask)

            if missing_rate < 0.1:
                # Peu de NaN → médiane
                fill_value = np.nanmedian(col_data)
                method = 'median'
            else:
                # Beaucoup de NaN → KNN simplifié
                valid_mask = ~missing_mask
                if np.sum(valid_mask) > 0:
                    fill_value = np.nanmedian(col_data)  # Approximation
                    method = 'robust_median'
                else:
                    fill_value = 0  # Fallback
                    method = 'fallback'

            processed_data[missing_mask, col] = fill_value

            print("6")

    remaining_nan = np.sum(np.isnan(processed_data))
    print(f"NaN restants: {remaining_nan}")

    # Étape 4: Détection et traitement des outliers
    print("
3. GESTION DES OUTLIERS")
    if config['outlier_method'] == 'iqr':
        outlier_mask = np.zeros(processed_data.shape[0], dtype=bool)

        for col in range(processed_data.shape[1]):
            col_data = processed_data[:, col]
            Q1, Q3 = np.percentile(col_data, [25, 75])
            IQR = Q3 - Q1

            lower_bound = Q1 - 1.5 * IQR
            upper_bound = Q3 + 1.5 * IQR

            col_outliers = (col_data < lower_bound) | (col_data > upper_bound)
            outlier_mask |= col_outliers

        n_outliers = np.sum(outlier_mask)
        print(f"Outliers détectés: {n_outliers} ({n_outliers/processed_data.shape[0]*100:.1f}%)")

        if n_outliers > 0:
            # Winsorisation
            for col in range(processed_data.shape[1]):
                col_data = processed_data[:, col]
                Q1, Q3 = np.percentile(col_data, [25, 75])
                IQR = Q3 - Q1

                lower_bound = Q1 - 1.5 * IQR
                upper_bound = Q3 + 1.5 * IQR

                processed_data[:, col] = np.clip(col_data, lower_bound, upper_bound)

            preprocessing_report['steps_applied'].append('outlier_treatment')
            preprocessing_report['transformations']['outliers_winsorized'] = n_outliers

    # Étape 5: Normalisation
    print("
4. NORMALISATION")
    if config['scaling_method'] == 'adaptive':
        # Scaling adaptatif par colonne
        scaling_info = {}

        for col in range(processed_data.shape[1]):
            col_data = processed_data[:, col]

            # Test de normalité
            try:
                _, p_value = stats.normaltest(col_data)
                is_normal = p_value > 0.05
            except:
                is_normal = False

            # Test d'asymétrie
            skewness = stats.skew(col_data)
            is_symmetric = abs(skewness) < 0.5

            # Choix de la méthode
            if is_normal and is_symmetric:
                # Standardisation
                mean_val = np.mean(col_data)
                std_val = np.std(col_data)
                processed_data[:, col] = (col_data - mean_val) / std_val
                method = 'standard'
            else:
                # Robust scaling
                median_val = np.median(col_data)
                mad = np.median(np.abs(col_data - median_val))
                if mad > 0:
                    processed_data[:, col] = (col_data - median_val) / mad
                method = 'robust'

            scaling_info[col] = {
                'method': method,
                'original_mean': np.mean(col_data) if method == 'standard' else median_val,
                'original_std': std_val if method == 'standard' else mad
            }

        preprocessing_report['steps_applied'].append('adaptive_scaling')
        preprocessing_report['transformations']['scaling_info'] = scaling_info

    print("Normalisation terminée")

    # Étape 6: Validation finale
    print("
5. VALIDATION FINALE")
    final_nan = np.sum(np.isnan(processed_data))
    print(f"NaN finaux: {final_nan}")

    print("Statistiques finales :")
    for col in range(processed_data.shape[1]):
        col_data = processed_data[:, col]
        print("6")

    preprocessing_report['final_shape'] = processed_data.shape
    preprocessing_report['final_nan_count'] = final_nan
    preprocessing_report['processing_time'] = "Mesuré si nécessaire"

    print("
✅ PIPELINE TERMINÉ AVEC SUCCÈS")
    print(f"Shape finale: {processed_data.shape}")
    print(f"Étapes appliquées: {preprocessing_report['steps_applied']}")

    return processed_data, preprocessing_report

# Test du pipeline complet
print("Test du pipeline de prétraitement complet :")

# Génération de données de test complexes
np.random.seed(42)
n_samples, n_features = 1000, 4

# Mélange de distributions
test_data = np.column_stack([
    np.random.normal(50, 10, n_samples),      # Normale
    np.random.exponential(2, n_samples),       # Exponentielle
    np.random.uniform(0, 100, n_samples),      # Uniforme
    np.random.normal(25, 5, n_samples)         # Petite normale
])

# Ajout réaliste de valeurs manquantes et outliers
missing_mask = np.random.rand(*test_data.shape) < 0.08
test_data[missing_mask] = np.nan

# Ajout d'outliers
outlier_indices = np.random.choice(n_samples, 30, replace=False)
test_data[outlier_indices] += np.random.choice([-1, 1], 30).reshape(-1, 1) * \
                             np.random.uniform(50, 100, (30, n_features))

print(f"Données de test générées: {test_data.shape}")
print(".1f")
print(".1f")

# Application du pipeline
processed_data, report = complete_preprocessing_pipeline(test_data)

print("
Rapport final :")
print(f"• Shape originale: {report['original_shape']}")
print(f"• Shape finale: {report['final_shape']}")
print(f"• Étapes appliquées: {report['steps_applied']}")
print(f"• NaN restants: {report['final_nan_count']}")

print("
Pipeline de prétraitement validé ! 🎉")
```

---

## 🎉 CONCLUSION

**Le prétraitement avancé transforme des données brutes en données prêtes pour l'analyse et le machine learning.** NumPy offre tous les outils nécessaires pour créer des pipelines robustes et efficaces.

**Règle d'or :**
- **Comprendre ses données** avant de les traiter
- **Valider chaque étape** du prétraitement
- **Préférer l'imputation** à la suppression quand possible
- **Adapter les méthodes** à la distribution des données
- **Documenter toutes les transformations** pour la reproductibilité

---

## 📋 POINTS CLÉS À RETENIR

### **Valeurs Manquantes :**
✅ **Patterns MCAR/MAR/MNAR** : Comprendre le mécanisme
✅ **Imputation multiple** : Moyenne, médiane, KNN, itérative
✅ **Seuil de suppression** : <30% NaN par colonne
✅ **Validation** : Pas d'introduction de biais

### **Outliers :**
✅ **Détection univariée** : IQR, Z-score, Isolation Forest
✅ **Détection multivariée** : Mahalanobis, LOF, One-Class SVM
✅ **Traitement** : Winsorisation, imputation, suppression
✅ **Robustesse** : Statistiques résistantes aux outliers

### **Encodage Catégoriel :**
✅ **One-hot** : Pour variables nominales <10 catégories
✅ **Target encoding** : Pour variables avec relation cible
✅ **Feature hashing** : Pour cardinalité élevée
✅ **Ordinal** : Préservation d'ordre naturel

### **Normalisation :**
✅ **Z-score** : Pour données normales symétriques
✅ **Robust scaling** : Avec outliers ou asymétrie
✅ **Min-Max** : Pour algorithmes sensibles aux bornes
✅ **Adaptive** : Choix automatique selon distribution

### **Validation :**
✅ **Réversibilité** : Possibilité de reconstruction
✅ **Conservation stats** : Moyenne/écart-type raisonnables
✅ **Distribution** : Pas de modification excessive
✅ **Performance** : Impact sur les métriques finales

### **Pipeline :**
✅ **Reproductibilité** : Même résultat à chaque exécution
✅ **Modularité** : Étapes indépendantes et testables
✅ **Robustesse** : Gestion d'erreurs et cas limites
✅ **Documentation** : Chaque transformation tracée

### **Bonnes Pratiques :**
✅ **Analyse préliminaire** : Exploration avant traitement
✅ **Validation croisée** : Test sur données non vues
✅ **Monitoring** : Suivi des métriques de qualité
✅ **Versionning** : Sauvegarde des paramètres de transformation
