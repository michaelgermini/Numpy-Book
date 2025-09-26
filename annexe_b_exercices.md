# Annexe B : Exercices corrigés

## Exercices du Chapitre 1

### Exercice 1.1 : Premiers pas
```python
import numpy as np

# Création du tableau
arr = np.array([1, 2, 3, 4, 5])

print("Tableau complet :", arr)
print("Type :", type(arr))
print("Forme :", arr.shape)
print("Type de données :", arr.dtype)
```

### Exercice 1.2 : Comparaison performance
```python
import numpy as np
import time

size = 1000000

# Liste Python
python_list = list(range(size))
start = time.time()
result_list = [x * 2 for x in python_list]
time_list = time.time() - start

# Tableau NumPy
numpy_array = np.arange(size)
start = time.time()
result_numpy = numpy_array * 2
time_numpy = time.time() - start

print(f"Liste Python : {time_list:.4f}s")
print(f"NumPy : {time_numpy:.4f}s")
print(f"Accélération : {time_list/time_numpy:.1f}x")
```

## Exercices du Chapitre 2

### Exercice 2.1 : Création de tableaux
```python
import numpy as np

# Tableau de zéros 4x3
zeros_arr = np.zeros((4, 3))
print("Zéros 4x3 :")
print(zeros_arr)

# Tableau d'uns 2x5
ones_arr = np.ones((2, 5))
print("Uns 2x5 :")
print(ones_arr)

# Nombres de 0 à 20 par pas de 2
range_arr = np.arange(0, 21, 2)
print("0 à 20 par pas de 2 :", range_arr)

# 10 valeurs espacées linéairement entre 0 et 1
linspace_arr = np.linspace(0, 1, 10)
print("10 valeurs entre 0 et 1 :", linspace_arr)
```

### Exercice 2.2 : Types de données
```python
import numpy as np

# Création tableau entier
int_arr = np.array([1, 2, 3, 4, 5])
print("Original (entier) :", int_arr.dtype)

# Conversion en flottant
float_arr = int_arr.astype(np.float32)
print("Convertit en float32 :", float_arr.dtype)

# Conversion float vers entier (troncature)
float_values = np.array([1.7, 2.9, 3.1])
int_converted = float_values.astype(np.int32)
print("Float vers int (troncature) :", int_converted)
```

## Exercices du Chapitre 3

### Exercice 3.1 : Indexation de base
```python
import numpy as np

# Tableau 1D de 10 éléments
arr = np.arange(10)
print("Tableau :", arr)

print("Premier élément :", arr[0])
print("Dernier élément :", arr[-1])
print("5ème élément :", arr[4])

# Modification du 3ème élément
arr[2] = 999
print("Après modification du 3ème :", arr)
```

### Exercice 3.2 : Slicing
```python
import numpy as np

# Matrice 4x4
matrix = np.arange(16).reshape(4, 4)
print("Matrice 4x4 :")
print(matrix)

print("Première ligne :", matrix[0])
print("Dernière colonne :", matrix[:, -1])
print("Sous-matrice 2x2 centrale :")
print(matrix[1:3, 1:3])

# Inversion
print("Lignes inversées :")
print(matrix[::-1])
print("Colonnes inversées :")
print(matrix[:, ::-1])
```

### Exercice 3.3 : Indexation booléenne
```python
import numpy as np

# Tableau aléatoire
arr = np.random.rand(20)
print("Éléments > 0.5 :", arr[arr > 0.5])

# Remplacement des éléments < 0.3 par 0
arr_modified = arr.copy()
arr_modified[arr_modified < 0.3] = 0
print("Après remplacement < 0.3 par 0 :", arr_modified)

# Comptage
print("Nombre d'éléments > 0.7 :", np.sum(arr > 0.7))
print("Proportion d'éléments < 0.5 :", np.mean(arr < 0.5))
```

## Exercices du Chapitre 4

### Exercice 4.1 : Opérations arithmétiques
```python
import numpy as np

a = np.array([1, 2, 3, 4])
b = np.array([5, 6, 7, 8])

print("a =", a)
print("b =", b)
print("a + b =", a + b)
print("a - b =", a - b)
print("a * b =", a * b)
print("a / b =", a / b)
print("a ** 2 =", a ** 2)

# Opérations in-place
a_copy = a.copy()
a_copy += 5
print("a + 5 (in-place) =", a_copy)
```

### Exercice 4.2 : Produit matriciel
```python
import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("Matrice A :")
print(A)
print("Matrice B :")
print(B)

print("Produit élément par élément A * B :")
print(A * B)

print("Produit matriciel A @ B :")
print(A @ B)
```

### Exercice 4.3 : Broadcasting
```python
import numpy as np

# Broadcasting 1D + 2D
arr_1d = np.array([1, 2, 3])
arr_2d = np.array([[10], [20], [30]])

print("arr_1d shape :", arr_1d.shape)
print("arr_2d shape :", arr_2d.shape)
print("arr_1d + arr_2d :")
print(arr_1d + arr_2d)

# Avec np.newaxis
arr_1d_col = arr_1d[:, np.newaxis]
print("arr_1d avec nouvelle dimension :", arr_1d_col.shape)
```

## Exercices du Chapitre 5

### Exercice 5.1 : Fonctions trigonométriques
```python
import numpy as np

# Angles de 0 à 2π
angles = np.linspace(0, 2*np.pi, 8)
print("Angles :", angles)

print("Sinus :", np.sin(angles))
print("Cosinus :", np.cos(angles))
print("Tangente :", np.tan(angles))

# Vérification identité
sin_vals = np.sin(angles)
cos_vals = np.cos(angles)
identity = sin_vals**2 + cos_vals**2
print("sin²(x) + cos²(x) :", identity)
print("Proche de 1 :", np.allclose(identity, 1))
```

### Exercice 5.2 : Fonctions exponentielles
```python
import numpy as np

x = np.array([0.1, 0.5, 1.0, 2.0])

print("x =", x)
print("exp(x) =", np.exp(x))
print("exp2(x) =", np.exp2(x))
print("log(exp(x)) =", np.log(np.exp(x)))
print("Vérification log(exp(x)) = x :", np.allclose(np.log(np.exp(x)), x))
```

### Exercice 5.3 : Arrondis
```python
import numpy as np

values = np.array([1.234, 2.567, -3.891, 4.999])

print("Valeurs originales :", values)
print("floor :", np.floor(values))
print("ceil :", np.ceil(values))
print("round :", np.round(values))
print("trunc :", np.trunc(values))
print("Arrondi à 2 décimales :", np.round(values, 2))
```

## Exercices du Chapitre 6

### Exercice 6.1 : Mesures de tendance centrale
```python
import numpy as np

# Données normales et avec outliers
normal_data = np.random.normal(50, 10, 100)
outlier_data = np.concatenate([normal_data, [200, -10]])

print("Données normales - Moyenne :", np.mean(normal_data))
print("Données normales - Médiane :", np.median(normal_data))

print("Données avec outliers - Moyenne :", np.mean(outlier_data))
print("Données avec outliers - Médiane :", np.median(outlier_data))
print("Impact des outliers sur la moyenne vs médiane")
```

### Exercice 6.2 : Mesures de dispersion
```python
import numpy as np

data = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

print("Données :", data)
print("Variance :", np.var(data))
print("Écart-type :", np.std(data))
print("Étendue :", np.max(data) - np.min(data))
print("IQR :", np.subtract(*np.percentile(data, [75, 25])))
```

### Exercice 6.3 : Statistiques par axes
```python
import numpy as np

# Notes d'étudiants (lignes = étudiants, colonnes = matières)
grades = np.random.randint(0, 21, (10, 5))

print("Moyenne par étudiant :", np.mean(grades, axis=1))
print("Moyenne par matière :", np.mean(grades, axis=0))
print("Meilleure note par étudiant :", np.max(grades, axis=1))
print("Moyenne générale :", np.mean(grades))
```

## Exercices du Chapitre 7

### Exercice 7.1 : Reshape
```python
import numpy as np

# Tableau de 24 éléments
arr = np.arange(24)
print("Tableau original :", arr)

# Reshapes
print("Reshape 6x4 :")
print(arr.reshape(6, 4))

print("Reshape 2x3x4 :")
print(arr.reshape(2, 3, 4))

print("Reshape avec -1 :")
print(arr.reshape(3, -1))
```

### Exercice 7.2 : Concaténation
```python
import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("A :")
print(A)
print("B :")
print(B)

print("vstack :")
print(np.vstack([A, B]))

print("hstack :")
print(np.hstack([A, B]))

print("concatenate axis=0 :")
print(np.concatenate([A, B], axis=0))

print("concatenate axis=1 :")
print(np.concatenate([A, B], axis=1))
```

### Exercice 7.3 : Split
```python
import numpy as np

arr = np.arange(20)
print("Tableau original :", arr)

# Split en 4 parties égales
parts = np.split(arr, 4)
for i, part in enumerate(parts):
    print(f"Partie {i} :", part)

# Split avec indices
parts_custom = np.split(arr, [5, 12, 17])
for i, part in enumerate(parts_custom):
    print(f"Partie custom {i} :", part)
```

## Exercices du Chapitre 8

### Exercice 8.1 : Produit matriciel
```python
import numpy as np

# Matrices de différentes tailles
A = np.random.rand(50, 100)
B = np.random.rand(100, 200)

print("A shape :", A.shape)
print("B shape :", B.shape)

# Comparaison des méthodes
import time

# Méthode @
start = time.time()
C1 = A @ B
time_at = time.time() - start

# Méthode np.dot
start = time.time()
C2 = np.dot(A, B)
time_dot = time.time() - start

print(f"Temps @ : {time_at:.6f}s")
print(f"Temps np.dot : {time_dot:.6f}s")
print("Résultats identiques :", np.allclose(C1, C2))
```

### Exercice 8.2 : Déterminant et inverse
```python
import numpy as np

# Matrice 3x3
A = np.array([[4, 2, 1], [1, 3, 2], [2, 1, 3]])
print("Matrice A :")
print(A)

print("Déterminant :", np.linalg.det(A))

# Inverse si déterminant ≠ 0
if np.linalg.det(A) != 0:
    A_inv = np.linalg.inv(A)
    print("Inverse :")
    print(A_inv)

    # Vérification
    identity_check = A @ A_inv
    print("A @ A_inv ≈ I :", np.allclose(identity_check, np.eye(3)))
else:
    print("Matrice non inversible")
```

### Exercice 8.3 : Valeurs propres
```python
import numpy as np

A = np.array([[2, -1], [1, 2]])
print("Matrice A :")
print(A)

eigenvals, eigenvecs = np.linalg.eig(A)

print("Valeurs propres :", eigenvals)
print("Vecteurs propres :")
print(eigenvecs)

# Vérification
for i in range(len(eigenvals)):
    lam = eigenvals[i]
    v = eigenvecs[:, i]
    Av = A @ v
    lam_v = lam * v
    print(f"Vérification λ_{i} : {np.allclose(Av, lam_v)}")
```

## Exercices du Chapitre 9

### Exercice 9.1 : Sauvegarde et chargement
```python
import numpy as np
import os

# Création de données
data1 = np.random.rand(100, 50)
data2 = np.arange(1000)

# Sauvegarde
np.save('exercice_data1.npy', data1)
np.savez('exercice_multi.npz', arr1=data1, arr2=data2)
np.savez_compressed('exercice_compressed.npz', data=data1)

print("Fichiers créés :")
for filename in ['exercice_data1.npy', 'exercice_multi.npz', 'exercice_compressed.npz']:
    if os.path.exists(filename):
        print(f"{filename}: {os.path.getsize(filename)} bytes")

# Chargement
loaded1 = np.load('exercice_data1.npy')
loaded_multi = np.load('exercice_multi.npz')

print("Données chargées correctement :", np.array_equal(data1, loaded1))
print("Clés disponibles :", list(loaded_multi.keys()))
```

### Exercice 9.2 : Format texte
```python
import numpy as np

# Matrice à sauvegarder
matrix = np.random.rand(5, 3)

print("Matrice originale :")
print(matrix)

# Sauvegarde avec format
np.savetxt('exercice_matrix.txt', matrix,
           fmt='%.4f', delimiter='\t',
           header='Matrice 5x3 aléatoire')

print("Fichier texte créé")

# Chargement
loaded_matrix = np.loadtxt('exercice_matrix.txt')
print("Matrice chargée :")
print(loaded_matrix)
print("Identique à l'original :", np.allclose(matrix, loaded_matrix))
```

## Exercices du Chapitre 10

### Exercice 10.1 : Graphiques de base
```python
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

plt.figure(figsize=(10, 6))
plt.plot(x, y1, 'b-', linewidth=2, label='sin(x)')
plt.plot(x, y2, 'r--', linewidth=2, label='cos(x)')
plt.title('Fonctions trigonométriques')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid(True)
plt.savefig('exercice_plot.png', dpi=150, bbox_inches='tight')
plt.show()

print("Graphique sauvegardé dans exercice_plot.png")
```

### Exercice 10.2 : Nuages de points
```python
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)
x = np.random.randn(100)
y = 2 * x + np.random.randn(100) * 0.5

plt.figure(figsize=(8, 6))
plt.scatter(x, y, alpha=0.6, c='blue', s=50, edgecolors='black')
plt.title('Nuage de points avec corrélation')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True, alpha=0.3)

# Ligne de tendance
slope, intercept = np.polyfit(x, y, 1)
x_line = np.linspace(x.min(), x.max(), 100)
y_line = slope * x_line + intercept
plt.plot(x_line, y_line, 'r-', linewidth=2, label='.2f')

plt.legend()
plt.show()

print(f"Coefficient de corrélation : {np.corrcoef(x, y)[0,1]:.3f}")
```

## Exercices du Chapitre 11

### Exercice 11.1 : Nettoyage de données
```python
import numpy as np

# Données avec NaN
np.random.seed(42)
data = np.random.rand(100, 3)
data[np.random.rand(*data.shape) < 0.1] = np.nan

print("Pourcentage de NaN :", np.mean(np.isnan(data)) * 100)

# Stratégies de remplissage
# 1. Moyenne
data_mean = np.where(np.isnan(data), np.nanmean(data, axis=0), data)

# 2. Médiane
data_median = np.where(np.isnan(data), np.nanmedian(data, axis=0), data)

# 3. Suppression des lignes
mask = ~np.any(np.isnan(data), axis=1)
data_clean = data[mask]

print(f"Original: {data.shape[0]} lignes")
print(f"Après suppression: {data_clean.shape[0]} lignes")
print("NaN restants (moyenne):", np.sum(np.isnan(data_mean)))
print("NaN restants (médiane):", np.sum(np.isnan(data_median)))
```

### Exercice 11.2 : Détection d'outliers
```python
import numpy as np

# Données avec outliers
np.random.seed(42)
normal_data = np.random.normal(50, 10, 1000)
data_with_outliers = np.concatenate([normal_data, [200, -10, 150, -5]])

print("Données shape :", data_with_outliers.shape)

# Méthode IQR
Q1 = np.percentile(data_with_outliers, 25)
Q3 = np.percentile(data_with_outliers, 75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

outliers_iqr = (data_with_outliers < lower_bound) | (data_with_outliers > upper_bound)
print("Outliers détectés (IQR) :", np.sum(outliers_iqr))

# Méthode z-score
z_scores = (data_with_outliers - np.mean(data_with_outliers)) / np.std(data_with_outliers)
outliers_z = np.abs(z_scores) > 3
print("Outliers détectés (z-score > 3) :", np.sum(outliers_z))

# Comparaison
print("Concordance entre méthodes :", np.mean(outliers_iqr == outliers_z))
```

### Exercice 11.3 : Normalisation
```python
import numpy as np

# Données à normaliser
np.random.seed(42)
data = np.random.normal(100, 15, (1000, 3))

print("Données originales - moyennes :", np.mean(data, axis=0))
print("Données originales - écarts-types :", np.std(data, axis=0))

# Standardisation
data_standardized = (data - np.mean(data, axis=0)) / np.std(data, axis=0)
print("Standardisées - moyennes :", np.mean(data_standardized, axis=0))
print("Standardisées - écarts-types :", np.std(data_standardized, axis=0))

# Normalisation min-max
data_normalized = (data - np.min(data, axis=0)) / (np.max(data, axis=0) - np.min(data, axis=0))
print("Normalisées - min :", np.min(data_normalized, axis=0))
print("Normalisées - max :", np.max(data_normalized, axis=0))
```

## Exercices du Chapitre 12

### Exercice 12.1 : Régression linéaire
```python
import numpy as np

# Données
np.random.seed(42)
X = np.random.rand(100, 1) * 10
y = 2.5 * X.ravel() + 1.0 + np.random.normal(0, 1, 100)

# Implémentation manuelle
def linear_regression(X, y):
    X_b = np.c_[np.ones((X.shape[0], 1)), X]
    weights = np.linalg.inv(X_b.T.dot(X_b)).dot(X_b.T).dot(y)
    return weights

weights = linear_regression(X, y)
intercept, slope = weights

print(f"Intercept estimé: {intercept:.3f} (réel: 1.0)")
print(f"Pente estimée: {slope:.3f} (réel: 2.5)")

# Prédictions et R²
X_b = np.c_[np.ones((X.shape[0], 1)), X]
y_pred = X_b.dot(weights)

ss_res = np.sum((y - y_pred) ** 2)
ss_tot = np.sum((y - np.mean(y)) ** 2)
r2 = 1 - (ss_res / ss_tot)

print(f"Coefficient de détermination R²: {r2:.4f}")
```

### Exercice 12.2 : Descente de gradient
```python
import numpy as np

def gradient_descent(X, y, learning_rate=0.01, n_iterations=1000):
    X_b = np.c_[np.ones((X.shape[0], 1)), X]
    weights = np.random.randn(X_b.shape[1])

    for iteration in range(n_iterations):
        gradients = (2/len(X_b)) * X_b.T.dot(X_b.dot(weights) - y)
        weights -= learning_rate * gradients

    return weights

# Test
weights_gd = gradient_descent(X, y, learning_rate=0.01, n_iterations=1000)
intercept_gd, slope_gd = weights_gd

print(f"GD - Intercept: {intercept_gd:.3f}")
print(f"GD - Pente: {slope_gd:.3f}")

# Comparaison avec solution analytique
weights_analytical = linear_regression(X, y)
print(f"Analytique - Intercept: {weights_analytical[0]:.3f}")
print(f"Analytique - Pente: {weights_analytical[1]:.3f}")
```

---

*Ces exercices corrigés vous permettent de pratiquer les concepts clés de chaque chapitre. N'hésitez pas à les modifier et à expérimenter avec différents paramètres pour mieux comprendre le comportement des fonctions NumPy.*
