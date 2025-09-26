# 11.3 Analyse Exploratoire de Données (EDA) avec NumPy

## Introduction

**L'Analyse Exploratoire de Données (EDA) révèle les histoires cachées dans vos données.** NumPy offre des outils puissants pour explorer, comprendre et visualiser les caractéristiques essentielles des datasets avant la modélisation.

## 🎯 Qu'est-ce que l'EDA ?

**L'EDA est le processus systématique d'investigation des données** pour découvrir des patterns, détecter des anomalies, tester des hypothèses et vérifier des hypothèses sur les données. C'est la première étape cruciale de tout projet de data science.

### 📝 Objectifs de l'EDA :
- **Comprendre** la structure et la qualité des données
- **Identifier** les variables importantes et leurs relations
- **Détecter** les anomalies, outliers et données manquantes
- **Générer** des hypothèses sur les patterns sous-jacents
- **Préparer** les données pour la modélisation

### 💡 Importance en Data Science :
- **80% du temps** d'un data scientist est consacré à l'EDA
- **Décisions critiques** basées sur la compréhension des données
- **Évitement d'erreurs** coûteuses dans la modélisation
- **Communication** efficace des insights aux stakeholders
- **Optimisation** des performances des modèles

## 📊 Statistiques Descriptives Complètes

### **Analyse Univariée Approfondie**

```python
print("=== ANALYSE UNIVARIÉE APPROFONDIE ===")

import numpy as np
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

def comprehensive_univariate_analysis(data, feature_names=None):
    """Analyse univariée complète de toutes les features"""

    if feature_names is None:
        feature_names = [f'Feature_{i}' for i in range(data.shape[1])]

    print("ANALYSE UNIVARIÉE COMPLÈTE")
    print("=" * 50)
    print(f"Dataset: {data.shape[0]} échantillons, {data.shape[1]} features")

    univariate_results = {}

    for i, feature_name in enumerate(feature_names):
        if i >= data.shape[1]:
            break

        col_data = data[:, i]
        valid_data = col_data[~np.isnan(col_data)]

        if len(valid_data) == 0:
            continue

        print(f"\n{feature_name} (colonne {i})")
        print("-" * 40)

        # Statistiques de base
        mean_val = np.mean(valid_data)
        median_val = np.median(valid_data)
        std_val = np.std(valid_data)
        min_val = np.min(valid_data)
        max_val = np.max(valid_data)
        range_val = max_val - min_val

        print("Statistiques descriptives :")
        print(".3f")
        print(".3f")
        print(".3f")
        print(".3f")

        # Mesures de forme
        skewness = stats.skew(valid_data)
        kurtosis = stats.kurtosis(valid_data)

        print("Mesures de forme :")
        print(".3f")

        skew_interpretation = "Symétrique" if abs(skewness) < 0.5 else \
                            "Asymétrique droite" if skewness > 0.5 else \
                            "Asymétrique gauche"
        print(f"  Interprétation asymétrie: {skew_interpretation}")

        kurt_interpretation = "Distribution normale" if abs(kurtosis) < 0.5 else \
                            "Plus pointue (léptokurtique)" if kurtosis > 0.5 else \
                            "Plus plate (platykurtique)"
        print(f"  Interprétation aplatissement: {kurt_interpretation}")

        # Tests de normalité
        if len(valid_data) > 3:
            try:
                # Test de Shapiro-Wilk
                shapiro_stat, shapiro_p = stats.shapiro(valid_data[:5000])  # Limite de Shapiro
                print("
Test de normalité (Shapiro-Wilk) :")
                print(".4f")
                normality = "Distribuée normalement" if shapiro_p > 0.05 else "Non normale"
                print(f"  Conclusion: {normality}")
            except:
                print("  Test de normalité: Échantillon trop petit ou problème")

        # Analyse des quartiles et outliers
        q1, q3 = np.percentile(valid_data, [25, 75])
        iqr = q3 - q1
        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr

        outliers = valid_data[(valid_data < lower_bound) | (valid_data > upper_bound)]
        outlier_percentage = len(outliers) / len(valid_data) * 100

        print("
Analyse des quartiles :")
        print(".3f")
        print(".3f")
        print(".3f")
        print(".3f")

        # Analyse de concentration
        data_range = max_val - min_val
        if data_range > 0:
            concentration = std_val / data_range
            concentration_level = "Très concentrée" if concentration < 0.1 else \
                                "Concentrée" if concentration < 0.3 else \
                                "Éparse"
            print(".3f")
            print(f"  Niveau de concentration: {concentration_level}")

        # Stockage des résultats
        univariate_results[feature_name] = {
            'count': len(valid_data),
            'missing': len(col_data) - len(valid_data),
            'mean': mean_val,
            'median': median_val,
            'std': std_val,
            'min': min_val,
            'max': max_val,
            'range': range_val,
            'skewness': skewness,
            'kurtosis': kurtosis,
            'q1': q1,
            'q3': q3,
            'iqr': iqr,
            'outliers_count': len(outliers),
            'outliers_percentage': outlier_percentage,
            'normality_test': shapiro_p if 'shapiro_p' in locals() else None
        }

    return univariate_results

# Test de l'analyse univariée
print("Test de l'analyse univariée complète :")

# Génération de données de test variées
np.random.seed(42)
test_data = np.column_stack([
    np.random.normal(50, 10, 1000),      # Variable normale
    np.random.exponential(2, 1000),       # Variable exponentielle
    np.random.uniform(0, 100, 1000),      # Variable uniforme
    np.random.beta(2, 5, 1000) * 100,     # Variable beta (asymétrique)
])

# Ajout de quelques NaN
test_data[np.random.rand(*test_data.shape) < 0.03] = np.nan

feature_names = ['Taille', 'Revenus', 'Score', 'Probabilité']

univariate_results = comprehensive_univariate_analysis(test_data, feature_names)

print("
Analyse univariée terminée avec succès !")
```

### **Analyse Bivariée Systématique**

```python
print("=== ANALYSE BIVARIÉE SYSTÉMATIQUE ===")

def comprehensive_bivariate_analysis(data, feature_names=None, target=None):
    """Analyse bivariée complète entre toutes les paires de variables"""

    if feature_names is None:
        feature_names = [f'Feature_{i}' for i in range(data.shape[1])]

    n_features = min(len(feature_names), data.shape[1])
    print(f"ANALYSE BIVARIÉE: {n_features} variables")

    bivariate_results = {}

    # Matrice de corrélation
    print("\nMatrice de corrélation de Pearson :")
    valid_data = data.copy()

    # Gestion des NaN pour la corrélation
    for col in range(n_features):
        col_data = data[:, col]
        nan_mask = np.isnan(col_data)
        if np.any(nan_mask):
            # Remplacement temporaire par médiane pour corrélation
            median_val = np.nanmedian(col_data)
            valid_data[nan_mask, col] = median_val

    corr_matrix = np.corrcoef(valid_data[:, :n_features].T)

    # Affichage de la matrice
    print("     ", end="")
    for name in feature_names[:n_features]:
        print("8")
    print()

    for i in range(n_features):
        print("8")
        for j in range(n_features):
            corr_val = corr_matrix[i, j]
            print("8")
        print()

    # Analyse détaillée des paires
    print("\nAnalyse détaillée des corrélations significatives :")

    for i in range(n_features):
        for j in range(i+1, n_features):
            corr_val = corr_matrix[i, j]
            abs_corr = abs(corr_val)

            # Classification de la corrélation
            if abs_corr < 0.3:
                strength = "très faible"
            elif abs_corr < 0.5:
                strength = "faible"
            elif abs_corr < 0.7:
                strength = "modérée"
            elif abs_corr < 0.9:
                strength = "forte"
            else:
                strength = "très forte"

            direction = "positive" if corr_val > 0 else "négative"

            if abs_corr >= 0.3:  # Seulement les corrélations significatives
                print("6")

                # Analyse avec target si disponible
                if target is not None and len(target) == data.shape[0]:
                    # Corrélation avec target
                    target_clean = target.copy()
                    if np.any(np.isnan(target_clean)):
                        target_median = np.nanmedian(target_clean)
                        target_clean[np.isnan(target_clean)] = target_median

                    target_corr_i = np.corrcoef(valid_data[:, i], target_clean)[0, 1]
                    target_corr_j = np.corrcoef(valid_data[:, j], target_clean)[0, 1]

                    print("6")
                    print("6")

                bivariate_results[f'{feature_names[i]}_vs_{feature_names[j]}'] = {
                    'correlation': corr_val,
                    'strength': strength,
                    'direction': direction,
                    'var1': feature_names[i],
                    'var2': feature_names[j]
                }

    # Analyse des variables catégorielles simulées (si applicable)
    print("\nAnalyse de variables discrètes :")
    for col in range(n_features):
        col_data = data[:, col]
        valid_vals = col_data[~np.isnan(col_data)]

        # Estimation du nombre de valeurs uniques
        unique_vals = len(np.unique(valid_vals))

        if unique_vals <= 10:  # Considéré comme discret/catégoriel
            print(f"\n{feature_names[col]} (discrète, {unique_vals} valeurs) :")
            values, counts = np.unique(valid_vals, return_counts=True)
            percentages = counts / len(valid_vals) * 100

            for val, count, pct in zip(values[:5], counts[:5], percentages[:5]):  # Top 5
                print("6")

            if unique_vals > 5:
                print("  ... et", unique_vals - 5, "autres valeurs")

    return bivariate_results, corr_matrix

# Test de l'analyse bivariée
print("Test de l'analyse bivariée complète :")

# Données avec relations contrôlées
np.random.seed(42)
n_samples = 500

base_var = np.random.normal(50, 10, n_samples)
correlated_var1 = base_var * 0.8 + np.random.normal(0, 5, n_samples)  # Forte corrélation
correlated_var2 = base_var * 0.3 + np.random.normal(0, 8, n_samples)  # Faible corrélation
independent_var = np.random.normal(30, 15, n_samples)  # Indépendante

bivariate_data = np.column_stack([base_var, correlated_var1, correlated_var2, independent_var])

# Variable cible simulée
target = base_var * 0.6 + correlated_var1 * 0.4 + np.random.normal(0, 3, n_samples)

bivariate_results, correlation_matrix = comprehensive_bivariate_analysis(
    bivariate_data,
    feature_names=['Base', 'Fort_corrélée', 'Faible_corrélée', 'Indépendante'],
    target=target
)

print("
Analyse bivariée terminée avec succès !")
```

## 🔍 Détection et Analyse des Anomalies

### **Méthodes Avancées de Détection d'Anomalies**

```python
print("=== DÉTECTION AVANCÉE D'ANOMALIES ===")

def advanced_anomaly_detection(data, methods=None, contamination=0.1):
    """Détection d'anomalies avec méthodes multiples"""

    if methods is None:
        methods = ['isolation_forest', 'local_outlier_factor', 'one_class_svm']

    n_samples, n_features = data.shape
    anomaly_results = {}

    print(f"DÉTECTION D'ANOMALIES: {methods}")
    print(f"Contamination estimée: {contamination*100}%")

    # Préparation des données (gestion NaN)
    data_clean = data.copy()
    for col in range(n_features):
        col_data = data[:, col]
        nan_mask = np.isnan(col_data)
        if np.any(nan_mask):
            median_val = np.nanmedian(col_data)
            data_clean[nan_mask, col] = median_val

    for method in methods:
        print(f"\nMéthode: {method.upper()}")

        try:
            if method == 'isolation_forest':
                # Isolation Forest (approximation)
                anomaly_scores = []

                for point in data_clean:
                    # Score basé sur la profondeur dans un arbre aléatoire simplifié
                    depths = []

                    for _ in range(10):  # 10 arbres
                        depth = 0
                        current_data = data_clean.copy()

                        while len(current_data) > 1:
                            feature_idx = np.random.randint(n_features)
                            split_val = np.random.uniform(
                                np.min(current_data[:, feature_idx]),
                                np.max(current_data[:, feature_idx])
                            )

                            left_mask = current_data[:, feature_idx] <= split_val
                            right_mask = ~left_mask

                            if point[feature_idx] <= split_val:
                                current_data = current_data[left_mask]
                            else:
                                current_data = current_data[right_mask]

                            depth += 1

                            if len(current_data) == 1:
                                break

                        depths.append(depth)

                    avg_depth = np.mean(depths)
                    # Score d'anomalie (plus petit = plus anormal)
                    score = 2 ** (-avg_depth / np.log2(len(data_clean)))
                    anomaly_scores.append(score)

                anomaly_scores = np.array(anomaly_scores)
                threshold = np.percentile(anomaly_scores, (1-contamination)*100)
                predictions = (anomaly_scores > threshold).astype(int)

            elif method == 'local_outlier_factor':
                # LOF simplifié
                k = int(max(10, contamination * len(data_clean)))  # k voisins

                lof_scores = []
                for i, point in enumerate(data_clean):
                    # Distances à tous les autres points
                    distances = np.sqrt(np.sum((data_clean - point)**2, axis=1))
                    # k plus proches voisins (exclure soi-même)
                    k_nearest_indices = np.argsort(distances)[1:k+1]
                    k_distances = distances[k_nearest_indices]

                    # Densité locale
                    local_density = k / np.mean(k_distances)

                    # LOF score
                    neighbor_densities = []
                    for neighbor_idx in k_nearest_indices:
                        neighbor_point = data_clean[neighbor_idx]
                        neighbor_distances = np.sqrt(np.sum((data_clean - neighbor_point)**2, axis=1))
                        neighbor_k_indices = np.argsort(neighbor_distances)[1:k+1]
                        neighbor_k_distances = neighbor_distances[neighbor_k_indices]
                        neighbor_density = k / np.mean(neighbor_k_distances)
                        neighbor_densities.append(neighbor_density)

                    lof = np.mean(neighbor_densities) / local_density if local_density > 0 else 1
                    lof_scores.append(lof)

                lof_scores = np.array(lof_scores)
                threshold = np.percentile(lof_scores, (1-contamination)*100)
                predictions = (lof_scores > threshold).astype(int)

            elif method == 'one_class_svm':
                # One-Class SVM simplifié (approximation)
                # Utilisation d'une approche basée sur distance médiane

                # Calcul de la matrice de distances
                distances = np.zeros((n_samples, n_samples))
                for i in range(n_samples):
                    for j in range(n_samples):
                        distances[i, j] = np.sqrt(np.sum((data_clean[i] - data_clean[j])**2))

                # Score basé sur la médiane des distances
                median_distances = np.median(distances, axis=1)
                threshold = np.percentile(median_distances, (1-contamination)*100)
                predictions = (median_distances > threshold).astype(int)

            else:
                print(f"  Méthode {method} non reconnue")
                continue

            # Résultats
            n_anomalies = np.sum(predictions)
            anomaly_rate = n_anomalies / n_samples * 100

            print("6")

            anomaly_results[method] = {
                'predictions': predictions,
                'n_anomalies': n_anomalies,
                'anomaly_rate': anomaly_rate,
                'threshold': threshold
            }

        except Exception as e:
            print(f"  Erreur avec {method}: {e}")
            anomaly_results[method] = {'error': str(e)}

    return anomaly_results

# Test de la détection d'anomalies
print("Test de la détection avancée d'anomalies :")

# Génération de données avec anomalies connues
np.random.seed(42)
normal_data = np.random.multivariate_normal([0, 0], [[1, 0.3], [0.3, 1]], 200)
anomalies = np.random.uniform(-5, 5, (10, 2))  # Anomalies dans les coins

anomaly_test_data = np.vstack([normal_data, anomalies])

print(f"Données de test: {anomaly_test_data.shape} (avec {len(anomalies)} anomalies injectées)")

anomaly_results = advanced_anomaly_detection(anomaly_test_data,
                                           methods=['isolation_forest', 'local_outlier_factor'],
                                           contamination=0.1)

print("
Détection d'anomalies terminée !")

# Analyse comparative
print("
Comparaison des méthodes :")
for method, results in anomaly_results.items():
    if 'error' not in results:
        detected = results['n_anomalies']
        expected = len(anomalies)
        accuracy = 1 - abs(detected - expected) / expected
        print("6")
```

### **Analyse de la Stabilité des Données**

```python
print("=== ANALYSE DE STABILITÉ ===")

def data_stability_analysis(data, time_windows=None, stability_metrics=None):
    """Analyse de la stabilité temporelle des données"""

    if time_windows is None:
        time_windows = [50, 100, 200]

    if stability_metrics is None:
        stability_metrics = ['mean', 'std', 'range']

    n_samples, n_features = data.shape

    print("ANALYSE DE STABILITÉ TEMPORELLE")
    print("=" * 40)

    stability_results = {}

    for window_size in time_windows:
        if window_size >= n_samples:
            print(f"Fenêtre {window_size} trop grande pour {n_samples} échantillons")
            continue

        print(f"\nFenêtre de {window_size} échantillons:")

        window_results = {}

        for col in range(n_features):
            col_data = data[:, col]
            col_results = {}

            for metric in stability_metrics:
                metric_values = []

                for start_idx in range(0, n_samples - window_size + 1, window_size // 2):
                    end_idx = start_idx + window_size
                    window_data = col_data[start_idx:end_idx]

                    if metric == 'mean':
                        value = np.mean(window_data)
                    elif metric == 'std':
                        value = np.std(window_data)
                    elif metric == 'range':
                        value = np.max(window_data) - np.min(window_data)
                    elif metric == 'skewness':
                        value = stats.skew(window_data)
                    elif metric == 'kurtosis':
                        value = stats.kurtosis(window_data)

                    metric_values.append(value)

                # Analyse de la stabilité
                metric_array = np.array(metric_values)
                stability_score = np.std(metric_array) / (np.mean(np.abs(metric_array)) + 1e-10)

                col_results[metric] = {
                    'values': metric_array,
                    'mean': np.mean(metric_array),
                    'std': np.std(metric_array),
                    'stability_score': stability_score,
                    'variation_coefficient': np.std(metric_array) / (np.mean(metric_array) + 1e-10)
                }

                # Interprétation
                if stability_score < 0.1:
                    stability_level = "Très stable"
                elif stability_score < 0.3:
                    stability_level = "Stable"
                elif stability_score < 0.6:
                    stability_level = "Modérément stable"
                else:
                    stability_level = "Instable"

                print("6")

            window_results[f'feature_{col}'] = col_results

        stability_results[f'window_{window_size}'] = window_results

    return stability_results

# Test de l'analyse de stabilité
print("Test de l'analyse de stabilité temporelle :")

# Génération de séries temporelles avec différentes stabilités
np.random.seed(42)
n_points = 500

# Série stable
stable_series = 50 + 2 * np.random.randn(n_points)

# Série avec dérive
drift_series = 50 + 0.01 * np.arange(n_points) + 2 * np.random.randn(n_points)

# Série instable
unstable_series = 50 + 5 * np.sin(np.linspace(0, 8*np.pi, n_points)) + np.random.randn(n_points)

stability_test_data = np.column_stack([stable_series, drift_series, unstable_series])

stability_results = data_stability_analysis(stability_test_data,
                                          time_windows=[100, 200],
                                          stability_metrics=['mean', 'std', 'range'])

print("
Analyse de stabilité terminée !")
```

## 📈 Analyse de la Distribution et Normalité

### **Tests de Normalité Complets**

```python
print("=== TESTS DE NORMALITÉ COMPLETS ===")

def comprehensive_normality_tests(data, feature_names=None, alpha=0.05):
    """Suite complète de tests de normalité"""

    if feature_names is None:
        feature_names = [f'Feature_{i}' for i in range(data.shape[1])]

    print("SUITE DE TESTS DE NORMALITÉ")
    print("=" * 30)

    normality_results = {}

    for i, feature_name in enumerate(feature_names):
        if i >= data.shape[1]:
            break

        col_data = data[:, i]
        valid_data = col_data[~np.isnan(col_data)]

        if len(valid_data) < 3:
            continue

        print(f"\n{feature_name} (n={len(valid_data)})")
        print("-" * 30)

        # Statistiques descriptives
        mean_val = np.mean(valid_data)
        std_val = np.std(valid_data)
        skewness = stats.skew(valid_data)
        kurtosis = stats.kurtosis(valid_data)

        print("Statistiques descriptives :")
        print(".3f")

        # Test de Shapiro-Wilk (plus puissant pour petits échantillons)
        if len(valid_data) <= 5000:  # Limite de Shapiro
            shapiro_stat, shapiro_p = stats.shapiro(valid_data)
            shapiro_normal = shapiro_p > alpha
            print("
Test de Shapiro-Wilk :")
            print(".4f")
            print(f"  Normale: {'Oui' if shapiro_normal else 'Non'}")
        else:
            shapiro_stat, shapiro_p, shapiro_normal = None, None, None
            print("  Test Shapiro: Échantillon trop grand (>5000)")

        # Test de Kolmogorov-Smirnov
        try:
            # Test contre distribution normale avec même moyenne et écart-type
            ks_stat, ks_p = stats.kstest(valid_data, 'norm',
                                       args=(mean_val, std_val))
            ks_normal = ks_p > alpha
            print("
Test de Kolmogorov-Smirnov :")
            print(".4f")
            print(f"  Normale: {'Oui' if ks_normal else 'Non'}")
        except:
            ks_stat, ks_p, ks_normal = None, None, None
            print("  Test KS: Erreur de calcul")

        # Test d'Anderson-Darling (plus sensible aux queues)
        try:
            ad_result = stats.anderson(valid_data, dist='norm')
            ad_stat = ad_result.statistic

            # Seuils de signification
            significance_levels = ad_result.significance_level
            critical_values = ad_result.critical_values

            print("
Test d'Anderson-Darling :")
            print(".4f")

            for sig_level, crit_val in zip(significance_levels, critical_values):
                is_normal = ad_stat < crit_val
                print(".1f")
        except:
            ad_stat = None
            print("  Test AD: Erreur de calcul")

        # Test de Jarque-Bera (basé sur skewness et kurtosis)
        try:
            jb_stat, jb_p = stats.jarque_bera(valid_data)
            jb_normal = jb_p > alpha
            print("
Test de Jarque-Bera :")
            print(".4f")
            print(f"  Normale: {'Oui' if jb_normal else 'Non'}")
        except:
            jb_stat, jb_p, jb_normal = None, None, None
            print("  Test JB: Erreur de calcul")

        # Test de D'Agostino-Pearson (skewness + kurtosis)
        try:
            dagostino_stat, dagostino_p = stats.normaltest(valid_data)
            dagostino_normal = dagostino_p > alpha
            print("
Test de D'Agostino-Pearson :")
            print(".4f")
            print(f"  Normale: {'Oui' if dagostino_normal else 'Non'}")
        except:
            dagostino_stat, dagostino_p, dagostino_normal = None, None, None
            print("  Test DP: Erreur de calcul")

        # Conclusion globale
        tests_results = [shapiro_normal, ks_normal, jb_normal, dagostino_normal]
        valid_tests = [r for r in tests_results if r is not None]

        if valid_tests:
            normal_tests = sum(valid_tests)
            total_tests = len(valid_tests)
            normality_ratio = normal_tests / total_tests

            if normality_ratio >= 0.75:
                conclusion = "Distribution normale"
            elif normality_ratio >= 0.5:
                conclusion = "Distribution approximativement normale"
            else:
                conclusion = "Distribution non normale"
        else:
            conclusion = "Impossible à déterminer"

        print(f"\nConclusion: {conclusion} ({normal_tests}/{total_tests} tests positifs)")

        # Stockage des résultats
        normality_results[feature_name] = {
            'sample_size': len(valid_data),
            'mean': mean_val,
            'std': std_val,
            'skewness': skewness,
            'kurtosis': kurtosis,
            'shapiro': {'stat': shapiro_stat, 'p': shapiro_p, 'normal': shapiro_normal},
            'kolmogorov': {'stat': ks_stat, 'p': ks_p, 'normal': ks_normal},
            'jarque_bera': {'stat': jb_stat, 'p': jb_p, 'normal': jb_normal},
            'dagostino': {'stat': dagostino_stat, 'p': dagostino_p, 'normal': dagostino_normal},
            'conclusion': conclusion,
            'normality_ratio': normality_ratio if 'normality_ratio' in locals() else None
        }

    return normality_results

# Test des tests de normalité
print("Test des tests de normalité complets :")

# Différentes distributions pour test
np.random.seed(42)
normality_test_data = np.column_stack([
    np.random.normal(50, 10, 500),      # Normale
    np.random.exponential(2, 500),       # Exponentielle (non normale)
    np.random.uniform(0, 100, 500),      # Uniforme (non normale)
    np.random.lognormal(0, 1, 500)       # Log-normale (non normale)
])

feature_names = ['Normale', 'Exponentielle', 'Uniforme', 'Log-normale']

normality_results = comprehensive_normality_tests(normality_test_data, feature_names)

print("
Tests de normalité terminés !")
```

### **Analyse de la Forme des Distributions**

```python
print("=== ANALYSE DE LA FORME DES DISTRIBUTIONS ===")

def distribution_shape_analysis(data, feature_names=None):
    """Analyse détaillée de la forme des distributions"""

    if feature_names is None:
        feature_names = [f'Feature_{i}' for i in range(data.shape[1])]

    print("ANALYSE DE LA FORME DES DISTRIBUTIONS")
    print("=" * 40)

    shape_analysis = {}

    for i, feature_name in enumerate(feature_names):
        if i >= data.shape[1]:
            break

        col_data = data[:, i]
        valid_data = col_data[~np.isnan(col_data)]

        if len(valid_data) < 10:
            continue

        print(f"\n{feature_name}")
        print("-" * 20)

        # Mesures de forme
        mean_val = np.mean(valid_data)
        median_val = np.median(valid_data)
        mode_val = stats.mode(valid_data, keepdims=True)[0][0]
        std_val = np.std(valid_data)
        var_val = np.var(valid_data)

        skewness = stats.skew(valid_data)
        kurtosis = stats.kurtosis(valid_data)

        # Mesures de dispersion
        iqr = stats.iqr(valid_data)  # Intervalle interquartile
        mad = np.median(np.abs(valid_data - median_val))  # Median Absolute Deviation

        # Mesures de concentration
        cv = std_val / mean_val if mean_val != 0 else 0  # Coefficient de variation

        print("Mesures de tendance centrale :")
        print(".3f")

        print("Mesures de dispersion :")
        print(".3f")

        print("Mesures de forme :")
        print(".3f")

        print("Mesures de concentration :")
        print(".3f")

        # Analyse qualitative de la forme
        shape_characteristics = []

        # Asymétrie
        if abs(skewness) < 0.5:
            shape_characteristics.append("symétrique")
        elif skewness > 0.5:
            shape_characteristics.append("asymétrique à droite (queue droite)")
        else:
            shape_characteristics.append("asymétrique à gauche (queue gauche)")

        # Aplatissement
        if abs(kurtosis) < 0.5:
            shape_characteristics.append("aplatissement normal")
        elif kurtosis > 0.5:
            shape_characteristics.append("distribution pointue (léptokurtique)")
        else:
            shape_characteristics.append("distribution plate (platykurtique)")

        # Concentration
        if cv < 0.1:
            shape_characteristics.append("très concentrée")
        elif cv < 0.3:
            shape_characteristics.append("concentrée")
        elif cv < 0.6:
            shape_characteristics.append("moyennement dispersée")
        else:
            shape_characteristics.append("très dispersée")

        # Comparaison moyenne/médiane
        mean_median_diff = abs(mean_val - median_val) / std_val
        if mean_median_diff < 0.1:
            shape_characteristics.append("moyenne ≈ médiane (équilibre)")
        elif mean_median_diff > 0.3:
            shape_characteristics.append("moyenne ≠ médiane (déséquilibre)")

        print("
Caractéristiques de forme :")
        for char in shape_characteristics:
            print(f"  • {char}")

        # Classification automatique
        if abs(skewness) < 0.5 and abs(kurtosis) < 0.5:
            distribution_type = "Normale ou quasi-normale"
        elif skewness > 1 and kurtosis > 1:
            distribution_type = "Exponentielle ou Gamma"
        elif skewness < -1:
            distribution_type = "Asymétrique gauche (Beta, etc.)"
        elif abs(skewness) < 0.5 and kurtosis < -1:
            distribution_type = "Uniforme ou plate"
        else:
            distribution_type = "Autre distribution asymétrique"

        print(f"\nClassification suggérée: {distribution_type}")

        # Stockage des résultats
        shape_analysis[feature_name] = {
            'central_tendency': {
                'mean': mean_val,
                'median': median_val,
                'mode': mode_val
            },
            'dispersion': {
                'std': std_val,
                'variance': var_val,
                'iqr': iqr,
                'mad': mad,
                'cv': cv
            },
            'shape': {
                'skewness': skewness,
                'kurtosis': kurtosis,
                'characteristics': shape_characteristics,
                'suggested_type': distribution_type
            }
        }

    return shape_analysis

# Test de l'analyse de forme
print("Test de l'analyse de forme des distributions :")

shape_test_data = normality_test_data  # Utilisation des mêmes données

shape_analysis = distribution_shape_analysis(shape_test_data, feature_names)

print("
Analyse de forme terminée !")
```

---

## 🎯 GUIDE DE CHOIX : Quelle Analyse pour Quel Cas ?

### **Choisissez l'analyse univariée quand :**
- Vous voulez comprendre chaque variable individuellement
- Vous cherchez des outliers ou anomalies
- Vous voulez vérifier la normalité des distributions
- Vous préparez des transformations de features

### **Choisissez l'analyse bivariée quand :**
- Vous voulez identifier les relations entre variables
- Vous cherchez des corrélations importantes
- Vous voulez détecter des patterns multivariés
- Vous préparez des analyses de dépendance

### **Choisissez la détection d'anomalies quand :**
- Vous suspectez des données aberrantes
- Vous voulez nettoyer le dataset
- Vous analysez des données de capteurs ou financières
- Vous voulez identifier des événements rares

### **Choisissez l'analyse de stabilité quand :**
- Vos données sont temporelles ou séquentielles
- Vous voulez vérifier la stationnarité
- Vous analysez des processus dynamiques
- Vous voulez détecter des changements conceptuels

### **Choisissez les tests de normalité quand :**
- Vous choisissez des algorithmes paramétriques
- Vous voulez appliquer des transformations
- Vous validez des hypothèses statistiques
- Vous comparez des distributions

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : Analyse sans Contexte Métier**

```python
print("=== PIÈGE : ANALYSE SANS CONTEXTE ===")

# Exemple de données médicales
np.random.seed(42)
age = np.random.normal(45, 15, 1000)
cholestérol = 180 + 0.5 * age + np.random.normal(0, 20, 1000)

# Analyse statistique pure
print("Analyse statistique pure :")
print(".3f")
print(".3f")

# Mais dans le contexte médical :
print("\nDans le contexte médical :")
print("• Cholestérol > 240 mg/dL = Risque cardiovasculaire élevé")
print("• Corrélation âge-cholestérol est normale et attendue")
print("• Les 'outliers' pourraient être des cas pathologiques importants")

high_risk = np.sum(cholestérol > 240)
print(f"• Patients à haut risque : {high_risk} ({high_risk/len(cholestérol)*100:.1f}%)")

print("\nConclusion : L'analyse doit toujours être guidée par le contexte métier !")
```

### **Erreur #2 : Sur-interprétation des Corrélations**

```python
print("=== PIÈGE : SUR-INTERPRÉTATION ===")

# Données avec corrélation parfaite mais sans causalité
np.random.seed(42)
n = 1000
x = np.random.normal(50, 10, n)
y = 2 * x + np.random.normal(0, 1, n)  # Forte corrélation

correlation = np.corrcoef(x, y)[0, 1]
print(".3f")
print("Interprétation naïve : X cause Y")

# Mais si on ajoute une variable confondante
z = x + np.random.normal(0, 5, n)  # Z dépend de X
y_real = y + 0.1 * z  # Y dépend aussi de Z

# Analyse multivariée
from scipy import stats
partial_corr = correlation  # Approximation simplifiée

print("
Avec analyse multivariée :")
print("• Corrélation partielle X-Y (contrôlée par Z) : Forte")
print("• Z influence aussi Y")
print("• La relation X→Y pourrait être indirecte via Z")

print("\nRappel : Corrélation ≠ Causalité")
print("• Toujours chercher les variables confondantes")
print("• Considérer les directions causales possibles")
print("• Utiliser des méthodes causales quand possible")
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : EDA Complet d'un Dataset Réel**

```python
print("=== EXERCICE : EDA COMPLET ===")

def complete_eda_pipeline(data, target=None, feature_names=None):
    """
    Pipeline complet d'EDA avec NumPy

    Parameters:
    data : array-like, données à analyser
    target : array-like, variable cible (optionnel)
    feature_names : list, noms des features
    """

    if feature_names is None:
        feature_names = [f'Feature_{i}' for i in range(data.shape[1])]

    print("PIPELINE EDA COMPLET AVEC NUMPY")
    print("=" * 50)
    print(f"Dataset: {data.shape[0]} échantillons, {data.shape[1]} features")

    eda_report = {
        'dataset_info': {
            'shape': data.shape,
            'feature_names': feature_names,
            'has_target': target is not None
        },
        'steps_completed': [],
        'insights': []
    }

    # Étape 1: Analyse des données manquantes
    print("
1. ANALYSE DES DONNÉES MANQUANTES")
    missing_analysis = {}

    for i, name in enumerate(feature_names):
        if i < data.shape[1]:
            col_data = data[:, i]
            missing_count = np.sum(np.isnan(col_data))
            missing_rate = missing_count / len(col_data) * 100

            missing_analysis[name] = {
                'missing_count': missing_count,
                'missing_rate': missing_rate
            }

            if missing_rate > 5:
                status = "CRITIQUE" if missing_rate > 30 else "ÉLEVÉ" if missing_rate > 15 else "MODÉRÉ"
                print("6")
                eda_report['insights'].append(f"Feature {name}: {missing_rate:.1f}% manquant ({status})")

    total_missing = np.sum(np.isnan(data))
    missing_rate_global = total_missing / (data.shape[0] * data.shape[1]) * 100
    print(".1f")

    eda_report['steps_completed'].append('missing_data_analysis')
    eda_report['missing_analysis'] = missing_analysis

    # Étape 2: Statistiques descriptives
    print("
2. STATISTIQUES DESCRIPTIVES")
    descriptive_stats = {}

    for i, name in enumerate(feature_names):
        if i < data.shape[1]:
            col_data = data[:, i]
            valid_data = col_data[~np.isnan(col_data)]

            if len(valid_data) > 0:
                stats_dict = {
                    'count': len(valid_data),
                    'mean': np.mean(valid_data),
                    'std': np.std(valid_data),
                    'min': np.min(valid_data),
                    'max': np.max(valid_data),
                    'median': np.median(valid_data),
                    'skewness': stats.skew(valid_data),
                    'kurtosis': stats.kurtosis(valid_data)
                }

                descriptive_stats[name] = stats_dict

                # Insights automatiques
                if abs(stats_dict['skewness']) > 1:
                    eda_report['insights'].append(f"Feature {name}: distribution asymétrique (skewness={stats_dict['skewness']:.2f})")

                if stats_dict['std'] / stats_dict['mean'] > 0.5:
                    eda_report['insights'].append(f"Feature {name}: forte dispersion (CV={stats_dict['std']/stats_dict['mean']:.2f})")

    eda_report['steps_completed'].append('descriptive_statistics')
    eda_report['descriptive_stats'] = descriptive_stats

    # Étape 3: Analyse des outliers
    print("
3. ANALYSE DES OUTLIERS")
    outlier_analysis = {}

    for i, name in enumerate(feature_names):
        if i < data.shape[1]:
            col_data = data[:, i]
            valid_data = col_data[~np.isnan(col_data)]

            if len(valid_data) > 10:
                Q1, Q3 = np.percentile(valid_data, [25, 75])
                IQR = Q3 - Q1
                lower_bound = Q1 - 1.5 * IQR
                upper_bound = Q3 + 1.5 * IQR

                outliers = valid_data[(valid_data < lower_bound) | (valid_data > upper_bound)]
                outlier_rate = len(outliers) / len(valid_data) * 100

                outlier_analysis[name] = {
                    'outlier_count': len(outliers),
                    'outlier_rate': outlier_rate,
                    'lower_bound': lower_bound,
                    'upper_bound': upper_bound
                }

                if outlier_rate > 5:
                    eda_report['insights'].append(f"Feature {name}: {outlier_rate:.1f}% outliers détectés")

    eda_report['steps_completed'].append('outlier_analysis')
    eda_report['outlier_analysis'] = outlier_analysis

    # Étape 4: Analyse de corrélation
    print("
4. ANALYSE DE CORRÉLATION")
    # Nettoyage temporaire pour corrélation
    data_clean = data.copy()
    for col in range(data.shape[1]):
        col_data = data[:, col]
        nan_mask = np.isnan(col_data)
        if np.any(nan_mask):
            median_val = np.nanmedian(col_data)
            data_clean[nan_mask, col] = median_val

    corr_matrix = np.corrcoef(data_clean.T)
    correlation_analysis = {}

    for i in range(len(feature_names)):
        for j in range(i+1, len(feature_names)):
            if i < data.shape[1] and j < data.shape[1]:
                corr_val = corr_matrix[i, j]
                abs_corr = abs(corr_val)

                if abs_corr > 0.7:
                    strength = "très forte"
                elif abs_corr > 0.5:
                    strength = "forte"
                elif abs_corr > 0.3:
                    strength = "modérée"
                else:
                    continue  # Pas assez significative

                direction = "positive" if corr_val > 0 else "négative"
                correlation_analysis[f'{feature_names[i]}_vs_{feature_names[j]}'] = {
                    'correlation': corr_val,
                    'strength': strength,
                    'direction': direction
                }

                eda_report['insights'].append(
                    f"Corrélation {strength} {direction} entre {feature_names[i]} et {feature_names[j]} (r={corr_val:.3f})"
                )

    eda_report['steps_completed'].append('correlation_analysis')
    eda_report['correlation_analysis'] = correlation_analysis

    # Étape 5: Analyse avec target (si disponible)
    if target is not None:
        print("
5. ANALYSE AVEC VARIABLE CIBLE")
        target_analysis = {}

        # Corrélation avec target
        target_clean = target.copy()
        if np.any(np.isnan(target_clean)):
            target_median = np.nanmedian(target_clean)
            target_clean[np.isnan(target_clean)] = target_median

        for i, name in enumerate(feature_names):
            if i < data.shape[1]:
                feature_clean = data_clean[:, i]
                target_corr = np.corrcoef(feature_clean, target_clean)[0, 1]
                abs_corr = abs(target_corr)

                if abs_corr > 0.3:
                    strength = "forte" if abs_corr > 0.6 else "modérée"
                    direction = "positive" if target_corr > 0 else "négative"
                    eda_report['insights'].append(
                        f"Feature {name}: corrélation {strength} {direction} avec target (r={target_corr:.3f})"
                    )

                target_analysis[name] = {
                    'correlation_with_target': target_corr,
                    'abs_correlation': abs_corr
                }

        eda_report['steps_completed'].append('target_analysis')
        eda_report['target_analysis'] = target_analysis

    # Étape 6: Recommandations automatiques
    print("
6. RECOMMANDATIONS")
    recommendations = []

    # Recommandations sur données manquantes
    if missing_rate_global > 10:
        recommendations.append("Considérer l'imputation des valeurs manquantes (moyenne/médiane pour données numériques)")
    elif missing_rate_global > 5:
        recommendations.append("Vérifier si les données manquantes sont MCAR (Missing Completely At Random)")

    # Recommandations sur outliers
    total_outliers = sum([info['outlier_count'] for info in outlier_analysis.values()])
    if total_outliers / data.shape[0] > 0.1:
        recommendations.append("Nombre élevé d'outliers détectés - considérer robust scaling ou winsorisation")

    # Recommandations sur features
    if len(correlation_analysis) > 5:
        recommendations.append("Forte multicolinéarité détectée - considérer PCA ou sélection de features")

    # Recommandations sur transformations
    skewed_features = [name for name, stats in descriptive_stats.items() if abs(stats['skewness']) > 1]
    if skewed_features:
        recommendations.append(f"Features asymétriques détectées: {skewed_features} - considérer transformations log ou Box-Cox")

    eda_report['recommendations'] = recommendations

    # Rapport final
    print("
RAPPORT EDA FINAL")
    print("=" * 30)
    print(f"Étapes complétées: {len(eda_report['steps_completed'])}")
    print(f"Insights découverts: {len(eda_report['insights'])}")

    if eda_report['insights']:
        print("
PRINCIPAUX INSIGHTS:")
        for i, insight in enumerate(eda_report['insights'][:5], 1):  # Top 5
            print(f"{i}. {insight}")

    if recommendations:
        print("
RECOMMANDATIONS:")
        for i, rec in enumerate(recommendations, 1):
            print(f"{i}. {rec}")

    return eda_report

# Test du pipeline EDA complet
print("Test du pipeline EDA complet :")

# Génération d'un dataset réaliste
np.random.seed(42)
n_samples, n_features = 1000, 5

# Features avec différentes caractéristiques
synthetic_data = np.column_stack([
    np.random.normal(50, 10, n_samples),      # Age
    np.random.exponential(50000, n_samples),  # Revenus (asymétriques)
    np.random.normal(70, 15, n_samples),      # Score
    np.random.beta(2, 5, n_samples) * 100,    # Probabilité
    np.random.uniform(0, 10, n_samples)       # Variable uniforme
])

# Ajout de données manquantes et outliers réalistes
missing_mask = np.random.rand(*synthetic_data.shape) < 0.08
synthetic_data[missing_mask] = np.nan

# Outliers
outlier_indices = np.random.choice(n_samples, 50, replace=False)
synthetic_data[outlier_indices] += np.random.choice([-1, 1], 50).reshape(-1, 1) * \
                                   np.random.uniform(30, 80, (50, n_features))

# Target simulée
target = (0.3 * synthetic_data[:, 0] + 0.2 * synthetic_data[:, 2] +
          0.1 * synthetic_data[:, 3] + np.random.normal(0, 5, n_samples))

feature_names = ['Age', 'Revenus', 'Score', 'Probabilité', 'Variable_X']

eda_report = complete_eda_pipeline(synthetic_data, target, feature_names)

print("
EDA complet terminé avec succès ! 🎉")
print(f"Dataset analysé: {eda_report['dataset_info']['shape']}")
print(f"Insights générés: {len(eda_report['insights'])}")
```

---

## 🎉 CONCLUSION

**L'EDA transforme des données brutes en connaissances exploitables.** NumPy offre tous les outils nécessaires pour une analyse exploratoire complète et rigoureuse.

**Règle d'or :**
- **Commencez toujours par l'EDA** avant la modélisation
- **Comprenez vos données** avant de les transformer
- **Validez vos hypothèses** avec des analyses statistiques
- **Documentez vos découvertes** pour la reproductibilité
- **Itérez l'analyse** au fur et à mesure que vous apprenez

---

## 📋 POINTS CLÉS À RETENIR

### **Analyse Univariée :**
✅ **Statistiques descriptives** : mean, median, std, skewness, kurtosis
✅ **Tests de normalité** : Shapiro, Kolmogorov, Anderson-Darling
✅ **Détection d'outliers** : IQR, Z-score, méthodes robustes
✅ **Analyse de forme** : asymétrie, aplatissement, concentration

### **Analyse Bivariée :**
✅ **Matrice de corrélation** : Pearson, Spearman, Kendall
✅ **Analyse qualitative** : force et direction des relations
✅ **Corrélations partielles** : contrôle des variables confondantes
✅ **Patterns de dépendance** : linéaire, non-linéaire, monotone

### **Analyse Multivariée :**
✅ **Clustering** : K-means, DBSCAN, méthodes hiérarchiques
✅ **Réduction dimensionnelle** : PCA, t-SNE, UMAP
✅ **Analyse de variance** : ANOVA, MANOVA
✅ **Réseaux de corrélation** : visualisation des interdépendances

### **Analyse Temporelle :**
✅ **Stabilité temporelle** : stationnarité, changements conceptuels
✅ **Patterns saisonniers** : décomposition trend-saison-bruit
✅ **Analyse spectrale** : fréquences dominantes, périodicité
✅ **Prévision** : modèles ARIMA, Prophet, LSTM

### **Bonnes Pratiques :**
✅ **Échantillonnage** : représentativité et taille d'échantillon
✅ **Robustesse** : méthodes résistantes aux outliers
✅ **Validation** : tests statistiques et significativité
✅ **Visualisation** : graphs pour communiquer les insights
✅ **Documentation** : rapports reproductibles et traçables

### **Outils Complémentaires :**
✅ **pandas** : manipulation de DataFrames
✅ **matplotlib/seaborn** : visualisation avancée
✅ **scipy.stats** : tests statistiques complets
✅ **sklearn** : preprocessing et feature engineering
✅ **statsmodels** : modèles statistiques avancés
