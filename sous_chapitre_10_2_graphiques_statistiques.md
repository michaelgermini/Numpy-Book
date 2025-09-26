# 10.2 Graphiques Statistiques et Analyse de Données

## Introduction

**Les graphiques statistiques transforment les données brutes en insights visuels compréhensibles.** NumPy et Matplotlib offrent des outils puissants pour explorer, analyser et présenter des données statistiques de manière efficace et professionnelle.

## 🎯 Qu'est-ce qu'un Graphique Statistique ?

**Un graphique statistique représente visuellement les propriétés statistiques des données** : tendances, distributions, corrélations, outliers, et relations entre variables. Il permet de découvrir des patterns cachés et de communiquer des résultats complexes.

### 📝 Types de Graphiques Statistiques :
- **Univariés** : Distribution d'une seule variable
- **Bivariés** : Relations entre deux variables
- **Multivariés** : Relations complexes entre plusieurs variables
- **Temps** : Évolution temporelle des statistiques
- **Comparatifs** : Comparaisons entre groupes ou catégories

### 💡 Applications en Analyse de Données :
- **Exploration de données** (EDA - Exploratory Data Analysis)
- **Validation d'hypothèses** visuelles
- **Détection d'outliers** et anomalies
- **Communication de résultats** à des non-experts
- **Support à la prise de décision** basée sur les données

## 📊 Histogrammes et Distributions

### **Histogrammes de Base**

```python
print("=== HISTOGRAMMES DE BASE ===")

import numpy as np
import matplotlib.pyplot as plt

# Génération de données avec différentes distributions
np.random.seed(42)

# Distribution normale
normal_data = np.random.normal(50, 15, 1000)

# Distribution exponentielle
exp_data = np.random.exponential(20, 1000)

# Distribution uniforme
uniform_data = np.random.uniform(0, 100, 1000)

# Création des histogrammes
fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))

# Histogramme simple
ax1.hist(normal_data, bins=30, alpha=0.7, color='skyblue', edgecolor='black')
ax1.set_title('Distribution Normale - Histogramme Simple', fontsize=14)
ax1.set_xlabel('Valeur')
ax1.set_ylabel('Fréquence')
ax1.grid(True, alpha=0.3)

# Histogramme avec densité
ax2.hist(normal_data, bins=30, alpha=0.7, color='lightcoral', edgecolor='black', density=True)
ax2.set_title('Distribution Normale - Densité', fontsize=14)
ax2.set_xlabel('Valeur')
ax2.set_ylabel('Densité de probabilité')
ax2.grid(True, alpha=0.3)

# Comparaison de distributions
ax3.hist(normal_data, bins=20, alpha=0.5, color='blue', label='Normale', density=True)
ax3.hist(exp_data, bins=20, alpha=0.5, color='red', label='Exponentielle', density=True)
ax3.hist(uniform_data, bins=20, alpha=0.5, color='green', label='Uniforme', density=True)
ax3.set_title('Comparaison de Distributions', fontsize=14)
ax3.set_xlabel('Valeur')
ax3.set_ylabel('Densité')
ax3.legend()
ax3.grid(True, alpha=0.3)

# Histogramme cumulatif
ax4.hist(normal_data, bins=30, alpha=0.7, color='purple', edgecolor='black',
         cumulative=True, density=True)
ax4.set_title('Distribution Cumulée', fontsize=14)
ax4.set_xlabel('Valeur')
ax4.set_ylabel('Probabilité cumulée')
ax4.grid(True, alpha=0.3)

plt.suptitle('Analyse des Distributions avec Histogrammes', fontsize=16)
plt.tight_layout()
plt.show()

print("Statistiques des distributions :")
for name, data in [("Normale", normal_data), ("Exponentielle", exp_data), ("Uniforme", uniform_data)]:
    print("6")
```

### **Histogrammes Avancés**

```python
print("=== HISTOGRAMMES AVANCÉS ===")

def advanced_histogram_analysis(data, title="Analyse Avancée"):
    """Analyse complète avec histogramme avancé"""

    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))

    # 1. Histogramme avec statistiques
    counts, bins, patches = ax1.hist(data, bins=30, alpha=0.7, color='steelblue', edgecolor='black')

    # Ajout des statistiques
    mean_val = np.mean(data)
    median_val = np.median(data)
    std_val = np.std(data)

    ax1.axvline(mean_val, color='red', linestyle='--', linewidth=2, label='.2f')
    ax1.axvline(median_val, color='green', linestyle='--', linewidth=2, label='.2f')
    ax1.axvspan(mean_val - std_val, mean_val + std_val, alpha=0.2, color='red', label='±σ')

    ax1.set_title(f'{title} - Statistiques', fontsize=14)
    ax1.set_xlabel('Valeur')
    ax1.set_ylabel('Fréquence')
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    # 2. Box plot intégré
    ax2.boxplot(data, vert=False, patch_artist=True,
                boxprops=dict(facecolor='lightblue', color='blue'),
                medianprops=dict(color='red', linewidth=2))
    ax2.set_title('Box Plot', fontsize=14)
    ax2.set_xlabel('Valeur')
    ax2.grid(True, alpha=0.3)

    # 3. Q-Q plot (quantile-quantile)
    from scipy import stats

    # Distribution théorique (normale)
    theoretical_quantiles = stats.norm.ppf(np.linspace(0.01, 0.99, len(data)))
    sample_quantiles = np.sort(data)

    # Ajustement linéaire pour voir l'écart à la normalité
    slope, intercept, r_value, p_value, std_err = stats.linregress(theoretical_quantiles, sample_quantiles)

    ax3.scatter(theoretical_quantiles, sample_quantiles, alpha=0.6, color='purple')
    ax3.plot(theoretical_quantiles, intercept + slope * theoretical_quantiles,
             'r-', linewidth=2, label='.3f')
    ax3.plot(theoretical_quantiles, theoretical_quantiles, 'k--', alpha=0.5, label='Ligne idéale')
    ax3.set_title('Q-Q Plot vs Distribution Normale', fontsize=14)
    ax3.set_xlabel('Quantiles théoriques (normale)')
    ax3.set_ylabel('Quantiles échantillon')
    ax3.legend()
    ax3.grid(True, alpha=0.3)

    # 4. Test de normalité visuel (histogramme + courbe normale)
    mu, sigma = np.mean(data), np.std(data)
    x_theory = np.linspace(np.min(data), np.max(data), 100)
    y_theory = stats.norm.pdf(x_theory, mu, sigma)

    ax4.hist(data, bins=30, alpha=0.7, color='lightgreen', edgecolor='black',
             density=True, label='Données')
    ax4.plot(x_theory, y_theory, 'r-', linewidth=3, label='Ajustement normal')
    ax4.set_title('Test Visuel de Normalité', fontsize=14)
    ax4.set_xlabel('Valeur')
    ax4.set_ylabel('Densité')
    ax4.legend()
    ax4.grid(True, alpha=0.3)

    plt.suptitle(f'{title} - Analyse Statistique Complète', fontsize=16)
    plt.tight_layout()
    plt.show()

    # Tests statistiques
    print("
Tests de normalité :")
    shapiro_stat, shapiro_p = stats.shapiro(data[:5000])  # Shapiro limité à 5000 points
    print(".4f")
    print("Kolmogorov-Smirnov:"    ks_stat, ks_p = stats.kstest(data, 'norm', args=(mu, sigma))
    print(".4f")

# Analyse de différentes distributions
print("Analyse d'une distribution normale :")
normal_data = np.random.normal(50, 10, 1000)
advanced_histogram_analysis(normal_data, "Distribution Normale")

print("\nAnalyse d'une distribution asymétrique :")
skewed_data = np.random.exponential(2, 1000)
advanced_histogram_analysis(skewed_data, "Distribution Exponentielle")
```

## 📈 Box Plots et Analyse Comparative

### **Box Plots de Base**

```python
print("=== BOX PLOTS DE BASE ===")

# Données de différents groupes
np.random.seed(42)

# Performances d'étudiants dans différentes matières
math_scores = np.random.normal(75, 10, 100)
physics_scores = np.random.normal(70, 15, 100)
chemistry_scores = np.random.normal(80, 8, 100)
biology_scores = np.random.normal(65, 12, 100)

# Ajout d'outliers
math_scores = np.append(math_scores, [30, 95, 25])  # Outliers en maths
physics_scores = np.append(physics_scores, [45, 90])  # Outliers en physique

scores_data = [math_scores, physics_scores, chemistry_scores, biology_scores]
subjects = ['Mathématiques', 'Physique', 'Chimie', 'Biologie']

plt.figure(figsize=(12, 8))

# Box plot simple
plt.subplot(2, 2, 1)
bp1 = plt.boxplot(scores_data, labels=subjects, patch_artist=True,
                  boxprops=dict(facecolor='lightblue'),
                  medianprops=dict(color='red', linewidth=2))
plt.title('Box Plots - Performances par Matière', fontsize=14)
plt.ylabel('Score (%)')
plt.grid(True, alpha=0.3)
plt.xticks(rotation=45)

# Box plot avec personnalisation
plt.subplot(2, 2, 2)
colors = ['lightcoral', 'lightgreen', 'lightblue', 'lightyellow']
bp2 = plt.boxplot(scores_data, labels=subjects, patch_artist=True,
                  boxprops=dict(facecolor='white', color='black'),
                  medianprops=dict(color='red', linewidth=2),
                  whiskerprops=dict(color='black'),
                  capprops=dict(color='black'),
                  flierprops=dict(marker='o', markerfacecolor='red', markersize=8))

# Colorer chaque box différemment
for patch, color in zip(bp2['boxes'], colors):
    patch.set_facecolor(color)

plt.title('Box Plots Personnalisés', fontsize=14)
plt.ylabel('Score (%)')
plt.grid(True, alpha=0.3)
plt.xticks(rotation=45)

# Statistiques comparatives
plt.subplot(2, 2, 3)
means = [np.mean(scores) for scores in scores_data]
stds = [np.std(scores) for scores in scores_data]
medians = [np.median(scores) for scores in scores_data]

x = np.arange(len(subjects))
width = 0.25

plt.bar(x - width, means, width, label='Moyenne', alpha=0.7, color='blue')
plt.bar(x, medians, width, label='Médiane', alpha=0.7, color='green')
plt.bar(x + width, stds, width, label='Écart-type', alpha=0.7, color='red')

plt.title('Statistiques Comparatives', fontsize=14)
plt.ylabel('Valeur')
plt.xticks(x, subjects, rotation=45)
plt.legend()
plt.grid(True, alpha=0.3)

# Analyse des outliers
plt.subplot(2, 2, 4)
outlier_counts = []
for i, scores in enumerate(scores_data):
    q1, q3 = np.percentile(scores, [25, 75])
    iqr = q3 - q1
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr
    outliers = scores[(scores < lower_bound) | (scores > upper_bound)]
    outlier_counts.append(len(outliers))

plt.bar(subjects, outlier_counts, color='orange', alpha=0.7, edgecolor='black')
plt.title('Nombre d\'Outliers par Matière', fontsize=14)
plt.ylabel('Nombre d\'outliers')
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)

# Ajouter les valeurs sur les barres
for i, count in enumerate(outlier_counts):
    plt.text(i, count + 0.1, str(count), ha='center', va='bottom', fontweight='bold')

plt.suptitle('Analyse Comparative des Performances', fontsize=16)
plt.tight_layout()
plt.show()

# Rapport détaillé
print("
Rapport d'analyse comparative :")
print("-" * 50)
for i, subject in enumerate(subjects):
    scores = scores_data[i]
    print(f"\n{subject} :")
    print(".1f")
    print(".1f")
    print(".1f")
    print(".1f")
    print(f"  Outliers détectés : {outlier_counts[i]}")
```

### **Box Plots Avancés avec Groupes**

```python
print("=== BOX PLOTS AVANCÉS ===")

def comparative_boxplot_analysis(data_dict, title="Analyse Comparative"):
    """Analyse comparative avec box plots avancés"""

    groups = list(data_dict.keys())
    n_groups = len(groups)

    # Préparation des données
    all_data = []
    group_labels = []

    for group_name, group_data in data_dict.items():
        if isinstance(group_data, dict):  # Sous-groupes
            for subgroup_name, subgroup_data in group_data.items():
                all_data.append(subgroup_data)
                group_labels.append(f"{group_name}\n{subgroup_name}")
        else:
            all_data.append(group_data)
            group_labels.append(group_name)

    # Création de la visualisation
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))

    # 1. Box plots comparatifs
    bp = ax1.boxplot(all_data, labels=group_labels, patch_artist=True)
    colors = plt.cm.Set3(np.linspace(0, 1, len(all_data)))

    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)

    # Personnalisation des éléments
    plt.setp(bp['medians'], color='red', linewidth=2)
    plt.setp(bp['whiskers'], color='black', linewidth=1.5)
    plt.setp(bp['caps'], color='black', linewidth=1.5)

    ax1.set_title('Box Plots Comparatifs', fontsize=14)
    ax1.set_ylabel('Valeur')
    ax1.grid(True, alpha=0.3)
    ax1.tick_params(axis='x', rotation=45)

    # 2. Statistiques résumées
    means = [np.mean(data) for data in all_data]
    medians = [np.median(data) for data in all_data]
    stds = [np.std(data) for data in all_data]
    sizes = [len(data) for data in all_data]

    x = np.arange(len(all_data))
    width = 0.2

    ax2.bar(x - width, means, width, label='Moyenne', alpha=0.7, color='blue')
    ax2.bar(x, medians, width, label='Médiane', alpha=0.7, color='green')
    ax2.bar(x + width, stds, width, label='Écart-type', alpha=0.7, color='red')

    ax2.set_title('Statistiques Résumées', fontsize=14)
    ax2.set_ylabel('Valeur')
    ax2.set_xticks(x)
    ax2.set_xticklabels(group_labels, rotation=45)
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    # 3. Test d'égalité des variances (Levene)
    from scipy import stats

    if len(all_data) > 1:
        levene_stat, levene_p = stats.levene(*all_data)
        ax3.bar(['Statistique', 'p-valeur'], [levene_stat, levene_p],
                color=['lightblue', 'lightcoral'], alpha=0.7)
        ax3.axhline(y=0.05, color='red', linestyle='--', label='Seuil α=0.05')
        ax3.set_title('Test de Levene (égalité des variances)', fontsize=14)
        ax3.set_ylabel('Valeur')
        ax3.legend()
        ax3.grid(True, alpha=0.3)

        # Interprétation
        if levene_p < 0.05:
            result_text = "Variances différentes\n(Rejet H0)"
            result_color = 'red'
        else:
            result_text = "Variances égales\n(Acceptation H0)"
            result_color = 'green'

        ax3.text(0.5, 0.8, result_text, ha='center', va='center',
                transform=ax3.transAxes, fontsize=12, fontweight='bold',
                bbox=dict(boxstyle='round', facecolor=result_color, alpha=0.3))

    # 4. Analyse des effectifs
    ax4.bar(group_labels, sizes, color='purple', alpha=0.7, edgecolor='black')
    ax4.set_title('Effectifs par Groupe', fontsize=14)
    ax4.set_ylabel('Nombre d\'observations')
    ax4.tick_params(axis='x', rotation=45)
    ax4.grid(True, alpha=0.3)

    # Ajouter les valeurs
    for i, size in enumerate(sizes):
        ax4.text(i, size + max(sizes)*0.01, str(size), ha='center', va='bottom')

    plt.suptitle(f'{title} - Analyse Statistique Complète', fontsize=16)
    plt.tight_layout()
    plt.show()

    # Rapport statistique
    print(f"\nRapport d'analyse : {title}")
    print("=" * 50)

    for i, label in enumerate(group_labels):
        data = all_data[i]
        print(f"\n{label} :")
        print(".1f")
        print(".1f")
        print(".1f")
        print(f"  Effectif : {len(data)}")
        print(f"  Asymétrie : {stats.skew(data):.3f}")
        print(f"  Kurtosis : {stats.kurtosis(data):.3f}")

# Exemple d'analyse comparative
print("Analyse des performances par niveau d'étude :")
performance_data = {
    'Licence': {
        '1ère année': np.random.normal(65, 12, 50),
        '2ème année': np.random.normal(70, 10, 45),
        '3ème année': np.random.normal(75, 8, 40)
    },
    'Master': {
        '1ère année': np.random.normal(80, 6, 35),
        '2ème année': np.random.normal(85, 5, 30)
    }
}

comparative_boxplot_analysis(performance_data, "Performances par Niveau d'Étude")
```

## 📊 Nuages de Points et Corrélations

### **Scatter Plots de Base**

```python
print("=== NUAGES DE POINTS DE BASE ===")

# Génération de données corrélées
np.random.seed(42)
n_points = 200

# Variables corrélées positivement
x1 = np.random.normal(50, 10, n_points)
y1 = x1 * 0.8 + np.random.normal(0, 8, n_points)

# Variables corrélées négativement
x2 = np.random.normal(50, 10, n_points)
y2 = -x2 * 0.6 + np.random.normal(0, 10, n_points)

# Variables non corrélées
x3 = np.random.normal(50, 10, n_points)
y3 = np.random.normal(50, 10, n_points)

# Création des scatter plots
fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 12))

# 1. Corrélation positive
ax1.scatter(x1, y1, alpha=0.6, color='blue', s=50, edgecolors='black')
ax1.set_title('Corrélation Positive Forte', fontsize=14)
ax1.set_xlabel('Variable X')
ax1.set_ylabel('Variable Y')
ax1.grid(True, alpha=0.3)

# Ligne de tendance
z1 = np.polyfit(x1, y1, 1)
p1 = np.poly1d(z1)
ax1.plot(x1, p1(x1), 'r-', linewidth=2, label='.3f')
ax1.legend()

# 2. Corrélation négative
ax2.scatter(x2, y2, alpha=0.6, color='red', s=50, edgecolors='black')
ax2.set_title('Corrélation Négative', fontsize=14)
ax2.set_xlabel('Variable X')
ax2.set_ylabel('Variable Y')
ax2.grid(True, alpha=0.3)

z2 = np.polyfit(x2, y2, 1)
p2 = np.poly1d(z2)
ax2.plot(x2, p2(x2), 'b-', linewidth=2, label='.3f')
ax2.legend()

# 3. Aucune corrélation
ax3.scatter(x3, y3, alpha=0.6, color='green', s=50, edgecolors='black')
ax3.set_title('Aucune Corrélation', fontsize=14)
ax3.set_xlabel('Variable X')
ax3.set_ylabel('Variable Y')
ax3.grid(True, alpha=0.3)

z3 = np.polyfit(x3, y3, 1)
p3 = np.poly1d(z3)
ax3.plot(x3, p3(x3), 'purple', linewidth=2, label='.3f')
ax3.legend()

# 4. Matrice de nuages de points
variables = [x1, y1, x2, y2]
var_names = ['X1', 'Y1', 'X2', 'Y2']

for i in range(4):
    for j in range(4):
        if i != j:
            ax4.scatter(variables[j], variables[i], alpha=0.4, s=20)
        else:
            # Histogramme diagonal
            ax4.hist(variables[i], bins=15, alpha=0.7, color='gray', edgecolor='black')

ax4.set_title('Matrice de Scatter Plots', fontsize=14)
ax4.grid(True, alpha=0.3)

plt.suptitle('Analyse des Corrélations avec Scatter Plots', fontsize=16)
plt.tight_layout()
plt.show()

# Calcul des corrélations
print("
Matrice de corrélation :")
correlation_matrix = np.corrcoef([x1, y1, x2, y2])
var_names_full = ['X1 (pos)', 'Y1 (pos)', 'X2 (neg)', 'Y2 (neg)']

for i, name_i in enumerate(var_names_full):
    for j, name_j in enumerate(var_names_full):
        corr = correlation_matrix[i, j]
        print("6")
```

### **Scatter Plots Avancés**

```python
print("=== SCATTER PLOTS AVANCÉS ===")

def advanced_scatter_analysis(x_data, y_data, x_label="Variable X", y_label="Variable Y",
                             title="Analyse de Corrélation"):
    """Analyse avancée d'un nuage de points"""

    # Calculs statistiques
    correlation = np.corrcoef(x_data, y_data)[0, 1]
    covariance = np.cov(x_data, y_data)[0, 1]

    # Régression linéaire
    slope, intercept = np.polyfit(x_data, y_data, 1)
    y_pred = slope * x_data + intercept

    # Résidus
    residuals = y_data - y_pred

    # Statistiques des résidus
    residual_std = np.std(residuals)
    r_squared = correlation**2

    # Création des visualisations
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))

    # 1. Scatter plot principal avec tendance
    ax1.scatter(x_data, y_data, alpha=0.6, color='blue', s=50, edgecolors='black')
    ax1.plot(x_data, y_pred, 'r-', linewidth=3, label='Régression linéaire')
    ax1.set_title(f'{title}\nCorrélation = {correlation:.3f}', fontsize=14)
    ax1.set_xlabel(x_label)
    ax1.set_ylabel(y_label)
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    # Équation de régression
    eq_text = '.3f'
    ax1.text(0.05, 0.95, eq_text, transform=ax1.transAxes,
             bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.8),
             fontsize=10, verticalalignment='top')

    # 2. Distribution des résidus
    ax2.hist(residuals, bins=20, alpha=0.7, color='green', edgecolor='black')
    ax2.axvline(x=0, color='red', linestyle='--', linewidth=2, label='Résidus nuls')
    ax2.set_title('Distribution des Résidus', fontsize=14)
    ax2.set_xlabel('Résidus')
    ax2.set_ylabel('Fréquence')
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    # Test de normalité des résidus
    from scipy import stats
    if len(residuals) > 3:
        shapiro_stat, shapiro_p = stats.shapiro(residuals)
        normality_text = '.4f'
        ax2.text(0.05, 0.95, normality_text, transform=ax2.transAxes,
                bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.8),
                fontsize=9, verticalalignment='top')

    # 3. QQ-plot des résidus
    if len(residuals) > 10:
        theoretical_quantiles = stats.norm.ppf(np.linspace(0.01, 0.99, len(residuals)))
        sample_quantiles = np.sort(residuals)

        ax3.scatter(theoretical_quantiles, sample_quantiles, alpha=0.6, color='purple')
        ax3.plot(theoretical_quantiles, theoretical_quantiles, 'k--', alpha=0.5, label='Ligne idéale')
        ax3.set_title('Q-Q Plot des Résidus', fontsize=14)
        ax3.set_xlabel('Quantiles théoriques (normale)')
        ax3.set_ylabel('Quantiles des résidus')
        ax3.legend()
        ax3.grid(True, alpha=0.3)

        # Test de normalité graphique
        slope_qq, intercept_qq, r_qq = stats.linregress(theoretical_quantiles, sample_quantiles)[:3]
        ax3.plot(theoretical_quantiles, intercept_qq + slope_qq * theoretical_quantiles,
                'r-', linewidth=2, label='.3f')
        ax3.legend()

    # 4. Analyse des outliers
    # Distance de Cook pour identifier les points influents
    n = len(x_data)
    mse = np.sum(residuals**2) / (n - 2)
    leverage = 1/n + (x_data - np.mean(x_data))**2 / np.sum((x_data - np.mean(x_data))**2)
    cook_distance = (residuals**2 / (2 * mse)) * (leverage / (1 - leverage)**2)

    # Seuil de Cook (règle empirique)
    cook_threshold = 4 / n

    ax4.scatter(range(len(cook_distance)), cook_distance, alpha=0.6, color='orange', s=50)
    ax4.axhline(y=cook_threshold, color='red', linestyle='--', linewidth=2,
                label='.4f')
    ax4.set_title('Distance de Cook (Points Influents)', fontsize=14)
    ax4.set_xlabel('Indice du point')
    ax4.set_ylabel('Distance de Cook')
    ax4.legend()
    ax4.grid(True, alpha=0.3)

    # Identifier les outliers
    outlier_indices = np.where(cook_distance > cook_threshold)[0]
    if len(outlier_indices) > 0:
        ax4.scatter(outlier_indices, cook_distance[outlier_indices],
                   color='red', s=100, marker='X', label='Outliers')
        ax4.legend()

    plt.suptitle(f'{title} - Analyse Statistique Avancée', fontsize=16)
    plt.tight_layout()
    plt.show()

    # Rapport détaillé
    print(f"\nRapport d'analyse : {title}")
    print("=" * 60)
    print("
Statistiques descriptives :")
    print(".3f")
    print(".3f")
    print(".6f")
    print(".6f")
    print(".6f")

    print("
Analyse de régression :")
    print(".6f")
    print(".6f")
    print(".6f")

    print("
Qualité du modèle :")
    print(".3f")
    print(".3f")

    if len(outlier_indices) > 0:
        print("
Points influents détectés :")
        for idx in outlier_indices:
            print("6")
    else:
        print("
Aucun point influent détecté")

    # Interprétation de la corrélation
    if abs(correlation) < 0.3:
        corr_strength = "très faible"
    elif abs(correlation) < 0.5:
        corr_strength = "faible"
    elif abs(correlation) < 0.7:
        corr_strength = "modérée"
    elif abs(correlation) < 0.9:
        corr_strength = "forte"
    else:
        corr_strength = "très forte"

    corr_direction = "positive" if correlation > 0 else "négative"
    print(f"\nInterprétation : Corrélation {corr_strength} et {corr_direction}")

# Exemple d'analyse
print("Analyse de données démographiques simulées :")
np.random.seed(42)
age = np.random.normal(35, 10, 150)
salaire = age * 800 + np.random.normal(0, 5000, 150)  # Corrélation positive

advanced_scatter_analysis(age, salaire, "Âge (années)", "Salaire (€)",
                         "Corrélation Âge-Salaire")
```

## 📈 Matrices de Corrélation Visuelles

### **Heatmaps de Corrélation**

```python
print("=== MATRICES DE CORRÉLATION ===")

def correlation_heatmap(data_dict, title="Matrice de Corrélation"):
    """Création d'une heatmap de corrélation interactive"""

    # Extraction des données et noms
    var_names = list(data_dict.keys())
    data_matrix = np.column_stack([data_dict[name] for name in var_names])

    # Calcul de la matrice de corrélation
    corr_matrix = np.corrcoef(data_matrix.T)

    # Création de la heatmap
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))

    # 1. Heatmap principale
    im = ax1.imshow(corr_matrix, cmap='RdYlBu_r', vmin=-1, vmax=1, aspect='equal')

    # Ajouter les valeurs numériques
    for i in range(len(var_names)):
        for j in range(len(var_names)):
            text = ax1.text(j, i, '.2f',
                          ha='center', va='center', color='black', fontweight='bold')

    ax1.set_title(f'{title}', fontsize=14)
    ax1.set_xticks(range(len(var_names)))
    ax1.set_yticks(range(len(var_names)))
    ax1.set_xticklabels(var_names, rotation=45, ha='right')
    ax1.set_yticklabels(var_names)

    # Colorbar
    cbar = plt.colorbar(im, ax=ax1, shrink=0.8)
    cbar.set_label('Coefficient de corrélation', rotation=270, labelpad=20)

    # 2. Scatter plot matrix (échantillon)
    n_vars = len(var_names)
    for i in range(n_vars):
        for j in range(n_vars):
            if i != j:
                ax2.scatter(data_matrix[:, j], data_matrix[:, i], alpha=0.4, s=10)
            else:
                ax2.text(0.5, 0.5, var_names[i], ha='center', va='center',
                        transform=ax2.transAxes, fontsize=8, fontweight='bold')

    ax2.set_title('Matrice de Scatter Plots', fontsize=14)
    ax2.set_xticks([])
    ax2.set_yticks([])

    # 3. Distribution des corrélations
    correlations_flat = corr_matrix[np.triu_indices_from(corr_matrix, k=1)]
    ax3.hist(correlations_flat, bins=20, alpha=0.7, color='purple', edgecolor='black')
    ax3.axvline(x=np.mean(correlations_flat), color='red', linestyle='--', linewidth=2,
                label='.3f')
    ax3.set_title('Distribution des Corrélations', fontsize=14)
    ax3.set_xlabel('Coefficient de corrélation')
    ax3.set_ylabel('Fréquence')
    ax3.legend()
    ax3.grid(True, alpha=0.3)

    # 4. Analyse par paires significatives
    significant_pairs = []
    for i in range(len(var_names)):
        for j in range(i+1, len(var_names)):
            corr = corr_matrix[i, j]
            if abs(corr) > 0.5:  # Seuil arbitraire
                significant_pairs.append((var_names[i], var_names[j], corr))

    if significant_pairs:
        pair_names = [f"{p[0]}\nvs\n{p[1]}" for p in significant_pairs]
        pair_corrs = [p[2] for p in significant_pairs]

        colors = ['red' if c < 0 else 'blue' for c in pair_corrs]
        bars = ax4.bar(pair_names, pair_corrs, color=colors, alpha=0.7, edgecolor='black')

        ax4.set_title('Corrélations Significatives (|r| > 0.5)', fontsize=14)
        ax4.set_ylabel('Coefficient de corrélation')
        ax4.axhline(y=0, color='black', linestyle='-', alpha=0.3)
        ax4.grid(True, alpha=0.3)

        # Rotation des labels
        ax4.tick_params(axis='x', rotation=45)

        # Ajouter les valeurs sur les barres
        for bar, corr in zip(bars, pair_corrs):
            height = bar.get_height()
            ax4.text(bar.get_x() + bar.get_width()/2,
                    height + 0.01 if height > 0 else height - 0.05,
                    '.2f', ha='center', va='bottom' if height > 0 else 'top')
    else:
        ax4.text(0.5, 0.5, 'Aucune corrélation\nsignificative détectée',
                ha='center', va='center', transform=ax4.transAxes,
                fontsize=12, style='italic')
        ax4.set_title('Corrélations Significatives', fontsize=14)

    plt.suptitle(f'{title} - Analyse Complète', fontsize=16)
    plt.tight_layout()
    plt.show()

    # Rapport textuel
    print(f"\nRapport de corrélation : {title}")
    print("=" * 60)
    print("
Matrice de corrélation :")
    print(" " * 12, end="")
    for name in var_names:
        print("8")
    print()

    for i, name_i in enumerate(var_names):
        print("8")
        for j, name_j in enumerate(var_names):
            corr = corr_matrix[i, j]
            print("8")
        print()

    # Analyse des corrélations fortes
    print("
Analyse des corrélations :")
    strong_positive = []
    strong_negative = []

    for i in range(len(var_names)):
        for j in range(i+1, len(var_names)):
            corr = corr_matrix[i, j]
            if corr > 0.7:
                strong_positive.append((var_names[i], var_names[j], corr))
            elif corr < -0.7:
                strong_negative.append((var_names[i], var_names[j], corr))

    if strong_positive:
        print("Forte corrélation positive (|r| > 0.7) :")
        for var1, var2, corr in strong_positive:
            print("6")

    if strong_negative:
        print("Forte corrélation négative (|r| < -0.7) :")
        for var1, var2, corr in strong_negative:
            print("6")

    if not strong_positive and not strong_negative:
        print("Aucune corrélation forte détectée (|r| < 0.7)")

# Exemple avec données économiques
print("Analyse de données économiques :")
economic_data = {
    'PIB': np.random.normal(100, 15, 200),
    'Inflation': np.random.normal(2, 0.5, 200),
    'Chômage': np.random.normal(8, 2, 200),
    'Taux_directeur': np.random.normal(3, 0.8, 200),
    'Cours_action': np.random.normal(150, 30, 200)
}

# Ajouter des corrélations artificielles
economic_data['Inflation'] += 0.3 * economic_data['Taux_directeur']
economic_data['Chômage'] -= 0.4 * economic_data['PIB'] / 100
economic_data['Cours_action'] += 0.5 * economic_data['PIB']

correlation_heatmap(economic_data, "Analyse Économique - Corrélations")
```

---

## 🎯 GUIDE DE CHOIX : Quel Graphique pour Quelle Analyse ?

### **Choisissez un histogramme quand :**
- Vous voulez voir la distribution d'une variable
- Vous voulez détecter des outliers
- Vous voulez comparer des distributions
- Vous voulez tester la normalité des données

### **Choisissez un box plot quand :**
- Vous voulez comparer des groupes
- Vous voulez voir les statistiques résumées (médiane, quartiles)
- Vous voulez détecter des outliers
- Vous voulez analyser la dispersion des données

### **Choisissez un scatter plot quand :**
- Vous voulez voir la relation entre deux variables
- Vous voulez détecter des patterns ou clusters
- Vous voulez calculer des corrélations
- Vous voulez identifier des outliers bivariés

### **Choisissez une heatmap quand :**
- Vous avez beaucoup de variables (>3)
- Vous voulez voir toutes les corrélations d'un coup
- Vous voulez identifier des patterns complexes
- Vous voulez communiquer des résultats à un public large

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : Mauvaise interprétation des corrélations**

```python
print("=== PIÈGE : CORRÉLATION ≠ CAUSALITÉ ===")

# Exemple classique : corrélation sans causalité
np.random.seed(42)
n = 100
x = np.random.normal(50, 10, n)
y = np.random.normal(50, 10, n)
z = x + y + np.random.normal(0, 5, n)

print("Variables indépendantes X et Y :")
print(".3f")
print("X et Z (X influence Z) :", np.corrcoef(x, z)[0, 1])
print("Y et Z (Y influence Z) :", np.corrcoef(y, z)[0, 1])

# Visualisation
plt.figure(figsize=(12, 4))

plt.subplot(1, 3, 1)
plt.scatter(x, y, alpha=0.6, color='blue')
plt.title('X vs Y\n(indépendantes)')
plt.xlabel('X')
plt.ylabel('Y')
plt.grid(True, alpha=0.3)

plt.subplot(1, 3, 2)
plt.scatter(x, z, alpha=0.6, color='red')
plt.title('X vs Z\n(corrélées)')
plt.xlabel('X')
plt.ylabel('Z')
plt.grid(True, alpha=0.3)

plt.subplot(1, 3, 3)
plt.scatter(y, z, alpha=0.6, color='green')
plt.title('Y vs Z\n(corrélées)')
plt.xlabel('Y')
plt.ylabel('Z')
plt.grid(True, alpha=0.3)

plt.suptitle('Corrélation ≠ Causalité', fontsize=14)
plt.tight_layout()
plt.show()

print("\nATTENTION : Une forte corrélation n'implique pas de causalité !")
```

### **Erreur #2 : Outliers masquant les tendances**

```python
print("=== PIÈGE : OUTLIERS MASQUANT LES TENDANCES ===")

# Données avec outliers
np.random.seed(42)
base_data = np.random.normal(50, 5, 100)
outliers = np.array([200, 10, 150, 5])  # Outliers extrêmes
data_with_outliers = np.concatenate([base_data, outliers])

print("Analyse avec et sans outliers :")
print(".1f")
print(".1f")
print(".1f")

# Visualisation comparative
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

# Avec outliers
ax1.hist(data_with_outliers, bins=20, alpha=0.7, color='red', edgecolor='black')
ax1.axvline(np.mean(data_with_outliers), color='red', linestyle='--', linewidth=2,
            label='.1f')
ax1.set_title('Avec Outliers - Distribution Distordue', fontsize=14)
ax1.set_xlabel('Valeur')
ax1.set_ylabel('Fréquence')
ax1.legend()
ax1.grid(True, alpha=0.3)

# Sans outliers
ax2.hist(base_data, bins=20, alpha=0.7, color='blue', edgecolor='black')
ax2.axvline(np.mean(base_data), color='blue', linestyle='--', linewidth=2,
            label='.1f')
ax2.set_title('Sans Outliers - Distribution Réelle', fontsize=14)
ax2.set_xlabel('Valeur')
ax2.set_ylabel('Fréquence')
ax2.legend()
ax2.grid(True, alpha=0.3)

plt.suptitle('Impact des Outliers sur l\'Analyse Statistique', fontsize=16)
plt.tight_layout()
plt.show()

print("\nSOLUTION : Toujours vérifier et traiter les outliers !")
print("• Détection : box plots, histogrammes")
print("• Traitement : suppression, winsorisation, transformation")
print("• Validation : analyse avec/sans outliers")
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Analyse de Données Médicales**

```python
print("=== EXERCICE : ANALYSE DE DONNÉES MÉDICALES ===")

def medical_data_analysis():
    """Analyse statistique de données médicales simulées"""

    np.random.seed(42)

    # Simulation de données médicales
    n_patients = 500

    # Variables démographiques
    age = np.random.normal(45, 15, n_patients)
    age = np.clip(age, 18, 80)  # Limiter l'âge entre 18 et 80

    # Variables cliniques avec corrélations réalistes
    imc = 25 + 0.1 * age + np.random.normal(0, 3, n_patients)
    tension_systolique = 120 + 0.3 * age + 2 * (imc - 25) + np.random.normal(0, 10, n_patients)
    cholesterol_total = 200 + 0.2 * age + 1.5 * (imc - 25) + np.random.normal(0, 20, n_patients)
    glycemie = 90 + 0.15 * age + 0.8 * (imc - 25) + np.random.normal(0, 15, n_patients)

    # Variables catégorielles
    sexe = np.random.choice(['Homme', 'Femme'], n_patients, p=[0.48, 0.52])
    fumeur = np.random.choice([0, 1], n_patients, p=[0.7, 0.3])

    # Ajustements par sexe
    femme_mask = sexe == 'Femme'
    tension_systolique[femme_mask] -= 5  # Femmes ont généralement tension plus basse
    cholesterol_total[femme_mask] -= 10

    # Ajustements par tabagisme
    fumeur_mask = fumeur == 1
    tension_systolique[fumeur_mask] += 8
    cholesterol_total[fumeur_mask] += 15

    # Création du dataset
    medical_data = {
        'Âge': age,
        'IMC': imc,
        'Tension': tension_systolique,
        'Cholestérol': cholesterol_total,
        'Glycémie': glycemie
    }

    # Analyse statistique complète
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))

    # 1. Distributions des variables cliniques
    variables = list(medical_data.keys())
    colors = ['blue', 'green', 'red', 'orange', 'purple']

    for var, color in zip(variables, colors):
        ax1.hist(medical_data[var], bins=20, alpha=0.5, color=color,
                label=var, density=True)

    ax1.set_title('Distributions des Variables Cliniques', fontsize=14)
    ax1.set_xlabel('Valeur')
    ax1.set_ylabel('Densité')
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    # 2. Matrice de corrélation
    data_matrix = np.column_stack([medical_data[var] for var in variables])
    corr_matrix = np.corrcoef(data_matrix.T)

    im = ax2.imshow(corr_matrix, cmap='RdYlBu_r', vmin=-1, vmax=1)
    ax2.set_xticks(range(len(variables)))
    ax2.set_yticks(range(len(variables)))
    ax2.set_xticklabels(variables, rotation=45, ha='right')
    ax2.set_yticklabels(variables)
    ax2.set_title('Corrélations entre Variables', fontsize=14)

    # Ajouter les valeurs
    for i in range(len(variables)):
        for j in range(len(variables)):
            text = ax2.text(j, i, '.2f',
                          ha='center', va='center', color='black', fontweight='bold')

    cbar = plt.colorbar(im, ax=ax2, shrink=0.8)
    cbar.set_label('Corrélation', rotation=270, labelpad=20)

    # 3. Analyse par sexe
    sexe_data = {}
    for sex in ['Homme', 'Femme']:
        mask = sexe == sex
        sexe_data[sex] = {
            'Tension': tension_systolique[mask],
            'Cholestérol': cholesterol_total[mask],
            'IMC': imc[mask]
        }

    # Box plots comparatifs
    bp_data = []
    labels = []
    for sex in ['Homme', 'Femme']:
        for var in ['Tension', 'Cholestérol', 'IMC']:
            bp_data.append(sexe_data[sex][var])
            labels.append(f'{sex}\n{var}')

    bp = ax3.boxplot(bp_data, labels=labels, patch_artist=True)
    colors_bp = ['lightblue', 'lightcoral'] * 3

    for patch, color in zip(bp['boxes'], colors_bp):
        patch.set_facecolor(color)

    ax3.set_title('Comparaison par Sexe', fontsize=14)
    ax3.set_ylabel('Valeur')
    ax3.tick_params(axis='x', rotation=45)
    ax3.grid(True, alpha=0.3)

    # 4. Analyse des facteurs de risque
    # Définition des seuils de risque
    risk_factors = {
        'Hypertension': tension_systolique >= 140,
        'Hypercholestérolémie': cholesterol_total >= 240,
        'Surpoids': imc >= 25,
        'Diabète': glycemie >= 126,
        'Tabagisme': fumeur == 1
    }

    risk_names = list(risk_factors.keys())
    risk_counts = [np.sum(risk_factors[name]) for name in risk_names]
    risk_percentages = [count / n_patients * 100 for count in risk_counts]

    bars = ax4.bar(risk_names, risk_percentages, color='darkred', alpha=0.7, edgecolor='black')
    ax4.set_title('Prévalence des Facteurs de Risque', fontsize=14)
    ax4.set_ylabel('Pourcentage de patients (%)')
    ax4.tick_params(axis='x', rotation=45)
    ax4.grid(True, alpha=0.3)

    # Ajouter les valeurs
    for bar, percentage in zip(bars, risk_percentages):
        ax4.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                '.1f', ha='center', va='bottom')

    plt.suptitle('Analyse Statistique de Données Médicales', fontsize=16)
    plt.tight_layout()
    plt.show()

    # Rapport médical détaillé
    print("
RAPPORT MÉDICAL - ANALYSE STATISTIQUE")
    print("=" * 60)

    print("
POPULATION ÉTUDIÉE :")
    print(f"• Nombre total de patients : {n_patients}")
    print(f"• Répartition par sexe : {np.sum(sexe == 'Homme')} hommes, {np.sum(sexe == 'Femme')} femmes")
    print(".1f")

    print("
STATISTIQUES CLINIQUES :")
    for var in variables:
        data = medical_data[var]
        print(f"\n{var} :")
        print(".1f")
        print(".1f")
        print(".1f")

    print("
CORRÉLATIONS FORTES (|r| > 0.3) :")
    for i in range(len(variables)):
        for j in range(i+1, len(variables)):
            corr = corr_matrix[i, j]
            if abs(corr) > 0.3:
                strength = "forte" if abs(corr) > 0.6 else "modérée"
                direction = "positive" if corr > 0 else "négative"
                print("6")

    print("
DIFFÉRENCES PAR SEXE :")
    for var in ['Tension', 'Cholestérol', 'IMC']:
        homme_data = sexe_data['Homme'][var]
        femme_data = sexe_data['Femme'][var]

        diff_moyenne = np.mean(homme_data) - np.mean(femme_data)
        print("6")

    print("
FACTEURS DE RISQUE :")
    for factor, mask in risk_factors.items():
        count = np.sum(mask)
        percentage = count / n_patients * 100
        print("6")

medical_data_analysis()
```

---

## 🎉 CONCLUSION

**Les graphiques statistiques transforment les données brutes en insights visuels actionnables.** NumPy et Matplotlib offrent une combinaison puissante pour explorer, analyser et communiquer des résultats statistiques complexes.

**Règle d'or :**
- **Comprendre vos données** avant de choisir un graphique
- **Commencer simple** avec histogrammes et box plots
- **Explorer les relations** avec scatter plots et corrélations
- **Communiquer clairement** avec des visualisations adaptées

---

## 📋 POINTS CLÉS À RETENIR

### **Histogrammes :**
✅ **plt.hist()** : Distribution univariée
✅ **bins** : Nombre d'intervalles
✅ **density=True** : Normalisation
✅ **cumulative=True** : Distribution cumulée

### **Box Plots :**
✅ **plt.boxplot()** : Statistiques résumées
✅ **patch_artist=True** : Remplissage coloré
✅ **labels** : Noms des groupes
✅ **Détection d'outliers** automatique

### **Scatter Plots :**
✅ **plt.scatter()** : Relations bivariées
✅ **alpha** : Transparence des points
✅ **s** : Taille des marqueurs
✅ **c** : Couleur des points
✅ **edgecolors** : Bordures

### **Matrice de Corrélation :**
✅ **np.corrcoef()** : Calcul des corrélations
✅ **plt.imshow()** : Heatmap
✅ **RdYlBu_r** : Palette divergente
✅ **Annotations** des valeurs

### **Bonnes Pratiques :**
✅ **Vérifier les dimensions** des données
✅ **Normaliser** quand nécessaire
✅ **Ajouter des légendes** explicites
✅ **Utiliser des couleurs** appropriées
✅ **Annoter** les points importants

### **Analyse Statistique :**
✅ **Moyenne, médiane, écart-type** : Statistiques de base
✅ **Corrélation** : Relations entre variables
✅ **Outliers** : Points aberrants
✅ **Normalité** : Tests et visualisations
✅ **Distribution** : Forme des données

### **Interprétation :**
✅ **Corrélation ≠ causalité** : Attention aux pièges
✅ **Outliers** : Impact sur les analyses
✅ **Échelles** : Linéaire vs logarithmique
✅ **Context** : Interprétation métier
✅ **Robustesse** : Validation des résultats
