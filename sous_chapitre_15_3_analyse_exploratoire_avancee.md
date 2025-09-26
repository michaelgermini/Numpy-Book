# 15.3 Analyse Exploratoire Avancée

## Introduction

**L'Analyse Exploratoire des Données (EDA) avancée utilise des techniques statistiques sophistiquées** pour découvrir des patterns complexes, des relations non-linéaires, et des structures cachées dans les données. NumPy fournit les fondations pour ces méthodes avancées.

## 🎯 Qu'est-ce que l'EDA Avancée ?

**L'EDA avancée va au-delà des statistiques descriptives classiques** : analyse de dépendance, détection d'anomalies, réduction de dimensionnalité, et modélisation de relations complexes entre variables.

### 📝 Objectifs de l'EDA Avancée :
- **Découvrir des relations non-linéaires** entre variables
- **Détecter des anomalies et outliers** sophistiqués
- **Identifier des structures cachées** dans les données
- **Comprendre les dépendances complexes** entre variables
- **Préparer les données** pour l'apprentissage automatique
- **Valider des hypothèses statistiques** avancées

### 💡 Applications Industrielles :
- **Data Science** : feature engineering, sélection de variables
- **Finance** : détection de fraude, analyse de risque
- **Santé** : biomarqueurs, diagnostics prédictifs
- **Marketing** : segmentation client, analyse comportementale
- **IoT/Industrie 4.0** : maintenance prédictive, contrôle qualité

## 📊 Analyse de Dépendance Avancée

### **Corrélations Non-Linéaires et Distance de Dependence**

```python
print("=== ANALYSE DE DÉPENDANCE AVANCÉE ===")

import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from sklearn.metrics import mutual_info_score
from sklearn.feature_selection import mutual_info_regression

def advanced_dependency_analysis():
    """Analyse avancée des dépendances entre variables"""

    print("ANALYSE DE DÉPENDANCE AVANCÉE")
    print("=" * 50)

    np.random.seed(42)
    n_samples = 1000

    # 1. Génération de données avec différentes dépendances
    print("GÉNÉRATION DE DONNÉES DE TEST:")

    # Relation linéaire
    x_linear = np.random.normal(0, 1, n_samples)
    y_linear = 2 * x_linear + np.random.normal(0, 0.5, n_samples)

    # Relation quadratique
    x_quad = np.random.normal(0, 1, n_samples)
    y_quad = x_quad**2 + np.random.normal(0, 0.3, n_samples)

    # Relation périodique
    x_periodic = np.random.uniform(0, 4*np.pi, n_samples)
    y_periodic = np.sin(x_periodic) + np.random.normal(0, 0.2, n_samples)

    # Relation exponentielle
    x_exp = np.random.uniform(0, 3, n_samples)
    y_exp = np.exp(x_exp) + np.random.normal(0, 1, n_samples)

    # Variables indépendantes
    x_indep = np.random.normal(0, 1, n_samples)
    y_indep = np.random.normal(0, 1, n_samples)

    datasets = [
        (x_linear, y_linear, "Linéaire"),
        (x_quad, y_quad, "Quadratique"),
        (x_periodic, y_periodic, "Périodique"),
        (x_exp, y_exp, "Exponentielle"),
        (x_indep, y_indep, "Indépendantes")
    ]

    # 2. Analyse comparative des méthodes
    print("\nCOMPARAISON DES MÉTHODES DE CORRÉLATION:")

    def analyze_dependency(x, y, name):
        """Analyse complète de dépendance"""

        results = {}

        # Corrélation de Pearson (linéaire)
        pearson_corr, pearson_p = stats.pearsonr(x, y)
        results['pearson'] = {'corr': pearson_corr, 'p_value': pearson_p}

        # Corrélation de Spearman (monotone)
        spearman_corr, spearman_p = stats.spearmanr(x, y)
        results['spearman'] = {'corr': spearman_corr, 'p_value': spearman_p}

        # Corrélation de Kendall (classement)
        kendall_corr, kendall_p = stats.kendalltau(x, y)
        results['kendall'] = {'corr': kendall_corr, 'p_value': kendall_p}

        # Information mutuelle (dépendance générale)
        # Discrétisation pour calcul
        x_discrete = np.digitize(x, np.percentile(x, np.linspace(0, 100, 20)))
        y_discrete = np.digitize(y, np.percentile(y, np.linspace(0, 100, 20)))
        mi_score = mutual_info_score(x_discrete, y_discrete)
        results['mutual_info'] = mi_score

        # Distance de corrélation (distance correlation)
        def distance_correlation(x, y):
            """Calcul de la distance de corrélation"""
            def centered_distance_matrix(z):
                n = len(z)
                # Matrice des distances
                dist_matrix = np.abs(z[:, np.newaxis] - z[np.newaxis, :])
                # Centrage
                row_means = np.mean(dist_matrix, axis=1)
                col_means = np.mean(dist_matrix, axis=0)
                total_mean = np.mean(dist_matrix)
                centered = dist_matrix - row_means[:, np.newaxis] - col_means[np.newaxis, :] + total_mean
                return centered

            A = centered_distance_matrix(x)
            B = centered_distance_matrix(y)

            # Distance de corrélation
            dcov = np.sqrt(np.sum(A * B)) / n
            dvar_x = np.sqrt(np.sum(A * A)) / n
            dvar_y = np.sqrt(np.sum(B * B)) / n

            if dvar_x > 0 and dvar_y > 0:
                dcor = dcov / np.sqrt(dvar_x * dvar_y)
            else:
                dcor = 0

            return dcor

        dcor = distance_correlation(x, y)
        results['distance_corr'] = dcor

        return results

    # Analyse de tous les datasets
    analysis_results = []

    for x, y, name in datasets:
        result = analyze_dependency(x, y, name)
        result['name'] = name
        analysis_results.append(result)

        print(f"\n{name}:")
        print(".3f")
        print(".3f")
        print(".3f")
        print(".3f")
        print(".3f")

    # 3. Test de normalité et transformation
    print("\nTEST DE NORMALITÉ ET TRANSFORMATIONS:")

    def normality_analysis(data, name):
        """Analyse de normalité avec transformations"""

        # Test de Shapiro-Wilk
        stat, p_value = stats.shapiro(data)
        is_normal = p_value > 0.05

        print(f"\n{name}:")
        print(".4f")
        print(".4f")
        print(f"Distribution normale: {is_normal}")

        # Transformations si nécessaire
        if not is_normal:
            # Transformation log
            if np.all(data > 0):
                log_data = np.log(data)
                log_stat, log_p = stats.shapiro(log_data)
                print(".4f")

            # Transformation racine carrée
            if np.all(data >= 0):
                sqrt_data = np.sqrt(data)
                sqrt_stat, sqrt_p = stats.shapiro(sqrt_data)
                print(".4f")

            # Transformation Box-Cox
            if np.all(data > 0):
                try:
                    boxcox_data, lambda_param = stats.boxcox(data)
                    boxcox_stat, boxcox_p = stats.shapiro(boxcox_data)
                    print(".4f")
                except:
                    print("  Box-Cox: échec de convergence")

        return is_normal

    # Analyse de normalité pour chaque dataset
    for x, y, name in datasets:
        normality_analysis(x, f"X - {name}")
        normality_analysis(y, f"Y - {name}")

    # 4. Analyse de covariance et matrice de covariance
    print("\nANALYSE DE COVARIANCE:")

    # Création d'un dataset multivarié
    np.random.seed(42)
    n_vars = 4
    n_obs = 500

    # Variables avec différentes dépendances
    data_matrix = np.random.randn(n_obs, n_vars)

    # Ajout de dépendances
    data_matrix[:, 1] = 0.8 * data_matrix[:, 0] + 0.2 * np.random.randn(n_obs)  # Forte corrélation
    data_matrix[:, 2] = 0.3 * data_matrix[:, 0] + 0.7 * np.random.randn(n_obs)  # Corrélation moyenne
    data_matrix[:, 3] = data_matrix[:, 0]**2 + np.random.randn(n_obs)  # Dépendance non-linéaire

    # Calcul de la matrice de covariance
    cov_matrix = np.cov(data_matrix.T)

    print("Matrice de covariance:")
    print(cov_matrix)
    print("
Corrélations:")
    for i in range(n_vars):
        for j in range(i+1, n_vars):
            corr = cov_matrix[i, j] / np.sqrt(cov_matrix[i, i] * cov_matrix[j, j])
            print(".3f")

    # 5. Visualisation complète
    plt.figure(figsize=(20, 16))

    # Scatter plots pour chaque type de dépendance
    for i, (x, y, name) in enumerate(datasets):
        plt.subplot(4, 5, i+1)
        plt.scatter(x, y, alpha=0.6, s=30, c='blue', edgecolors='black', linewidth=0.5)
        plt.xlabel('X')
        plt.ylabel('Y')
        plt.title(f'{name}')
        plt.grid(True, alpha=0.3)

    # Histogrammes des méthodes de corrélation
    plt.subplot(4, 5, 6)
    names = [r['name'] for r in analysis_results]
    pearson_vals = [r['pearson']['corr'] for r in analysis_results]
    plt.bar(names, pearson_vals, alpha=0.7, color='blue')
    plt.ylabel('Corrélation de Pearson')
    plt.title('Corrélation Linéaire')
    plt.xticks(rotation=45, ha='right')
    plt.grid(True, alpha=0.3)

    plt.subplot(4, 5, 7)
    spearman_vals = [r['spearman']['corr'] for r in analysis_results]
    plt.bar(names, spearman_vals, alpha=0.7, color='green')
    plt.ylabel('Corrélation de Spearman')
    plt.title('Corrélation Monotone')
    plt.xticks(rotation=45, ha='right')
    plt.grid(True, alpha=0.3)

    plt.subplot(4, 5, 8)
    kendall_vals = [r['kendall']['corr'] for r in analysis_results]
    plt.bar(names, kendall_vals, alpha=0.7, color='orange')
    plt.ylabel('Corrélation de Kendall')
    plt.title('Corrélation de Classement')
    plt.xticks(rotation=45, ha='right')
    plt.grid(True, alpha=0.3)

    plt.subplot(4, 5, 9)
    mi_vals = [r['mutual_info'] for r in analysis_results]
    plt.bar(names, mi_vals, alpha=0.7, color='red')
    plt.ylabel('Information Mutuelle')
    plt.title('Dépendance Générale')
    plt.xticks(rotation=45, ha='right')
    plt.grid(True, alpha=0.3)

    plt.subplot(4, 5, 10)
    dcor_vals = [r['distance_corr'] for r in analysis_results]
    plt.bar(names, dcor_vals, alpha=0.7, color='purple')
    plt.ylabel('Distance Correlation')
    plt.title('Dépendance Distance')
    plt.xticks(rotation=45, ha='right')
    plt.grid(True, alpha=0.3)

    # Matrice de covariance
    plt.subplot(4, 5, 11)
    im = plt.imshow(cov_matrix, cmap='RdBu_r', aspect='equal')
    plt.colorbar(im, shrink=0.8)
    plt.title('Matrice de Covariance')
    plt.xticks(range(n_vars), [f'Var {i+1}' for i in range(n_vars)])
    plt.yticks(range(n_vars), [f'Var {i+1}' for i in range(n_vars)])

    # Heatmap des corrélations
    plt.subplot(4, 5, 12)
    corr_matrix = np.corrcoef(data_matrix.T)
    im2 = plt.imshow(corr_matrix, cmap='RdBu_r', vmin=-1, vmax=1, aspect='equal')
    plt.colorbar(im2, shrink=0.8)
    plt.title('Matrice de Corrélation')
    plt.xticks(range(n_vars), [f'Var {i+1}' for i in range(n_vars)])
    plt.yticks(range(n_vars), [f'Var {i+1}' for i in range(n_vars)])

    # Analyse de normalité - Q-Q plots
    plt.subplot(4, 5, 13)
    stats.probplot(x_linear, dist="norm", plot=plt)
    plt.title('Q-Q Plot Linéaire')
    plt.grid(True, alpha=0.3)

    plt.subplot(4, 5, 14)
    stats.probplot(y_exp, dist="norm", plot=plt)
    plt.title('Q-Q Plot Exponentiel')
    plt.grid(True, alpha=0.3)

    # Distribution des p-values
    plt.subplot(4, 5, 15)
    p_values = []
    for result in analysis_results:
        p_values.extend([
            result['pearson']['p_value'],
            result['spearman']['p_value'],
            result['kendall']['p_value']
        ])

    plt.hist(p_values, bins=20, alpha=0.7, color='gray', edgecolor='black')
    plt.axvline(0.05, color='red', linestyle='--', linewidth=2, label='α = 0.05')
    plt.xlabel('p-value')
    plt.ylabel('Fréquence')
    plt.title('Distribution des p-values')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Analyse de dépendance non-linéaire
    plt.subplot(4, 5, 16)
    # Variable quadratique vs linéaire
    plt.scatter(x_quad, y_quad, alpha=0.6, s=30, c='red', edgecolors='black', linewidth=0.5)
    # Ajustement polynomial
    coeffs = np.polyfit(x_quad, y_quad, 2)
    x_fit = np.linspace(np.min(x_quad), np.max(x_quad), 100)
    y_fit = np.polyval(coeffs, x_fit)
    plt.plot(x_fit, y_fit, 'k-', linewidth=3, label='Ajustement quadratique')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.title('Ajustement Non-Linéaire')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Comparaison des méthodes sur données quadratiques
    plt.subplot(4, 5, 17)
    methods = ['Pearson', 'Spearman', 'Kendall', 'MI', 'Distance']
    quad_result = analysis_results[1]  # Quadratique
    values = [
        quad_result['pearson']['corr'],
        quad_result['spearman']['corr'],
        quad_result['kendall']['corr'],
        quad_result['mutual_info'],
        quad_result['distance_corr']
    ]

    bars = plt.bar(methods, values, alpha=0.7, color=['blue', 'green', 'orange', 'red', 'purple'])
    plt.ylabel('Coefficient')
    plt.title('Méthodes sur Données\nQuadratiques')
    plt.xticks(rotation=45, ha='right')

    # Ajouter les valeurs
    for bar, value in zip(bars, values):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
                '.2f', ha='center', va='bottom', fontsize=8)

    plt.grid(True, alpha=0.3)

    # Scatter plot 3D pour dépendance complexe
    ax = plt.subplot(4, 5, 18, projection='3d')
    x_3d = data_matrix[:, 0]
    y_3d = data_matrix[:, 1]
    z_3d = data_matrix[:, 3]  # Dépendance non-linéaire

    ax.scatter(x_3d, y_3d, z_3d, alpha=0.6, c='blue', s=30, edgecolors='black', linewidth=0.5)
    ax.set_xlabel('Var 1')
    ax.set_ylabel('Var 2')
    ax.set_zlabel('Var 4')
    ax.set_title('Dépendance 3D')

    # Résumé des performances
    plt.subplot(4, 5, 19)
    perf_data = {
        'Linéaire': [r['pearson']['corr'] for r in analysis_results if r['name'] == 'Linéaire'][0],
        'Quadratique': [r['spearman']['corr'] for r in analysis_results if r['name'] == 'Quadratique'][0],
        'Périodique': [r['distance_corr'] for r in analysis_results if r['name'] == 'Périodique'][0],
        'Exponentielle': [r['mutual_info'] for r in analysis_results if r['name'] == 'Exponentielle'][0]
    }

    best_methods = []
    for name, value in perf_data.items():
        if name == 'Linéaire':
            best_methods.append('Pearson')
        elif name == 'Quadratique':
            best_methods.append('Spearman')
        elif name == 'Périodique':
            best_methods.append('Distance')
        elif name == 'Exponentielle':
            best_methods.append('MI')

    plt.bar(list(perf_data.keys()), list(perf_data.values()), alpha=0.7, color='teal')
    plt.ylabel('Meilleur coefficient')
    plt.title('Performance par Type')
    plt.xticks(rotation=45, ha='right')
    plt.grid(True, alpha=0.3)

    # Guide de choix des méthodes
    plt.subplot(4, 5, 20)
    plt.axis('off')
    guide_text = """GUIDE DES MÉTHODES:

• Linéaire → Pearson
• Monotone → Spearman
• Classement → Kendall
• Générale → MI/Distance
• Non-linéaire → Distance

• p < 0.05 → Significatif
• |r| > 0.7 → Forte corrélation
• MI > 0.5 → Forte dépendance"""

    plt.text(0.1, 0.5, guide_text, fontsize=10, verticalalignment='center',
             bbox=dict(boxstyle="round,pad=0.3", facecolor="lightblue", alpha=0.5))

    plt.tight_layout()
    plt.show()

    print("\nRÉSUMÉ DE L'ANALYSE DE DÉPENDANCE:")
    print("=" * 50)
    print("• Pearson: mesure la dépendance linéaire")
    print("• Spearman: mesure les dépendances monotones")
    print("• Kendall: mesure la concordance de classement")
    print("• Information mutuelle: mesure toute dépendance")
    print("• Distance correlation: détecte les dépendances non-linéaires")
    print("• Choix: adapté au type de relation attendu")

advanced_dependency_analysis()
```

## 🔍 Détection d'Anomalies Avancée

### **Méthodes Statistiques et Machine Learning**

```python
print("=== DÉTECTION D'ANOMALIES AVANCÉE ===")

def advanced_anomaly_detection():
    """Détection d'anomalies avec méthodes avancées"""

    print("DÉTECTION D'ANOMALIES AVANCÉE")
    print("=" * 50)

    np.random.seed(42)

    # 1. Génération de données avec anomalies
    print("GÉNÉRATION DE DONNÉES AVEC ANOMALIES:")

    n_normal = 1000
    n_anomalies = 50

    # Données normales (distribution normale multivariée)
    mean_normal = [0, 0]
    cov_normal = [[1, 0.3], [0.3, 1]]
    normal_data = np.random.multivariate_normal(mean_normal, cov_normal, n_normal)

    # Anomalies de différents types
    # Type 1: Anomalies ponctuelles (outliers)
    anomalies_type1 = np.random.multivariate_normal([5, 5], [[0.5, 0], [0, 0.5]], n_anomalies//3)

    # Type 2: Anomalies contextuelles (clusters séparés)
    anomalies_type2 = np.random.multivariate_normal([-4, 3], [[0.3, 0.1], [0.1, 0.3]], n_anomalies//3)

    # Type 3: Anomalies collectives (pattern anormal)
    t = np.linspace(0, 4*np.pi, n_anomalies//3)
    anomalies_type3 = np.column_stack([
        2 + 0.5*np.cos(t) + np.random.normal(0, 0.1, len(t)),
        -1 + 0.5*np.sin(t) + np.random.normal(0, 0.1, len(t))
    ])

    # Combinaison des données
    all_anomalies = np.vstack([anomalies_type1, anomalies_type2, anomalies_type3])
    all_data = np.vstack([normal_data, all_anomalies])

    # Labels (0 = normal, 1 = anomalie)
    labels = np.concatenate([np.zeros(n_normal), np.ones(n_anomalies)])

    print(f"Dataset: {len(all_data)} observations")
    print(f"  Normales: {n_normal}")
    print(f"  Anomalies: {n_anomalies}")
    print(".2f")

    # 2. Méthode 1: Distance de Mahalanobis
    print("\nMÉTHODE 1: DISTANCE DE MAHALANOBIS")

    def mahalanobis_distance(data, mean, cov_inv):
        """Calcule la distance de Mahalanobis"""
        diff = data - mean
        return np.sqrt(np.sum(diff * (cov_inv @ diff.T).T, axis=1))

    # Calcul pour les données normales
    mean_normal = np.mean(normal_data, axis=0)
    cov_normal = np.cov(normal_data.T)
    cov_inv = np.linalg.inv(cov_normal)

    # Distances pour toutes les données
    mahal_distances = mahalanobis_distance(all_data, mean_normal, cov_inv)

    # Seuil basé sur chi-carré (95% confiance pour 2 dimensions)
    threshold_mahal = np.sqrt(stats.chi2.ppf(0.95, df=2))

    mahal_predictions = (mahal_distances > threshold_mahal).astype(int)

    print("Distance de Mahalanobis:")
    print(".2f")
    print(f"Seuil: {threshold_mahal:.2f}")
    print(".3f")

    # 3. Méthode 2: Score Z multivarié
    print("\nMÉTHODE 2: SCORE Z MULTIVARIÉ")

    def multivariate_zscore(data, mean, std):
        """Calcule le score Z multivarié"""
        z_scores = (data - mean) / std
        # Score combiné (norme L2)
        return np.linalg.norm(z_scores, axis=1)

    mean_all = np.mean(all_data, axis=0)
    std_all = np.std(all_data, axis=0)

    z_scores = multivariate_zscore(all_data, mean_all, std_all)

    # Seuil basé sur distribution normale
    threshold_z = stats.norm.ppf(0.95)  # 95% percentile

    z_predictions = (z_scores > threshold_z).astype(int)

    print("Score Z multivarié:")
    print(".2f")
    print(".2f")
    print(".3f")

    # 4. Méthode 3: Local Outlier Factor (LOF)
    print("\nMÉTHODE 3: LOCAL OUTLIER FACTOR")

    def local_outlier_factor(data, k=20):
        """Approximation simple du LOF"""

        n_points = len(data)
        lof_scores = np.zeros(n_points)

        for i in range(n_points):
            # Distance aux k plus proches voisins
            distances = np.linalg.norm(data - data[i], axis=1)
            # Trier les distances (exclure le point lui-même)
            sorted_distances = np.sort(distances)[1:k+1]

            # Distance au k-ième voisin
            k_distance = sorted_distances[-1]

            # Densité locale (inverse de la distance moyenne)
            local_density = 1 / np.mean(sorted_distances)

            # LOF pour les k voisins
            lof_neighbors = []
            for j in range(k):
                neighbor_idx = np.argsort(distances)[j+1]  # +1 pour exclure soi-même
                neighbor_distances = np.linalg.norm(data - data[neighbor_idx], axis=1)
                neighbor_sorted = np.sort(neighbor_distances)[1:k+1]
                neighbor_density = 1 / np.mean(neighbor_sorted)
                lof_neighbors.append(neighbor_density / local_density)

            lof_scores[i] = np.mean(lof_neighbors)

        return lof_scores

    lof_scores = local_outlier_factor(all_data, k=20)

    # Seuil pour LOF (valeurs > 1 indiquent des outliers)
    threshold_lof = 1.5

    lof_predictions = (lof_scores > threshold_lof).astype(int)

    print("Local Outlier Factor:")
    print(".2f")
    print(".2f")
    print(".3f")

    # 5. Méthode 4: Isolation Forest (approximation)
    print("\nMÉTHODE 4: ISOLATION FOREST (APPROXIMATION)")

    def isolation_forest_approx(data, n_trees=100, subsample_size=256):
        """Approximation simple d'Isolation Forest"""

        def build_isolation_tree(data_subset, height_limit):
            """Construit un arbre d'isolation"""
            if len(data_subset) <= 1 or height_limit == 0:
                return {'size': len(data_subset), 'height': height_limit}

            # Sélection aléatoire d'une dimension
            n_features = data_subset.shape[1]
            split_feature = np.random.randint(n_features)

            # Sélection aléatoire d'un seuil de split
            feature_values = data_subset[:, split_feature]
            min_val, max_val = np.min(feature_values), np.max(feature_values)
            split_value = np.random.uniform(min_val, max_val)

            # Partition
            left_mask = feature_values <= split_value
            right_mask = ~left_mask

            left_subset = data_subset[left_mask]
            right_subset = data_subset[right_mask]

            # Récursion
            left_tree = build_isolation_tree(left_subset, height_limit - 1)
            right_tree = build_isolation_tree(right_subset, height_limit - 1)

            return {
                'feature': split_feature,
                'value': split_value,
                'left': left_tree,
                'right': right_tree,
                'size': len(data_subset)
            }

        def path_length(tree, point, current_height=0):
            """Calcule la longueur du chemin dans l'arbre"""
            if 'size' in tree:
                # Feuille
                return current_height + c_factor(tree['size'])

            # Nœud interne
            if point[tree['feature']] <= tree['value']:
                return path_length(tree['left'], point, current_height + 1)
            else:
                return path_length(tree['right'], point, current_height + 1)

        def c_factor(n):
            """Facteur de correction pour les feuilles"""
            if n > 1:
                return 2 * (np.log(n - 1) + 0.5772156649) - 2 * (n - 1) / n
            else:
                return 0

        # Construction de la forêt
        height_limit = int(np.ceil(np.log2(subsample_size)))
        trees = []

        for _ in range(n_trees):
            # Échantillonnage
            indices = np.random.choice(len(data), size=min(subsample_size, len(data)), replace=False)
            subset = data[indices]

            # Construction de l'arbre
            tree = build_isolation_tree(subset, height_limit)
            trees.append(tree)

        # Calcul des scores d'anomalie
        anomaly_scores = np.zeros(len(data))

        for i, point in enumerate(data):
            path_lengths = [path_length(tree, point) for tree in trees]
            avg_path_length = np.mean(path_lengths)
            anomaly_scores[i] = 2 ** (-avg_path_length / c_factor(subsample_size))

        return anomaly_scores

    if_scores = isolation_forest_approx(all_data, n_trees=50, subsample_size=256)

    # Seuil pour Isolation Forest
    threshold_if = np.percentile(if_scores, 95)  # Top 5% comme anomalies

    if_predictions = (if_scores > threshold_if).astype(int)

    print("Isolation Forest (approximation):")
    print(".2f")
    print(".2f")
    print(".3f")

    # 6. Méthode 5: One-Class SVM (approximation avec distance)
    print("\nMÉTHODE 5: ONE-CLASS SVM (APPROXIMATION)")

    def one_class_svm_approx(data, nu=0.1):
        """Approximation simple de One-Class SVM"""

        # Centre des données normales
        center = np.mean(data, axis=0)

        # Distance au centre
        distances_to_center = np.linalg.norm(data - center, axis=1)

        # Calcul du rayon (quantile)
        radius = np.percentile(distances_to_center[:n_normal], 100 * (1 - nu))

        # Prédictions
        predictions = (distances_to_center > radius).astype(int)

        return distances_to_center, radius, predictions

    ocsvm_distances, ocsvm_radius, ocsvm_predictions = one_class_svm_approx(all_data, nu=0.05)

    print("One-Class SVM (approximation):")
    print(".2f")
    print(".2f")
    print(".3f")

    # 7. Comparaison des méthodes
    print("\nCOMPARAISON DES MÉTHODES:")

    methods = {
        'Mahalanobis': mahal_predictions,
        'Z-Score': z_predictions,
        'LOF': lof_predictions,
        'Isolation Forest': if_predictions,
        'One-Class SVM': ocsvm_predictions
    }

    print("Performances sur données de test:")
    print("-" * 60)
    print("15")
    print("-" * 60)

    for name, predictions in methods.items():
        accuracy = np.mean(predictions == labels)
        precision = np.sum((predictions == 1) & (labels == 1)) / np.sum(predictions == 1) if np.sum(predictions == 1) > 0 else 0
        recall = np.sum((predictions == 1) & (labels == 1)) / np.sum(labels == 1) if np.sum(labels == 1) > 0 else 0
        f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0

        print("15")

    # 8. Analyse des erreurs
    print("\nANALYSE DES ERREURS:")

    # Matrice de confusion pour la meilleure méthode (Mahalanobis)
    best_method = 'Mahalanobis'
    best_predictions = methods[best_method]

    tp = np.sum((best_predictions == 1) & (labels == 1))  # True Positives
    fp = np.sum((best_predictions == 1) & (labels == 0))  # False Positives
    tn = np.sum((best_predictions == 0) & (labels == 0))  # True Negatives
    fn = np.sum((best_predictions == 0) & (labels == 1))  # False Negatives

    print("Matrice de confusion (Mahalanobis):")
    print(f"  Prédit Normal:  [{tn:3d}, {fp:3d}]")
    print(f"  Prédit Anomalie: [{fn:3d}, {tp:3d}]")
    print(f"       (Normal)    (Anomalie)")

    # 9. Visualisation complète
    plt.figure(figsize=(20, 16))

    # Données avec anomalies
    plt.subplot(4, 5, 1)
    plt.scatter(normal_data[:, 0], normal_data[:, 1], alpha=0.6, c='blue', s=30,
               label='Normal', edgecolors='black', linewidth=0.5)
    plt.scatter(all_anomalies[:, 0], all_anomalies[:, 1], alpha=0.8, c='red', s=50,
               marker='x', linewidth=2, label='Anomalie')
    plt.xlabel('Variable 1')
    plt.ylabel('Variable 2')
    plt.title('Données avec Anomalies')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Distance de Mahalanobis
    plt.subplot(4, 5, 2)
    scatter = plt.scatter(all_data[:, 0], all_data[:, 1], c=mahal_distances,
                         cmap='RdYlBu_r', alpha=0.7, s=40, edgecolors='black', linewidth=0.5)
    plt.colorbar(scatter, shrink=0.8)
    plt.xlabel('Variable 1')
    plt.ylabel('Variable 2')
    plt.title('Distance Mahalanobis')
    plt.grid(True, alpha=0.3)

    # Score Z
    plt.subplot(4, 5, 3)
    scatter = plt.scatter(all_data[:, 0], all_data[:, 1], c=z_scores,
                         cmap='RdYlBu_r', alpha=0.7, s=40, edgecolors='black', linewidth=0.5)
    plt.colorbar(scatter, shrink=0.8)
    plt.xlabel('Variable 1')
    plt.ylabel('Variable 2')
    plt.title('Score Z Multivarié')
    plt.grid(True, alpha=0.3)

    # LOF
    plt.subplot(4, 5, 4)
    scatter = plt.scatter(all_data[:, 0], all_data[:, 1], c=lof_scores,
                         cmap='RdYlBu_r', alpha=0.7, s=40, edgecolors='black', linewidth=0.5)
    plt.colorbar(scatter, shrink=0.8)
    plt.xlabel('Variable 1')
    plt.ylabel('Variable 2')
    plt.title('Local Outlier Factor')
    plt.grid(True, alpha=0.3)

    # Isolation Forest
    plt.subplot(4, 5, 5)
    scatter = plt.scatter(all_data[:, 0], all_data[:, 1], c=if_scores,
                         cmap='RdYlBu_r', alpha=0.7, s=40, edgecolors='black', linewidth=0.5)
    plt.colorbar(scatter, shrink=0.8)
    plt.xlabel('Variable 1')
    plt.ylabel('Variable 2')
    plt.title('Isolation Forest')
    plt.grid(True, alpha=0.3)

    # Histogrammes des scores
    scores_data = [mahal_distances, z_scores, lof_scores, if_scores, ocsvm_distances]
    titles = ['Mahalanobis', 'Z-Score', 'LOF', 'Isolation Forest', 'One-Class SVM']

    for i, (scores, title) in enumerate(zip(scores_data, titles)):
        plt.subplot(4, 5, 6+i)
        plt.hist(scores, bins=30, alpha=0.7, color='blue', edgecolor='black', density=True)
        if i < 4:  # Seuils pour les premières méthodes
            thresholds = [threshold_mahal, threshold_z, threshold_lof, threshold_if]
            plt.axvline(thresholds[i], color='red', linestyle='--', linewidth=2,
                       label='.2f')
        plt.xlabel('Score')
        plt.ylabel('Densité')
        plt.title(f'Distribution {title}')
        plt.legend()
        plt.grid(True, alpha=0.3)

    # ROC curves (approximation)
    plt.subplot(4, 5, 11)
    for name, predictions in methods.items():
        # Calcul des taux (approximation)
        thresholds_test = np.linspace(0, np.max(list(methods.values())[0]), 100)
        tpr_list = []
        fpr_list = []

        for threshold in thresholds_test:
            pred_binary = (np.array(list(methods.values())[0]) > threshold).astype(int)
            if np.sum(pred_binary) > 0 and np.sum(labels) > 0:
                tpr = np.sum((pred_binary == 1) & (labels == 1)) / np.sum(labels == 1)
                fpr = np.sum((pred_binary == 1) & (labels == 0)) / np.sum(labels == 0)
                tpr_list.append(tpr)
                fpr_list.append(fpr)

        plt.plot(fpr_list, tpr_list, label=name, alpha=0.7)

    plt.plot([0, 1], [0, 1], 'k--', alpha=0.5, label='Aléatoire')
    plt.xlabel('Taux Faux Positifs')
    plt.ylabel('Taux Vrais Positifs')
    plt.title('Courbes ROC')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Comparaison des prédictions
    plt.subplot(4, 5, 12)
    method_names = list(methods.keys())
    accuracies = [np.mean(pred == labels) for pred in methods.values()]

    bars = plt.bar(method_names, accuracies, alpha=0.7, color='green')
    plt.ylabel('Précision')
    plt.title('Comparaison des Méthodes')
    plt.xticks(rotation=45, ha='right')

    # Ajouter les valeurs
    for bar, acc in zip(bars, accuracies):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
                '.2f', ha='center', va='bottom', fontsize=8)

    plt.grid(True, alpha=0.3)

    # Analyse des types d'anomalies
    plt.subplot(4, 5, 13)
    anomaly_types = ['Ponctuelles', 'Contextuelles', 'Collectives']
    n_per_type = n_anomalies // 3

    # Performances par type (approximation)
    type_performance = []
    for i in range(3):
        start_idx = n_normal + i * n_per_type
        end_idx = n_normal + (i + 1) * n_per_type

        type_labels = labels[start_idx:end_idx]
        type_predictions = mahal_predictions[start_idx:end_idx]  # Utiliser Mahalanobis

        accuracy = np.mean(type_predictions == type_labels)
        type_performance.append(accuracy)

    bars = plt.bar(anomaly_types, type_performance, alpha=0.7, color='orange')
    plt.ylabel('Taux de Détection')
    plt.title('Détection par Type')
    plt.xticks(rotation=45, ha='right')

    for bar, perf in zip(bars, type_performance):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
                '.2f', ha='center', va='bottom', fontsize=8)

    plt.grid(True, alpha=0.3)

    # Matrice de confusion détaillée
    plt.subplot(4, 5, 14)
    cm = np.array([[tn, fp], [fn, tp]])
    im = plt.imshow(cm, cmap='Blues', aspect='equal')
    plt.colorbar(im, shrink=0.8)

    plt.xticks([0, 1], ['Normal', 'Anomalie'])
    plt.yticks([0, 1], ['Normal', 'Anomalie'])
    plt.xlabel('Prédit')
    plt.ylabel('Réel')
    plt.title('Matrice de Confusion')

    # Ajouter les valeurs dans les cellules
    for i in range(2):
        for j in range(2):
            plt.text(j, i, f'{cm[i, j]}', ha='center', va='center',
                    color='white' if cm[i, j] > np.max(cm)/2 else 'black',
                    fontsize=12, fontweight='bold')

    # Métriques de performance
    plt.subplot(4, 5, 15)
    plt.axis('off')
    metrics_text = f"""MÉTRIQUES:
Précision: {tp/(tp+fp):.2f}
Rappel: {tp/(tp+fn):.2f}
F1-Score: {2*tp/(2*tp+fp+fn):.2f}

Spécificité: {tn/(tn+fp):.2f}
Exactitude: {(tp+tn)/len(labels):.2f}"""

    plt.text(0.1, 0.5, metrics_text, fontsize=10, verticalalignment='center',
             bbox=dict(boxstyle="round,pad=0.3", facecolor="lightgreen", alpha=0.5))

    # Graphiques supplémentaires
    plt.subplot(4, 5, 16)
    # Scatter plot avec prédictions Mahalanobis
    colors = ['blue' if pred == 0 else 'red' for pred in mahal_predictions]
    plt.scatter(all_data[:, 0], all_data[:, 1], c=colors, alpha=0.7, s=40,
               edgecolors='black', linewidth=0.5)
    plt.xlabel('Variable 1')
    plt.ylabel('Variable 2')
    plt.title('Prédictions Mahalanobis')
    plt.grid(True, alpha=0.3)

    plt.subplot(4, 5, 17)
    # Distribution des scores pour normales vs anomalies
    normal_scores = mahal_distances[labels == 0]
    anomaly_scores = mahal_distances[labels == 1]

    plt.hist(normal_scores, bins=20, alpha=0.5, label='Normal', density=True)
    plt.hist(anomaly_scores, bins=20, alpha=0.5, label='Anomalie', density=True)
    plt.axvline(threshold_mahal, color='red', linestyle='--', linewidth=2)
    plt.xlabel('Score Mahalanobis')
    plt.ylabel('Densité')
    plt.title('Scores par Classe')
    plt.legend()
    plt.grid(True, alpha=0.3)

    plt.subplot(4, 5, 18)
    # Analyse des seuils
    thresholds_range = np.linspace(np.min(mahal_distances), np.max(mahal_distances), 100)
    accuracies = []
    precisions = []
    recalls = []

    for thresh in thresholds_range:
        pred = (mahal_distances > thresh).astype(int)
        acc = np.mean(pred == labels)
        if np.sum(pred) > 0:
            prec = np.sum((pred == 1) & (labels == 1)) / np.sum(pred)
        else:
            prec = 0
        rec = np.sum((pred == 1) & (labels == 1)) / np.sum(labels == 1)

        accuracies.append(acc)
        precisions.append(prec)
        recalls.append(rec)

    plt.plot(thresholds_range, accuracies, label='Exactitude', linewidth=2)
    plt.plot(thresholds_range, precisions, label='Précision', linewidth=2)
    plt.plot(thresholds_range, recalls, label='Rappel', linewidth=2)
    plt.axvline(threshold_mahal, color='red', linestyle='--', linewidth=2,
               label='.2f')
    plt.xlabel('Seuil')
    plt.ylabel('Métrique')
    plt.title('Impact du Seuil')
    plt.legend()
    plt.grid(True, alpha=0.3)

    plt.subplot(4, 5, 19)
    plt.axis('off')
    guide_text = """GUIDE DE CHOIX:

• Données gaussiennes → Mahalanobis
• Outliers ponctuels → Z-Score
• Clusters locaux → LOF
• Forêts denses → Isolation Forest
• Frontières complexes → One-Class SVM

• Ajuster seuil selon coût erreurs
• Validation croisée recommandée"""

    plt.text(0.1, 0.5, guide_text, fontsize=9, verticalalignment='center',
             bbox=dict(boxstyle="round,pad=0.3", facecolor="lightyellow", alpha=0.5))

    plt.subplot(4, 5, 20)
    # Comparaison des méthodes - résumé
    method_perf = {}
    for name, predictions in methods.items():
        precision = np.sum((predictions == 1) & (labels == 1)) / np.sum(predictions == 1) if np.sum(predictions == 1) > 0 else 0
        recall = np.sum((predictions == 1) & (labels == 1)) / np.sum(labels == 1)
        f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0
        method_perf[name] = f1

    best_method_name = max(method_perf, key=method_perf.get)

    summary_text = f"""MEILLEURE MÉTHODE:
{best_method_name}

F1-Score: {method_perf[best_method_name]:.3f}

Recommandations:
• Validation sur données réelles
• Ajustement des paramètres
• Combinaison de méthodes"""

    plt.text(0.1, 0.5, summary_text, fontsize=10, verticalalignment='center',
             bbox=dict(boxstyle="round,pad=0.3", facecolor="lightcoral", alpha=0.5))

    plt.tight_layout()
    plt.show()

    print("\nRÉSUMÉ DE LA DÉTECTION D'ANOMALIES:")
    print("=" * 50)
    print("• Mahalanobis: efficace pour données multivariées gaussiennes")
    print("• Z-Score: simple et rapide pour outliers ponctuels")
    print("• LOF: excellent pour détecter des clusters locaux")
    print("• Isolation Forest: performant sur grandes dimensions")
    print("• One-Class SVM: flexible pour frontières complexes")
    print("• Choix: dépend du type d'anomalies et des données")

advanced_anomaly_detection()
```

---

## 🎯 GUIDE DE CHOIX : Quelle Méthode pour Quel Type d'Analyse ?

### **Pour l'Analyse de Dépendance :**
- **Données linéaires** → Corrélation de Pearson
- **Relations monotones** → Corrélation de Spearman/Kendall
- **Dépendances non-linéaires** → Distance correlation
- **Dépendances générales** → Information mutuelle
- **Plusieurs variables** → Analyse de covariance

### **Pour la Détection d'Anomalies :**
- **Données gaussiennes** → Distance de Mahalanobis
- **Outliers simples** → Score Z multivarié
- **Clusters locaux** → Local Outlier Factor
- **Données complexes** → Isolation Forest
- **Frontières personnalisées** → One-Class SVM

### **Pour l'EDA Avancée :**
- **Normalité** → Tests de Shapiro-Wilk, transformations
- **Relations complexes** → Analyse de dépendance multivariée
- **Préparation ML** → Feature engineering, sélection
- **Validation** → Tests statistiques, intervalles de confiance

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : Corrélation ≠ Causalité**

```python
print("=== PIÈGE : CORRÉLATION ≠ CAUSALITÉ ===")

# Exemple classique : corrélation spurious
np.random.seed(42)
n = 1000

# Température et ventes de crème glacée (corrélées)
temperature = np.random.normal(20, 5, n)
ice_cream_sales = 50 + 3 * temperature + np.random.normal(0, 10, n)

# Nombre de noyades (corrélé aux deux)
drownings = 2 + 0.1 * temperature + np.random.normal(0, 2, n)

print("Corrélations spurious:")
print(".3f")
print(".3f")
print(".3f")

print("Piège: ne pas conclure à une causalité sans analyse causale!")
```

### **Erreur #2 : Seuils d'anomalies mal choisis**

```python
print("=== PIÈGE : SEUILS MAL CHOISIS ===")

# Impact du choix du seuil sur les performances
scores = np.random.normal(0, 1, 1000)
true_labels = np.random.binomial(1, 0.1, 1000)  # 10% d'anomalies

thresholds = [1, 2, 3, 4]
print("Impact du seuil sur la détection:")
print("Seuil | Précision | Rappel | F1-Score")
print("-" * 40)

for thresh in thresholds:
    predictions = (scores > thresh).astype(int)
    if np.sum(predictions) > 0:
        precision = np.sum((predictions == 1) & (true_labels == 1)) / np.sum(predictions)
        recall = np.sum((predictions == 1) & (true_labels == 1)) / np.sum(true_labels)
        f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0
        print("2d")

print("Solution: optimiser le seuil selon le coût métier!")
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Analyse de Dataset Réel**

```python
print("=== EXERCICE : ANALYSE DE DATASET RÉEL ===")

def real_dataset_analysis():
    """Analyse exploratoire avancée d'un dataset simulé réaliste"""

    print("ANALYSE EXPLORATOIRE AVANCÉE")
    print("=" * 50)

    np.random.seed(42)

    # Simulation d'un dataset de e-commerce
    n_customers = 5000

    # Variables démographiques
    age = np.random.normal(35, 10, n_customers).clip(18, 80)
    income = np.random.lognormal(10, 0.5, n_customers)  # Distribution log-normale

    # Variables comportementales
    purchase_frequency = np.random.poisson(2, n_customers) + 1
    avg_order_value = 50 + 0.5 * income/1000 + np.random.normal(0, 20, n_customers)

    # Variables temporelles
    days_since_last_purchase = np.random.exponential(30, n_customers)
    total_spent = purchase_frequency * avg_order_value * np.random.uniform(0.8, 1.2, n_customers)

    # Variable cible (churn)
    churn_prob = 1 / (1 + np.exp(-(days_since_last_purchase - 60) / 20 +
                                  (income - np.median(income)) / 10000))
    churn = np.random.binomial(1, churn_prob, n_customers)

    # Création du DataFrame-like avec array 2D
    dataset = np.column_stack([
        age, income, purchase_frequency, avg_order_value,
        days_since_last_purchase, total_spent, churn
    ])

    print(f"Dataset: {n_customers} clients, {dataset.shape[1]} variables")
    print("Variables: Age, Income, Frequency, Avg_Order, Days_Last, Total_Spent, Churn")

    # 1. Statistiques descriptives
    print("\nSTATISTIQUES DESCRIPTIVES:")
    for i, var_name in enumerate(['Age', 'Income', 'Frequency', 'Avg_Order', 'Days_Last', 'Total_Spent']):
        data = dataset[:, i]
        print("12")

    # 2. Analyse de dépendance avec la variable cible
    print("\nANALYSE DE DÉPENDANCE AVEC CHURN:")

    churn_data = dataset[:, -1]
    feature_names = ['Age', 'Income', 'Frequency', 'Avg_Order', 'Days_Last', 'Total_Spent']

    for i, name in enumerate(feature_names):
        feature = dataset[:, i]

        # Tests pour données continues vs binaire
        if len(np.unique(feature)) > 10:  # Considérer comme continue
            # Test de Mann-Whitney (différence de médianes)
            group0 = feature[churn_data == 0]
            group1 = feature[churn_data == 1]
            stat, p_value = stats.mannwhitneyu(group0, group1, alternative='two-sided')
            effect_size = "Différent" if p_value < 0.05 else "Similaire"
        else:
            # Test du chi-carré pour variables discrètes
            contingency = np.histogram2d(feature, churn_data, bins=[len(np.unique(feature)), 2])[0]
            if contingency.shape[0] > 1 and contingency.shape[1] > 1:
                stat, p_value, _, _ = stats.chi2_contingency(contingency)
                effect_size = "Associé" if p_value < 0.05 else "Indépendant"
            else:
                stat, p_value, effect_size = 0, 1, "N/A"

        print("15")

    # 3. Détection d'anomalies dans le comportement client
    print("\nDÉTECTION D'ANOMALIES CLIENTS:")

    # Sélection des variables numériques
    numeric_data = dataset[:, :-1]  # Exclure churn

    # Normalisation
    from sklearn.preprocessing import StandardScaler
    scaler = StandardScaler()
    normalized_data = scaler.fit_transform(numeric_data)

    # Distance de Mahalanobis
    mean_vec = np.mean(normalized_data, axis=0)
    cov_matrix = np.cov(normalized_data.T)
    cov_inv = np.linalg.inv(cov_matrix)

    def mahalanobis_batch(data, mean, cov_inv):
        diff = data - mean
        return np.sqrt(np.sum(diff * (cov_inv @ diff.T).T, axis=1))

    mahal_scores = mahalanobis_batch(normalized_data, mean_vec, cov_inv)

    # Identification des anomalies
    threshold = np.percentile(mahal_scores, 95)  # Top 5%
    anomalies = mahal_scores > threshold

    print("Anomalies détectées:")
    print(".1f")
    print(".2f")

    # Profil des clients anormaux
    print("Profil des clients anormaux:")
    anomalous_customers = dataset[anomalies]
    normal_customers = dataset[~anomalies]

    for i, name in enumerate(feature_names):
        anom_mean = np.mean(anomalous_customers[:, i])
        norm_mean = np.mean(normal_customers[:, i])
        diff_pct = (anom_mean - norm_mean) / norm_mean * 100
        print("12")

    # 4. Analyse de clusters
    print("\nANALYSE DE CLUSTERS:")

    # K-means simple sur 2D (Age, Income)
    from sklearn.cluster import KMeans

    X_cluster = dataset[:, [0, 1]]  # Age et Income
    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
    clusters = kmeans.fit_predict(X_cluster)

    print("Analyse par cluster:")
    for cluster_id in range(3):
        cluster_data = dataset[clusters == cluster_id]
        churn_rate = np.mean(cluster_data[:, -1])
        avg_income = np.mean(cluster_data[:, 1])
        avg_age = np.mean(cluster_data[:, 0])

        print("Cluster 1d")

    # 5. Feature engineering
    print("\nFEATURE ENGINEERING:")

    # Création de nouvelles variables
    dataset_enhanced = dataset.copy()

    # Ratio dépenses/fréquence
    spending_ratio = dataset[:, 5] / dataset[:, 2]  # Total_Spent / Frequency
    dataset_enhanced = np.column_stack([dataset_enhanced, spending_ratio])

    # Score de récence (inverse des jours depuis dernier achat)
    recency_score = 1 / (1 + dataset[:, 4])  # Évite division par zéro
    dataset_enhanced = np.column_stack([dataset_enhanced, recency_score])

    # Score composite
    composite_score = (0.3 * recency_score +
                      0.3 * (dataset[:, 1] / np.max(dataset[:, 1])) +  # Income normalisé
                      0.4 * (dataset[:, 5] / np.max(dataset[:, 5])))   # Total_Spent normalisé
    dataset_enhanced = np.column_stack([dataset_enhanced, composite_score])

    print("Nouvelles variables créées:")
    print("• Ratio dépenses/fréquence")
    print("• Score de récence")
    print("• Score composite (pondéré)")

    # Corrélation des nouvelles variables avec churn
    for i, var_name in enumerate(['Ratio_Dépenses', 'Score_Récence', 'Score_Composite']):
        var_data = dataset_enhanced[:, -(3-i)]
        corr, p_value = stats.spearmanr(var_data, dataset[:, -1])
        print("15")

    # 6. Validation croisée pour la détection de churn
    print("\nVALIDATION POUR PRÉDICTION CHURN:")

    # Métriques de performance simulées
    n_folds = 5
    fold_size = n_customers // n_folds

    accuracies = []
    precisions = []
    recalls = []

    for fold in range(n_folds):
        # Split train/test (simulation simple)
        test_start = fold * fold_size
        test_end = (fold + 1) * fold_size

        test_labels = dataset[test_start:test_end, -1]
        train_labels = np.concatenate([
            dataset[:test_start, -1],
            dataset[test_end:, -1]
        ])

        # Simulation de prédictions (modèle simple basé sur recency)
        test_recency = dataset[test_start:test_end, 4]
        threshold_recency = np.percentile(train_labels[train_labels == 1], 70)  # 70ème percentile des churners

        predictions = (test_recency > threshold_recency).astype(int)

        # Métriques
        accuracy = np.mean(predictions == test_labels)
        if np.sum(predictions) > 0:
            precision = np.sum((predictions == 1) & (test_labels == 1)) / np.sum(predictions)
        else:
            precision = 0
        recall = np.sum((predictions == 1) & (test_labels == 1)) / np.sum(test_labels)

        accuracies.append(accuracy)
        precisions.append(precision)
        recalls.append(recall)

    print("Validation croisée (5-fold):")
    print(".3f")
    print(".3f")
    print(".3f")

    # 7. Visualisation complète
    plt.figure(figsize=(20, 16))

    # Distribution des variables
    for i in range(6):
        plt.subplot(4, 6, i+1)
        plt.hist(dataset[:, i], bins=30, alpha=0.7, color='blue', edgecolor='black')
        plt.xlabel(feature_names[i])
        plt.ylabel('Fréquence')
        plt.title(f'{feature_names[i]}')
        plt.grid(True, alpha=0.3)

    # Matrice de corrélation
    plt.subplot(4, 6, 7)
    corr_matrix = np.corrcoef(dataset[:, :-1].T)
    im = plt.imshow(corr_matrix, cmap='RdBu_r', vmin=-1, vmax=1, aspect='equal')
    plt.colorbar(im, shrink=0.8)
    plt.xticks(range(6), [name[:4] for name in feature_names], rotation=45)
    plt.yticks(range(6), [name[:4] for name in feature_names])
    plt.title('Corrélations')

    # Boxplots par classe (churn)
    for i in range(6):
        plt.subplot(4, 6, 8+i)
        churn_0 = dataset[dataset[:, -1] == 0, i]
        churn_1 = dataset[dataset[:, -1] == 1, i]

        plt.boxplot([churn_0, churn_1], labels=['Non-churn', 'Churn'])
        plt.title(f'{feature_names[i][:8]}')
        plt.grid(True, alpha=0.3)

    # Anomalies détectées
    plt.subplot(4, 6, 14)
    plt.scatter(dataset[:, 0], dataset[:, 1], c='blue', alpha=0.6, s=30, label='Normal')
    plt.scatter(dataset[anomalies, 0], dataset[anomalies, 1], c='red', alpha=0.8, s=50,
               marker='x', linewidth=2, label='Anomalie')
    plt.xlabel('Age')
    plt.ylabel('Income')
    plt.title('Anomalies Détectées')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Clusters
    plt.subplot(4, 6, 15)
    colors = ['red', 'green', 'blue']
    for cluster_id in range(3):
        cluster_mask = clusters == cluster_id
        plt.scatter(dataset[cluster_mask, 0], dataset[cluster_mask, 1],
                   c=colors[cluster_id], alpha=0.6, s=30, label=f'Cluster {cluster_id}')
    plt.xlabel('Age')
    plt.ylabel('Income')
    plt.title('Clustering K-means')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Nouvelles variables
    plt.subplot(4, 6, 16)
    plt.scatter(dataset_enhanced[:, -1], dataset[:, -1], alpha=0.6, c='purple', s=30)
    plt.xlabel('Score Composite')
    plt.ylabel('Churn (0/1)')
    plt.title('Score vs Churn')
    plt.grid(True, alpha=0.3)

    # ROC curve pour le modèle simple
    plt.subplot(4, 6, 17)
    # Simulation d'un modèle
    scores = dataset[:, 4]  # Recency comme score
    thresholds = np.linspace(np.min(scores), np.max(scores), 100)
    tpr_list = []
    fpr_list = []

    for thresh in thresholds:
        predictions = (scores > thresh).astype(int)
        if np.sum(predictions) > 0 and np.sum(dataset[:, -1]) > 0:
            tpr = np.sum((predictions == 1) & (dataset[:, -1] == 1)) / np.sum(dataset[:, -1] == 1)
            fpr = np.sum((predictions == 1) & (dataset[:, -1] == 0)) / np.sum(dataset[:, -1] == 0)
            tpr_list.append(tpr)
            fpr_list.append(fpr)

    plt.plot(fpr_list, tpr_list, 'b-', linewidth=2, label='Modèle simple')
    plt.plot([0, 1], [0, 1], 'k--', alpha=0.5, label='Aléatoire')
    plt.xlabel('FPR')
    plt.ylabel('TPR')
    plt.title('Courbe ROC')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Distribution des scores d'anomalie
    plt.subplot(4, 6, 18)
    plt.hist(mahal_scores, bins=30, alpha=0.7, color='red', edgecolor='black', density=True)
    plt.axvline(threshold, color='darkred', linestyle='--', linewidth=2)
    plt.xlabel('Score Mahalanobis')
    plt.ylabel('Densité')
    plt.title('Scores Anomalie')
    plt.grid(True, alpha=0.3)

    # Performance par cluster
    plt.subplot(4, 6, 19)
    cluster_churn_rates = []
    for cluster_id in range(3):
        rate = np.mean(dataset[clusters == cluster_id, -1])
        cluster_churn_rates.append(rate)

    bars = plt.bar(range(3), cluster_churn_rates, alpha=0.7, color='orange')
    plt.xlabel('Cluster')
    plt.ylabel('Taux de Churn')
    plt.title('Churn par Cluster')
    plt.xticks(range(3), [f'C{i}' for i in range(3)])

    for bar, rate in zip(bars, cluster_churn_rates):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
                '.2f', ha='center', va='bottom', fontsize=8)

    plt.grid(True, alpha=0.3)

    # Résumé des insights
    plt.subplot(4, 6, 20)
    plt.axis('off')
    insights_text = f"""INSIGHTS CLÉS:

• {feature_names[np.argmax([abs(stats.spearmanr(dataset[:, i], dataset[:, -1])[0]) for i in range(6)])]}: variable la plus prédictive

• Taux de churn: {np.mean(dataset[:, -1]):.1%}

• Anomalies: {np.sum(anomalies)} clients ({100*np.sum(anomalies)/len(dataset):.1f}%)

• Clusters: {np.argmax(cluster_churn_rates)}+1 à risque élevé

• Recommandation: focus prévention cluster {np.argmax(cluster_churn_rates)}"""

    plt.text(0.05, 0.5, insights_text, fontsize=8, verticalalignment='center',
             bbox=dict(boxstyle="round,pad=0.3", facecolor="lightcyan", alpha=0.5))

    # Métriques finales
    plt.subplot(4, 6, 21)
    plt.axis('off')
    metrics_text = f"""MÉTRIQUES FINALES:

Précision moyenne: {np.mean(precisions):.3f}
Rappel moyen: {np.mean(recalls):.3f}
Exactitude: {np.mean(accuracies):.3f}

Variables créées: 3
Corrélations significatives: {sum(1 for i in range(6) if stats.spearmanr(dataset[:, i], dataset[:, -1])[1] < 0.05)}

Clusters identifiés: 3"""

    plt.text(0.05, 0.5, metrics_text, fontsize=8, verticalalignment='center',
             bbox=dict(boxstyle="round,pad=0.3", facecolor="lightgreen", alpha=0.5))

    # Graphique de synthèse
    plt.subplot(4, 6, 22)
    # Diagramme en barres des variables les plus importantes
    importance_scores = [abs(stats.spearmanr(dataset[:, i], dataset[:, -1])[0]) for i in range(6)]
    bars = plt.barh(range(6), importance_scores, alpha=0.7, color='steelblue')
    plt.yticks(range(6), [name[:8] for name in feature_names])
    plt.xlabel('Importance')
    plt.title('Variables Clés')

    for bar, score in zip(bars, importance_scores):
        plt.text(bar.get_width(), bar.get_y() + bar.get_height()/2,
                '.2f', ha='left', va='center', fontsize=8)

    plt.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()

    print("\nRÉSUMÉ DE L'ANALYSE EXPLORATOIRE:")
    print("=" * 50)
    print("• Dataset analysé: caractéristiques démographiques et comportementales")
    print("• Variables clés identifiées pour la prédiction du churn")
    print("• Anomalies détectées et profilées")
    print("• Clusters de clients identifiés")
    print("• Nouvelles variables créées par feature engineering")
    print("• Validation croisée des performances")
    print("• Recommandations opérationnelles générées")

real_dataset_analysis()
```

---

## 🎉 CONCLUSION

**L'Analyse Exploratoire Avancée permet de découvrir des patterns complexes** et de préparer efficacement les données pour l'apprentissage automatique. NumPy offre tous les outils nécessaires pour ces analyses sophistiquées.

**Règle d'or :**
- **Explorer avant d'expliquer** : toujours commencer par l'EDA
- **Tester les hypothèses** : validation statistique systématique
- **Créer des variables** : feature engineering pour améliorer les modèles
- **Détecter les anomalies** : identification des cas particuliers
- **Valider les insights** : confirmation sur données indépendantes

---

## 📋 POINTS CLÉS À RETENIR

### **Analyse de Dépendance :**
✅ **Corrélation de Pearson** : mesure la dépendance linéaire
✅ **Corrélation de Spearman** : mesure les dépendances monotones
✅ **Distance correlation** : détecte toute forme de dépendance
✅ **Information mutuelle** : mesure la dépendance informationnelle
✅ **Tests statistiques** : validation des relations découvertes

### **Détection d'Anomalies :**
✅ **Distance de Mahalanobis** : efficace pour données gaussiennes
✅ **Local Outlier Factor** : détecte les clusters locaux anormaux
✅ **Isolation Forest** : performant sur données de haute dimension
✅ **One-Class SVM** : flexible pour frontières complexes
✅ **Validation** : matrice de confusion et courbes ROC

### **EDA Avancée :**
✅ **Tests de normalité** : Shapiro-Wilk et transformations
✅ **Analyse multivariée** : matrices de covariance et corrélation
✅ **Feature engineering** : création de variables composites
✅ **Clustering** : identification de groupes homogènes
✅ **Validation croisée** : évaluation robuste des insights

### **Bonnes Pratiques :**
✅ **Exploration systématique** : couvrir tous les aspects des données
✅ **Visualisation** : graphiques pour valider les analyses
✅ **Tests statistiques** : p-values et intervalles de confiance
✅ **Documentation** : traçabilité des décisions et insights
✅ **Reproductibilité** : code et paramètres sauvegardés
