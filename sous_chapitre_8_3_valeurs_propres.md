# 8.3 Valeurs Propres et Vecteurs Propres : L'analyse spectrale

## Introduction

**Les valeurs propres et vecteurs propres sont des concepts fondamentaux de l'algèbre linéaire.** Ils permettent d'analyser la structure interne des matrices et sont essentiels en analyse de données, mécanique quantique, et apprentissage automatique.

## 🎯 Qu'est-ce qu'une valeur propre ?

**Une valeur propre λ et son vecteur propre v satisfont l'équation : A × v = λ × v**

Cela signifie que le vecteur v est seulement étiré (par λ) quand multiplié par A, sans changer de direction.

### 📝 Définition mathématique :
Pour une matrice A et un scalaire λ :
A × v = λ × v
(A - λ×I) × v = 0

### 💡 Exemples fondamentaux :

```python
import numpy as np

# Matrice simple
A = np.array([[4, -2],
              [1,  1]])

print("Matrice A :")
print(A)

# Calcul des valeurs et vecteurs propres
eigenvalues, eigenvectors = np.linalg.eig(A)

print(f"\nValeurs propres : {eigenvalues}")
print("Vecteurs propres :")
print(eigenvectors)

# Vérification : A × v = λ × v
for i in range(len(eigenvalues)):
    lam = eigenvalues[i]
    v = eigenvectors[:, i]

    Av = A @ v
    lam_v = lam * v

    print(f"\nValeur propre {i+1}: λ = {lam}")
    print(f"A × v = {Av}")
    print(f"λ × v = {lam_v}")
    print(f"Vérification : {np.allclose(Av, lam_v)}")
```

---

## 🎨 **SCHÉMAS MATHÉMATIQUES DÉTAILLÉS**

### 📐 **Schéma 1 : Équation fondamentale A×v = λ×v**

```
VALEUR PROPRE : TRANSFORMATION SANS ROTATION
═══════════════════════════════════════════════════════════════

MATRICE A :            VECTEUR v :           VALEUR λ :
┌───┬───┐               ┌───┐                 ┌───┐
│ 4 │-2 │               │ x │                 │ 3 │
├───┼───┤    ×          ├───┤      =          └───┘
│ 1 │ 1 │               │ y │
└───┴───┘               └───┘

ÉQUATION DÉVELOPPÉE :
┌───┬───┐   ┌───┐     ┌───┬───┐   ┌───┐
│ 4 │-2 │ × │ x │  =  │ 3 │ 0 │ × │ x │
├───┼───┤   ├───┤     ├───┼───┤   ├───┤
│ 1 │ 1 │   │ y │     │ 0 │ 3 │   │ y │
└───┴───┘   └───┘     └───┴───┘   └───┘

FORMA POLYNOMIALE : det(A - λ×I) = 0
(A - λ×I)×v = 0 (système homogène)
```

### 📐 **Schéma 2 : Visualisation géométrique**

```
INTERPRÉTATION GÉOMÉTRIQUE :
═══════════════════════════════════════════════════════════════

VECTEUR ORIGINAL v :   APRÈS A×v = λ×v :
┌───┐                  ┌───┐
│ 1 │                  │ 3 │  ← Étiré par λ=3
├───┼───┐   ┌───┬───┐  ├───┼───┐   ┌───┐
│ 0 │ → │ 4 │-2 │ → │ 1 │ → │ 3 │ = 3×│ 1 │
└───┘   ├───┼───┤  └───┘   └───┼───┘   ├───┼───┤
        │ 1 │ 1 │             │ 0 │     │ 0 │ 0 │
        └───┴───┘             └───┘     └───┴───┘

CARACTÉRISTIQUES :
• Même direction : angle = 0°
• Étirement seulement : |λ| > 1 = agrandissement
• λ < 0 = retournement + étirement
• λ = 0 = projection nulle
```

### 📐 **Schéma 3 : Décomposition spectrale**

```
DÉCOMPOSITION SPECTRALE : A = Q × Λ × Q⁻¹
═══════════════════════════════════════════════════════════════

MATRICE A :           MATRICE Q (vecteurs propres) :
┌───┬───┐             ┌─────┬─────┐
│ 4 │-2 │             │0.894│0.707│
├───┼───┤             ├─────┼─────┤
│ 1 │ 1 │             │0.447│-0.707│
└───┴───┘             └─────┴─────┘

DIAGONALE Λ :         VÉRIFICATION A×Q = Q×Λ :
┌───┬───┐             ┌───┬───┐   ┌─────┬─────┐   ┌─────┬─────┐
│ 3 │ 0 │             │ 4 │-2 │ × │0.894│0.707│ = │2.683│0.707│
├───┼───┤             ├───┼───┤   ├───┼───┤   ├───┼───┤
│ 0 │ 2 │             │ 1 │ 1 │   │0.447│-0.707│ │1.342│-1.414│
└───┴───┘             └───┴───┘   └─────┴─────┘   └─────┴─────┘

PROPRIÉTÉS :
• Q est orthogonale (Q⁻¹ = Qᵀ)
• Λ est diagonale avec valeurs propres
• Reconstruction parfaite : Q×Λ×Q⁻¹ = A
```

### 📐 **Schéma 4 : Applications pratiques**

```
ANALYSE EN COMPOSANTES PRINCIPALES (PCA) :
═══════════════════════════════════════════════════════════════

DONNÉES BRUTES :       MATRICE DE COVARIANCE Σ :
(X₁, X₂, X₃)           ┌───┬───┬───┐
                       │1.0│0.8│0.3│
                       ├───┼───┼───┤
                       │0.8│1.0│0.5│
                       ├───┼───┼───┤
                       │0.3│0.5│1.0│
                       └───┴───┘

VALEURS PROPRES :      VECTEURS PROPRES (AXES PRINCIPAUX) :
λ₁ = 2.1 (73%)         PC₁ = [0.7, 0.6, 0.4]  ← Direction principale
λ₂ = 0.8 (22%)         PC₂ = [-0.4, 0.8, -0.4] ← Direction secondaire
λ₃ = 0.1 (5%)          PC₃ = [0.6, -0.1, -0.8] ← Direction mineure

PROJECTION : X × PCᵀ donne les nouvelles coordonnées
```

### 📐 **Schéma 5 : Systèmes physiques**

```
OSCILLATEUR HARMONIQUE QUANTIQUE :
═══════════════════════════════════════════════════════════════

HAMILTONIEN H :        FONCTIONS D'ONDE ψₙ :
(Masse + Ressort)      ┌─────────────┐
                       │ ψ₀(x) = e⁻ˣ²│ ← État fondamental
                       ├─────────────┤
                       │ ψ₁(x) = x×e⁻ˣ²│ ← Premier excité
                       ├─────────────┤
                       │ ψ₂(x) = (2x²-1)×e⁻ˣ²│
                       └─────────────┘

ÉQUATION : H × ψₙ = Eₙ × ψₙ

ÉNERGIES : Eₙ = (n + ½)×ℏ×ω
VALEURS PROPRES : 0.5, 1.5, 2.5, ... (en unités ℏω)
```

---

## 🔍 Interprétation géométrique

### **Transformation des vecteurs propres**

```python
# Visualisation de la transformation
v1 = eigenvectors[:, 0]
v2 = eigenvectors[:, 1]

print("Vecteur propre 1 :", v1)
print("Vecteur propre 2 :", v2)

# Application de la matrice
Av1 = A @ v1
Av2 = A @ v2

print("\nAprès transformation A :")
print("A × v1 =", Av1)
print("A × v2 =", Av2)

# Facteurs d'échelle
scale1 = eigenvalues[0]
scale2 = eigenvalues[1]

print(f"\nFacteurs d'échelle :")
print(f"v1 est multiplié par {scale1}")
print(f"v2 est multiplié par {scale2}")

# Les vecteurs propres gardent leur direction !
direction_preserved_1 = np.allclose(Av1 / np.linalg.norm(Av1), v1 / np.linalg.norm(v1))
direction_preserved_2 = np.allclose(Av2 / np.linalg.norm(Av2), v2 / np.linalg.norm(v2))

print(f"\nDirection préservée pour v1 : {direction_preserved_1}")
print(f"Direction préservée pour v2 : {direction_preserved_2}")
```

### **Base des vecteurs propres**

```python
# Les vecteurs propres forment-ils une base ?
print("Matrice des vecteurs propres :")
print(eigenvectors)

# Vérification : matrice inversible (déterminant ≠ 0)
det_P = np.linalg.det(eigenvectors)
print(f"\nDéterminant de P : {det_P}")
print(f"Vecteurs propres forment une base : {det_P != 0}")

# Diagonalisation : A = P × D × P^(-1)
D = np.diag(eigenvalues)
P = eigenvectors
P_inv = np.linalg.inv(P)

print("\nMatrice diagonale D :")
print(D)

# Reconstruction
A_reconstructed = P @ D @ P_inv
print("\nReconstruction A = P × D × P^(-1) :")
print(A_reconstructed)
print(f"Reconstruction réussie : {np.allclose(A, A_reconstructed)}")
```

## 📊 Applications en analyse de données

### **1️⃣ Analyse en Composantes Principales (ACP)**

```python
def pca_analysis(data, n_components=None):
    """Analyse en Composantes Principales"""

    # Centrage des données
    data_centered = data - np.mean(data, axis=0)

    # Matrice de covariance
    cov_matrix = np.cov(data_centered.T)

    print("Matrice de covariance :")
    print(cov_matrix)

    # Valeurs et vecteurs propres
    eigenvalues, eigenvectors = np.linalg.eig(cov_matrix)

    # Tri par valeurs propres décroissantes
    sorted_idx = np.argsort(eigenvalues)[::-1]
    eigenvalues = eigenvalues[sorted_idx]
    eigenvectors = eigenvectors[:, sorted_idx]

    print(f"\nValeurs propres (variance) : {eigenvalues}")

    # Variance expliquée
    total_variance = np.sum(eigenvalues)
    explained_variance_ratio = eigenvalues / total_variance

    print(f"Variance expliquée par composante : {explained_variance_ratio}")
    print(f"Variance cumulée : {np.cumsum(explained_variance_ratio)}")

    # Sélection du nombre de composantes
    if n_components is None:
        # Règle de Kaiser : garder λ > 1
        n_components = np.sum(eigenvalues > 1)

    print(f"\nNombre de composantes sélectionnées : {n_components}")

    # Composantes principales
    principal_components = eigenvectors[:, :n_components]

    # Projection des données
    data_pca = data_centered @ principal_components

    return data_pca, principal_components, explained_variance_ratio

# Données 2D simulées
np.random.seed(42)
data_2d = np.random.multivariate_normal([0, 0], [[2, 1.5], [1.5, 1]], 200)

print("=== ANALYSE EN COMPOSANTES PRINCIPALES ===")
pca_result, components, variance_ratio = pca_analysis(data_2d)

print(f"\nDonnées originales shape : {data_2d.shape}")
print(f"Données PCA shape : {pca_result.shape}")
print(f"Composantes principales :")
print(components)
```

### **2️⃣ Analyse de stabilité de systèmes**

```python
def analyze_system_stability(A_matrix):
    """Analyse la stabilité d'un système linéaire"""

    # Calcul des valeurs propres
    eigenvalues, eigenvectors = np.linalg.eig(A_matrix)

    print("Matrice du système A :")
    print(A_matrix)
    print(f"\nValeurs propres : {eigenvalues}")

    # Critère de stabilité pour systèmes continus
    # Toutes les parties réelles doivent être négatives
    real_parts = np.real(eigenvalues)
    imag_parts = np.imag(eigenvalues)

    print(f"Parties réelles : {real_parts}")
    print(f"Parties imaginaires : {imag_parts}")

    # Classification des modes
    stable_modes = real_parts < 0
    unstable_modes = real_parts > 0
    oscillatory_modes = (real_parts == 0) & (imag_parts != 0)
    critical_modes = (real_parts == 0) & (imag_parts == 0)

    print("
Classification des modes :")
    print(f"Modes stables : {np.sum(stable_modes)}")
    print(f"Modes instables : {np.sum(unstable_modes)}")
    print(f"Modes oscillatoires : {np.sum(oscillatory_modes)}")
    print(f"Modes critiques : {np.sum(critical_modes)}")

    # Système globalement stable ?
    is_stable = np.all(real_parts <= 0)
    print(f"\nSystème stable : {is_stable}")

    if not is_stable:
        print("Modes instables aux indices :", np.where(real_parts > 0)[0])

    return is_stable, eigenvalues, eigenvectors

# Exemple : système masse-ressort-amortisseur
# Équation : mÿ + cẏ + kx = 0
# Paramètres
m = 1.0    # masse
c = 0.5    # amortissement
k = 4.0    # raideur

# Matrice d'état
A_system = np.array([[0, 1],
                     [-k/m, -c/m]])

stability, eigenvals, eigenvecs = analyze_system_stability(A_system)

if stability:
    print("\n✅ Le système converge vers l'équilibre")
else:
    print("\n❌ Le système diverge (instable)")
```

### **3️⃣ Décomposition spectrale**

```python
def spectral_decomposition(A):
    """Décomposition spectrale d'une matrice"""

    # Calcul des valeurs et vecteurs propres
    eigenvalues, eigenvectors = np.linalg.eig(A)

    print("Matrice A :")
    print(A)

    # Tri par valeurs absolues décroissantes
    sorted_idx = np.argsort(np.abs(eigenvalues))[::-1]
    eigenvalues = eigenvalues[sorted_idx]
    eigenvectors = eigenvectors[:, sorted_idx]

    print(f"\nValeurs propres : {eigenvalues}")
    print("Vecteurs propres :")
    print(eigenvectors)

    # Reconstruction spectrale : A = Σ λᵢ vᵢ vᵢ^T
    A_reconstructed = np.zeros_like(A, dtype=complex)

    for i in range(len(eigenvalues)):
        lam = eigenvalues[i]
        v = eigenvectors[:, i]

        # Contribution du mode i
        outer_product = np.outer(v, v.conj())
        A_reconstructed += lam * outer_product

    print("
Reconstruction spectrale :")
    print(A_reconstructed.real)
    print(f"Reconstruction réussie : {np.allclose(A, A_reconstructed.real)}")

    return eigenvalues, eigenvectors

# Matrice symétrique (cas idéal pour décomposition spectrale)
A_symmetric = np.array([[4, 2, 1],
                        [2, 5, 3],
                        [1, 3, 6]])

eigenvals, eigenvecs = spectral_decomposition(A_symmetric)
```

## 🔄 Valeurs propres complexes

### **Matrice avec valeurs propres complexes**

```python
# Matrice avec valeurs propres complexes
A_complex = np.array([[0, -1],
                      [1,  0]])  # Matrice de rotation

print("Matrice de rotation (90°) :")
print(A_complex)

eigenvalues, eigenvectors = np.linalg.eig(A_complex)

print(f"\nValeurs propres complexes : {eigenvalues}")
print(f"Parties réelles : {np.real(eigenvalues)}")
print(f"Parties imaginaires : {np.imag(eigenvalues)}")

# Valeurs propres : i et -i (rotation pure)
print("\nInterprétation : rotation sans dilatation")

# Vérification avec un vecteur
v = eigenvectors[:, 0]
Av = A_complex @ v
lam_v = eigenvalues[0] * v

print(f"\nVecteur propre : {v}")
print(f"A × v = {Av}")
print(f"λ × v = {lam_v}")
print(f"Vérification : {np.allclose(Av, lam_v)}")
```

### **Interprétation géométrique des valeurs propres complexes**

```python
# Analyse des valeurs propres complexes
for i, lam in enumerate(eigenvalues):
    real_part = np.real(lam)
    imag_part = np.imag(lam)

    print(f"\nValeur propre {i+1}: {lam}")

    if imag_part == 0:
        print("  → Transformation pure : dilatation par", real_part)
    elif real_part == 0:
        print("  → Rotation pure d'angle", np.angle(lam) * 180/np.pi, "degrés")
    else:
        magnitude = np.abs(lam)
        angle = np.angle(lam) * 180/np.pi
        print(f"  → Rotation + dilatation : facteur {magnitude}, angle {angle}°")

        if real_part > 0:
            print("    Spirale expansive")
        elif real_part < 0:
            print("    Spirale contractante")
        else:
            print("    Cercle (rotation pure)")
```

## 📈 Méthodes avancées

### **Décomposition SVD (Singular Value Decomposition)**

```python
def svd_analysis(matrix):
    """Analyse par décomposition SVD"""

    print("Matrice originale :")
    print(matrix)

    # Décomposition SVD : A = U × S × V^T
    U, s, Vt = np.linalg.svd(matrix)

    print(f"\nDécomposition SVD : A = U × S × V^T")
    print(f"U shape : {U.shape}")
    print(f"Vt shape : {Vt.shape}")
    print(f"Valeurs singulières : {s}")

    # Reconstruction de la matrice S
    S = np.zeros(matrix.shape)
    np.fill_diagonal(S, s)

    # Reconstruction complète
    A_reconstructed = U @ S @ Vt
    print("
Reconstruction SVD :")
    print(A_reconstructed)
    print(f"Reconstruction réussie : {np.allclose(matrix, A_reconstructed)}")

    # Rang de la matrice
    rank = np.sum(s > 1e-10)  # Valeurs singulières non nulles
    print(f"\nRang de la matrice : {rank}")

    # Condition number
    if s[0] > 0:
        cond_num = s[0] / s[-1]
        print(f"Condition number : {cond_num}")

    return U, s, Vt

# Exemple avec matrice rectangulaire
A_rect = np.array([[1, 2, 3],
                   [4, 5, 6]])

U, s, Vt = svd_analysis(A_rect)

# Compression par SVD
k = 1  # Garder seulement la première valeur singulière
A_compressed = U[:, :k] @ np.diag(s[:k]) @ Vt[:k, :]
print("
Compression SVD (k=1) :")
print(A_compressed)
```

### **Algorithme de Jacobi pour matrices symétriques**

```python
def jacobi_eigenvalue_algorithm(A, max_iterations=100, tolerance=1e-10):
    """Algorithme de Jacobi pour valeurs propres (matrices symétriques)"""

    n = A.shape[0]
    A_current = A.copy()
    eigenvectors = np.eye(n)

    for iteration in range(max_iterations):
        # Trouver l'élément hors-diagonal le plus grand
        max_val = 0
        p, q = 0, 1

        for i in range(n):
            for j in range(i+1, n):
                if abs(A_current[i, j]) > max_val:
                    max_val = abs(A_current[i, j])
                    p, q = i, j

        # Critère d'arrêt
        if max_val < tolerance:
            break

        # Rotation de Jacobi
        theta = 0.5 * np.arctan2(2 * A_current[p, q],
                                A_current[p, p] - A_current[q, q])

        cos_theta = np.cos(theta)
        sin_theta = np.sin(theta)

        # Mise à jour de la matrice
        A_new = A_current.copy()

        # Éléments diagonaux
        A_new[p, p] = A_current[p, p] * cos_theta**2 + A_current[q, q] * sin_theta**2 + 2 * A_current[p, q] * cos_theta * sin_theta
        A_new[q, q] = A_current[q, q] * cos_theta**2 + A_current[p, p] * sin_theta**2 - 2 * A_current[p, q] * cos_theta * sin_theta

        # Éléments hors-diagonaux
        A_new[p, q] = 0
        A_new[q, p] = 0

        # Mise à jour des autres éléments
        for r in range(n):
            if r != p and r != q:
                A_new[r, p] = A_current[r, p] * cos_theta + A_current[r, q] * sin_theta
                A_new[p, r] = A_new[r, p]

                A_new[r, q] = A_current[r, q] * cos_theta - A_current[r, p] * sin_theta
                A_new[q, r] = A_new[r, q]

        A_current = A_new

        # Mise à jour des vecteurs propres
        eigenvectors_new = eigenvectors.copy()
        for r in range(n):
            eigenvectors_new[r, p] = eigenvectors[r, p] * cos_theta + eigenvectors[r, q] * sin_theta
            eigenvectors_new[r, q] = eigenvectors[r, q] * cos_theta - eigenvectors[r, p] * sin_theta

        eigenvectors = eigenvectors_new

    # Extraction des valeurs propres (diagonale)
    eigenvalues = np.diag(A_current)

    return eigenvalues, eigenvectors

# Test avec matrice symétrique
A_sym = np.array([[4, 2, 1],
                  [2, 5, 3],
                  [1, 3, 6]])

print("Matrice symétrique :")
print(A_sym)

eigenvals_jacobi, eigenvecs_jacobi = jacobi_eigenvalue_algorithm(A_sym)

# Comparaison avec np.linalg.eig
eigenvals_numpy, eigenvecs_numpy = np.linalg.eig(A_sym)

print("
Algorithme de Jacobi :")
print(f"Valeurs propres : {np.sort(eigenvals_jacobi)}")

print("
NumPy eig() :")
print(f"Valeurs propres : {np.sort(eigenvals_numpy)}")

print(f"\nRésultats similaires : {np.allclose(np.sort(eigenvals_jacobi), np.sort(eigenvals_numpy))}")
```

## 🚀 Applications avancées

### **Moteur de recherche : PageRank**

```python
def pagerank(transition_matrix, damping_factor=0.85, max_iterations=100, tolerance=1e-8):
    """Algorithme PageRank (valeur propre dominante)"""

    n = transition_matrix.shape[0]

    # Matrice Google : G = d*A + (1-d)/n * ones
    G = damping_factor * transition_matrix + (1 - damping_factor) / n * np.ones((n, n))

    print("Matrice de transition :")
    print(transition_matrix)
    print(f"\nFacteur d'amortissement : {damping_factor}")

    # Méthode de puissance pour trouver le vecteur propre dominant
    # (correspondant à la valeur propre 1)

    # Vecteur initial uniforme
    pagerank_vector = np.ones(n) / n

    for iteration in range(max_iterations):
        new_pagerank = G @ pagerank_vector

        # Normalisation
        new_pagerank = new_pagerank / np.sum(new_pagerank)

        # Critère d'arrêt
        if np.linalg.norm(new_pagerank - pagerank_vector) < tolerance:
            print(f"\nConvergence atteinte à l'itération {iteration}")
            break

        pagerank_vector = new_pagerank

    # Tri par importance décroissante
    sorted_indices = np.argsort(pagerank_vector)[::-1]
    pagerank_sorted = pagerank_vector[sorted_indices]

    return pagerank_vector, sorted_indices

# Exemple avec un petit web (4 pages)
# Liens : 0→1, 0→2, 1→2, 2→0, 3→1
transition_matrix = np.array([
    [0, 0, 1, 0],  # Page 0 pointe vers 2
    [1, 0, 0, 0],  # Page 1 pointe vers 0
    [1, 1, 0, 0],  # Page 2 pointe vers 0,1
    [0, 1, 0, 0]   # Page 3 pointe vers 1
])

# Normalisation (chaque colonne somme à 1)
transition_matrix = transition_matrix / transition_matrix.sum(axis=0)

pagerank_scores, sorted_pages = pagerank(transition_matrix)

print("\n=== PAGE RANK RESULTS ===")
print("Scores PageRank :")
for i, score in enumerate(pagerank_scores):
    print(".4f")

print("\nClassement des pages :")
for rank, page_idx in enumerate(sorted_pages):
    print(".4f")
```

### **Classification d'images par PCA**

```python
def pca_image_classification(train_images, train_labels, test_images, n_components=50):
    """Classification d'images par PCA + kNN"""

    # Aplatissement des images
    n_train, h, w = train_images.shape
    n_test = test_images.shape[0]

    X_train = train_images.reshape(n_train, -1)
    X_test = test_images.reshape(n_test, -1)

    print(f"Images d'entraînement : {n_train} images de {h}x{w}")
    print(f"Images de test : {n_test} images de {h}x{w}")

    # Centrage
    mean_train = np.mean(X_train, axis=0)
    X_train_centered = X_train - mean_train
    X_test_centered = X_test - mean_train

    # PCA
    cov_matrix = np.cov(X_train_centered.T)
    eigenvalues, eigenvectors = np.linalg.eig(cov_matrix)

    # Tri et sélection des composantes
    sorted_idx = np.argsort(eigenvalues)[::-1]
    eigenvalues = eigenvalues[sorted_idx]
    eigenvectors = eigenvectors[:, sorted_idx]

    principal_components = eigenvectors[:, :n_components]

    # Projection
    X_train_pca = X_train_centered @ principal_components
    X_test_pca = X_test_centered @ principal_components

    print(f"\nPCA avec {n_components} composantes")
    print(f"Variance expliquée : {np.sum(eigenvalues[:n_components]) / np.sum(eigenvalues):.3f}")

    # Classification kNN simple
    def knn_predict(test_point, train_data, train_labels, k=5):
        distances = np.linalg.norm(train_data - test_point, axis=1)
        nearest_indices = np.argsort(distances)[:k]
        nearest_labels = train_labels[nearest_indices]
        return np.argmax(np.bincount(nearest_labels))

    # Prédiction
    predictions = []
    for test_point in X_test_pca:
        pred = knn_predict(test_point, X_train_pca, train_labels)
        predictions.append(pred)

    predictions = np.array(predictions)

    # Évaluation
    accuracy = np.mean(predictions == test_labels)
    print(f"\nPrécision de classification : {accuracy:.3f}")

    return predictions, accuracy

# Simulation de données d'images
np.random.seed(42)

# Images simulées (8x8 pixels, 3 classes)
n_train, n_test = 200, 50
h, w = 8, 8

# Génération d'images avec motifs différents par classe
train_images = []
train_labels = []

for label in range(3):
    for _ in range(n_train // 3):
        # Motif de base + bruit
        if label == 0:
            image = np.random.rand(h, w) * 0.5  # Classe 0 : sombre
        elif label == 1:
            image = 0.5 + np.random.rand(h, w) * 0.5  # Classe 1 : moyen
        else:
            image = np.random.rand(h, w)  # Classe 2 : aléatoire

        train_images.append(image)
        train_labels.append(label)

train_images = np.array(train_images)
train_labels = np.array(train_labels)

# Images de test
test_images = []
test_labels = []
for label in range(3):
    for _ in range(n_test // 3):
        if label == 0:
            image = np.random.rand(h, w) * 0.5
        elif label == 1:
            image = 0.5 + np.random.rand(h, w) * 0.5
        else:
            image = np.random.rand(h, w)

        test_images.append(image)
        test_labels.append(label)

test_images = np.array(test_images)
test_labels = np.array(test_labels)

# Classification
predictions, accuracy = pca_image_classification(train_images, train_labels, test_images)

print(f"\nPrédictions pour les 10 premières images de test :")
print(f"Prédites : {predictions[:10]}")
print(f"Réelles  : {test_labels[:10]}")
```

---

## 🎯 GUIDE DE CHOIX : Quelle fonction utiliser ?

### **Choisissez np.linalg.eig() si :**
- Vous voulez toutes les valeurs propres et vecteurs propres
- Votre matrice est carrée générale (pas forcément symétrique)
- Vous avez besoin d'une implémentation robuste

### **Choisissez np.linalg.eigh() si :**
- Votre matrice est symétrique ou hermitienne
- Vous voulez plus de stabilité numérique
- Les valeurs propres sont réelles (cas fréquent)

### **Choisissez l'algorithme de puissance si :**
- Vous voulez seulement la valeur propre dominante
- Votre matrice est très grande (sparse)
- Vous faites du PageRank ou des moteurs de recherche

### **Choisissez SVD si :**
- Vous voulez une décomposition robuste
- Votre matrice peut être rectangulaire
- Vous faites de la compression ou réduction de dimension

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : Matrice non diagonalisable**

```python
# Matrice avec valeur propre multiple mais pas assez de vecteurs propres
A_deficient = np.array([[3, 1],
                        [0, 3]])

eigenvals, eigenvecs = np.linalg.eig(A_deficient)

print("Matrice non diagonalisable :")
print(A_deficient)
print(f"Valeurs propres : {eigenvals}")

# Les vecteurs propres peuvent être complexes ou mal définis
print("Vecteurs propres :")
print(eigenvecs)

# Vérification de la géométrie algébrique
# Valeur propre 3 a multiplicité algébrique 2
# Mais multiplicité géométrique = 1 (un seul vecteur propre)
```

### **Erreur #2 : Précision numérique avec matrices mal conditionnées**

```python
# Matrice presque singulière
A_ill = np.array([[1, 1],
                  [1, 1 + 1e-15]])

eigenvals, eigenvecs = np.linalg.eig(A_ill)

print("Matrice mal conditionnée :")
print(A_ill)
print(f"Valeurs propres : {eigenvals}")

# Condition number élevé indique instabilité numérique
cond_num = np.linalg.cond(A_ill)
print(f"Condition number : {cond_num}")

if cond_num > 1e12:
    print("⚠️ Valeurs propres imprécises !")
```

### **Erreur #3 : Oubli de trier les valeurs propres**

```python
A = np.random.rand(5, 5)
A = A @ A.T  # Rend symétrique positive

eigenvals, eigenvecs = np.linalg.eig(A)

print("Valeurs propres non triées :")
print(eigenvals)

# Tri décroissant
sorted_idx = np.argsort(eigenvals)[::-1]
eigenvals_sorted = eigenvals[sorted_idx]
eigenvecs_sorted = eigenvecs[:, sorted_idx]

print("\nValeurs propres triées :")
print(eigenvals_sorted)

# Maintenant eigenvecs_sorted[:, 0] correspond à eigenvals_sorted[0]
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Analyse vibratoire d'une structure**

```python
def modal_analysis(mass_matrix, stiffness_matrix):
    """Analyse modale d'une structure (calcul des fréquences propres)"""

    print("Matrice de masse M :")
    print(mass_matrix)
    print("\nMatrice de raideur K :")
    print(stiffness_matrix)

    # Problème généralisé : K × φ = ω² × M × φ
    # Où ω sont les pulsations propres, φ les modes propres

    # Solution : résoudre det(K - ω²M) = 0
    # Méthode : diagonaliser M^(-1)K

    # Inversion de la matrice de masse
    M_inv = np.linalg.inv(mass_matrix)

    # Matrice généralisée
    generalized_matrix = M_inv @ stiffness_matrix

    # Valeurs et vecteurs propres
    eigenvals, eigenvecs = np.linalg.eig(generalized_matrix)

    # Fréquences angulaires (racine carrée des valeurs propres)
    frequencies = np.sqrt(np.real(eigenvals))

    # Tri par fréquence croissante
    sorted_idx = np.argsort(frequencies)
    frequencies = frequencies[sorted_idx]
    eigenvecs = eigenvecs[:, sorted_idx]

    print("
Fréquences propres (rad/s) :")
    for i, freq in enumerate(frequencies):
        print(".2f")

    print("\nModes propres (vecteurs propres) :")
    for i in range(len(frequencies)):
        print(f"Mode {i+1} : {eigenvecs[:, i]}")

    return frequencies, eigenvecs

# Exemple : système masse-ressort 2 degrés de liberté
# Masses m1 = m2 = 1 kg
# Raideurs k1 = k2 = 100 N/m

m1 = m2 = 1.0
k1 = k2 = 100.0

# Matrices
M = np.array([[m1, 0],
              [0, m2]])

K = np.array([[k1 + k2, -k2],
              [-k2, k2]])

frequencies, modes = modal_analysis(M, K)

print("
Vérification des modes :")
for i in range(len(frequencies)):
    omega = frequencies[i]
    mode = modes[:, i]

    # Vérification K × φ = ω² × M × φ
    left_side = K @ mode
    right_side = omega**2 * (M @ mode)

    print(".2f")
```

### **Exercice 2 : Quantification en mécanique quantique**

```python
def quantum_harmonic_oscillator_eigenstates(n_max=5):
    """États propres de l'oscillateur harmonique quantique"""

    # En mécanique quantique, les niveaux d'énergie sont E_n = (n + 1/2) ℏω
    # Les fonctions d'onde sont des polynômes d'Hermite

    # Pour simplifier, calculons les valeurs propres de la matrice hamiltonienne discrétisée

    # Paramètres
    hbar = 1.0  # Constante de Planck réduite (unités atomiques)
    omega = 1.0  # Fréquence
    n_points = 100  # Points de discrétisation

    # Grille spatiale
    x_min, x_max = -5, 5
    x = np.linspace(x_min, x_max, n_points)
    dx = x[1] - x[0]

    # Matrice hamiltonienne pour oscillateur harmonique
    # H = - (ℏ²/2m) d²/dx² + (1/2) m ω² x²

    # Approximation par différences finies
    # d²/dx² ≈ (ψ[i+1] - 2ψ[i] + ψ[i-1]) / dx²

    H = np.zeros((n_points, n_points))

    # Terme cinétique : - (ℏ²/2m) d²/dx²
    for i in range(1, n_points - 1):
        H[i, i-1] = -hbar**2 / (2 * dx**2)
        H[i, i] = hbar**2 / dx**2  # - (-ℏ²/2m) * (-2/dx²) = ℏ²/2m * 2/dx²
        H[i, i+1] = -hbar**2 / (2 * dx**2)

    # Terme potentiel : (1/2) m ω² x²
    for i in range(n_points):
        H[i, i] += 0.5 * omega**2 * x[i]**2

    # Conditions aux limites (ψ = 0 aux bords)
    H[0, :] = H[-1, :] = 0
    H[:, 0] = H[:, -1] = 0
    H[0, 0] = H[-1, -1] = 1  # Pour éviter singularité

    # Calcul des états propres
    eigenenergies, eigenstates = np.linalg.eigh(H)

    # Les n_max premiers niveaux
    eigenenergies = eigenenergies[:n_max]
    eigenstates = eigenstates[:, :n_max]

    print("=== OSCILLATEUR HARMONIQUE QUANTIQUE ===")
    print(f"Fréquence ω = {omega}")
    print(f"Constante ℏ = {hbar}")

    print("
Niveaux d'énergie calculés :")
    theoretical_energies = [(n + 0.5) * hbar * omega for n in range(n_max)]

    for n in range(n_max):
        calculated = eigenenergies[n]
        theoretical = theoretical_energies[n]
        error = abs(calculated - theoretical) / theoretical * 100

        print(".6f")

    # Visualisation des fonctions d'onde
    print("
Premiers états propres :")
    for n in range(min(3, n_max)):
        print(f"\nÉtat n={n} :")
        wavefunction = eigenstates[:, n]
        # Normalisation
        norm = np.sqrt(np.sum(np.abs(wavefunction)**2) * dx)
        wavefunction_normalized = wavefunction / norm

        print(f"Énergie : {eigenenergies[n]:.6f}")
        print("Fonction d'onde (premiers points) :")
        print(f"  x = {x[:5]}")
        print(f"  ψ = {wavefunction_normalized[:5]}")

    return eigenenergies, eigenstates

# Calcul des états propres
energies, states = quantum_harmonic_oscillator_eigenstates(n_max=5)
```

### **Exercice 3 : Compression d'images par analyse spectrale**

```python
def spectral_image_compression(image, compression_ratio=0.1):
    """Compression d'image par analyse spectrale"""

    print(f"Image originale shape : {image.shape}")

    if len(image.shape) == 3:  # Image couleur
        compressed_channels = []

        for channel in range(3):
            channel_data = image[:, :, channel]

            # Analyse spectrale 2D (FFT)
            fft_image = np.fft.fft2(channel_data)
            fft_shifted = np.fft.fftshift(fft_image)

            # Masque pour garder seulement les basses fréquences
            rows, cols = fft_shifted.shape
            crow, ccol = rows // 2, cols // 2

            # Rayon du masque (pourcentage des fréquences gardées)
            radius = int(min(rows, cols) * np.sqrt(compression_ratio) / 2)

            # Création du masque circulaire
            y, x = np.ogrid[:rows, :cols]
            mask = (x - ccol)**2 + (y - crow)**2 <= radius**2

            # Application du masque
            fft_filtered = fft_shifted * mask

            # Reconstruction
            fft_ishifted = np.fft.ifftshift(fft_filtered)
            reconstructed_channel = np.fft.ifft2(fft_ishifted)
            reconstructed_channel = np.real(reconstructed_channel)

            compressed_channels.append(reconstructed_channel)

        compressed_image = np.stack(compressed_channels, axis=2)
        compressed_image = np.clip(compressed_image, 0, 255).astype(np.uint8)

    else:  # Image en niveaux de gris
        # FFT 2D
        fft_image = np.fft.fft2(image)
        fft_shifted = np.fft.fftshift(fft_image)

        # Tri des coefficients par amplitude
        magnitude = np.abs(fft_shifted)
        threshold = np.percentile(magnitude, (1 - compression_ratio) * 100)

        # Seuillage
        fft_filtered = fft_shifted * (magnitude > threshold)

        # Reconstruction
        fft_ishifted = np.fft.ifftshift(fft_filtered)
        compressed_image = np.fft.ifft2(fft_ishifted)
        compressed_image = np.real(compressed_image)
        compressed_image = np.clip(compressed_image, 0, 255).astype(np.uint8)

    # Calcul du taux de compression
    original_size = image.nbytes
    compressed_size = compressed_image.nbytes

    # Erreur quadratique moyenne
    mse = np.mean((image.astype(float) - compressed_image.astype(float))**2)
    psnr = 20 * np.log10(255 / np.sqrt(mse))

    print(f"Image compressée shape : {compressed_image.shape}")
    print(".2f")
    print(".2f")
    print(".2f")

    return compressed_image, psnr

# Test avec une image simulée
np.random.seed(42)

# Image synthétique avec motifs périodiques
rows, cols = 64, 64
x = np.linspace(0, 4*np.pi, cols)
y = np.linspace(0, 4*np.pi, rows)
X, Y = np.meshgrid(x, y)

# Motif : somme de sinusoïdes
synthetic_image = (50 + 30 * np.sin(X) +
                   20 * np.sin(2*Y) +
                   10 * np.sin(3*X + 2*Y) +
                   5 * np.random.randn(rows, cols))

synthetic_image = np.clip(synthetic_image, 0, 255).astype(np.uint8)

print("=== COMPRESSION SPECTRALE D'IMAGE ===")
print(f"Image synthétique : {synthetic_image.shape}")

# Différents niveaux de compression
compression_ratios = [0.9, 0.5, 0.1, 0.05]

for ratio in compression_ratios:
    compressed, psnr = spectral_image_compression(synthetic_image, ratio)
    print(".0f")
```

---

## 🎉 CONCLUSION

**Les valeurs propres et vecteurs propres sont au cœur de l'analyse spectrale** en algèbre linéaire. Ils permettent de comprendre la structure interne des matrices et sont essentiels dans de nombreux domaines scientifiques.

**Règle d'or :**
- **np.linalg.eig()** pour l'analyse générale
- **np.linalg.eigh()** pour les matrices symétriques
- **Algorithme de puissance** pour la valeur propre dominante
- **SVD** pour les matrices rectangulaires

---

## 📋 POINTS CLÉS À RETENIR

### **Valeurs propres :**
✅ **A × v = λ × v** : définition fondamentale
✅ **np.linalg.eig()** : calcul général
✅ **np.linalg.eigh()** : matrices symétriques
✅ **Valeurs complexes** : rotations dans le plan complexe

### **Interprétation géométrique :**
✅ **Direction préservée** : v reste dans la même direction
✅ **Échelle modifiée** : v multiplié par λ
✅ **Base privilégiée** : décomposition spectrale
✅ **Diagonalisation** : A = P × D × P^(-1)

### **Applications :**
✅ **ACP** : réduction de dimension
✅ **Stabilité** : analyse de systèmes dynamiques
✅ **PageRank** : classement web
✅ **Compression** : SVD pour images
✅ **Quantique** : états stationnaires

### **Bonnes pratiques :**
✅ **Vérifier symétrie** pour utiliser eigh()
✅ **Trier valeurs propres** par importance
✅ **Gérer précision** avec matrices mal conditionnées
✅ **Utiliser SVD** pour robustesse
✅ **Normaliser vecteurs propres** si nécessaire

### **Performance :**
✅ **eigh()** : 2x plus rapide que eig() pour matrices symétriques
✅ **Algorithme de puissance** : efficace pour grandes matrices
✅ **SVD** : stable numériquement
✅ **Préconditionnement** : améliore convergence
