# 11.2 Feature Engineering avec NumPy

## Introduction

**Le feature engineering crée de nouvelles variables informatives à partir des données brutes.** NumPy offre des outils puissants pour transformer, combiner et enrichir les features de manière efficace et vectorisée.

## 🎯 Qu'est-ce que le Feature Engineering ?

**Le feature engineering transforme les variables existantes en features plus prédictives.** Il comprend la création de nouvelles variables, la transformation des distributions, et l'extraction d'informations cachées.

### 📝 Objectifs du Feature Engineering :
- **Extraire l'information** cachée dans les données brutes
- **Améliorer la performance** des modèles prédictifs
- **Réduire la dimensionalité** tout en préservant l'information
- **Créer des features robustes** aux variations des données
- **Faciliter l'interprétation** des modèles

### 💡 Types de Features Engineering :
- **Transformation** : Changement d'échelle ou distribution
- **Création** : Nouvelles variables à partir d'existantes
- **Sélection** : Identification des features les plus importantes
- **Extraction** : Réduction de dimension (PCA, etc.)
- **Encodage** : Variables catégorielles en numériques

## 🔄 Transformations de Features

### **Transformations Mathématiques Avancées**

```python
print("=== TRANSFORMATIONS MATHÉMATIQUES AVANCÉES ===")

import numpy as np
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

def advanced_feature_transformations(data, transformations=None):
    """Transformations mathématiques avancées des features"""

    if transformations is None:
        transformations = ['log', 'sqrt', 'boxcox', 'yeojohnson', 'polynomial']

    transformed_data = data.copy()
    transformation_info = {}

    print("TRANSFORMATIONS MATHÉMATIQUES AVANCÉES")
    print("=" * 50)

    for col in range(data.shape[1]):
        col_data = data[:, col]
        original_skew = stats.skew(col_data)

        print(f"\nColonne {col} - Asymétrie originale: {original_skew:.3f}")

        best_transformation = 'none'
        best_skew = abs(original_skew)
        best_data = col_data.copy()

        # Test de différentes transformations
        for transform in transformations:
            try:
                if transform == 'log':
                    # Transformation logarithmique (données positives)
                    if np.all(col_data > 0):
                        transformed = np.log(col_data)
                        method = 'log'
                    elif np.all(col_data >= 0):
                        # Translation pour rendre positif
                        min_val = np.min(col_data)
                        transformed = np.log(col_data - min_val + 1e-10)
                        method = 'log_shifted'
                    else:
                        continue

                elif transform == 'sqrt':
                    # Racine carrée (données positives)
                    if np.all(col_data >= 0):
                        transformed = np.sqrt(col_data)
                        method = 'sqrt'
                    else:
                        continue

                elif transform == 'boxcox':
                    # Box-Cox (données strictement positives)
                    if np.all(col_data > 0):
                        transformed, lambda_param = stats.boxcox(col_data)
                        method = f'boxcox_{lambda_param:.3f}'
                    else:
                        continue

                elif transform == 'yeojohnson':
                    # Yeo-Johnson (gère les données négatives)
                    transformed, lambda_param = stats.yeojohnson(col_data)
                    method = f'yeojohnson_{lambda_param:.3f}'

                elif transform == 'polynomial':
                    # Features polynomiales (degré 2)
                    transformed = col_data ** 2
                    method = 'polynomial_2'

                elif transform == 'reciprocal':
                    # Inverse (éviter division par zéro)
                    transformed = 1 / (col_data + 1e-10)
                    method = 'reciprocal'

                # Évaluation de la transformation
                new_skew = abs(stats.skew(transformed))

                if new_skew < best_skew:
                    best_skew = new_skew
                    best_transformation = method
                    best_data = transformed

                print("6")

            except Exception as e:
                print(f"   ❌ {transform}: Erreur ({e})")
                continue

        # Application de la meilleure transformation
        transformed_data[:, col] = best_data

        transformation_info[col] = {
            'original_skew': original_skew,
            'best_transformation': best_transformation,
            'final_skew': best_skew,
            'improvement': abs(original_skew) - best_skew
        }

        print("6")

    return transformed_data, transformation_info

# Test des transformations
print("Test des transformations mathématiques avancées :")

# Génération de données avec différentes distributions
np.random.seed(42)
test_data = np.column_stack([
    np.random.exponential(2, 500),      # Exponentielle (asymétrique droite)
    np.random.beta(2, 5, 500),          # Beta (asymétrique gauche)
    np.random.normal(50, 10, 500),      # Normale (symétrique)
    np.random.lognormal(0, 1, 500)      # Log-normale (fortement asymétrique)
])

transformed_data, transform_info = advanced_feature_transformations(test_data)

print("
Résumé des transformations appliquées :")
for col, info in transform_info.items():
    print("6")
```

### **Features d'Interaction et Combinaisons**

```python
print("=== FEATURES D'INTERACTION ===")

def create_interaction_features(data, max_degree=2, interaction_type='all'):
    """Création de features d'interaction entre variables"""

    n_samples, n_features = data.shape
    interaction_features = []

    print(f"Création de features d'interaction (degré {max_degree})")
    print(f"Features originales: {n_features}")

    if interaction_type == 'all' or interaction_type == 'polynomial':
        # Features polynomiales (puissances)
        for degree in range(2, max_degree + 1):
            for col in range(n_features):
                poly_feature = data[:, col] ** degree
                interaction_features.append(poly_feature.reshape(-1, 1))
                print(f"  Ajouté: X{col}^{degree}")

    if interaction_type == 'all' or interaction_type == 'product':
        # Produits entre variables
        for i in range(n_features):
            for j in range(i + 1, n_features):
                product_feature = data[:, i] * data[:, j]
                interaction_features.append(product_feature.reshape(-1, 1))
                print(f"  Ajouté: X{i} × X{j}")

    if interaction_type == 'all' or interaction_type == 'ratio':
        # Ratios entre variables (éviter division par zéro)
        for i in range(n_features):
            for j in range(n_features):
                if i != j:
                    ratio_feature = data[:, i] / (data[:, j] + 1e-10)
                    interaction_features.append(ratio_feature.reshape(-1, 1))
                    print(f"  Ajouté: X{i} / X{j}")

    if interaction_type == 'all' or interaction_type == 'difference':
        # Différences entre variables
        for i in range(n_features):
            for j in range(i + 1, n_features):
                diff_feature = data[:, i] - data[:, j]
                interaction_features.append(diff_feature.reshape(-1, 1))
                print(f"  Ajouté: X{i} - X{j}")

    # Concaténation de toutes les features
    if interaction_features:
        interaction_matrix = np.hstack(interaction_features)
        result = np.hstack([data, interaction_matrix])
    else:
        result = data

    print(f"\nTotal features après ajout: {result.shape[1]}")
    print(f"Features d'interaction ajoutées: {result.shape[1] - n_features}")

    return result

# Test des features d'interaction
print("Test des features d'interaction :")

# Données simples pour l'exemple
np.random.seed(42)
simple_data = np.random.randn(100, 3)

# Création d'interactions
data_with_interactions = create_interaction_features(simple_data,
                                                   max_degree=2,
                                                   interaction_type='all')

print(f"\nShape originale: {simple_data.shape}")
print(f"Shape avec interactions: {data_with_interactions.shape}")

# Analyse de la corrélation des nouvelles features
correlation_matrix = np.corrcoef(data_with_interactions.T)
print("
Corrélations des 5 premières features :")
for i in range(min(5, correlation_matrix.shape[0])):
    for j in range(min(5, correlation_matrix.shape[1])):
        corr = correlation_matrix[i, j]
        print("6")
```

## 📊 Features Temporelles et Sérielles

### **Extraction de Features Temporelles**

```python
print("=== FEATURES TEMPORELLES ===")

def extract_temporal_features(time_series, window_size=10):
    """Extraction de features temporelles à partir de séries chronologiques"""

    n_samples = len(time_series)
    temporal_features = []

    print(f"Extraction de features temporelles (fenêtre: {window_size})")

    # Features de base
    temporal_features.append(time_series.reshape(-1, 1))  # Série originale

    # Features statistiques glissantes
    rolling_mean = []
    rolling_std = []
    rolling_min = []
    rolling_max = []

    for i in range(window_size, n_samples + 1):
        window = time_series[i-window_size:i]

        rolling_mean.append(np.mean(window))
        rolling_std.append(np.std(window))
        rolling_min.append(np.min(window))
        rolling_max.append(np.max(window))

    # Conversion en arrays
    rolling_mean = np.array(rolling_mean)
    rolling_std = np.array(rolling_std)
    rolling_min = np.array(rolling_min)
    rolling_max = np.array(rolling_max)

    temporal_features.extend([
        rolling_mean.reshape(-1, 1),
        rolling_std.reshape(-1, 1),
        rolling_min.reshape(-1, 1),
        rolling_max.reshape(-1, 1)
    ])

    print("  Ajouté: Moyenne glissante")
    print("  Ajouté: Écart-type glissant")
    print("  Ajouté: Minimum glissant")
    print("  Ajouté: Maximum glissant")

    # Features de tendance
    trend_features = []

    for i in range(window_size, n_samples + 1):
        window = time_series[i-window_size:i]

        # Pente de régression linéaire
        x = np.arange(window_size)
        slope, _ = np.polyfit(x, window, 1)
        trend_features.append(slope)

    trend_features = np.array(trend_features)
    temporal_features.append(trend_features.reshape(-1, 1))
    print("  Ajouté: Pente de tendance")

    # Features saisonniers (différences)
    seasonal_features = []

    # Différences d'ordre 1
    diff_1 = np.diff(time_series, n=1)
    seasonal_features.append(diff_1.reshape(-1, 1))
    print("  Ajouté: Différences 1er ordre")

    # Différences d'ordre 2 (si assez de données)
    if len(time_series) > window_size:
        diff_2 = np.diff(time_series, n=2)
        seasonal_features.append(diff_2.reshape(-1, 1))
        print("  Ajouté: Différences 2ème ordre")

    # Concaténation de toutes les features
    all_features = []
    max_length = max(len(feat) for feat in temporal_features)

    for feature in temporal_features:
        if len(feature) < max_length:
            # Padding pour aligner les longueurs
            padding = np.full((max_length - len(feature), feature.shape[1]), np.nan)
            feature = np.vstack([padding, feature])
        all_features.append(feature)

    result = np.hstack(all_features)

    print("
Résumé de l'extraction temporelle :")
    print(f"  Longueur série originale: {n_samples}")
    print(f"  Features extraites: {result.shape[1]}")
    print(f"  Échantillons avec features: {result.shape[0]}")

    return result

# Test des features temporelles
print("Test des features temporelles :")

# Génération d'une série temporelle simulée
np.random.seed(42)
n_points = 200

# Série avec tendance et saisonnalité
t = np.linspace(0, 4*np.pi, n_points)
trend = 0.1 * t
seasonal = np.sin(2*t) + 0.5 * np.cos(4*t)
noise = 0.2 * np.random.randn(n_points)

time_series = trend + seasonal + noise

print(f"Série temporelle générée: {len(time_series)} points")

# Extraction des features
temporal_features = extract_temporal_features(time_series, window_size=20)

print(f"\nFeatures temporelles extraites: {temporal_features.shape}")

# Analyse des corrélations temporelles
if temporal_features.shape[1] > 1:
    temp_corr = np.corrcoef(temporal_features.T)
    print("
Corrélations entre features temporelles :")
    feature_names = ['Original', 'Rolling_Mean', 'Rolling_Std', 'Rolling_Min',
                    'Rolling_Max', 'Trend', 'Diff_1', 'Diff_2'][:temporal_features.shape[1]]

    for i in range(min(5, len(feature_names))):
        for j in range(min(5, len(feature_names))):
            if i != j:
                corr = temp_corr[i, j]
                if abs(corr) > 0.5:
                    print("6")
```

### **Features de Distance et Similarité**

```python
print("=== FEATURES DE DISTANCE ET SIMILARITÉ ===")

def create_distance_features(data, n_neighbors=5, distance_metrics=None):
    """Création de features basées sur les distances aux voisins"""

    if distance_metrics is None:
        distance_metrics = ['euclidean', 'manhattan', 'cosine']

    n_samples, n_features = data.shape
    distance_features = []

    print(f"Création de features de distance ({n_neighbors} voisins)")

    for metric in distance_metrics:
        print(f"\nMétrique: {metric}")

        # Calcul de la matrice de distances
        if metric == 'euclidean':
            # Distance euclidienne vectorisée
            diff = data[:, np.newaxis, :] - data[np.newaxis, :, :]
            distances = np.sqrt(np.sum(diff**2, axis=2))

        elif metric == 'manhattan':
            # Distance de Manhattan
            diff = data[:, np.newaxis, :] - data[np.newaxis, :, :]
            distances = np.sum(np.abs(diff), axis=2)

        elif metric == 'cosine':
            # Similarité cosinus (1 - cosinus = distance)
            dot_products = data @ data.T
            norms = np.linalg.norm(data, axis=1)
            similarities = dot_products / (norms[:, np.newaxis] * norms[np.newaxis, :])
            distances = 1 - similarities

        # Pour chaque point, extraire les distances aux k plus proches voisins
        for k in range(1, n_neighbors + 1):
            # Trier les distances (exclure la distance à soi-même)
            sorted_distances = np.sort(distances, axis=1)

            if metric == 'cosine':
                # Pour la similarité cosinus, prendre les plus similaires (distances faibles)
                kth_distance = sorted_distances[:, k]
            else:
                # Pour les distances, prendre les k-ièmes plus proches
                kth_distance = sorted_distances[:, k]

            distance_features.append(kth_distance.reshape(-1, 1))
            print(".3f")

        # Distance moyenne aux k plus proches voisins
        mean_distance = np.mean(sorted_distances[:, 1:n_neighbors+1], axis=1)
        distance_features.append(mean_distance.reshape(-1, 1))
        print(".3f")

        # Écart-type des distances aux k plus proches voisins
        std_distance = np.std(sorted_distances[:, 1:n_neighbors+1], axis=1)
        distance_features.append(std_distance.reshape(-1, 1))
        print(".3f")

    # Concaténation des features
    if distance_features:
        distance_matrix = np.hstack(distance_features)
        result = np.hstack([data, distance_matrix])
    else:
        result = data

    print("
Résumé des features de distance :")
    print(f"  Features originales: {n_features}")
    print(f"  Features de distance ajoutées: {len(distance_features)}")
    print(f"  Total features: {result.shape[1]}")

    return result

# Test des features de distance
print("Test des features de distance :")

# Données 2D pour visualisation
np.random.seed(42)
distance_data = np.random.multivariate_normal([0, 0], [[1, 0.5], [0.5, 1]], 100)

# Ajout de quelques outliers
outliers = np.random.uniform(-5, 5, (5, 2))
distance_data = np.vstack([distance_data, outliers])

print(f"Données de test: {distance_data.shape}")

# Création des features de distance
data_with_distances = create_distance_features(distance_data,
                                             n_neighbors=3,
                                             distance_metrics=['euclidean', 'cosine'])

print(f"\nDonnées avec features de distance: {data_with_distances.shape}")

# Analyse des nouvelles features
print("
Analyse des features de distance :")
for i in range(distance_data.shape[1], data_with_distances.shape[1]):
    feature_values = data_with_distances[:, i]
    print("6")
```

## 🔍 Features de Groupement et Clustering

### **Features Basées sur le Clustering**

```python
print("=== FEATURES DE CLUSTERING ===")

def create_clustering_features(data, n_clusters_range=range(2, 6), method='kmeans'):
    """Création de features basées sur le clustering"""

    from sklearn.cluster import KMeans
    from sklearn.metrics import silhouette_score

    n_samples, n_features = data.shape
    clustering_features = []

    print(f"Création de features de clustering ({method})")

    best_n_clusters = 2
    best_silhouette = -1

    # Test de différents nombres de clusters
    for n_clusters in n_clusters_range:
        try:
            if method == 'kmeans':
                kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
                cluster_labels = kmeans.fit_predict(data)
                centroids = kmeans.cluster_centers_

            # Calcul du score de silhouette
            if n_clusters > 1 and n_samples > n_clusters:
                silhouette_avg = silhouette_score(data, cluster_labels)
                print("6")

                if silhouette_avg > best_silhouette:
                    best_silhouette = silhouette_avg
                    best_n_clusters = n_clusters
            else:
                silhouette_avg = 0

        except Exception as e:
            print(f"  Erreur avec {n_clusters} clusters: {e}")
            continue

    print(f"\nMeilleur nombre de clusters: {best_n_clusters} (silhouette: {best_silhouette:.3f})")

    # Application du meilleur modèle
    kmeans = KMeans(n_clusters=best_n_clusters, random_state=42, n_init=10)
    cluster_labels = kmeans.fit_predict(data)
    centroids = kmeans.cluster_centers_

    # Feature: label du cluster
    clustering_features.append(cluster_labels.reshape(-1, 1))
    print("  Ajouté: Label du cluster")

    # Feature: distance au centroïde de son cluster
    distances_to_centroid = []
    for i, point in enumerate(data):
        cluster_id = cluster_labels[i]
        centroid = centroids[cluster_id]
        distance = np.linalg.norm(point - centroid)
        distances_to_centroid.append(distance)

    distances_to_centroid = np.array(distances_to_centroid)
    clustering_features.append(distances_to_centroid.reshape(-1, 1))
    print("  Ajouté: Distance au centroïde")

    # Feature: distance au centroïde le plus proche
    min_distances = []
    for point in data:
        distances = [np.linalg.norm(point - centroid) for centroid in centroids]
        min_dist = min(distances)
        min_distances.append(min_dist)

    min_distances = np.array(min_distances)
    clustering_features.append(min_distances.reshape(-1, 1))
    print("  Ajouté: Distance au centroïde le plus proche")

    # Feature: probabilité d'appartenance (simplifiée)
    # Distance inverse comme proxy de probabilité
    membership_probs = 1 / (distances_to_centroid + 1e-10)
    # Normalisation
    membership_probs = membership_probs / np.sum(membership_probs)
    clustering_features.append(membership_probs.reshape(-1, 1))
    print("  Ajouté: Score d'appartenance au cluster")

    # Features: coordonnées des centroïdes (une par dimension)
    for dim in range(n_features):
        centroid_coords = np.array([centroids[cluster_id, dim] for cluster_id in cluster_labels])
        clustering_features.append(centroid_coords.reshape(-1, 1))
        print(f"  Ajouté: Coordonnée centroïde dimension {dim}")

    # Concaténation
    if clustering_features:
        clustering_matrix = np.hstack(clustering_features)
        result = np.hstack([data, clustering_matrix])
    else:
        result = data

    print("
Résumé du clustering :")
    print(f"  Features originales: {n_features}")
    print(f"  Features de clustering ajoutées: {len(clustering_features)}")
    print(f"  Total features: {result.shape[1]}")

    # Analyse des clusters
    print("
Analyse des clusters :")
    for cluster_id in range(best_n_clusters):
        cluster_mask = cluster_labels == cluster_id
        cluster_size = np.sum(cluster_mask)
        print("6")

    return result, cluster_labels, centroids

# Test des features de clustering
print("Test des features de clustering :")

# Données avec structure de clusters
np.random.seed(42)

# Cluster 1
cluster1 = np.random.multivariate_normal([2, 2], [[0.5, 0.2], [0.2, 0.5]], 50)

# Cluster 2
cluster2 = np.random.multivariate_normal([-2, -2], [[0.8, -0.3], [-0.3, 0.8]], 50)

# Cluster 3
cluster3 = np.random.multivariate_normal([0, 0], [[1.2, 0.1], [0.1, 1.2]], 50)

clustering_data = np.vstack([cluster1, cluster2, cluster3])

print(f"Données de clustering: {clustering_data.shape}")

# Création des features
data_with_clusters, labels, centroids = create_clustering_features(clustering_data,
                                                                 n_clusters_range=range(2, 8))

print(f"\nDonnées avec features de clustering: {data_with_clusters.shape}")
```

## 🎨 Features d'Agrégation et Statistiques

### **Features Statistiques Locales**

```python
print("=== FEATURES STATISTIQUES LOCALES ===")

def create_local_statistical_features(data, window_sizes=[5, 10, 20], statistics=None):
    """Création de features statistiques locales"""

    if statistics is None:
        statistics = ['mean', 'std', 'min', 'max', 'median', 'skew', 'kurtosis']

    n_samples, n_features = data.shape
    statistical_features = []

    print(f"Création de features statistiques locales ({len(window_sizes)} fenêtres)")

    for window_size in window_sizes:
        print(f"\nFenêtre de taille {window_size}:")

        # Pour chaque statistique
        for stat in statistics:
            for col in range(n_features):
                col_data = data[:, col]

                # Calcul de la statistique glissante
                stat_values = []

                for i in range(window_size, n_samples + 1):
                    window = col_data[i-window_size:i]

                    if stat == 'mean':
                        value = np.mean(window)
                    elif stat == 'std':
                        value = np.std(window)
                    elif stat == 'min':
                        value = np.min(window)
                    elif stat == 'max':
                        value = np.max(window)
                    elif stat == 'median':
                        value = np.median(window)
                    elif stat == 'skew':
                        value = stats.skew(window)
                    elif stat == 'kurtosis':
                        value = stats.kurtosis(window)

                    stat_values.append(value)

                # Conversion et stockage
                stat_array = np.array(stat_values)
                statistical_features.append(stat_array.reshape(-1, 1))

                print("6")

    # Gestion des longueurs différentes (padding)
    if statistical_features:
        max_length = max(len(feat) for feat in statistical_features)

        padded_features = []
        for feature in statistical_features:
            if len(feature) < max_length:
                padding = np.full((max_length - len(feature), 1), np.nan)
                feature = np.vstack([padding, feature])
            padded_features.append(feature)

        stat_matrix = np.hstack(padded_features)
        result = np.hstack([data, stat_matrix])
    else:
        result = data

    print("
Résumé des features statistiques :")
    print(f"  Features originales: {n_features}")
    print(f"  Features statistiques ajoutées: {len(statistical_features)}")
    print(f"  Total features: {result.shape[1]}")

    return result

# Test des features statistiques locales
print("Test des features statistiques locales :")

# Série temporelle pour l'exemple
np.random.seed(42)
n_points = 200
t = np.linspace(0, 10, n_points)

# Signal avec différentes composantes
trend = 0.5 * t
seasonal = 2 * np.sin(t) + np.cos(2*t)
noise = 0.5 * np.random.randn(n_points)

statistical_series = trend + seasonal + noise

print(f"Série statistique: {len(statistical_series)} points")

# Création des features statistiques
series_with_stats = create_local_statistical_features(
    statistical_series.reshape(-1, 1),
    window_sizes=[10, 20],
    statistics=['mean', 'std', 'min', 'max']
)

print(f"\nSérie avec features statistiques: {series_with_stats.shape}")
```

---

## 🎯 GUIDE DE CHOIX : Quand Utiliser Quelle Technique ?

### **Choisissez les transformations mathématiques quand :**
- Vos données sont asymétriques (skewed)
- Vous voulez normaliser les distributions
- Vous suspectez des relations non-linéaires
- Les algorithmes nécessitent des distributions normales

### **Choisissez les features d'interaction quand :**
- Vous soupçonnez des effets combinés entre variables
- Les relations sont non-linéaires
- Vous voulez capturer des synergies
- La dimensionalité n'est pas un problème critique

### **Choisissez les features temporelles quand :**
- Vos données sont séquentielles ou temporelles
- Vous voulez capturer des tendances locales
- L'ordre des observations est important
- Vous analysez des séries chronologiques

### **Choisissez les features de distance quand :**
- La proximité entre observations est informative
- Vous voulez détecter des anomalies
- Les données sont de haute dimension
- Vous faites du clustering ou de la classification

### **Choisissez les features de clustering quand :**
- Vos données forment des groupes naturels
- Vous voulez réduire la dimensionalité
- L'appartenance à un groupe est prédictive
- Vous voulez créer des features plus robustes

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : Data Leakage dans le Feature Engineering**

```python
print("=== PIÈGE : DATA LEAKAGE ===")

# ❌ MAUVAIS : Utilisation d'informations futures
def bad_temporal_features(data, target):
    # Calcul de statistiques sur TOUTES les données
    future_stats = []

    for i in range(len(data)):
        # Utilise des données futures pour calculer les stats !
        future_window = data[i:i+10]  # Inclut des données futures
        future_stats.append(np.mean(future_window))

    return np.array(future_stats)

# ✅ BON : Calcul uniquement sur données passées
def good_temporal_features(data, target):
    temporal_features = []

    for i in range(len(data)):
        if i >= 5:  # Assez de données passées
            past_window = data[i-5:i]  # Uniquement données passées
            temporal_features.append(np.mean(past_window))
        else:
            temporal_features.append(np.nan)  # Pas assez de données

    return np.array(temporal_features)

print("Data leakage évité !")
print("• Toujours utiliser uniquement des données passées")
print("• Valider sur des données temporelles séparées")
print("• Attention aux fenêtres glissantes")
```

### **Erreur #2 : Explosion de la Dimensionalité**

```python
print("=== PIÈGE : EXPLOSION DIMENSIONNELLE ===")

# Simulation de données
np.random.seed(42)
n_features = 10
n_samples = 1000

original_data = np.random.randn(n_samples, n_features)
print(f"Données originales: {original_data.shape}")

# ❌ MAUVAIS : Création de toutes les interactions possibles
def bad_interactions(data):
    n_feat = data.shape[1]
    interactions = []

    # Toutes les paires (explosion !)
    for i in range(n_feat):
        for j in range(n_feat):
            if i != j:
                interactions.append((data[:, i] * data[:, j]).reshape(-1, 1))

    return np.hstack(interactions) if interactions else data

# ✅ BON : Sélection intelligente des interactions
def good_interactions(data, max_features=50):
    n_feat = data.shape[1]
    interactions = []

    # Seulement les interactions les plus prometteuses
    corr_matrix = np.corrcoef(data.T)

    for i in range(n_feat):
        for j in range(i+1, n_feat):
            if abs(corr_matrix[i, j]) > 0.3:  # Forte corrélation
                interactions.append((data[:, i] * data[:, j]).reshape(-1, 1))

                if len(interactions) >= max_features:
                    break
        if len(interactions) >= max_features:
            break

    return np.hstack(interactions) if interactions else data

bad_result = bad_interactions(original_data)
good_result = good_interactions(original_data)

print(f"Interactions non contrôlées: {bad_result.shape[1]} features")
print(f"Interactions contrôlées: {good_result.shape[1]} features")
print("Explosion dimensionnelle évitée !")
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Pipeline de Feature Engineering Complet**

```python
print("=== EXERCICE : PIPELINE COMPLET ===")

def complete_feature_engineering_pipeline(data, target=None, config=None):
    """
    Pipeline complet de feature engineering

    Parameters:
    data : array-like, données brutes
    target : array-like, variable cible (optionnel)
    config : dict, configuration du feature engineering
    """

    if config is None:
        config = {
            'add_polynomial': True,
            'add_interactions': True,
            'add_temporal': False,
            'add_clustering': True,
            'max_new_features': 20,
            'correlation_threshold': 0.3
        }

    print("PIPELINE DE FEATURE ENGINEERING COMPLET")
    print("=" * 50)
    print(f"Données d'entrée: {data.shape}")

    engineered_data = data.copy()
    engineering_report = {
        'original_shape': data.shape,
        'steps_applied': [],
        'features_added': 0,
        'transformations': {}
    }

    # Étape 1: Transformations mathématiques
    print("
1. TRANSFORMATIONS MATHÉMATIQUES")
    transformations_applied = []

    for col in range(data.shape[1]):
        col_data = data[:, col]

        # Test d'asymétrie
        skewness = stats.skew(col_data)

        if abs(skewness) > 1:  # Asymétrie forte
            if np.all(col_data > 0):
                # Transformation log
                transformed = np.log(col_data + 1e-10)
                engineered_data[:, col] = transformed
                transformations_applied.append(f'log_col_{col}')
                print(f"  Appliqué log à colonne {col} (skewness: {skewness:.2f})")
            elif np.all(col_data >= 0):
                # Transformation sqrt
                transformed = np.sqrt(col_data)
                engineered_data[:, col] = transformed
                transformations_applied.append(f'sqrt_col_{col}')
                print(f"  Appliqué sqrt à colonne {col} (skewness: {skewness:.2f})")

    engineering_report['steps_applied'].append('mathematical_transformations')
    engineering_report['transformations']['math_transforms'] = transformations_applied

    # Étape 2: Features polynomiales
    if config['add_polynomial']:
        print("
2. FEATURES POLYNOMIALES")
        polynomial_features = []

        for col in range(data.shape[1]):
            if len(polynomial_features) >= config['max_new_features']:
                break

            # Ajout de x²
            poly_feature = data[:, col] ** 2
            polynomial_features.append(poly_feature.reshape(-1, 1))
            print(f"  Ajouté: X{col}²")

            # Ajout de x³ si la distribution le justifie
            if abs(stats.skew(data[:, col])) > 0.5:
                poly_feature_3 = data[:, col] ** 3
                polynomial_features.append(poly_feature_3.reshape(-1, 1))
                print(f"  Ajouté: X{col}³")

        if polynomial_features:
            poly_matrix = np.hstack(polynomial_features)
            engineered_data = np.hstack([engineered_data, poly_matrix])
            engineering_report['steps_applied'].append('polynomial_features')
            engineering_report['features_added'] += len(polynomial_features)

    # Étape 3: Features d'interaction
    if config['add_interactions']:
        print("
3. FEATURES D'INTERACTION")
        interaction_features = []

        # Calcul de la matrice de corrélation
        corr_matrix = np.corrcoef(data.T)

        for i in range(data.shape[1]):
            for j in range(i+1, data.shape[1]):
                if len(interaction_features) >= config['max_new_features']:
                    break

                # Interaction si corrélation modérée
                if abs(corr_matrix[i, j]) > config['correlation_threshold']:
                    interaction = data[:, i] * data[:, j]
                    interaction_features.append(interaction.reshape(-1, 1))
                    print(f"  Ajouté: X{i} × X{j} (corr: {corr_matrix[i, j]:.2f})")

            if len(interaction_features) >= config['max_new_features']:
                break

        if interaction_features:
            interaction_matrix = np.hstack(interaction_features)
            engineered_data = np.hstack([engineered_data, interaction_matrix])
            engineering_report['steps_applied'].append('interaction_features')
            engineering_report['features_added'] += len(interaction_features)

    # Étape 4: Features de clustering
    if config['add_clustering'] and data.shape[0] > 10:
        print("
4. FEATURES DE CLUSTERING")

        try:
            from sklearn.cluster import KMeans

            # Clustering simple
            n_clusters = min(5, data.shape[0] // 10)
            kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
            cluster_labels = kmeans.fit_predict(data)

            # Distance aux centroïdes
            centroids = kmeans.cluster_centers_
            distances = []

            for point in data:
                point_distances = [np.linalg.norm(point - centroid) for centroid in centroids]
                distances.append(point_distances)

            distance_matrix = np.array(distances)

            # Ajout des features
            clustering_matrix = np.column_stack([
                cluster_labels,
                distance_matrix.min(axis=1),  # Distance au plus proche
                distance_matrix.mean(axis=1)  # Distance moyenne
            ])

            engineered_data = np.hstack([engineered_data, clustering_matrix])
            engineering_report['steps_applied'].append('clustering_features')
            engineering_report['features_added'] += clustering_matrix.shape[1]

            print(f"  Ajouté {clustering_matrix.shape[1]} features de clustering")

        except Exception as e:
            print(f"  Erreur clustering: {e}")

    # Étape 5: Sélection de features (si trop de features)
    max_total_features = data.shape[1] + config['max_new_features'] * 2

    if engineered_data.shape[1] > max_total_features:
        print("
5. SÉLECTION DE FEATURES")

        # Sélection basée sur la variance (features les plus variables)
        variances = np.var(engineered_data, axis=0)
        top_indices = np.argsort(variances)[-max_total_features:]

        engineered_data = engineered_data[:, top_indices]
        engineering_report['steps_applied'].append('feature_selection')
        print(f"  Sélectionné {len(top_indices)} features les plus variables")

    # Rapport final
    print("
RAPPORT FINAL")
    print("=" * 30)
    print(f"Shape originale: {engineering_report['original_shape']}")
    print(f"Shape finale: {engineered_data.shape}")
    print(f"Features ajoutées: {engineering_report['features_added']}")
    print(f"Étapes appliquées: {engineering_report['steps_applied']}")

    # Analyse de la qualité
    print("
Analyse de qualité :")
    nan_count = np.sum(np.isnan(engineered_data))
    print(f"NaN dans données finales: {nan_count}")

    if engineered_data.shape[1] > 0:
        variances = np.var(engineered_data, axis=0)
        print(".6f")
        print(".6f")

    return engineered_data, engineering_report

# Test du pipeline complet
print("Test du pipeline de feature engineering complet :")

# Génération de données de test réalistes
np.random.seed(42)
n_samples, n_features = 500, 4

# Features avec différentes caractéristiques
test_data = np.column_stack([
    np.random.normal(50, 10, n_samples),      # Normale symétrique
    np.random.exponential(2, n_samples),       # Exponentielle asymétrique
    np.random.uniform(0, 100, n_samples),      # Uniforme
    np.sin(np.linspace(0, 4*np.pi, n_samples)) + 0.1 * np.random.randn(n_samples)  # Sinusoïdale
])

print(f"Données de test générées: {test_data.shape}")

# Application du pipeline
engineered_data, engineering_report = complete_feature_engineering_pipeline(
    test_data,
    config={
        'add_polynomial': True,
        'add_interactions': True,
        'add_clustering': True,
        'max_new_features': 15,
        'correlation_threshold': 0.1
    }
)

print("
Pipeline de feature engineering validé ! 🎉")
print(f"Transformation réussie: {test_data.shape} → {engineered_data.shape}")
```

---

## 🎉 CONCLUSION

**Le feature engineering transforme des données brutes en features prédictives puissantes.** NumPy offre tous les outils nécessaires pour créer des transformations sophistiquées et des interactions complexes.

**Règle d'or :**
- **Comprendre vos données** avant de créer des features
- **Valider chaque transformation** sur des données de test
- **Éviter l'explosion dimensionnelle** avec une sélection intelligente
- **Préférer la qualité** à la quantité de features
- **Documenter toutes les transformations** pour la reproductibilité

---

## 📋 POINTS CLÉS À RETENIR

### **Transformations Mathématiques :**
✅ **Log/Sqrt** : Pour données asymétriques positives
✅ **Box-Cox/Yeo-Johnson** : Normalisation automatique
✅ **Polynomial** : Capture de non-linéarités
✅ **Validation** : Amélioration de l'asymétrie

### **Features d'Interaction :**
✅ **Produits** : X₁ × X₂ pour effets multiplicatifs
✅ **Ratios** : X₁ / X₂ pour relations proportionnelles
✅ **Différences** : X₁ - X₂ pour écarts
✅ **Corrélation** : Guide pour les interactions importantes

### **Features Temporelles :**
✅ **Moyennes glissantes** : Lissage et tendances
✅ **Différences** : Changements et dérivées
✅ **Statistiques locales** : Robustesse aux variations
✅ **Saisonnalité** : Patterns périodiques

### **Features de Distance :**
✅ **K-plus proches voisins** : Proximité locale
✅ **Distances aux centroïdes** : Appartenance aux groupes
✅ **Métriques multiples** : Euclidienne, Manhattan, Cosinus
✅ **Applications** : Anomalies, clustering, similarité

### **Features de Clustering :**
✅ **Labels de cluster** : Groupes naturels
✅ **Distances aux centroïdes** : Degré d'appartenance
✅ **Scores de silhouette** : Qualité du clustering
✅ **Validation** : Nombre optimal de clusters

### **Bonnes Pratiques :**
✅ **Évaluation** : Impact sur les métriques de performance
✅ **Robustesse** : Fonctionnement sur données nouvelles
✅ **Interprétabilité** : Features compréhensibles
✅ **Efficacité** : Calcul rapide et mémoire optimisée
✅ **Reproductibilité** : Résultats identiques à chaque exécution
