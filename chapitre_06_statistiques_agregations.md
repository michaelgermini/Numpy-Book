# Chapitre 6 : Statistiques et agrégations

## 6.1 Mesures de tendance centrale

### Moyenne arithmétique
```python
import numpy as np

# Tableau 1D
data = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

print("Données :", data)
print("Moyenne :", np.mean(data))
print("Moyenne (méthode alternative) :", data.mean())

# Tableau 2D
matrix = np.array([[1, 2, 3, 4],
                   [5, 6, 7, 8],
                   [9, 10, 11, 12]])

print("Matrice :")
print(matrix)
print("Moyenne globale :", np.mean(matrix))
print("Moyenne par ligne :", np.mean(matrix, axis=1))
print("Moyenne par colonne :", np.mean(matrix, axis=0))
```

### Médiane
```python
# Données symétriques
symmetric = np.array([1, 2, 3, 4, 5])
print("Données symétriques :", symmetric)
print("Médiane :", np.median(symmetric))

# Données avec outliers
with_outliers = np.array([1, 2, 3, 4, 100])
print("Données avec outlier :", with_outliers)
print("Moyenne :", np.mean(with_outliers))
print("Médiane :", np.median(with_outliers))

# Médiane sur tableaux 2D
print("Médiane par ligne :", np.median(matrix, axis=1))
print("Médiane par colonne :", np.median(matrix, axis=0))
```

### Mode (valeur la plus fréquente)
```python
from scipy import stats

# Mode simple
data = np.array([1, 2, 2, 3, 3, 3, 4, 4, 4, 4])
mode_result = stats.mode(data)
print("Données :", data)
print("Mode :", mode_result.mode)
print("Fréquence :", mode_result.count)

# Mode avec NumPy (approximation)
def numpy_mode(arr):
    values, counts = np.unique(arr, return_counts=True)
    max_count_index = np.argmax(counts)
    return values[max_count_index], counts[max_count_index]

mode_val, count = numpy_mode(data)
print("Mode (NumPy) :", mode_val, "apparaît", count, "fois")
```

### Autres mesures de tendance centrale
```python
data = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

# Moyenne géométrique (produit des valeurs élevé à 1/n)
from scipy.stats import gmean
print("Moyenne géométrique :", gmean(data))

# Moyenne harmonique (réciproque de la moyenne des réciproques)
from scipy.stats import hmean
print("Moyenne harmonique :", hmean(data))

# Moyenne tronquée (exclut les outliers)
from scipy.stats import trim_mean
print("Moyenne tronquée (10%) :", trim_mean(data, 0.1))
```

## 6.2 Mesures de dispersion

### Variance et écart-type
```python
data = np.array([1, 2, 3, 4, 5])

print("Données :", data)
print("Variance (population) :", np.var(data))
print("Variance (échantillon) :", np.var(data, ddof=1))
print("Écart-type (population) :", np.std(data))
print("Écart-type (échantillon) :", np.std(data, ddof=1))

# Sur tableaux 2D
matrix = np.array([[1, 2, 3],
                   [4, 5, 6],
                   [7, 8, 9]])

print("Variance par colonne :", np.var(matrix, axis=0))
print("Écart-type par ligne :", np.std(matrix, axis=1))
```

### Étendue et percentiles
```python
data = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

print("Données :", data)
print("Minimum :", np.min(data))
print("Maximum :", np.max(data))
print("Étendue :", np.max(data) - np.min(data))

# Percentiles
print("25ème percentile :", np.percentile(data, 25))
print("Médiane (50ème percentile) :", np.percentile(data, 50))
print("75ème percentile :", np.percentile(data, 75))

# Quartiles
Q1 = np.percentile(data, 25)
Q3 = np.percentile(data, 75)
IQR = Q3 - Q1
print("Premier quartile :", Q1)
print("Troisième quartile :", Q3)
print("Écart interquartile :", IQR)
```

### Écart absolu médian (MAD)
```python
from scipy.stats import median_abs_deviation

data = np.array([1, 2, 3, 4, 5, 10])  # Avec un outlier

print("Données :", data)
print("Écart-type :", np.std(data))
print("MAD :", median_abs_deviation(data))

# MAD manuel avec NumPy
mad_manual = np.median(np.abs(data - np.median(data)))
print("MAD (calcul manuel) :", mad_manual)
```

## 6.3 Application par axes

### Comprendre les axes
```python
# Tableau 3D pour illustration
arr_3d = np.array([[[1, 2, 3, 4],
                    [5, 6, 7, 8],
                    [9, 10, 11, 12]],
                   [[13, 14, 15, 16],
                    [17, 18, 19, 20],
                    [21, 22, 23, 24]]])

print("Forme du tableau 3D :", arr_3d.shape)
print("Tableau 3D :")
print(arr_3d)

# Axes : 0 = profondeur, 1 = lignes, 2 = colonnes
print("Somme totale :", np.sum(arr_3d))
print("Somme par profondeur (axis=0) :", np.sum(arr_3d, axis=0))
print("Somme par ligne (axis=1) :", np.sum(arr_3d, axis=1))
print("Somme par colonne (axis=2) :", np.sum(arr_3d, axis=2))
```

### Statistiques par axes sur données réelles
```python
# Simulation de données d'étudiants (lignes = étudiants, colonnes = notes)
np.random.seed(42)
student_grades = np.random.randint(0, 21, (10, 5))  # 10 étudiants, 5 matières

print("Notes des étudiants (lignes = étudiants, colonnes = matières) :")
print(student_grades)

# Statistiques par étudiant
print("Moyenne par étudiant :", np.mean(student_grades, axis=1))
print("Meilleure note par étudiant :", np.max(student_grades, axis=1))
print("Écart-type par étudiant :", np.std(student_grades, axis=1))

# Statistiques par matière
print("Moyenne par matière :", np.mean(student_grades, axis=0))
print("Note maximale par matière :", np.max(student_grades, axis=0))
print("Médiane par matière :", np.median(student_grades, axis=0))
```

### Fonctions d'agrégation avancées
```python
# Minimum et maximum avec indices
arr = np.array([3, 1, 4, 1, 5, 9, 2, 6])

print("Tableau :", arr)
print("Minimum :", np.min(arr), "à l'indice", np.argmin(arr))
print("Maximum :", np.max(arr), "à l'indice", np.argmax(arr))

# Somme cumulative
print("Somme cumulative :", np.cumsum(arr))
print("Produit cumulé :", np.cumprod(arr))

# Somme avec conditions
mask = arr > 3
print("Éléments > 3 :", arr[mask])
print("Somme des éléments > 3 :", np.sum(arr[mask]))
```

### Traitement d'images : statistiques locales
```python
# Simulation d'une petite image en niveaux de gris
image = np.random.randint(0, 256, (6, 8))
print("Image simulée :")
print(image)

# Statistiques sur des fenêtres glissantes (simplifié)
kernel_size = 3

# Fonction pour calculer les statistiques locales
def local_stats(img, kernel_size):
    from scipy.ndimage import generic_filter

    # Moyenne locale
    mean_local = generic_filter(img, np.mean, size=kernel_size)

    # Écart-type local
    std_local = generic_filter(img, np.std, size=kernel_size)

    return mean_local, std_local

# Note: nécessite scipy
# mean_local, std_local = local_stats(image, 3)
# print("Moyenne locale :")
# print(mean_local.astype(int))
```

## Exercices pratiques

### Exercice 6.1 : Mesures de tendance centrale
- Créez un tableau de données avec et sans outliers
- Comparez moyenne, médiane et mode
- Observez comment les outliers affectent chaque mesure
- Calculez moyenne géométrique et harmonique

### Exercice 6.2 : Mesures de dispersion
- Calculez variance, écart-type, étendue et IQR
- Comparez écart-type et MAD (résistance aux outliers)
- Calculez différents percentiles (10%, 25%, 75%, 90%)
- Visualisez la distribution avec un boxplot

### Exercice 6.3 : Statistiques par axes
- Créez une matrice de notes d'étudiants
- Calculez les moyennes par étudiant et par matière
- Trouvez les meilleures et pires performances
- Identifiez les matières les plus difficiles

### Exercice 6.4 : Analyse de données réelles
- Générez des données avec différentes distributions
- Calculez des statistiques descriptives complètes
- Identifiez les outliers avec le critère IQR
- Normalisez les données et comparez les statistiques

### Exercice 6.5 : Fonctions avancées
- Utilisez np.where() avec des statistiques
- Calculez des corrélations entre colonnes
- Implémentez une fonction de normalisation z-score
- Créez un résumé statistique automatique

---

## 🎯 RÉSUMÉ COMPLET : STATISTIQUES ET AGRÉGATIONS

### 📋 Qu'est-ce que les statistiques NumPy ?

**Les fonctions statistiques de NumPy** permettent d'analyser et de résumer des datasets numériques de manière efficace. Elles offrent des opérations d'agrégation vectorielles qui éliminent les boucles explicites et supportent le calcul par axes multidimensionnels.

**🎯 Objectif des statistiques NumPy :**
- Fournir des mesures descriptives complètes des données
- Supporter l'analyse multidimensionnelle (par axes)
- Offrir des calculs robustes et optimisés
- Faciliter l'exploration et la compréhension des données

---

## 📊 LES 3 CATÉGORIES DE STATISTIQUES

### **1️⃣ MESURES DE TENDANCE CENTRALE** : Où se concentrent les données ?

```python
data = np.array([1, 3, 5, 7, 9, 11, 13, 15, 17, 19])

# Moyenne arithmétique
print("Moyenne :", np.mean(data))  # 10.0

# Médiane (valeur centrale)
print("Médiane :", np.median(data))  # 10.0

# Mode (plus fréquent)
from scipy import stats
mode_result = stats.mode(data)
print("Mode :", mode_result.mode[0])
```

### **2️⃣ MESURES DE DISPERSION** : Quelle est la variabilité ?

```python
# Écart-type et variance
print("Écart-type :", np.std(data, ddof=1))  # Pour échantillon
print("Variance :", np.var(data, ddof=1))

# Percentiles
print("25ème percentile :", np.percentile(data, 25))
print("75ème percentile :", np.percentile(data, 75))

# Étendue interquartile
Q1, Q3 = np.percentile(data, [25, 75])
print("IQR :", Q3 - Q1)
```

### **3️⃣ AGRÉGATIONS PAR AXES** : Analyse multidimensionnelle

```python
# Données 2D : étudiants x matières
grades = np.array([[12, 15, 14, 16], [8, 10, 9, 11], [18, 17, 19, 20]])

# Statistiques globales
print("Moyenne globale :", np.mean(grades))

# Par étudiant (axis=1)
print("Moyenne par étudiant :", np.mean(grades, axis=1))

# Par matière (axis=0)
print("Moyenne par matière :", np.mean(grades, axis=0))
```

---

## 🛠️ FONCTIONS STATISTIQUES AVANCÉES

### **Statistiques cumulées :**
```python
arr = np.array([1, 2, 3, 4, 5])
print("Somme cumulée :", np.cumsum(arr))      # [1, 3, 6, 10, 15]
print("Produit cumulé :", np.cumprod(arr))    # [1, 2, 6, 24, 120]
```

### **Statistiques conditionnelles :**
```python
data = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
mask = data > 5
print("Moyenne des éléments > 5 :", np.mean(data[mask]))
```

---

## 📈 APPLICATIONS PRATIQUES

### **Analyse de performances :**
```python
student_grades = np.random.randint(0, 21, (20, 5))
print("Moyenne générale :", np.mean(student_grades))
print("Moyenne par étudiant :", np.mean(student_grades, axis=1))
print("Moyenne par matière :", np.mean(student_grades, axis=0))
```

### **Détection d'outliers :**
```python
def detect_outliers_iqr(data):
    Q1, Q3 = np.percentile(data, [25, 75])
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    return (data < lower_bound) | (data > upper_bound)

data_with_outliers = np.array([1, 2, 3, 4, 5, 100])
outliers = detect_outliers_iqr(data_with_outliers)
print("Outliers détectés :", data_with_outliers[outliers])
```

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : Confusion variance population/échantillon**
```python
# Population (divise par n)
variance_pop = np.var(data)

# Échantillon (divise par n-1)
variance_sample = np.var(data, ddof=1)
```

### **Erreur #2 : Oubli des axes**
```python
matrix = np.array([[1, 2, 3], [4, 5, 6]])

# Moyenne globale
global_mean = np.mean(matrix)

# Moyenne par colonne
column_mean = np.mean(matrix, axis=0)

# Moyenne par ligne
row_mean = np.mean(matrix, axis=1)
```

---

## 🎯 GUIDE DE CHOIX : QUELLE STATISTIQUE UTILISER ?

### **Pour la tendance centrale :**
- **Moyenne** : Données symétriques sans outliers
- **Médiane** : Données avec outliers
- **Mode** : Données catégorielles

### **Pour la dispersion :**
- **Écart-type** : Mesure absolue de variabilité
- **IQR** : Mesure robuste aux outliers
- **Étendue** : Aperçu rapide de la dispersion

### **Pour l'analyse multidimensionnelle :**
- **axis=0** : Statistiques par colonnes
- **axis=1** : Statistiques par lignes
- **axis=None** : Statistiques globales

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Analyse complète de dataset**
```python
# Génération de données d'étudiants
np.random.seed(42)
grades = np.random.normal(12, 3, (100, 5))
grades = np.clip(grades, 0, 20)

print("=== ANALYSE STATISTIQUE ===")
print("Moyenne générale :", np.mean(grades))
print("Écart-type général :", np.std(grades))
print("Moyenne par matière :", np.mean(grades, axis=0))
print("Moyenne par étudiant :", np.mean(grades, axis=1))
```

### **Exercice 2 : Détection d'anomalies**
```python
def detect_anomalies_zscore(data, threshold=3):
    mean = np.mean(data)
    std = np.std(data)
    z_scores = np.abs((data - mean) / std)
    return z_scores > threshold

data = np.array([1, 2, 3, 4, 5, 100])
anomalies = detect_anomalies_zscore(data)
print("Anomalies :", data[anomalies])
```

---

## 🎉 CONCLUSION : LA PUISSANCE DES STATISTIQUES NUMPY

**Les fonctions statistiques de NumPy transforment l'analyse de données** en fournissant des outils puissants et efficaces pour comprendre et résumer les datasets.

### **Transformation apportée par NumPy :**

| Aspect | Avant NumPy | Avec NumPy |
|--------|-------------|-------------|
| **Calcul de moyenne** | `sum(data)/len(data)` | `np.mean(data)` |
| **Analyse multidimensionnelle** | Boucles imbriquées | `axis=0/1` |
| **Filtrage conditionnel** | List comprehensions | `data[mask]` |
| **Robustesse** | Gestion manuelle | Fonctions intégrées |
| **Performance** | Secondes | Millisecondes |

**🚀 Points forts de NumPy pour les statistiques :**

- **Performance exceptionnelle** : Opérations vectorielles optimisées
- **Syntaxe intuitive** : Expressions mathématiques directes
- **Souplesse dimensionnelle** : Analyse par axes multidimensionnelle
- **Robustesse intégrée** : Gestion des cas particuliers
- **Écosystème complet** : Intégration avec Pandas, SciPy, etc.

**Règle d'or :** Toute analyse statistique en Python devrait commencer par explorer les données avec les fonctions statistiques de NumPy !

---

## 📋 POINTS CLÉS À RETENIR

### **Mesures de tendance centrale :**
✅ **np.mean()** : Moyenne arithmétique (sensible aux outliers)
✅ **np.median()** : Valeur centrale (robuste aux outliers)
✅ **scipy.stats.mode()** : Valeur la plus fréquente
✅ **scipy.stats.gmean()** : Moyenne géométrique
✅ **scipy.stats.hmean()** : Moyenne harmonique

### **Mesures de dispersion :**
✅ **np.std()** : Écart-type (avec ddof=1 pour échantillons)
✅ **np.var()** : Variance
✅ **np.percentile()** : Quantiles et percentiles
✅ **scipy.stats.median_abs_deviation()** : MAD (robuste)

### **Agrégations par axes :**
✅ **axis=0** : Statistiques par colonnes (variables)
✅ **axis=1** : Statistiques par lignes (observations)
✅ **axis=None** : Statistiques globales
✅ **np.argmin()/np.argmax()** : Indices des extrêmes

### **Fonctions avancées :**
✅ **np.cumsum()/np.cumprod()** : Opérations cumulées
✅ **np.where()** : Sélections conditionnelles
✅ **np.corrcoef()** : Coefficients de corrélation
✅ **np.cov()** : Matrices de covariance

### **Bonnes pratiques :**
✅ **Choisir la métrique adaptée** au type de données
✅ **Utiliser ddof=1** pour les échantillons
✅ **Comprendre les axes** pour l'analyse multidimensionnelle
✅ **Vérifier les types de données** pour éviter les overflows
✅ **Utiliser np.isclose()** pour les comparaisons flottantes

### **Performance :**
✅ **Opérations vectorielles** : 10-100x plus rapides que les boucles
✅ **Calculs par axes** : Analyse multidimensionnelle optimisée
✅ **Fonctions intégrées** : Implémentées en C pour vitesse maximale
✅ **Mémoire efficace** : Calculs in-place quand possible

---

## 📋 RÉSUMÉ DÉTAILLÉ : Chapitre 6 - Statistiques et Agrégations

### 🎯 **Vue d'ensemble du chapitre**

Le **Chapitre 6** constitue le **pivot analytique** de votre apprentissage de NumPy. Après avoir maîtrisé les opérations mathématiques de base, vous abordez maintenant l'**analyse statistique avancée** qui transforme vos données brutes en **informations exploitables**. Ce chapitre fait de vous un **analyste de données compétent** avec NumPy.

### 📚 **Contenu principal abordé**

#### **6.1 Mesures de tendance centrale**
- **Moyenne arithmétique** : `mean()` pour tendance générale
- **Médiane** : `median()` robuste aux valeurs extrêmes
- **Mode** : Valeur la plus fréquente dans les données
- **Moyenne pondérée** : Prise en compte de poids différents

#### **6.2 Mesures de dispersion**
- **Écart-type** : `std()` mesure de variabilité
- **Variance** : `var()` carrée de l'écart-type
- **Étendue** : `ptp()` différence min-max
- **Écart absolu médian** : Robustesse aux outliers

#### **6.3 Application par axes**
- **Analyse multidimensionnelle** : Paramètre `axis`
- **Réductions partielles** : Statistiques par lignes/colonnes
- **Agrégations conditionnelles** : Masques booléens
- **Performance optimisée** : Calculs vectorisés

### 🔧 **Concepts techniques maîtrisés**

#### **Statistiques descriptives de base**
```python
# Données de test
data = np.array([12, 15, 18, 22, 25, 28, 30, 35, 40, 45])

# Mesures de tendance centrale
mean_val = np.mean(data)        # Moyenne arithmétique
median_val = np.median(data)    # Médiane (valeur centrale)
std_val = np.std(data)          # Écart-type
var_val = np.var(data)          # Variance

# Mesures de dispersion
min_val = np.min(data)          # Minimum
max_val = np.max(data)          # Maximum
range_val = np.ptp(data)        # Étendue (max - min)
```

#### **Analyse par axes multidimensionnelle**
```python
# Matrice de données (lignes = observations, colonnes = variables)
matrix = np.array([[1, 2, 3],
                   [4, 5, 6],
                   [7, 8, 9]])

# Statistiques globales
total_mean = np.mean(matrix)    # Moyenne de tous les éléments

# Statistiques par lignes (axis=1)
row_means = np.mean(matrix, axis=1)    # [2.0, 5.0, 8.0]
row_stds = np.std(matrix, axis=1)      # Écarts-types par ligne

# Statistiques par colonnes (axis=0)
col_means = np.mean(matrix, axis=0)    # [4.0, 5.0, 6.0]
col_stds = np.std(matrix, axis=0)      # Écarts-types par colonne
```

#### **Indices et positions extrêmes**
```python
# Trouver les positions des valeurs extrêmes
data = np.array([12, 45, 23, 67, 34, 89, 56, 78, 90, 43])

# Indices des valeurs min/max
min_idx = np.argmin(data)       # Index de la valeur minimale
max_idx = np.argmax(data)       # Index de la valeur maximale

# Valeurs correspondantes
min_val = data[min_idx]         # Valeur minimale
max_val = data[max_idx]         # Valeur maximale

# Top k valeurs
top_3_indices = np.argsort(data)[-3:]  # Indices des 3 plus grandes valeurs
top_3_values = data[top_3_indices]     # Valeurs correspondantes
```

### 💡 **Points clés à retenir**

#### **Principes statistiques fondamentaux**
1. **Moyenne vs Médiane** : La médiane est robuste aux outliers
2. **Variance vs Écart-type** : L'écart-type garde les unités d'origine
3. **Paramètre `ddof`** : Correction de Bessel pour les échantillons
4. **Axes multidimensionnels** : `axis=0` (colonnes), `axis=1` (lignes)

#### **Applications stratégiques**
- **Analyse exploratoire** : Compréhension rapide des données
- **Détection d'anomalies** : Identification des valeurs aberrantes
- **Normalisation** : Préparation des données pour ML
- **Validation** : Vérification de la qualité des données

### 🎯 **Objectifs pédagogiques atteints**

#### **Maîtrise statistique**
- ✅ **Mesures descriptives** : Tendances centrales et dispersion
- ✅ **Analyse multidimensionnelle** : Travail avec des matrices de données
- ✅ **Robustesse** : Gestion des outliers et valeurs extrêmes
- ✅ **Performance** : Calculs optimisés sur grandes datasets

#### **Compréhension analytique**
- ✅ **Interprétation** : Signification des différentes métriques
- ✅ **Choix stratégiques** : Sélection des statistiques appropriées
- ✅ **Validation** : Vérification de la fiabilité des résultats

### 🚀 **Transition vers les chapitres suivants**

Ce chapitre constitue la **base analytique** pour explorer :

#### **Chapitre 7 : Manipulation de tableaux**
- **Reshape et transposition** : `reshape()`, `transpose()`, `.T`
- **Aplatissement** : `flatten()`, `ravel()` (vues vs copies)
- **Concaténation** : `vstack()`, `hstack()`, `dstack()`
- **Division** : `split()`, `vsplit()`, `hsplit()`

#### **Chapitre 8 : Algèbre linéaire**
- **Produit matriciel** : `@`, `np.dot()`, `np.matmul()`
- **Déterminant et inverse** : `np.linalg.det()`, `np.linalg.inv()`
- **Valeurs propres** : `np.linalg.eig()`, `np.linalg.eigvals()`
- **Décomposition** : SVD, QR, Cholesky

#### **Chapitre 9 : NumPy et fichiers**
- **Sauvegarde binaire** : `np.save()`, `np.savez()`
- **Chargement de données** : `np.load()`, `np.loadtxt()`
- **Lecture CSV** : `np.genfromtxt()` avec options avancées
- **Formats spécialisés** : Images, audio, données scientifiques

### 📊 **Évaluation des compétences**

#### **Niveau intermédiaire analytique** ✅
- Maîtrise des statistiques descriptives de base
- Compréhension de l'analyse par axes multidimensionnelle
- Application correcte des mesures de dispersion

#### **Niveau data scientist opérationnel** 🔄
- Choix stratégiques des métriques selon le contexte
- Gestion efficace des données manquantes et outliers
- Optimisation des calculs pour les gros volumes de données

### 🔍 **Erreurs communes à éviter**

#### **Pièges statistiques**
- ❌ **Moyenne vs médiane** : Utilisation de la moyenne sur données asymétriques
- ❌ **Variance biaisée** : Oubli de `ddof=1` pour les échantillons
- ❌ **Confusion d'axes** : Erreurs dans l'interprétation des dimensions
- ❌ **Types de données** : Overflow avec des entiers trop petits

#### **Bonnes pratiques à adopter**
- ✅ **Analyser la distribution** avant de choisir les statistiques
- ✅ **Vérifier les unités** et l'échelle des données
- ✅ **Utiliser des masques** pour exclure les valeurs aberrantes
- ✅ **Documenter l'approche** choisie pour chaque analyse

### 🎓 **Conseils pour la suite de l'apprentissage**

#### **Stratégie d'analyse de données**
1. **Exploration initiale** : Statistiques descriptives complètes
2. **Nettoyage des données** : Gestion des valeurs manquantes et outliers
3. **Transformation** : Normalisation et standardisation selon les besoins
4. **Validation croisée** : Vérification de la robustesse des analyses

#### **Outils d'analyse avancée**
- **Tests statistiques** : SciPy pour tests d'hypothèses
- **Visualisation** : Matplotlib/Seaborn pour graphiques statistiques
- **Machine Learning** : Scikit-learn pour modèles prédictifs
- **Big Data** : Dask pour données dépassant la mémoire

### ✨ **Conclusion du chapitre**

Le **Chapitre 6** vous a doté des **compétences analytiques essentielles** pour comprendre et interpréter vos données avec NumPy. Vous maîtrisez désormais :

- **L'ensemble des mesures statistiques** pour caractériser vos données
- **L'analyse multidimensionnelle** pour comprendre des datasets complexes
- **Les techniques de réduction** pour agréger l'information
- **La gestion des cas particuliers** (outliers, données manquantes)

**Vous êtes maintenant un analyste de données compétent** capable d'extraire des insights significatifs de n'importe quel dataset ! 🚀

---

**Navigation :** ← [Chapitre 5 : Fonctions mathématiques](chapitre_05_fonctions_mathematiques.md) | [Chapitre 7 : Manipulation de tableaux](chapitre_07_manipulation_tableaux.md) →
