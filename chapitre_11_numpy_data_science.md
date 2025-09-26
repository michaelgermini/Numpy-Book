# Chapitre 11 : NumPy et data science

## 🎯 **INTRODUCTION AU CHAPITRE 11**

### 🧠 **Qu'est-ce que le Data Science ?**

**Le Data Science est l'art d'extraire des connaissances et des insights précieux à partir de données brutes.** C'est comme être un **détective numérique** qui transforme des chiffres apparemment insignifiants en décisions stratégiques.

**NumPy est l'outil fondamental du data scientist moderne** car il fournit :
- ⚡ **Performance ultra-rapide** pour traiter des millions de données
- 🎨 **Outils mathématiques avancés** pour l'analyse statistique
- 🔧 **Primitives de base** pour la manipulation de données
- 🌉 **Pont vers d'autres bibliothèques** (Pandas, Scikit-learn, TensorFlow)

---

## 📊 **DÉFINITIONS FONDAMENTALES DU DATA SCIENCE**

### 🔍 **Data Science : Définition Complète**

```
DATA SCIENCE : SCIENCE DES DONNÉES
═══════════════════════════════════════════════════════════════

COMPOSANTES CLÉS :
──────────────────
• 📊 STATISTIQUES : Analyse et interprétation des données
• 🤖 MACHINE LEARNING : Apprentissage automatique
• 💾 BIG DATA : Traitement de gros volumes de données
• 🎨 VISUALISATION : Représentation graphique des résultats
• 🏗️ INGÉNIERIE : Architecture et optimisation des systèmes

PROCESSUS TYPICAL :
───────────────────
1. 📥 COLLECTE : Rassembler les données brutes
2. 🧹 NETTOYAGE : Préparer et nettoyer les données
3. 🔍 EXPLORATION : Analyser et comprendre les données
4. 📈 MODÉLISATION : Construire des modèles prédictifs
5. 🎯 DÉPLOIEMENT : Mettre en production les solutions
6. 📊 MONITORING : Surveiller et maintenir les performances

OUTILS ESSENTIELS :
───────────────────
• NumPy : Calculs numériques et manipulation de tableaux
• Pandas : Analyse et manipulation de données tabulaires
• Scikit-learn : Machine Learning et statistiques
• Matplotlib/Seaborn : Visualisation de données
• TensorFlow/PyTorch : Deep Learning avancé
```

### 🎯 **Prétraitement de Données : Définition**

```
PRÉTRAITEMENT DE DONNÉES : PRÉPARATION POUR L'ANALYSE
═══════════════════════════════════════════════════════════════

OBJECTIF :
──────────
Transformer des données brutes en données exploitables pour l'analyse

ÉTAPES PRINCIPALES :
───────────────────
1. 🔍 INSPECTION : Examiner la structure et la qualité des données
2. 🧹 NETTOYAGE : Corriger les erreurs et incohérences
3. 🔧 TRANSFORMATION : Adapter le format aux besoins d'analyse
4. ⚖️ NORMALISATION : Mettre à l'échelle comparable
5. 🎯 SÉLECTION : Choisir les variables pertinentes

TECHNIQUES COURANTES :
──────────────────────
• Suppression des valeurs manquantes (NaN)
• Correction des valeurs aberrantes (outliers)
• Encodage des variables catégorielles
• Normalisation/standardisation des variables numériques
• Sélection de features importantes
```

### 📏 **Normalisation vs Standardisation : Concepts Clés**

```
NORMALISATION vs STANDARDISATION : DIFFÉRENCES CRUCIALES
═══════════════════════════════════════════════════════════════

NORMALISATION (Min-Max Scaling) :
────────────────────────────────
• Formule : X_norm = (X - X_min) / (X_max - X_min)
• Résultat : [0, 1] ou [-1, 1]
• Usage : Quand les bornes sont connues et importantes
• Avantages : Préserve les relations relatives
• Inconvénients : Sensible aux outliers

STANDARDISATION (Z-Score) :
──────────────────────────
• Formule : X_std = (X - μ) / σ
• Résultat : μ = 0, σ = 1 (distribution normale centrée)
• Usage : Quand les données suivent une distribution normale
• Avantages : Moins sensible aux outliers
• Inconvénients : Perd les bornes originales

QUAND UTILISER CHAQUE TECHNIQUE :
─────────────────────────────────
• Normalisation : Images (pixels 0-255), pourcentages, réseaux de neurones
• Standardisation : Algorithmes de ML sensibles à l'échelle (SVM, KNN, PCA)
• Les deux : Exploration de données, visualisation
```

---

## 🎨 **RÉSUMÉS PÉDAGOGIQUES PAR SECTION**

### 📋 **Résumé Section 11.1 : Prétraitement de Données**

**🎯 OBJECTIF : Transformer des données brutes en données analysables**

**PROBLÈMES COURANTS À RÉSOUDRE :**
- ❌ **Valeurs manquantes (NaN)** : Interruptions dans les séries de données
- ❌ **Valeurs aberrantes (outliers)** : Points de données extrêmes qui biaisent l'analyse
- ❌ **Données bruitées** : Variations aléatoires qui masquent les tendances réelles
- ❌ **Échelles différentes** : Variables avec des unités incompatibles
- ❌ **Types de données mixtes** : Mélange de numérique et catégoriel

**STRATÉGIES DE SOLUTION AVEC NUMPY :**
- ✅ **Détection automatique** : `np.isnan()`, `np.isinf()`, masquage conditionnel
- ✅ **Suppression intelligente** : Lignes/colonnes avec seuils configurables
- ✅ **Imputation statistique** : Moyennes, médianes, modes par groupes
- ✅ **Transformation robuste** : Winsorisation, transformation logarithmique
- ✅ **Normalisation flexible** : Min-max, z-score, robust scaling

---

## 📊 **RÉSUMÉ EXÉCUTIF DU CHAPITRE 11**

**🎯 MISSION : Maîtriser l'écosystème NumPy pour le Data Science**

**COMPÉTENCES ACQUISES :**
- 🧹 **Nettoyage de données** : Gestion des NaN et outliers
- 📏 **Préparation de features** : Normalisation et standardisation
- 🔍 **Exploration de données** : Statistiques descriptives avancées
- 🎨 **Visualisation NumPy** : Graphiques intégrés avec Matplotlib
- 🤖 **Préparation ML** : Formats optimaux pour les algorithmes

**VALEUR AJOUTÉE DE NUMPY EN DATA SCIENCE :**
- ⚡ **Performance** : 10-100x plus rapide que Python pur
- 💾 **Mémoire efficace** : Utilisation optimale des ressources
- 🔧 **Interopérabilité** : Pont naturel vers Pandas et Scikit-learn
- 🎯 **Précision** : Calculs numériques stables et fiables
- 📈 **Évolutivité** : Traitement de datasets massifs

**PARCOURS D'APPRENTISSAGE RECOMMANDÉ :**
1. 🔰 **Débutant** : Comprendre les bases du nettoyage de données
2. 🔧 **Intermédiaire** : Maîtriser la normalisation et les transformations
3. 🎯 **Avancé** : Intégrer NumPy dans des pipelines de ML complets
4. 🚀 **Expert** : Optimiser les performances pour le big data

---

## 11.1 Prétraitement de données

### Nettoyage des données manquantes
```python
import numpy as np

# Simulation de données avec valeurs manquantes
np.random.seed(42)
data = np.random.rand(100, 5)
# Introduire des NaN
data[np.random.rand(*data.shape) < 0.1] = np.nan

print("Données avec NaN shape :", data.shape)
print("Nombre de NaN par colonne :", np.sum(np.isnan(data), axis=0))

# Méthodes de traitement des NaN
# 1. Suppression des lignes avec NaN
data_clean_rows = data[~np.any(np.isnan(data), axis=1)]
print("Après suppression lignes :", data_clean_rows.shape)

# 2. Remplacement par la moyenne
col_means = np.nanmean(data, axis=0)
data_filled_mean = np.where(np.isnan(data), col_means, data)
print("Après remplissage moyenne - NaN restants :", np.sum(np.isnan(data_filled_mean)))

# 3. Remplacement par médiane (plus robuste)
col_medians = np.nanmedian(data, axis=0)
data_filled_median = np.where(np.isnan(data), col_medians, data)
print("Après remplissage médiane - NaN restants :", np.sum(np.isnan(data_filled_median)))
```

### Détection et traitement des outliers
```python
# Génération de données avec outliers
np.random.seed(42)
normal_data = np.random.normal(50, 10, 1000)
outliers = np.random.choice([1, 150], size=50)  # Outliers extrêmes
all_data = np.concatenate([normal_data, outliers])

print("Données shape :", all_data.shape)
print("Moyenne avec outliers :", np.mean(all_data))
print("Médiane avec outliers :", np.median(all_data))

# Détection d'outliers avec IQR
Q1 = np.percentile(all_data, 25)
Q3 = np.percentile(all_data, 75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

outlier_mask = (all_data < lower_bound) | (all_data > upper_bound)
print("Nombre d'outliers détectés :", np.sum(outlier_mask))

# Suppression des outliers
data_no_outliers = all_data[~outlier_mask]
print("Après suppression outliers :", data_no_outliers.shape)
print("Nouvelle moyenne :", np.mean(data_no_outliers))
```

### Encodage des variables catégorielles
```python
# Données catégorielles
categories = np.array(['rouge', 'bleu', 'vert', 'rouge', 'vert', 'bleu'])
unique_cats = np.unique(categories)

print("Catégories originales :", categories[:10])
print("Catégories uniques :", unique_cats)

# Encodage one-hot manuel
one_hot = np.zeros((len(categories), len(unique_cats)))
for i, cat in enumerate(categories):
    one_hot[i, np.where(unique_cats == cat)[0][0]] = 1

print("One-hot encoding :")
print(one_hot[:6])

# Encodage ordinal
ordinal_mapping = {'rouge': 0, 'vert': 1, 'bleu': 2}
ordinal_encoded = np.array([ordinal_mapping[cat] for cat in categories])
print("Encodage ordinal :", ordinal_encoded[:10])
```

## 11.2 Normalisation et standardisation

### Standardisation (Z-score)
```python
# Données à standardiser
np.random.seed(42)
data = np.random.normal(100, 15, (1000, 3))

print("Données originales - moyennes :", np.mean(data, axis=0))
print("Données originales - écarts-types :", np.std(data, axis=0))

# Standardisation : (x - mean) / std
data_standardized = (data - np.mean(data, axis=0)) / np.std(data, axis=0)

print("Données standardisées - moyennes :", np.mean(data_standardized, axis=0))
print("Données standardisées - écarts-types :", np.std(data_standardized, axis=0))

# Vérification visuelle
import matplotlib.pyplot as plt
plt.figure(figsize=(12, 4))

plt.subplot(1, 2, 1)
plt.hist(data[:, 0], bins=30, alpha=0.7, label='Original')
plt.title('Distribution originale')
plt.legend()

plt.subplot(1, 2, 2)
plt.hist(data_standardized[:, 0], bins=30, alpha=0.7, label='Standardisé')
plt.title('Distribution standardisée')
plt.legend()

plt.show()
```

### Normalisation Min-Max
```python
# Normalisation entre 0 et 1
data_min = np.min(data, axis=0)
data_max = np.max(data, axis=0)

data_normalized = (data - data_min) / (data_max - data_min)

print("Données normalisées - min :", np.min(data_normalized, axis=0))
print("Données normalisées - max :", np.max(data_normalized, axis=0))

# Normalisation entre -1 et 1
data_normalized_sym = 2 * (data - data_min) / (data_max - data_min) - 1
print("Normalisation symétrique - min :", np.min(data_normalized_sym, axis=0))
print("Normalisation symétrique - max :", np.max(data_normalized_sym, axis=0))
```

### Robust scaling (résistant aux outliers)
```python
# Utilise médiane et IQR au lieu de moyenne et écart-type
data_median = np.median(data, axis=0)
data_iqr = np.subtract(*np.percentile(data, [75, 25], axis=0))

data_robust = (data - data_median) / data_iqr

print("Robust scaling - médiane :", np.median(data_robust, axis=0))
print("Robust scaling - IQR :", np.subtract(*np.percentile(data_robust, [75, 25], axis=0)))
```

### Comparaison des méthodes de scaling
```python
# Données avec outliers
np.random.seed(42)
clean_data = np.random.normal(50, 10, 1000)
outlier_data = np.concatenate([clean_data, [200, -50, 150]])

scaling_methods = {
    'Standard': lambda x: (x - np.mean(x)) / np.std(x),
    'Min-Max': lambda x: (x - np.min(x)) / (np.max(x) - np.min(x)),
    'Robust': lambda x: (x - np.median(x)) / (np.subtract(*np.percentile(x, [75, 25])))
}

plt.figure(figsize=(15, 5))

for i, (name, method) in enumerate(scaling_methods.items(), 1):
    scaled = method(outlier_data)

    plt.subplot(1, 3, i)
    plt.hist(scaled, bins=30, alpha=0.7)
    plt.title(f'{name} Scaling')
    plt.xlabel('Valeur transformée')
    plt.ylabel('Fréquence')

plt.tight_layout()
plt.show()

print("Impact des outliers sur les méthodes de scaling :")
for name, method in scaling_methods.items():
    scaled = method(outlier_data)
    print(f"{name}: moyenne = {np.mean(scaled):.3f}, std = {np.std(scaled):.3f}")
```

## 11.3 Exemple pratique

### Pipeline complet de prétraitement
```python
def preprocess_dataset(X, y=None, handle_outliers=True, scaling_method='standard'):
    """
    Pipeline complet de prétraitement des données

    Parameters:
    X : array-like, features
    y : array-like, target (optionnel)
    handle_outliers : bool, traiter les outliers
    scaling_method : str, méthode de scaling ('standard', 'minmax', 'robust')
    """
    X = np.array(X)
    print(f"Dataset original shape: {X.shape}")

    # 1. Gestion des valeurs manquantes
    if np.any(np.isnan(X)):
        print("Traitement des valeurs manquantes...")
        # Remplacement par médiane (robuste)
        col_medians = np.nanmedian(X, axis=0)
        X = np.where(np.isnan(X), col_medians, X)

    # 2. Détection et traitement des outliers
    if handle_outliers:
        print("Détection des outliers...")
        Q1 = np.percentile(X, 25, axis=0)
        Q3 = np.percentile(X, 75, axis=0)
        IQR = Q3 - Q1

        lower_bounds = Q1 - 1.5 * IQR
        upper_bounds = Q3 + 1.5 * IQR

        # Masque des valeurs normales
        normal_mask = np.all((X >= lower_bounds) & (X <= upper_bounds), axis=1)
        X_clean = X[normal_mask]

        if y is not None:
            y_clean = y[normal_mask]
        else:
            y_clean = None

        print(f"Outliers supprimés: {X.shape[0] - X_clean.shape[0]}")
        X = X_clean
        y = y_clean

    # 3. Scaling
    print(f"Application du scaling: {scaling_method}")
    if scaling_method == 'standard':
        X_scaled = (X - np.mean(X, axis=0)) / np.std(X, axis=0)
    elif scaling_method == 'minmax':
        X_scaled = (X - np.min(X, axis=0)) / (np.max(X, axis=0) - np.min(X, axis=0))
    elif scaling_method == 'robust':
        median = np.median(X, axis=0)
        iqr = np.subtract(*np.percentile(X, [75, 25], axis=0))
        X_scaled = (X - median) / iqr
    else:
        raise ValueError("Méthode de scaling non reconnue")

    return X_scaled, y

# Test du pipeline
np.random.seed(42)
X_test = np.random.normal(50, 10, (500, 3))
# Ajout d'outliers et NaN
X_test[np.random.rand(*X_test.shape) < 0.05] = np.nan
X_test = np.concatenate([X_test, [[200, -10, 300], [0, 150, -50]]])

y_test = np.random.rand(502)  # Note: 500 + 2 outliers

print("=== Test du pipeline de prétraitement ===")
X_processed, y_processed = preprocess_dataset(X_test, y_test,
                                             handle_outliers=True,
                                             scaling_method='robust')

print(f"Shape après prétraitement: {X_processed.shape}")
print(f"Moyennes après scaling: {np.mean(X_processed, axis=0)}")
print(f"Écarts-types après scaling: {np.std(X_processed, axis=0)}")
```

## Exercices pratiques

### Exercice 11.1 : Nettoyage de données
- Créez un dataset avec des valeurs manquantes
- Testez différentes stratégies de remplissage
- Comparez l'impact sur les statistiques descriptives

### Exercice 11.2 : Détection d'outliers
- Implémentez la méthode IQR pour détecter les outliers
- Comparez avec la méthode des z-scores
- Testez sur des distributions différentes

### Exercice 11.3 : Normalisation
- Comparez standardisation et normalisation min-max
- Testez le robust scaling sur des données avec outliers
- Visualisez l'impact des différentes méthodes

### Exercice 11.4 : Pipeline de prétraitement
- Créez une fonction complète de prétraitement
- Gérez variables numériques et catégorielles
- Implémentez la validation croisée des paramètres

### Exercice 11.5 : Analyse comparative
- Comparez les performances de modèles avant/après prétraitement
- Mesurez l'impact du scaling sur la convergence
- Analysez l'importance des différentes étapes

## Points clés à retenir

✅ Le prétraitement est crucial pour les algorithmes de ML
✅ La médiane est plus robuste que la moyenne pour les outliers
✅ La standardisation centre-réduit les données
✅ Le robust scaling utilise médiane et IQR
✅ Un pipeline de prétraitement doit être reproductible
✅ La visualisation aide à comprendre l'impact du prétraitement
