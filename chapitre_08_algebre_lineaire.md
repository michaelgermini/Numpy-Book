# Chapitre 8 : Algèbre linéaire

## 8.1 Produit matriciel

### Produit matriciel avec @ et np.dot()
```python
import numpy as np

# Matrices d'exemple
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("Matrice A :")
print(A)
print("Matrice B :")
print(B)

# Produit matriciel avec @
C1 = A @ B
print("A @ B :")
print(C1)

# Produit matriciel avec np.dot()
C2 = np.dot(A, B)
print("np.dot(A, B) :")
print(C2)

# Vérification
print("Résultats identiques :", np.array_equal(C1, C2))
```

### np.matmul() et différences avec np.dot()
```python
# Pour matrices 2D
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("Matrice A :", A.shape)
print("Matrice B :", B.shape)

# Tous équivalents pour matrices 2D
print("A @ B :", A @ B)
print("np.dot(A, B) :", np.dot(A, B))
print("np.matmul(A, B) :", np.matmul(A, B))

# Pour tableaux 3D+
A_3d = np.random.rand(2, 3, 4)
B_3d = np.random.rand(2, 4, 5)

print("A_3d shape :", A_3d.shape)
print("B_3d shape :", B_3d.shape)

# np.dot() traite comme 1D pour dimensions > 2
# print("np.dot(A_3d, B_3d) :", np.dot(A_3d, B_3d).shape)  # Erreur

# np.matmul() et @ gèrent correctement les dimensions supérieures
print("np.matmul(A_3d, B_3d) shape :", np.matmul(A_3d, B_3d).shape)
```

### Produit vectoriel et autres produits
```python
# Produit scalaire (dot product)
v1 = np.array([1, 2, 3])
v2 = np.array([4, 5, 6])

dot_product = np.dot(v1, v2)
print("Produit scalaire :", dot_product)

# Vérification manuelle
manual_dot = np.sum(v1 * v2)
print("Vérification manuelle :", manual_dot)

# Produit vectoriel (cross product)
cross_product = np.cross(v1, v2)
print("Produit vectoriel :", cross_product)

# Produit extérieur
outer_product = np.outer(v1, v2)
print("Produit extérieur :")
print(outer_product)
```

## 8.2 Déterminant et inverse

### Calcul du déterminant
```python
# Matrice 2x2
A = np.array([[4, 2], [3, 1]])
det_A = np.linalg.det(A)
print("Matrice A :")
print(A)
print("Déterminant de A :", det_A)

# Matrice 3x3
B = np.array([[1, 2, 3], [0, 1, 4], [5, 6, 0]])
det_B = np.linalg.det(B)
print("Matrice B :")
print(B)
print("Déterminant de B :", det_B)

# Propriétés du déterminant
C = np.array([[2, 0], [0, 3]])
print("Matrice diagonale C :", C)
print("Déterminant de C :", np.linalg.det(C))
print("Produit des éléments diagonaux :", 2 * 3)
```

### Matrice inverse
```python
# Matrice carrée inversible
A = np.array([[4, 2], [3, 1]])
print("Matrice A :")
print(A)

# Calcul de l'inverse
A_inv = np.linalg.inv(A)
print("Inverse de A :")
print(A_inv)

# Vérification : A @ A_inv devrait donner l'identité
identity_check = A @ A_inv
print("A @ A_inv (devrait être identité) :")
print(identity_check)
print("Est proche de l'identité :", np.allclose(identity_check, np.eye(2)))

# Résolution de système d'équations
b = np.array([11, 8])
x = A_inv @ b
print("Solution de A @ x = b :", x)
print("Vérification :", A @ x)
```

### Pseudo-inverse (pour matrices non carrées)
```python
# Matrice rectangulaire
A = np.array([[1, 2], [3, 4], [5, 6]])
print("Matrice rectangulaire A :", A.shape)
print(A)

# Pseudo-inverse
A_pinv = np.linalg.pinv(A)
print("Pseudo-inverse shape :", A_pinv.shape)
print("Pseudo-inverse :")
print(A_pinv)

# Propriétés de la pseudo-inverse
print("A @ A_pinv @ A ≈ A :", np.allclose(A, A @ A_pinv @ A))
print("A_pinv @ A @ A_pinv ≈ A_pinv :", np.allclose(A_pinv, A_pinv @ A @ A_pinv))
```

## 8.3 Valeurs propres

### Calcul des valeurs propres et vecteurs propres
```python
# Matrice d'exemple
A = np.array([[4, -2], [1, 1]])
print("Matrice A :")
print(A)

# Valeurs propres et vecteurs propres
eigenvalues, eigenvectors = np.linalg.eig(A)

print("Valeurs propres :", eigenvalues)
print("Vecteurs propres :")
print(eigenvectors)

# Vérification : A @ v = λ * v
for i in range(len(eigenvalues)):
    lam = eigenvalues[i]
    v = eigenvectors[:, i]
    Av = A @ v
    lam_v = lam * v
    print(f"Valeur propre {i+1}: {lam}")
    print(f"A @ v{lam} ≈ λ * v{lam} :", np.allclose(Av, lam_v))
    print()
```

### Diagonalisation
```python
A = np.array([[4, -2], [1, 1]])
eigenvals, eigenvecs = np.linalg.eig(A)

print("Matrice A :")
print(A)
print("Valeurs propres :", eigenvals)
print("Matrice des vecteurs propres :")
print(eigenvecs)

# Matrice diagonale des valeurs propres
D = np.diag(eigenvals)
print("Matrice diagonale D :")
print(D)

# Vérification de la diagonalisation : A = P @ D @ P^(-1)
P = eigenvecs
P_inv = np.linalg.inv(P)

A_reconstructed = P @ D @ P_inv
print("A reconstruite :")
print(A_reconstructed)
print("Reconstruction réussie :", np.allclose(A, A_reconstructed))
```

### Applications pratiques
```python
# Analyse de covariance (ACP simplifiée)
np.random.seed(42)
data = np.random.multivariate_normal([0, 0], [[1, 0.8], [0.8, 1]], 100)

# Matrice de covariance
cov_matrix = np.cov(data.T)
print("Matrice de covariance :")
print(cov_matrix)

# Valeurs et vecteurs propres
eigenvals, eigenvecs = np.linalg.eig(cov_matrix)
print("Valeurs propres :", eigenvals)
print("Vecteurs propres (composantes principales) :")
print(eigenvecs)

# Pourcentage de variance expliquée
total_variance = np.sum(eigenvals)
explained_variance_ratio = eigenvals / total_variance
print("Variance expliquée par composante :", explained_variance_ratio)
```

### Décomposition SVD (Singular Value Decomposition)
```python
# Matrice rectangulaire
A = np.array([[1, 2, 3], [4, 5, 6]])
print("Matrice A :", A.shape)
print(A)

# Décomposition SVD : A = U @ S @ V^T
U, s, Vt = np.linalg.svd(A)

print("Matrice U :", U.shape)
print(U)
print("Valeurs singulières s :", s)
print("Matrice Vt :", Vt.shape)
print(Vt)

# Reconstruction de la matrice diagonale S
S = np.zeros(A.shape)
np.fill_diagonal(S, s)

# Reconstruction
A_reconstructed = U @ S @ Vt
print("Reconstruction SVD :")
print(A_reconstructed)
print("Reconstruction réussie :", np.allclose(A, A_reconstructed))
```

## Exercices pratiques

### Exercice 8.1 : Produit matriciel
- Comparez les performances de @, np.dot(), np.matmul()
- Testez avec différentes dimensions de matrices
- Implémentez le produit matriciel à la main pour vérifier

### Exercice 8.2 : Déterminant et inverse
- Calculez déterminants de matrices de différentes tailles
- Vérifiez quand une matrice n'est pas inversible (det = 0)
- Résolvez des systèmes d'équations linéaires

### Exercice 8.3 : Valeurs propres
- Calculez valeurs propres et vecteurs propres
- Vérifiez les propriétés : A @ v = λ * v
- Implémentez la diagonalisation

### Exercice 8.4 : Applications pratiques
- Implémentez une ACP simple avec NumPy
- Utilisez SVD pour la compression d'images
- Résolvez des problèmes de moindres carrés

### Exercice 8.5 : Décomposition matricielle
- Comparez eig() et svd()
- Utilisez les décompositions pour résoudre des problèmes
- Implémentez une fonction de réduction de dimension

## Points clés à retenir

✅ @ est l'opérateur recommandé pour le produit matriciel
✅ np.linalg.det() calcule le déterminant, np.linalg.inv() l'inverse
✅ np.linalg.eig() retourne valeurs et vecteurs propres
✅ np.linalg.svd() effectue la décomposition en valeurs singulières
✅ La pseudo-inverse étend l'inverse aux matrices rectangulaires
✅ Les valeurs propres sont utilisées en ACP et analyse spectrale

---

## 📋 RÉSUMÉ DÉTAILLÉ : Chapitre 8 - Algèbre Linéaire

### 🎯 **Vue d'ensemble du chapitre**

Le **Chapitre 8** constitue le **sommet mathématique** de votre apprentissage de NumPy. Vous abordez maintenant l'**algèbre linéaire avancée**, cœur des méthodes numériques modernes. Ce chapitre transforme NumPy en une **calculatrice matricielle professionnelle** capable de résoudre les problèmes les plus complexes.

### 📚 **Contenu principal abordé**

#### **8.1 Produit matriciel**
- **Opérateur moderne** : `@` pour le produit matriciel intuitif
- **Fonctions classiques** : `np.dot()` et `np.matmul()` pour compatibilité
- **Produits vectoriels** : Scalaires, matrices, tenseurs
- **Optimisations** : Calculs vectorisés et parallèles

#### **8.2 Déterminant et inverse**
- **Déterminant** : `np.linalg.det()` pour mesurer la "taille" d'une matrice
- **Matrice inverse** : `np.linalg.inv()` pour résolution de systèmes
- **Pseudo-inverse** : `np.linalg.pinv()` pour matrices rectangulaires
- **Conditionnement** : Stabilité numérique des calculs

#### **8.3 Valeurs propres**
- **Problème spectral** : `np.linalg.eig()` pour valeurs et vecteurs propres
- **Valeurs propres seules** : `np.linalg.eigvals()` pour optimisation
- **Matrices complexes** : Support des nombres complexes
- **Applications** : PCA, vibrations, quantification

### 🔧 **Concepts techniques maîtrisés**

#### **Produit matriciel avancé**
```python
# Matrices de test
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

# Opérateur moderne (recommandé)
C1 = A @ B  # Produit matriciel

# Fonctions classiques
C2 = np.dot(A, B)     # Compatible avec anciens codes
C3 = np.matmul(A, B)  # Similaire à @

# Produits mixtes
vector = np.array([1, 2])
scalar_prod = np.dot(vector, vector)  # Produit scalaire: 5
```

#### **Systèmes d'équations linéaires**
```python
# Système Ax = b
A = np.array([[2, 1], [1, 3]])
b = np.array([5, 8])

# Solution via inverse
A_inv = np.linalg.inv(A)
x1 = A_inv @ b

# Solution directe (plus efficace)
x2 = np.linalg.solve(A, b)

# Vérification
print("Solutions identiques:", np.allclose(x1, x2))
print("Vérification Ax = b:", np.allclose(A @ x1, b))
```

#### **Analyse spectrale**
```python
# Matrice symétrique
A = np.array([[4, 2], [2, 3]])

# Valeurs et vecteurs propres
eigenvals, eigenvecs = np.linalg.eig(A)

print("Valeurs propres:", eigenvals)
print("Vecteurs propres:")
print(eigenvecs)

# Vérification Av = λv
for i in range(len(eigenvals)):
    lambda_i = eigenvals[i]
    v_i = eigenvecs[:, i]
    Av = A @ v_i
    lambda_v = lambda_i * v_i
    print(f"Valeur propre {i}: vérification {np.allclose(Av, lambda_v)}")
```

### 💡 **Points clés à retenir**

#### **Règles fondamentales**
1. **Produit matriciel** : Dimensions (m×n) @ (n×p) = (m×p)
2. **Déterminant nul** : Matrice singulière non inversible
3. **Valeurs propres** : Solutions de det(A - λI) = 0
4. **SVD** : Décomposition A = U Σ V^T pour analyse

#### **Applications stratégiques**
- **Résolution de systèmes** : Équations linéaires, optimisation
- **Analyse de données** : PCA, réduction de dimensionnalité
- **Physique numérique** : Vibrations, mécanique quantique
- **Traitement du signal** : Filtres, transformations

### 🎯 **Objectifs pédagogiques atteints**

#### **Maîtrise algébrique**
- ✅ **Calculs matriciels** : Produits, inverses, déterminants
- ✅ **Analyse spectrale** : Valeurs et vecteurs propres
- ✅ **Décompositions** : SVD, QR, factorisations
- ✅ **Résolution numérique** : Systèmes linéaires, optimisation

#### **Compréhension théorique**
- ✅ **Théorie des matrices** : Propriétés et opérations
- ✅ **Stabilité numérique** : Conditionnement et erreurs
- ✅ **Applications pratiques** : Domaines d'usage concrets

### 🚀 **Transition vers les chapitres suivants**

Ce chapitre constitue la **base algébrique** pour explorer :

#### **Chapitre 9 : NumPy et fichiers**
- **Sauvegarde binaire** : `np.save()`, `np.savez()`
- **Chargement de données** : `np.load()`, `np.loadtxt()`
- **Lecture CSV** : `np.genfromtxt()` avec options avancées
- **Formats spécialisés** : Images, audio, données scientifiques

#### **Chapitre 10 : NumPy et visualisation**
- **Graphiques 2D** : Courbes, scatter plots, histogrammes
- **Visualisation 3D** : Surfaces, contours, volumes
- **Animation** : Évolution temporelle des données
- **Publication** : Graphiques prêts pour articles

### 📊 **Évaluation des compétences**

#### **Niveau intermédiaire algébrique** ✅
- Maîtrise des opérations matricielles de base
- Compréhension des déterminants et inverses
- Utilisation correcte des valeurs propres

#### **Niveau scientifique opérationnel** 🔄
- Résolution efficace de systèmes linéaires complexes
- Application des décompositions spectrales
- Gestion des problèmes de conditionnement

### 🔍 **Erreurs communes à éviter**

#### **Pièges mathématiques**
- ❌ **Dimensions incompatibles** : Erreurs de produit matriciel
- ❌ **Matrices singulières** : Tentatives d'inversion impossibles
- ❌ **Précision perdue** : Problèmes de conditionnement numérique
- ❌ **Confusion opérateurs** : `*` vs `@` vs `np.dot()`

#### **Bonnes pratiques à adopter**
- ✅ **Vérifier les dimensions** avant les opérations matricielles
- ✅ **Utiliser `np.linalg.solve()`** plutôt que inverse explicite
- ✅ **Contrôler le conditionnement** avec `np.linalg.cond()`
- ✅ **Préférer l'opérateur `@`** pour la lisibilité moderne

### 🎓 **Conseils pour la suite de l'apprentissage**

#### **Approche méthodique**
1. **Fondamentaux mathématiques** : Réviser l'algèbre linéaire théorique
2. **Pratique intensive** : Résoudre des systèmes d'équations concrets
3. **Validation numérique** : Vérifier les résultats analytiquement
4. **Applications interdisciplinaires** : Physique, économie, ingénierie

#### **Bibliothèques complémentaires**
- **SciPy.linalg** : Fonctions algébriques avancées
- **Scikit-learn** : Algorithmes d'apprentissage automatique
- **TensorFlow** : Calcul tensoriel et deep learning
- **SymPy** : Calcul symbolique pour vérifications

### ✨ **Conclusion du chapitre**

Le **Chapitre 8** vous a élevé au rang d'**expert en algèbre linéaire numérique**. Vous maîtrisez désormais :

- **Les opérations matricielles** essentielles du calcul scientifique
- **La résolution de systèmes** linéaires complexes
- **L'analyse spectrale** pour comprendre les structures cachées
- **Les décompositions** pour la réduction de dimensionnalité

**Vous êtes maintenant un algébriste numérique** capable de résoudre les problèmes mathématiques les plus sophistiqués avec NumPy ! 🚀

---

**Navigation :** ← [Chapitre 7 : Manipulation de tableaux](chapitre_07_manipulation_tableaux.md) | [Chapitre 9 : NumPy et fichiers](chapitre_09_numpy_fichiers.md) →
