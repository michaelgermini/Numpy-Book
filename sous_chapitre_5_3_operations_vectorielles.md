# 5.3 Opérations Vectorielles : Calculs Éléments par Éléments

## Introduction

**Les opérations vectorielles permettent d'effectuer des calculs élément par élément** sur des tableaux NumPy. Ces opérations sont au cœur de la puissance de NumPy, permettant de remplacer les boucles lentes par des calculs vectorisés ultra-rapides.

## 🎯 Qu'est-ce qu'une Opération Vectorielle ?

**Une opération vectorielle applique la même fonction à tous les éléments d'un tableau** sans utiliser de boucles explicites. C'est le concept fondamental qui rend NumPy si performant.

### 📝 Syntaxe de Base :
```python
# Opération scalaire sur tableau
result = array + scalar      # Addition vectorielle
result = array * scalar      # Multiplication vectorielle
result = function(array)     # Fonction vectorielle
```

### 💡 Exemples Fondamentaux :

```python
import numpy as np

# Tableaux de test
a = np.array([1, 2, 3, 4, 5])
b = np.array([10, 20, 30, 40, 50])

print("=== OPÉRATIONS VECTORIELLES DE BASE ===")
print("Tableau a :", a)
print("Tableau b :", b)

# Opérations arithmétiques élément par élément
print("\nOpérations arithmétiques :")
print("a + b :", a + b)      # Addition vectorielle
print("a - b :", a - b)      # Soustraction vectorielle
print("a * b :", a * b)      # Multiplication vectorielle
print("a / b :", a / b)      # Division vectorielle
print("a ** 2 :", a ** 2)    # Puissance vectorielle
print("a % 3 :", a % 3)      # Modulo vectoriel
```

## 🔢 Fonctions Mathématiques Vectorielles

### **Fonctions sur des Séquences**

```python
print("=== FONCTIONS SUR DES SÉQUENCES ===")

# Tableau de test
data = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print("Données :", data)

# Fonctions de base
print("\nFonctions mathématiques :")
print("Carré :", np.square(data))
print("Racine carrée :", np.sqrt(data))
print("Exponentielle :", np.exp(data))
print("Logarithme :", np.log(data + 1))  # +1 pour éviter log(0)

# Fonctions trigonométriques
angles = np.linspace(0, 2*np.pi, 10)
print("\nFonctions trigonométriques :")
print("Sinus :", np.sin(angles))
print("Cosinus :", np.cos(angles))
print("Tangente :", np.tan(angles))

# Arrondis et valeurs absolues
float_data = np.array([1.234, -2.567, 3.891, -4.123])
print("\nArrondis et absolu :")
print("Arrondi :", np.round(float_data, 1))
print("Valeur absolue :", np.abs(float_data))
print("Signe :", np.sign(float_data))
```

### **Différences Finies et Cumuls**

```python
print("=== DIFFÉRENCES FINIES ET CUMULS ===")

# Série temporelle simulée
time_series = np.array([10, 12, 15, 11, 14, 16, 13, 17, 15, 18])
print("Série temporelle :", time_series)

# Différences finies (dérivées approximatives)
diffs = np.diff(time_series)
print("Différences :", diffs)
print("Dérivée approximative :", diffs)

# Différences d'ordre supérieur
second_diff = np.diff(time_series, n=2)
print("Différences secondes :", second_diff)

# Cumuls
print("\nCumuls :")
print("Somme cumulée :", np.cumsum(time_series))
print("Produit cumulé :", np.cumprod(time_series))

# Cumul conditionnel
mask = time_series > 13
print("Masque :", mask)
print("Cumul des valeurs > 13 :", np.cumsum(time_series * mask))
```

## 🔍 Fonctions de Recherche et Comparaison

### **Comparaisons Vectorielles**

```python
print("=== COMPARAISONS VECTORIELLES ===")

data = np.array([15, 8, 23, 12, 19, 6, 27, 14, 31, 9])
threshold = 15

print("Données :", data)
print("Seuil :", threshold)

# Comparaisons élément par élément
print("\nComparaisons :")
print("data > seuil :", data > threshold)
print("data < seuil :", data < threshold)
print("data == max :", data == np.max(data))
print("data % 2 == 0 :", data % 2 == 0)  # Nombres pairs

# Comptage conditionnel
print("\nComptages :")
print("Nombre d'éléments > seuil :", np.sum(data > threshold))
print("Pourcentage > seuil :", np.mean(data > threshold) * 100, "%")
print("Nombre de pairs :", np.sum(data % 2 == 0))
```

### **Recherche d'Indices**

```python
print("=== RECHERCHE D'INDICES ===")

# Recherche de valeurs spécifiques
print("Données :", data)

# Indices des éléments vérifiant une condition
indices_above_threshold = np.where(data > threshold)[0]
print("Indices des éléments >", threshold, ":", indices_above_threshold)

# Premier et dernier éléments
first_above = np.argmax(data > threshold)  # Premier True
last_above = len(data) - 1 - np.argmax((data > threshold)[::-1])  # Dernier True
print("Premier élément >", threshold, "à l'indice :", first_above)
print("Dernier élément >", threshold, "à l'indice :", last_above)

# Recherche de motifs
pattern = np.array([12, 19, 6])  # Motif à chercher
print("Motif recherché :", pattern)

# Recherche simple (pour petits tableaux)
for i in range(len(data) - len(pattern) + 1):
    if np.array_equal(data[i:i+len(pattern)], pattern):
        print("Motif trouvé à l'indice :", i)
        break
else:
    print("Motif non trouvé")

# Recherche avec corrélation (plus sophistiqué)
correlation = np.correlate(data, pattern, mode='valid')
best_match_idx = np.argmax(correlation)
print("Meilleure correspondance à l'indice :", best_match_idx)
```

## 🎯 Broadcasting : Extension Automatique des Dimensions

### **Principes du Broadcasting**

```python
print("=== BROADCASTING : EXTENSION AUTOMATIQUE ===")

# Exemple 1: Scalaire + tableau
scalar = 5
array = np.array([1, 2, 3, 4])
print("Scalaire :", scalar)
print("Tableau :", array)
print("scalar + array :", scalar + array)

# Exemple 2: Tableaux de formes différentes
a = np.array([[1, 2, 3]])  # Shape (1, 3)
b = np.array([[4], [5], [6]])  # Shape (3, 1)
print("\nTableau a shape", a.shape, ":", a)
print("Tableau b shape", b.shape, ":", b)
print("a + b shape", (a + b).shape, ":", a + b)

# Exemple 3: Broadcasting avec moyenne
data_2d = np.random.rand(5, 3)
mean_per_column = np.mean(data_2d, axis=0)
print("\nDonnées 2D shape :", data_2d.shape)
print("Moyenne par colonne shape :", mean_per_column.shape)
print("Centrage (data - moyenne) shape :", (data_2d - mean_per_column).shape)
```

### **Règles du Broadcasting**

```python
print("=== RÈGLES DU BROADCASTING ===")

print("Règle 1: Si les shapes sont identiques, broadcasting normal")
a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
print("a.shape =", a.shape, ", b.shape =", b.shape)
print("a + b =", a + b)

print("\nRègle 2: Si une dimension est 1, elle peut être étendue")
a = np.array([[1, 2, 3]])  # (1, 3)
b = np.array([4, 5, 6])    # (3,)
print("a.shape =", a.shape, ", b.shape =", b.shape)
print("a + b =", a + b)

print("\nRègle 3: Dimensions manquantes sont traitées comme 1")
a = np.array([1, 2, 3])    # (3,) → (1, 3)
b = np.array([[4], [5]])  # (2, 1)
print("a.shape =", a.shape, ", b.shape =", b.shape)
try:
    result = a + b
    print("a + b =", result)
except ValueError as e:
    print("Erreur :", e)
```

## 🚀 Applications Pratiques

### **1️⃣ Traitement d'Images : Filtres et Transformations**

```python
print("=== APPLICATION : TRAITEMENT D'IMAGES ===")

# Image simulée (niveaux de gris)
image = np.random.rand(8, 8) * 255
print("Image simulée (8x8) :")
print("Coin supérieur gauche :")
print(image[:3, :3])

# Filtre de seuillage
threshold = 128
binary_image = (image > threshold).astype(int)
print("\nImage seuillée (0/1) :")
print(binary_image[:3, :3])

# Filtre de contraste
contrast_factor = 1.5
contrasted = np.clip(image * contrast_factor, 0, 255)
print("\nImage contrastée (facteur 1.5) :")
print(contrasted[:3, :3])

# Moyenne locale (flou)
kernel_size = 3
padded = np.pad(image, 1, mode='edge')
blurred = np.zeros_like(image)

for i in range(image.shape[0]):
    for j in range(image.shape[1]):
        neighborhood = padded[i:i+3, j:j+3]
        blurred[i, j] = np.mean(neighborhood)

print("\nImage floutée (moyenne 3x3) :")
print(blurred[:3, :3])

# Version vectorisée du flou (plus efficace)
def vectorized_blur(image, kernel_size=3):
    """Flou vectorisé utilisant des sommes cumulées"""
    pad_size = kernel_size // 2
    padded = np.pad(image, pad_size, mode='edge')

    # Sommes cumulées pour calculs rapides
    cumsum = np.cumsum(np.cumsum(padded, axis=0), axis=1)

    # Moyenne locale
    kernel_area = kernel_size * kernel_size
    blurred = (cumsum[kernel_size:, kernel_size:] -
               cumsum[kernel_size:, :-kernel_size] -
               cumsum[:-kernel_size, kernel_size:] +
               cumsum[:-kernel_size, :-kernel_size]) / kernel_area

    return blurred

fast_blurred = vectorized_blur(image)
print("\nVersion vectorisée (identique) :")
print(np.allclose(blurred, fast_blurred))
```

### **2️⃣ Analyse de Données Financières**

```python
print("=== APPLICATION : ANALYSE FINANCIÈRE ===")

# Prix d'actions simulés
np.random.seed(42)
days = 100
initial_price = 100
daily_returns = np.random.normal(0.001, 0.02, days)
stock_prices = initial_price * np.cumprod(1 + daily_returns)

print("Analyse de prix d'actions :")
print(f"Jours : {days}")
print(f"Prix initial : {stock_prices[0]:.2f}")
print(f"Prix final : {stock_prices[-1]:.2f}")
print(f"Rendement total : {(stock_prices[-1]/stock_prices[0] - 1)*100:.2f}%")

# Rendements quotidiens
daily_returns_pct = (np.diff(stock_prices) / stock_prices[:-1]) * 100
print("
Rendements quotidiens (%) :")
print("Moyenne :", np.mean(daily_returns_pct))
print("Écart-type :", np.std(daily_returns_pct))
print("Maximum :", np.max(daily_returns_pct))
print("Minimum :", np.min(daily_returns_pct))

# Volatilité glissante
window_size = 20
rolling_volatility = []

for i in range(window_size, len(daily_returns_pct)):
    window = daily_returns_pct[i-window_size:i]
    vol = np.std(window)
    rolling_volatility.append(vol)

rolling_volatility = np.array(rolling_volatility)
print("
Volatilité glissante (fenêtre de 20 jours) :")
print("Moyenne :", np.mean(rolling_volatility))
print("Maximum :", np.max(rolling_volatility))

# Jours de forte variation
big_moves = np.abs(daily_returns_pct) > 3  # > 3%
print(f"\nJours de forte variation (>3%) : {np.sum(big_moves)}")
print("Indices de ces jours :", np.where(big_moves)[0])

# Sharpe ratio (simplifié)
risk_free_rate = 0.02 / 252  # Taux sans risque annualisé
excess_returns = daily_returns - risk_free_rate
sharpe_ratio = np.sqrt(252) * np.mean(excess_returns) / np.std(excess_returns)
print(f"\nRatio de Sharpe : {sharpe_ratio:.3f}")
```

### **3️⃣ Simulation Physique : Particules**

```python
print("=== APPLICATION : SIMULATION PHYSIQUE ===")

def simulate_particle_system(n_particles=50, n_steps=100, dt=0.01):
    """Simulation simple de particules en 2D"""

    # Conditions initiales
    positions = np.random.rand(n_particles, 2) * 10  # Positions 0-10
    velocities = np.random.randn(n_particles, 2) * 2  # Vitesses aléatoires

    # Propriétés physiques
    masses = np.ones(n_particles) * 1.0  # Masse unitaire
    damping = 0.99  # Amortissement

    # Historique
    position_history = [positions.copy()]

    print(f"Simulation : {n_particles} particules, {n_steps} pas de temps")

    for step in range(n_steps):
        # Forces : gravité + rebonds aux bords
        forces = np.zeros((n_particles, 2))

        # Gravité
        forces[:, 1] -= 9.81 * masses * dt

        # Rebonds aux bords (simplifié)
        margin = 0.1
        left_wall = positions[:, 0] < margin
        right_wall = positions[:, 0] > 10 - margin
        bottom_wall = positions[:, 1] < margin

        # Réflexion
        velocities[left_wall, 0] = np.abs(velocities[left_wall, 0])
        velocities[right_wall, 0] = -np.abs(velocities[right_wall, 0])
        velocities[bottom_wall, 1] = np.abs(velocities[bottom_wall, 1])

        # Intégration d'Euler
        accelerations = forces / masses[:, np.newaxis]
        velocities += accelerations * dt
        velocities *= damping  # Amortissement
        positions += velocities * dt

        # Sauvegarde
        position_history.append(positions.copy())

    position_history = np.array(position_history)

    print("Simulation terminée")
    print(f"Shape de l'historique : {position_history.shape}")

    # Analyse des trajectoires
    final_positions = position_history[-1]
    initial_positions = position_history[0]

    displacements = np.linalg.norm(final_positions - initial_positions, axis=1)
    print("
Analyse des déplacements :")
    print("Déplacement moyen :", np.mean(displacements))
    print("Déplacement maximum :", np.max(displacements))
    print("Déplacement minimum :", np.min(displacements))

    # Énergie cinétique
    kinetic_energy = 0.5 * masses * np.sum(velocities**2, axis=1)
    print("
Énergie cinétique finale :")
    print("Moyenne :", np.mean(kinetic_energy))
    print("Maximum :", np.max(kinetic_energy))

    return position_history

# Simulation
trajectory = simulate_particle_system(n_particles=20, n_steps=200)

print(f"\nTrajectoire sauvegardée : {trajectory.shape}")
print("Format : (pas_de_temps, particules, dimensions)")
```

## ⚡ Performance : Vectoriel vs Boucles

### **Benchmark de Performance**

```python
print("=== PERFORMANCE : VECTORIEL VS BOUCLES ===")

import time

# Données de test
size = 1000000
a = np.random.rand(size)
b = np.random.rand(size)

print(f"Taille des données : {size} éléments")

# Version vectorisée
start = time.time()
c_vectorized = a**2 + b**2 + 2*a*b + np.sin(a) + np.cos(b)
time_vectorized = time.time() - start

# Version avec boucle (très inefficace)
c_loop = np.zeros(size)
start = time.time()
for i in range(size):
    c_loop[i] = a[i]**2 + b[i]**2 + 2*a[i]*b[i] + np.sin(a[i]) + np.cos(b[i])
time_loop = time.time() - start

print(".6f")
print(".6f")
print(".1f")

# Vérification des résultats
print("Résultats identiques :", np.allclose(c_vectorized, c_loop))

# Version avec list comprehension (un peu mieux)
start = time.time()
c_listcomp = np.array([x**2 + y**2 + 2*x*y + np.sin(x) + np.cos(y)
                       for x, y in zip(a, b)])
time_listcomp = time.time() - start

print(".6f")
print(".1f")
```

### **Optimisations Mémoire**

```python
print("=== OPTIMISATIONS MÉMOIRE ===")

# Calculs in-place quand possible
a = np.random.rand(1000000)
print("Array original :", a.shape, "éléments")

# Opération normale (crée une copie)
b = np.sin(a) + np.cos(a)
print("Après opération normale :", b.shape)

# Opération in-place (modifie l'array existant)
a_copy = a.copy()
a_copy += np.sin(a_copy)  # In-place addition
a_copy *= 2               # In-place multiplication
print("Après opérations in-place : même shape")

# Utilisation de vues pour économiser la mémoire
large_matrix = np.random.rand(1000, 1000)
print("
Matrice large :", large_matrix.shape)

# Vue sur une sous-matrice (pas de copie)
submatrix_view = large_matrix[100:900, 100:900]
print("Vue sur sous-matrice :", submatrix_view.shape)
print("Mémoire partagée :", np.shares_memory(large_matrix, submatrix_view))

# Copie explicite seulement si nécessaire
submatrix_copy = large_matrix[100:900, 100:900].copy()
print("Copie explicite :", submatrix_copy.shape)
print("Mémoire indépendante :", not np.shares_memory(large_matrix, submatrix_copy))
```

## 🎮 Cas d'Usage Avancés

### **Calcul de Distances Matricielles**

```python
print("=== CALCUL DE DISTANCES MATRICIELLES ===")

def pairwise_distances(points, metric='euclidean'):
    """Calcul des distances entre toutes les paires de points"""

    n_points = len(points)
    distances = np.zeros((n_points, n_points))

    if metric == 'euclidean':
        # Utilisation de broadcasting pour calcul vectorisé
        diff = points[:, np.newaxis, :] - points[np.newaxis, :, :]
        distances = np.sqrt(np.sum(diff**2, axis=2))

    elif metric == 'manhattan':
        diff = points[:, np.newaxis, :] - points[np.newaxis, :, :]
        distances = np.sum(np.abs(diff), axis=2)

    elif metric == 'cosine':
        # Similarité cosinus (1 - cosinus = distance)
        dot_products = points @ points.T
        norms = np.linalg.norm(points, axis=1)
        similarities = dot_products / (norms[:, np.newaxis] * norms[np.newaxis, :])
        distances = 1 - similarities

    return distances

# Points 2D
points_2d = np.random.rand(10, 2) * 10
print("Points 2D :", points_2d.shape)

# Distances euclidiennes
euclidean_dist = pairwise_distances(points_2d, 'euclidean')
print("\nMatrice des distances euclidiennes :")
print(euclidean_dist)

# Point le plus proche pour chaque point
nearest_indices = np.argsort(euclidean_dist, axis=1)[:, 1]  # Exclure soi-même
print("\nIndices des plus proches voisins :")
print(nearest_indices)

# Clustering simple : points dans un rayon
center_point = points_2d[0]
radius = 3.0
within_radius = euclidean_dist[0] <= radius
print(f"\nPoints dans un rayon de {radius} du point 0 : {np.sum(within_radius)}")
print("Indices :", np.where(within_radius)[0])
```

### **Transformations Géométriques 3D**

```python
print("=== TRANSFORMATIONS GÉOMÉTRIQUES 3D ===")

def apply_transformations(points, transformations):
    """Applique une séquence de transformations 3D"""

    # Coordonnées homogènes
    homogeneous = np.hstack([points, np.ones((len(points), 1))])
    current_points = homogeneous.copy()

    print("Points originaux :")
    for i, point in enumerate(points):
        print(".3f")

    for transform_name, matrix in transformations:
        # Application de la transformation
        current_points = (matrix @ current_points.T).T

        # Conversion vers coordonnées cartésiennes
        if current_points.shape[1] == 4:  # Coordonnées homogènes
            w_coords = current_points[:, 3]
            mask = w_coords != 0
            current_points[mask, :3] /= w_coords[mask, np.newaxis]

        print(f"\nAprès {transform_name} :")
        for i in range(min(3, len(points))):  # Montrer les 3 premiers
            print(".3f")

    # Retour vers coordonnées cartésiennes
    result = current_points[:, :3] if current_points.shape[1] >= 3 else current_points
    return result

# Matrices de transformation
def rotation_matrix_x(angle_deg):
    angle = np.radians(angle_deg)
    c, s = np.cos(angle), np.sin(angle)
    return np.array([[1, 0, 0, 0],
                     [0, c, -s, 0],
                     [0, s, c, 0],
                     [0, 0, 0, 1]])

def translation_matrix(dx, dy, dz):
    return np.array([[1, 0, 0, dx],
                     [0, 1, 0, dy],
                     [0, 0, 1, dz],
                     [0, 0, 0, 1]])

def scale_matrix(sx, sy, sz):
    return np.array([[sx, 0, 0, 0],
                     [0, sy, 0, 0],
                     [0, 0, sz, 0],
                     [0, 0, 0, 1]])

# Cube en 3D
cube_vertices = np.array([
    [0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0],  # Face avant
    [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1]   # Face arrière
])

# Séquence de transformations
transformations = [
    ("translation (2, 1, 0)", translation_matrix(2, 1, 0)),
    ("rotation X 45°", rotation_matrix_x(45)),
    ("mise à l'échelle (0.5, 2, 1)", scale_matrix(0.5, 2, 1))
]

# Application
transformed_cube = apply_transformations(cube_vertices, transformations)

print("
Transformation terminée")
print(f"Cube original : {cube_vertices.shape}")
print(f"Cube transformé : {transformed_cube.shape}")
```

### **Analyse Spectrale de Signaux**

```python
print("=== ANALYSE SPECTRALE ===")

def spectral_analysis(signal, fs=1000):
    """Analyse spectrale complète d'un signal"""

    n = len(signal)
    print(f"Signal : {n} échantillons à {fs} Hz")

    # Transformée de Fourier
    fft_signal = np.fft.fft(signal)
    frequencies = np.fft.fftfreq(n, 1/fs)

    # Spectre d'amplitude (côté positif seulement)
    positive_freq_mask = frequencies >= 0
    amplitudes = np.abs(fft_signal[positive_freq_mask])
    freqs_positive = frequencies[positive_freq_mask]

    # Puissance spectrale
    power_spectrum = amplitudes**2

    # Fréquence fondamentale (pic principal)
    fundamental_idx = np.argmax(power_spectrum[1:]) + 1  # Exclure DC
    fundamental_freq = freqs_positive[fundamental_idx]
    fundamental_power = power_spectrum[fundamental_idx]

    print("
Analyse fréquentielle :")
    print(".2f")
    print(".6f")

    # Harmoniques (multiples de la fréquence fondamentale)
    n_harmonics = 5
    harmonics = []
    for i in range(2, n_harmonics + 2):
        harmonic_freq = i * fundamental_freq
        # Trouver la fréquence la plus proche
        freq_diffs = np.abs(freqs_positive - harmonic_freq)
        harmonic_idx = np.argmin(freq_diffs)
        harmonic_power = power_spectrum[harmonic_idx]
        harmonics.append((harmonic_freq, harmonic_power))

    print("
Harmoniques :")
    for i, (freq, power) in enumerate(harmonics, 2):
        ratio = power / fundamental_power
        print(".2f")

    # Bande passante (fréquences contenant 95% de l'énergie)
    total_energy = np.sum(power_spectrum)
    cumulative_energy = np.cumsum(power_spectrum) / total_energy

    bandwidth_idx = np.where(cumulative_energy >= 0.95)[0][0]
    bandwidth = freqs_positive[bandwidth_idx]

    print("
Propriétés spectrales :")
    print(".2f")
    print(".1f")

    return {
        'frequencies': freqs_positive,
        'amplitudes': amplitudes,
        'power_spectrum': power_spectrum,
        'fundamental_freq': fundamental_freq,
        'bandwidth': bandwidth
    }

# Signal composite
t = np.linspace(0, 2, 2000)
signal = (np.sin(2*np.pi*10*t) +                    # 10 Hz
          0.5 * np.sin(2*np.pi*30*t) +             # 30 Hz
          0.3 * np.sin(2*np.pi*50*t) +             # 50 Hz
          0.1 * np.random.randn(len(t)))           # Bruit

analysis = spectral_analysis(signal, fs=1000)

print("
Analyse spectrale terminée")
print(f"Fréquences analysées : {len(analysis['frequencies'])} bins")
print(".2f")
```

---

## 🎯 GUIDE DE CHOIX : Quand Utiliser Quoi ?

### **Choisissez les opérations vectorielles quand :**
- Vous traitez des tableaux NumPy
- La performance est importante
- Vous pouvez éviter les boucles explicites
- Les opérations sont élément par élément

### **Choisissez np.vectorize() quand :**
- Vous avez une fonction scalaire existante
- Vous voulez l'appliquer à des tableaux
- La fonction ne peut pas être vectorisée facilement
- Vous préférez garder la lisibilité

### **Choisissez le broadcasting quand :**
- Les dimensions sont compatibles selon les règles
- Vous voulez éviter la duplication mémoire
- Les opérations impliquent des scalaires ou petits tableaux
- Vous voulez du code concis et efficace

### **Choisissez np.einsum() quand :**
- Vous faites des sommes sur plusieurs indices
- Vous voulez un contrôle précis des opérations
- Les expressions matricielles sont complexes
- Vous voulez optimiser la mémoire

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : Dimensions incompatibles**

```python
print("=== ERREUR : DIMENSIONS INCOMPATIBLES ===")

a = np.array([1, 2, 3])      # (3,)
b = np.array([[1, 2], [3, 4]])  # (2, 2)

try:
    result = a + b
    print("Addition réussie :", result)
except ValueError as e:
    print("Erreur de dimensions :", e)

# Solution : broadcasting compatible
a_reshaped = a[:2, np.newaxis]  # (2, 1)
result = a_reshaped + b
print("Avec reshaping :", result)
```

### **Erreur #2 : Confusion entre * et @**

```python
print("=== ERREUR : * VS @ ===")

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("Matrice A :")
print(A)
print("Matrice B :")
print(B)

# Produit élément par élément
elementwise = A * B
print("\nProduit élément par élément A * B :")
print(elementwise)

# Produit matriciel
matrix_prod = A @ B
print("\nProduit matriciel A @ B :")
print(matrix_prod)

print("\nDifférence importante !")
print("Somme A * B :", np.sum(elementwise))
print("Somme A @ B :", np.sum(matrix_prod))
```

### **Erreur #3 : Copies inutiles**

```python
print("=== ERREUR : COPIES INUTILES ===")

large_array = np.random.rand(10000, 10000)

# ❌ Copie inutile
result_bad = large_array + 1  # Crée une copie
result_bad *= 2               # Modifie la copie

# ✅ Opération in-place
large_array += 1              # Modifie l'original
large_array *= 2              # Continue la modification

print("Évitez les copies intermédiaires !")
print("Utilisez les opérateurs in-place (+=, *=, etc.)")
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Simulation d'Écosystème**

```python
print("=== EXERCICE : SIMULATION D'ÉCOSYSTÈME ===")

def simulate_ecosystem(n_prey=100, n_predators=20, n_steps=200):
    """Simulation simple proie-prédateur"""

    # Paramètres
    prey_birth_rate = 0.1
    prey_death_rate = 0.02
    predator_birth_rate = 0.005
    predator_death_rate = 0.1
    predation_rate = 0.001

    # Populations initiales
    prey = np.full(n_prey, 1.0)          # Santé des proies
    predators = np.full(n_predators, 1.0) # Santé des prédateurs

    # Historique
    prey_history = [np.sum(prey > 0)]
    predator_history = [np.sum(predators > 0)]

    print(f"Écosystème initial : {prey_history[0]} proies, {predator_history[0]} prédateurs")

    for step in range(n_steps):
        # Croissance des proies
        alive_prey = prey > 0
        prey[alive_prey] += prey_birth_rate * prey[alive_prey] - prey_death_rate

        # Prédation
        for i in range(n_predators):
            if predators[i] > 0:
                # Trouver une proie proche
                alive_prey_indices = np.where(alive_prey)[0]
                if len(alive_prey_indices) > 0:
                    target_idx = np.random.choice(alive_prey_indices)
                    # Prédation réussie avec probabilité
                    if np.random.rand() < predation_rate:
                        prey[target_idx] = 0  # Proie mangée
                        predators[i] += predator_birth_rate  # Prédateur renforcé

        # Mort des prédateurs
        predators -= predator_death_rate
        predators[predators < 0] = 0

        # Régénération des proies (simplifiée)
        dead_prey = prey <= 0
        if np.random.rand() < 0.05:  # 5% de chance par pas
            regeneration_idx = np.random.choice(np.where(dead_prey)[0])
            prey[regeneration_idx] = 1.0

        # Statistiques
        current_prey = np.sum(prey > 0)
        current_predators = np.sum(predators > 0)

        prey_history.append(current_prey)
        predator_history.append(current_predators)

        if step % 50 == 0:
            print(f"Étape {step}: {current_prey} proies, {current_predators} prédateurs")

    return np.array(prey_history), np.array(predator_history)

# Simulation
prey_pop, pred_pop = simulate_ecosystem()

print("
Simulation terminée")
print(f"Évolution des proies : {prey_pop[:10]}...{prey_pop[-10:]}")
print(f"Évolution des prédateurs : {pred_pop[:10]}...{pred_pop[-10:]}")

# Analyse des cycles
print("
Analyse des populations :")
print("Moyenne proies :", np.mean(prey_pop))
print("Moyenne prédateurs :", np.mean(pred_pop))
print("Amplitude proies :", np.max(prey_pop) - np.min(prey_pop))
print("Amplitude prédateurs :", np.max(pred_pop) - np.min(pred_pop))
```

### **Exercice 2 : Optimisation de Portefeuille**

```python
print("=== EXERCICE : OPTIMISATION DE PORTEFEUILLE ===")

def portfolio_optimization(returns, risk_free_rate=0.02):
    """Optimisation de portefeuille Markowitz"""

    # Rendements moyens
    mean_returns = np.mean(returns, axis=0)

    # Matrice de covariance
    cov_matrix = np.cov(returns.T)

    print("Analyse des actifs :")
    print(f"Nombre d'actifs : {returns.shape[1]}")
    print(f"Périodes : {returns.shape[0]}")
    print("Rendements moyens annuels :")
    for i, ret in enumerate(mean_returns):
        print(".2f")

    print("
Matrice de covariance :")
    print(cov_matrix)

    # Portefeuille équipondéré
    n_assets = len(mean_returns)
    equal_weights = np.ones(n_assets) / n_assets

    portfolio_return = np.dot(equal_weights, mean_returns)
    portfolio_risk = np.sqrt(np.dot(equal_weights, np.dot(cov_matrix, equal_weights)))

    print("
Portefeuille équipondéré :")
    print(".4f")
    print(".4f")
    print(".4f")

    # Optimisation : maximiser Sharpe ratio
    # Approximation simple (recherche par grille)
    n_portfolios = 10000
    results = np.zeros((3, n_portfolios))

    for i in range(n_portfolios):
        # Poids aléatoires
        weights = np.random.random(n_assets)
        weights /= np.sum(weights)

        # Métriques du portefeuille
        port_return = np.dot(weights, mean_returns)
        port_volatility = np.sqrt(np.dot(weights, np.dot(cov_matrix, weights)))
        sharpe_ratio = (port_return - risk_free_rate) / port_volatility

        results[0, i] = port_return
        results[1, i] = port_volatility
        results[2, i] = sharpe_ratio

    # Meilleur portefeuille
    max_sharpe_idx = np.argmax(results[2])
    optimal_return = results[0, max_sharpe_idx]
    optimal_volatility = results[1, max_sharpe_idx]
    optimal_sharpe = results[2, max_sharpe_idx]

    print("
Optimisation par simulation :")
    print(".4f")
    print(".4f")
    print(".4f")

    # Portefeuille à variance minimale
    min_vol_idx = np.argmin(results[1])
    min_vol_return = results[0, min_vol_idx]
    min_vol_volatility = results[1, min_vol_idx]

    print("
Portefeuille à risque minimal :")
    print(".4f")
    print(".4f")

    return {
        'equal_weights': {
            'return': portfolio_return,
            'volatility': portfolio_risk,
            'sharpe': (portfolio_return - risk_free_rate) / portfolio_risk
        },
        'optimal': {
            'return': optimal_return,
            'volatility': optimal_volatility,
            'sharpe': optimal_sharpe
        },
        'min_vol': {
            'return': min_vol_return,
            'volatility': min_vol_volatility,
            'sharpe': (min_vol_return - risk_free_rate) / min_vol_volatility
        }
    }

# Simulation de rendements d'actifs
np.random.seed(42)
n_periods = 252  # Un an de données quotidiennes
n_assets = 4

# Rendements simulés avec corrélation
base_returns = np.random.normal(0.001, 0.02, (n_periods, n_assets))

# Ajout de corrélation
correlation_matrix = np.array([
    [1.0, 0.5, 0.2, 0.1],
    [0.5, 1.0, 0.3, 0.2],
    [0.2, 0.3, 1.0, 0.4],
    [0.1, 0.2, 0.4, 1.0]
])

# Simulation de rendements corrélés (approximation)
L = np.linalg.cholesky(correlation_matrix)
correlated_returns = base_returns @ L

optimization_results = portfolio_optimization(correlated_returns)

print("
Résumé de l'optimisation :")
for portfolio_type, metrics in optimization_results.items():
    print("6")
```

### **Exercice 3 : Traitement d'Images Avancé**

```python
print("=== EXERCICE : TRAITEMENT D'IMAGES AVANCÉ ===")

def advanced_image_processing(image):
    """Traitement d'image avec opérations vectorielles"""

    print(f"Image d'entrée : {image.shape}")

    # 1. Normalisation
    image_norm = (image - np.min(image)) / (np.max(image) - np.min(image))
    print("Image normalisée : [0, 1]")

    # 2. Seuillage adaptatif
    window_size = 15
    padded = np.pad(image_norm, window_size//2, mode='reflect')

    # Moyenne locale vectorisée
    kernel = np.ones((window_size, window_size)) / (window_size * window_size)
    local_mean = np.zeros_like(image_norm)

    for i in range(image_norm.shape[0]):
        for j in range(image_norm.shape[1]):
            neighborhood = padded[i:i+window_size, j:j+window_size]
            local_mean[i, j] = np.sum(neighborhood * kernel)

    # Seuillage
    adaptive_threshold = local_mean + 0.1  # Ajustement
    binary_image = (image_norm > adaptive_threshold).astype(float)

    print("Seuillage adaptatif appliqué")

    # 3. Analyse de texture
    # Gradient (Sobel simplifié)
    sobel_x = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
    sobel_y = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]])

    # Convolution vectorisée
    def convolve2d(image, kernel):
        padded = np.pad(image, 1, mode='edge')
        result = np.zeros_like(image)

        for i in range(image.shape[0]):
            for j in range(image.shape[1]):
                result[i, j] = np.sum(padded[i:i+3, j:j+3] * kernel)

        return result

    grad_x = convolve2d(image_norm, sobel_x)
    grad_y = convolve2d(image_norm, sobel_y)
    gradient_magnitude = np.sqrt(grad_x**2 + grad_y**2)

    print("Analyse de gradient terminée")

    # 4. Segmentation par régions
    # K-means simplifié pour segmentation
    def kmeans_segmentation(data, k=3, max_iter=10):
        # Données aplaties
        flat_data = data.reshape(-1, 1)

        # Centres initiaux
        centers = np.linspace(np.min(flat_data), np.max(flat_data), k).reshape(-1, 1)

        for _ in range(max_iter):
            # Assignation des clusters
            distances = np.abs(flat_data[:, np.newaxis] - centers.T)
            labels = np.argmin(distances, axis=1)

            # Mise à jour des centres
            for i in range(k):
                if np.sum(labels == i) > 0:
                    centers[i] = np.mean(flat_data[labels == i])

        # Reconstruction de l'image segmentée
        segmented = centers[labels].reshape(data.shape)
        return segmented, labels.reshape(data.shape)

    segmented_image, labels = kmeans_segmentation(gradient_magnitude, k=4)

    print("Segmentation par K-means terminée")

    # 5. Mesures de qualité
    print("
Mesures de qualité :")
    print(".4f")
    print(".4f")
    print(".2f")
    print(".2f")

    return {
        'original': image,
        'normalized': image_norm,
        'binary': binary_image,
        'gradient': gradient_magnitude,
        'segmented': segmented_image,
        'labels': labels
    }

# Image de test (dégradé avec bruit)
x, y = np.meshgrid(np.linspace(0, 1, 64), np.linspace(0, 1, 64))
test_image = (x + y) / 2 + 0.1 * np.random.randn(64, 64)
test_image = np.clip(test_image, 0, 1)

processed = advanced_image_processing(test_image)

print("
Traitement d'image terminé")
print(f"Images générées : {list(processed.keys())}")
```

---

## 🎉 CONCLUSION

**Les opérations vectorielles sont le cœur de la puissance de NumPy.** Elles permettent de remplacer les boucles lentes par des calculs optimisés qui exploitent pleinement le matériel moderne.

**Règle d'or :**
- **Vectorisez toujours** quand c'est possible
- **Utilisez le broadcasting** pour les opérations compatibles
- **Préférez les vues** aux copies pour économiser la mémoire
- **Profilez** pour identifier les goulots d'étranglement

---

## 📋 POINTS CLÉS À RETENIR

### **Opérations de Base :**
✅ **+ - * /** : Arithmétiques élément par élément
✅ **np.sin(), np.cos()** : Fonctions trigonométriques vectorielles
✅ **np.exp(), np.log()** : Fonctions exponentielles et logarithmiques
✅ **np.sqrt(), np.square()** : Racines et puissances

### **Opérations Avancées :**
✅ **np.diff()** : Différences finies
✅ **np.cumsum(), np.cumprod()** : Sommes et produits cumulés
✅ **np.where()** : Sélection conditionnelle
✅ **Broadcasting** : Extension automatique des dimensions

### **Performance :**
✅ **10-100x plus rapide** que les boucles Python
✅ **Vectorisation automatique** pour toutes les fonctions
✅ **Optimisations BLAS** pour les gros calculs
✅ **Parallélisation** sur les CPU modernes

### **Applications :**
✅ **Traitement d'images** : Filtres, seuillage, segmentation
✅ **Analyse financière** : Rendements, volatilité, ratios
✅ **Simulation physique** : Particules, champs, ondes
✅ **Machine Learning** : Normalisation, distance, métriques

### **Bonnes Pratiques :**
✅ **Éviter les boucles** explicites quand possible
✅ **Utiliser le broadcasting** pour les opérations compatibles
✅ **Préférer les opérations in-place** (+=, *=, etc.)
✅ **Profiler le code** pour identifier les optimisations
✅ **Documenter les opérations** complexes avec des commentaires

### **Débogage :**
✅ **Vérifier les dimensions** avant les opérations
✅ **Utiliser np.allclose()** pour comparer les flottants
✅ **Ajouter des assertions** pour valider les résultats
✅ **Isoler les opérations** problématiques
✅ **Utiliser des données de test** simples pour le débogage
