# Chapitre 14 : Interopérabilité avec d'autres bibliothèques

## 14.1 NumPy + Pandas

### Conversion entre NumPy et Pandas
```python
import numpy as np
import pandas as pd

# Création de données NumPy
np.random.seed(42)
data_numpy = np.random.rand(100, 4)
columns = ['Feature_A', 'Feature_B', 'Feature_C', 'Target']

print("Données NumPy shape:", data_numpy.shape)

# Conversion NumPy -> Pandas
df_pandas = pd.DataFrame(data_numpy, columns=columns)
print("DataFrame Pandas:")
print(df_pandas.head())

# Conversion Pandas -> NumPy
data_back_numpy = df_pandas.values
print("Retour à NumPy - shape:", data_back_numpy.shape)
print("Arrays identiques:", np.allclose(data_numpy, data_back_numpy))

# Travailler avec des types mixtes
mixed_data = {
    'numeric': np.random.rand(10),
    'integer': np.random.randint(0, 100, 10),
    'categorical': np.random.choice(['A', 'B', 'C'], 10),
    'boolean': np.random.choice([True, False], 10)
}

df_mixed = pd.DataFrame(mixed_data)
print("DataFrame avec types mixtes:")
print(df_mixed.dtypes)
```

### Opérations combinées NumPy/Pandas
```python
# Création d'un dataset plus réaliste
np.random.seed(42)
n_samples = 1000

# Génération de données
ages = np.random.normal(35, 10, n_samples)
salaries = ages * 1000 + np.random.normal(0, 5000, n_samples)
departments = np.random.choice(['IT', 'HR', 'Finance', 'Marketing'], n_samples)
performance_scores = np.random.beta(2, 2, n_samples) * 100  # Distribution beta

# Création du DataFrame
employee_data = pd.DataFrame({
    'Age': ages,
    'Salary': salaries,
    'Department': departments,
    'Performance': performance_scores
})

print("Dataset employé:")
print(employee_data.head())
print(f"\nShape: {employee_data.shape}")

# Analyse avec Pandas + NumPy
print("\n=== Analyse statistique ===")

# Statistiques par département (Pandas groupby + NumPy)
dept_stats = employee_data.groupby('Department').agg({
    'Salary': ['mean', 'std', 'min', 'max'],
    'Performance': ['mean', 'std'],
    'Age': 'mean'
})

print("Statistiques par département:")
print(dept_stats)

# Analyse de corrélation (NumPy sur DataFrame)
numeric_cols = ['Age', 'Salary', 'Performance']
correlation_matrix = np.corrcoef(employee_data[numeric_cols].values.T)

print("\nMatrice de corrélation:")
corr_df = pd.DataFrame(correlation_matrix,
                      index=numeric_cols,
                      columns=numeric_cols)
print(corr_df)

# Détection d'outliers (NumPy sur Pandas)
salary_array = employee_data['Salary'].values
Q1 = np.percentile(salary_array, 25)
Q3 = np.percentile(salary_array, 75)
IQR = Q3 - Q1

outlier_mask = (salary_array < Q1 - 1.5*IQR) | (salary_array > Q3 + 1.5*IQR)
outliers = employee_data[outlier_mask]

print(f"\nNombre d'outliers salariaux: {len(outliers)}")
if len(outliers) > 0:
    print("Outliers détectés:")
    print(outliers[['Department', 'Salary']])
```

### Performance et optimisation
```python
import time

# Comparaison de performance
np.random.seed(42)
large_data = np.random.rand(100000, 10)
df_large = pd.DataFrame(large_data, columns=[f'col_{i}' for i in range(10)])

print("=== Comparaison de performance ===")

# Opération 1: Somme de colonnes
# Méthode Pandas
start = time.time()
pandas_sum = df_large.sum(axis=0)
time_pandas = time.time() - start

# Méthode NumPy
start = time.time()
numpy_sum = np.sum(large_data, axis=0)
time_numpy = time.time() - start

print("Somme de colonnes:")
print(f"  Pandas: {time_pandas:.6f}s")
print(f"  NumPy:  {time_numpy:.6f}s")
print(".1f")
print(f"  Résultats identiques: {np.allclose(pandas_sum.values, numpy_sum)}")

# Opération 2: Normalisation
# Méthode Pandas
start = time.time()
pandas_normalized = (df_large - df_large.mean()) / df_large.std()
time_pandas = time.time() - start

# Méthode NumPy
start = time.time()
numpy_normalized = (large_data - np.mean(large_data, axis=0)) / np.std(large_data, axis=0)
time_numpy = time.time() - start

print("Normalisation:")
print(f"  Pandas: {time_pandas:.6f}s")
print(f"  NumPy:  {time_numpy:.6f}s")
print(".1f")

# Opération 3: Filtrage complexe
condition = (df_large['col_0'] > 0.5) & (df_large['col_1'] < 0.3)

# Méthode Pandas
start = time.time()
pandas_filtered = df_large[condition]
time_pandas = time.time() - start

# Méthode NumPy
start = time.time()
mask = (large_data[:, 0] > 0.5) & (large_data[:, 1] < 0.3)
numpy_filtered = large_data[mask]
time_numpy = time.time() - start

print("Filtrage complexe:")
print(f"  Pandas: {time_pandas:.6f}s")
print(f"  NumPy:  {time_numpy:.6f}s")
print(".1f")
print(f"  Nombre d'éléments filtrés: {len(pandas_filtered)}")
```

## 14.2 NumPy + TensorFlow / PyTorch

### Avec TensorFlow
```python
# Note: nécessite tensorflow
# pip install tensorflow

"""
import tensorflow as tf
import numpy as np

print("=== NumPy + TensorFlow ===")

# Conversion NumPy -> TensorFlow
np_array = np.random.rand(100, 50)
tf_tensor = tf.convert_to_tensor(np_array)

print(f"NumPy array shape: {np_array.shape}")
print(f"TensorFlow tensor shape: {tf_tensor.shape}")
print(f"Types: NumPy={np_array.dtype}, TF={tf_tensor.dtype}")

# Opérations mixtes
# Calcul avec NumPy
np_result = np.mean(np_array, axis=0)

# Même calcul avec TensorFlow
tf_result = tf.reduce_mean(tf_tensor, axis=0)

# Conversion retour NumPy
tf_result_np = tf_result.numpy()

print(f"Résultats identiques: {np.allclose(np_result, tf_result_np)}")

# Avantages de TensorFlow
print("\\n=== Avantages de TensorFlow ===")

# Calcul sur GPU (si disponible)
with tf.device('/GPU:0' if tf.config.list_physical_devices('GPU') else '/CPU:0'):
    large_tensor = tf.random.normal((1000, 1000))
    tf_gpu_result = tf.matmul(large_tensor, large_tensor)

print("Calcul matriciel GPU terminé")

# Gradient automatique
x = tf.Variable(np.random.rand(10), dtype=tf.float32)
with tf.GradientTape() as tape:
    y = tf.reduce_sum(x**2)

gradients = tape.gradient(y, x)
print(f"Gradients calculés automatiquement: {gradients.numpy()[:3]}...")
"""
```

### Avec PyTorch
```python
# Note: nécessite pytorch
# pip install torch

"""
import torch
import numpy as np

print("=== NumPy + PyTorch ===")

# Conversion NumPy -> PyTorch
np_array = np.random.rand(100, 50)

# Méthode 1: torch.from_numpy (partage mémoire)
torch_tensor_shared = torch.from_numpy(np_array)
print(f"Mémoire partagée: {torch_tensor_shared.data_ptr() == np_array.__array_interface__['data'][0]}")

# Méthode 2: torch.tensor (copie)
torch_tensor_copy = torch.tensor(np_array)

print(f"NumPy array shape: {np_array.shape}")
print(f"PyTorch tensor shape: {torch_tensor_shared.shape}")

# Conversion PyTorch -> NumPy
back_to_numpy = torch_tensor_shared.numpy()
print(f"Conversion retour - identique: {np.array_equal(np_array, back_to_numpy)}")

# Opérations avancées PyTorch
print("\\n=== Fonctionnalités PyTorch ===")

# Tenseurs sur GPU
if torch.cuda.is_available():
    device = torch.device('cuda')
    gpu_tensor = torch_tensor_copy.to(device)
    print("Tensor déplacé sur GPU")
else:
    print("GPU non disponible, utilisation CPU")

# Autograd (différentiation automatique)
x = torch.tensor(np.random.rand(5), requires_grad=True)
y = torch.sum(x**3)

# Calcul du gradient
y.backward()
print(f"Gradient de x^3: {x.grad.numpy()}")

# Réseaux de neurones simples
class SimpleNN(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.linear = torch.nn.Linear(10, 1)

    def forward(self, x):
        return self.linear(x)

model = SimpleNN()
print("Modèle PyTorch créé avec une couche linéaire")
"""
```

## 14.3 NumPy + SciPy

### Fonctions d'optimisation
```python
import numpy as np
from scipy import optimize
import matplotlib.pyplot as plt

print("=== NumPy + SciPy Optimization ===")

# Fonction à optimiser
def objective_function(x):
    """Fonction quadratique: f(x) = (x-2)^2 + 1"""
    return (x - 2)**2 + 1

# Dérivée de la fonction
def objective_derivative(x):
    """Dérivée: f'(x) = 2*(x-2)"""
    return 2 * (x - 2)

# Minimisation avec SciPy
result = optimize.minimize(objective_function,
                          x0=np.array([0.0]),  # Point de départ
                          method='BFGS',
                          jac=objective_derivative)

print(f"Minimum trouvé: x = {result.x[0]:.4f}")
print(f"Valeur minimale: f(x) = {result.fun:.4f}")
print(f"Nombre d'itérations: {result.nit}")
print(f"Convergence: {result.success}")

# Visualisation
x_values = np.linspace(-1, 5, 100)
y_values = objective_function(x_values)

plt.figure(figsize=(10, 6))
plt.plot(x_values, y_values, 'b-', linewidth=2, label='f(x) = (x-2)² + 1')
plt.scatter(result.x, result.fun, c='red', s=100,
           label=f'Minimum: ({result.x[0]:.3f}, {result.fun:.3f})')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.title('Optimisation avec SciPy')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()
```

### Statistiques avec SciPy
```python
from scipy import stats
import numpy as np

print("=== NumPy + SciPy Statistics ===")

# Génération de données
np.random.seed(42)
sample1 = np.random.normal(10, 2, 100)
sample2 = np.random.normal(12, 3, 100)

print(f"Échantillon 1 - Moyenne: {np.mean(sample1):.3f}, Écart-type: {np.std(sample1):.3f}")
print(f"Échantillon 2 - Moyenne: {np.mean(sample2):.3f}, Écart-type: {np.std(sample2):.3f}")

# Test t de Student
t_statistic, p_value = stats.ttest_ind(sample1, sample2)

print(f"\nTest t de Student:")
print(f"  Statistique t: {t_statistic:.4f}")
print(f"  p-value: {p_value:.4f}")
print(f"  Différence significative (p < 0.05): {p_value < 0.05}")

# Test de normalité
_, normality_p1 = stats.shapiro(sample1)
_, normality_p2 = stats.shapiro(sample2)

print(f"\nTest de normalité (Shapiro-Wilk):")
print(f"  Échantillon 1: p = {normality_p1:.4f} {'normal' if normality_p1 > 0.05 else 'non-normal'}")
print(f"  Échantillon 2: p = {normality_p2:.4f} {'normal' if normality_p2 > 0.05 else 'non-normal'}")

# Régression linéaire
from scipy.stats import linregress

# Données avec tendance
x = np.linspace(0, 10, 50)
y = 2 * x + 1 + np.random.normal(0, 1, 50)

# Régression linéaire
slope, intercept, r_value, p_value, std_err = linregress(x, y)

print(f"\nRégression linéaire:")
print(f"  Pente: {slope:.4f} (réel: 2.0)")
print(f"  Intercept: {intercept:.4f} (réel: 1.0)")
print(f"  R²: {r_value**2:.4f}")
print(f"  Erreur standard: {std_err:.4f}")
```

### Algèbre linéaire avancée
```python
from scipy import linalg
import numpy as np

print("=== NumPy + SciPy Linear Algebra ===")

# Matrice d'exemple
np.random.seed(42)
A = np.random.rand(5, 5)
A = A @ A.T  # Rend la matrice définie positive

print(f"Matrice A shape: {A.shape}")

# Décomposition SVD avec SciPy
U, s, Vt = linalg.svd(A)

print(f"Décomposition SVD:")
print(f"  U shape: {U.shape}")
print(f"  Valeurs singulières: {s}")
print(f"  Vt shape: {Vt.shape}")

# Reconstruction
S = linalg.diagsvd(s, A.shape[0], A.shape[1])
A_reconstructed = U @ S @ Vt

print(f"Reconstruction réussie: {np.allclose(A, A_reconstructed)}")

# Résolution de système d'équations
b = np.random.rand(5)
x_scipy = linalg.solve(A, b)

# Vérification
residual = np.dot(A, x_scipy) - b
print(f"Résolution système - Résidu max: {np.max(np.abs(residual)):.2e}")

# Comparaison avec NumPy
x_numpy = np.linalg.solve(A, b)
print(f"Solutions identiques: {np.allclose(x_scipy, x_numpy)}")

# Décomposition en valeurs propres
eigenvals_scipy, eigenvecs_scipy = linalg.eig(A)

print(f"Valeurs propres (SciPy): {eigenvals_scipy.real}")
print(f"Partie imaginaire max: {np.max(np.abs(eigenvals_scipy.imag)):.2e}")
```

## Exercices pratiques

### Exercice 14.1 : Pandas + NumPy
- Créez un pipeline de traitement de données mixant Pandas et NumPy
- Comparez les performances pour différentes opérations
- Gérez des données manquantes avec les deux bibliothèques

### Exercice 14.2 : TensorFlow/PyTorch + NumPy
- Convertissez des données NumPy vers les frameworks de deep learning
- Implémentez un réseau de neurones simple
- Comparez les performances GPU/CPU

### Exercice 14.3 : SciPy + NumPy
- Utilisez l'optimisation de SciPy pour calibrer un modèle
- Effectuez des tests statistiques sur vos données
- Résolvez des systèmes d'équations linéaires

### Exercice 14.4 : Pipeline intégré
- Créez un workflow complet combinant plusieurs bibliothèques
- De Pandas pour le prétraitement à TensorFlow pour le ML
- Optimisez les conversions entre bibliothèques

## Points clés à retenir

✅ Pandas excelle dans la manipulation de données tabulaires
✅ TensorFlow/PyTorch offrent GPU et autograd pour le deep learning
✅ SciPy complète NumPy avec des algorithmes avancés
✅ Les conversions entre bibliothèques sont généralement simples
✅ L'interopérabilité permet de choisir le meilleur outil pour chaque tâche
✅ Les performances peuvent varier selon les opérations et tailles de données
