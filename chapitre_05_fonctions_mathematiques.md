# Chapitre 5 : Fonctions mathématiques

## 5.1 Fonctions trigonométriques et exponentielles

### Fonctions trigonométriques de base
```python
import numpy as np
import matplotlib.pyplot as plt

# Angles en radians
angles = np.array([0, np.pi/6, np.pi/4, np.pi/3, np.pi/2])

print("Angles (radians) :", angles)
print("Sinus :", np.sin(angles))
print("Cosinus :", np.cos(angles))
print("Tangente :", np.tan(angles))

# Fonctions trigonométriques inverses
sin_values = np.array([0, 0.5, 0.707, 0.866, 1.0])
print("Arcsin :", np.arcsin(sin_values))
print("Arccos :", np.arccos(sin_values))
print("Arctan :", np.arctan(sin_values))
```

### Fonctions hyperboliques
```python
x = np.linspace(-2, 2, 9)

print("x :", x)
print("Sinh :", np.sinh(x))
print("Cosh :", np.cosh(x))
print("Tanh :", np.tanh(x))

# Fonctions hyperboliques inverses
y = np.array([0, 1, 2])
print("Arcsinh :", np.arcsinh(y))
print("Arccosh :", np.arccosh(y + 1))  # arccosh(x) pour x >= 1
print("Arctanh :", np.arctanh(np.array([0, 0.5, 0.9])))
```

### Fonctions exponentielles et logarithmiques
```python
x = np.array([0.1, 0.5, 1.0, 2.0, 10.0])

print("Exponentielle :", np.exp(x))
print("Exponentielle base 2 :", np.exp2(x))
print("Exponentielle base 10 :", np.power(10, x))

# Logarithmes
print("Logarithme naturel :", np.log(x))
print("Logarithme base 2 :", np.log2(x))
print("Logarithme base 10 :", np.log10(x))

# Logarithme de x+1 (utile pour x≈0)
print("Log(1+x) :", np.log1p(x))
```

## 5.2 Arrondis et valeurs absolues

### Fonctions d'arrondi
```python
values = np.array([1.234, 2.567, -3.891, 4.999])

print("Valeurs originales :", values)

# Arrondi à l'entier le plus proche
print("Arrondi standard :", np.round(values))

# Arrondi à l'entier inférieur
print("Floor :", np.floor(values))

# Arrondi à l'entier supérieur
print("Ceil :", np.ceil(values))

# Troncature (partie entière)
print("Troncature :", np.trunc(values))

# Arrondi avec précision
print("Arrondi à 2 décimales :", np.round(values, 2))
print("Arrondi à 1 décimale :", np.round(values, 1))
```

### Valeur absolue et fonctions connexes
```python
values = np.array([-3, -2, -1, 0, 1, 2, 3])

print("Valeurs :", values)
print("Valeur absolue :", np.abs(values))
print("Valeur absolue (fabs) :", np.fabs(values))  # Plus rapide pour float

# Signe
print("Signe :", np.sign(values))

# Partie fractionnaire
print("Partie fractionnaire :", np.modf(values.astype(float))[0])
```

## 5.3 Opérations vectorielles

### Fonctions sur des séquences
```python
# Création de données de test
x = np.linspace(0, 2*np.pi, 100)
y = np.sin(x) + 0.1 * np.random.randn(100)

# Différences finies
dx = np.diff(x)
dy = np.diff(y)

print("Pas en x :", dx[:5])
print("Dérivée approximative :", dy/dx)[:5]

# Sommes cumulées
arr = np.array([1, 2, 3, 4, 5])
print("Somme cumulée :", np.cumsum(arr))
print("Produit cumulé :", np.cumprod(arr))

# Différences cumulées
print("Différences cumulées :", np.cumsum(np.diff(arr)))
```

### Fonctions de comparaison et recherche
```python
arr = np.array([1, 3, 2, 5, 4, 2, 3])

# Comparaisons
print("Éléments > 3 :", arr > 3)
print("Éléments == 2 :", arr == 2)

# Recherche
print("Premier indice où arr > 3 :", np.argmax(arr > 3))
print("Tous les indices où arr == 2 :", np.where(arr == 2)[0])

# Comptage
print("Nombre d'éléments > 3 :", np.sum(arr > 3))
print("Nombre d'éléments pairs :", np.sum(arr % 2 == 0))
```

### Fonctions de manipulation élément par élément
```python
# Fonctions de base
x = np.array([0.5, 1.5, 2.5, 3.5])

print("Carré :", np.square(x))
print("Racine carrée :", np.sqrt(x))
print("Cube :", np.power(x, 3))
print("Racine cubique :", np.power(x, 1/3))

# Fonctions réciproques
print("Réciproque :", np.reciprocal(x))

# Fonctions sur les signes
print("Signe :", np.sign(x))
print("Valeur absolue :", np.abs(x))
```

### Applications pratiques : traitement du signal
```python
# Simulation d'un signal
t = np.linspace(0, 4*np.pi, 1000)
signal = np.sin(t) + 0.5 * np.sin(3*t) + 0.3 * np.random.randn(1000)

# Calcul de la moyenne mobile
def moving_average(data, window_size):
    return np.convolve(data, np.ones(window_size)/window_size, mode='valid')

ma = moving_average(signal, 50)

print("Signal original (premiers 10) :", signal[:10])
print("Moyenne mobile (premiers 10) :", ma[:10])

# Normalisation
normalized = (signal - np.mean(signal)) / np.std(signal)
print("Signal normalisé - moyenne :", np.mean(normalized))
print("Signal normalisé - écart-type :", np.std(normalized))
```

## Exercices pratiques

### Exercice 5.1 : Fonctions trigonométriques
- Créez un tableau d'angles de 0 à 2π
- Calculez sinus, cosinus et tangente
- Vérifiez l'identité trigonométrique : sin²(x) + cos²(x) = 1
- Tracez les fonctions trigonométriques de base

### Exercice 5.2 : Fonctions exponentielles
- Comparez np.exp(), np.exp2(), et np.power(2, x)
- Calculez les logarithmes en différentes bases
- Vérifiez que log(exp(x)) = x (pour les valeurs raisonnables)

### Exercice 5.3 : Arrondis et précision
- Testez les différentes fonctions d'arrondi
- Observez les différences entre floor, ceil, trunc et round
- Créez un exemple où la précision flottante cause des problèmes

### Exercice 5.4 : Analyse de signal
- Générez un signal sinusoïdal bruité
- Calculez sa moyenne mobile
- Normalisez le signal
- Calculez des statistiques sur le signal traité

### Exercice 5.5 : Fonctions vectorielles avancées
- Utilisez np.where() pour des remplacements conditionnels
- Calculez des différences finies pour estimer des dérivées
- Implémentez une fonction de clipping (limitation de valeurs)

## Points clés à retenir

✅ Les fonctions trigonométriques travaillent en radians
✅ np.exp(), np.log(), np.sqrt() sont des fonctions vectorielles
✅ Les fonctions d'arrondi incluent round, floor, ceil, trunc
✅ np.abs() et np.sign() pour les valeurs absolues et signes
✅ np.diff() pour les différences finies, np.cumsum() pour les sommes cumulées
✅ Les fonctions mathématiques de NumPy sont optimisées et vectorielles

---

## 📋 RÉSUMÉ DÉTAILLÉ : Chapitre 5 - Fonctions Mathématiques

### 🎯 **Vue d'ensemble du chapitre**

Le **Chapitre 5** représente l'**extension fonctionnelle** de votre arsenal NumPy. Après avoir maîtrisé les opérations de base, vous explorez maintenant le **riche écosystème des fonctions mathématiques** qui transforme NumPy en une **calculatrice scientifique complète**. Ce chapitre fait de vous un **mathématicien numérique opérationnel**.

### 📚 **Contenu principal abordé**

#### **5.1 Fonctions trigonométriques et exponentielles**
- **Trigonométrie complète** : `sin`, `cos`, `tan` et leurs inverses
- **Hyperboliques** : `sinh`, `cosh`, `tanh` pour fonctions hyperboliques
- **Exponentielles** : `exp`, `exp2`, `expm1` pour calculs précis
- **Logarithmes** : `log`, `log2`, `log10`, `log1p` pour tous types de logs

#### **5.2 Arrondis et valeurs absolues**
- **Arrondis standards** : `round`, `around` avec contrôle de précision
- **Arrondis directionnels** : `floor`, `ceil`, `trunc`, `fix`
- **Valeurs absolues** : `abs`, `absolute`, `fabs` pour différents types
- **Signes** : `sign` pour déterminer le signe des valeurs

#### **5.3 Opérations vectorielles**
- **Différences finies** : `diff` pour calculs de dérivées numériques
- **Sommes cumulées** : `cumsum`, `cumprod` pour accumulations
- **Convolutions** : `convolve` pour filtres et transformations
- **Fonctions spéciales** : `sqrt`, `square`, `power`, `reciprocal`

### 🔧 **Concepts techniques maîtrisés**

#### **Trigonométrie vectorisée**
```python
# Angles en radians (conversion depuis degrés)
angles_deg = np.array([0, 30, 45, 60, 90])
angles_rad = np.radians(angles_deg)

# Fonctions trigonométriques vectorielles
sin_values = np.sin(angles_rad)
cos_values = np.cos(angles_rad)
tan_values = np.tan(angles_rad)

# Fonctions inverses
arcsin_values = np.arcsin(sin_values)
arccos_values = np.arccos(cos_values)
arctan_values = np.arctan(tan_values)
```

#### **Exponentielles et logarithmes**
```python
# Données de test
x = np.array([0.1, 0.5, 1.0, 2.0, 10.0])

# Exponentielles
exp_x = np.exp(x)      # e^x
exp2_x = np.exp2(x)    # 2^x
expm1_x = np.expm1(x)  # e^x - 1 (plus précis pour x ≈ 0)

# Logarithmes
log_x = np.log(x)      # ln(x)
log2_x = np.log2(x)    # log2(x)
log10_x = np.log10(x)  # log10(x)
log1p_x = np.log1p(x)  # ln(1+x) (plus précis pour x ≈ 0)
```

#### **Opérations différentielles**
```python
# Signal de test
signal = np.array([1, 4, 9, 16, 25, 36, 49, 64])

# Différences finies (estimation de dérivée)
diff1 = np.diff(signal)     # [3, 5, 7, 9, 11, 13, 15]
diff2 = np.diff(signal, 2)  # Différences secondes

# Sommes cumulées
cumsum = np.cumsum(signal)  # [1, 5, 14, 30, 55, 91, 140, 204]
cumprod = np.cumprod(signal) # Produits cumulés

# Fonctions puissance
squared = np.square(signal)     # Carrés
sqrt_signal = np.sqrt(signal)   # Racines carrées
power_3 = np.power(signal, 3)   # Puissances
```

### 💡 **Points clés à retenir**

#### **Règles fondamentales**
1. **Radians par défaut** : Toutes les fonctions trigonométriques utilisent les radians
2. **Précision numérique** : Fonctions spéciales (`expm1`, `log1p`) pour éviter les erreurs d'arrondi
3. **Vectorisation systématique** : Toutes les fonctions s'appliquent élément-par-élément
4. **Gestion des cas particuliers** : `nan`, `inf`, `-inf` selon les règles mathématiques

#### **Applications stratégiques**
- **Analyse de signaux** : Filtrage, transformation, analyse fréquentielle
- **Calculs physiques** : Forces, énergies, trajectoires
- **Statistiques** : Distributions, transformations, normalisations
- **Traitement d'images** : Filtres, seuillage, corrections

### 🎯 **Objectifs pédagogiques atteints**

#### **Maîtrise mathématique**
- ✅ **Trigonométrie complète** : Toutes les fonctions et leurs propriétés
- ✅ **Calculs exponentiels** : Gestion précise des très grands/ petits nombres
- ✅ **Opérations vectorielles** : Transformations mathématiques sur des données
- ✅ **Précision numérique** : Évite les erreurs d'arrondi classiques

#### **Compréhension algorithmique**
- ✅ **Choix des fonctions** : Sélection selon les besoins de précision
- ✅ **Optimisations automatiques** : Vectorisation et calculs parallèles
- ✅ **Cas d'usage appropriés** : Applications concrètes de chaque fonction

### 🚀 **Transition vers les chapitres suivants**

Ce chapitre constitue la **base mathématique** pour explorer :

#### **Chapitre 6 : Statistiques et agrégations**
- **Mesures de tendance centrale** : `np.mean()`, `np.median()`, `np.mode()`
- **Mesures de dispersion** : `np.std()`, `np.var()`, `np.ptp()`
- **Quantiles et percentiles** : `np.percentile()`, `np.quantile()`
- **Réductions par axes** : Paramètre `axis` dans toutes les fonctions

#### **Chapitre 7 : Manipulation de tableaux**
- **Reshape et transposition** : `reshape()`, `transpose()`, `.T`
- **Aplatissement** : `flatten()`, `ravel()` (vues vs copies)
- **Concaténation** : `concatenate()`, `vstack()`, `hstack()`, `dstack()`
- **Division** : `split()`, `vsplit()`, `hsplit()`, `dsplit()`

#### **Chapitre 8 : Algèbre linéaire**
- **Produit matriciel** : `@`, `np.dot()`, `np.matmul()`
- **Déterminant et inverse** : `np.linalg.det()`, `np.linalg.inv()`
- **Valeurs propres** : `np.linalg.eig()`, `np.linalg.eigvals()`
- **Décomposition** : SVD, QR, Cholesky

### 📊 **Évaluation des compétences**

#### **Niveau intermédiaire mathématique** ✅
- Maîtrise des fonctions trigonométriques et exponentielles
- Compréhension des principes de précision numérique
- Application correcte des opérations vectorielles

#### **Niveau scientifique opérationnel** 🔄
- Choix stratégiques des fonctions selon les besoins de précision
- Optimisation des calculs pour les gros volumes de données
- Gestion efficace des cas particuliers (nan, inf)

### 🔍 **Erreurs communes à éviter**

#### **Pièges mathématiques**
- ❌ **Radians vs degrés** : Confusion dans les angles
- ❌ **Domaine des fonctions** : Valeurs interdites (log(0), sqrt(-1))
- ❌ **Précision perdue** : Utilisation de fonctions non optimisées
- ❌ **Types incompatibles** : Application sur dtypes inappropriés

#### **Bonnes pratiques à adopter**
- ✅ **Vérifier les domaines** avant d'appliquer les fonctions
- ✅ **Utiliser les fonctions spéciales** pour la précision (`expm1`, `log1p`)
- ✅ **Gérer les cas particuliers** avec `np.isfinite()`, `np.isnan()`
- ✅ **Préférer les opérations in-place** quand c'est possible

### 🎓 **Conseils pour la suite de l'apprentissage**

#### **Approche méthodique**
1. **Fondamentaux mathématiques** : Réviser les propriétés des fonctions
2. **Pratique intensive** : Implémenter des algorithmes mathématiques classiques
3. **Benchmark de précision** : Comparer les résultats avec des calculs théoriques
4. **Applications interdisciplinaires** : Physique, statistiques, traitement du signal

#### **Ressources mathématiques avancées**
- **Bibliothèques spécialisées** : SciPy pour fonctions spéciales avancées
- **Calcul symbolique** : SymPy pour vérifications algébriques
- **Calcul haute précision** : mpmath pour dépassement des limites de float64
- **Optimisation numérique** : Recherche de racines, minimisation

### ✨ **Conclusion du chapitre**

Le **Chapitre 5** vous a transformé en un **mathématicien numérique compétent** capable d'utiliser NumPy pour résoudre des problèmes mathématiques complexes. Vous maîtrisez désormais :

- **L'ensemble des fonctions mathématiques** disponibles dans NumPy
- **Les subtilités de précision numérique** pour éviter les erreurs d'arrondi
- **Les opérations vectorielles avancées** pour le traitement de données
- **La gestion des cas particuliers** dans les calculs mathématiques

**Vous êtes maintenant armé** pour affronter n'importe quel problème mathématique avec NumPy comme outil principal ! 🚀

---

**Navigation :** ← [Chapitre 4 : Opérations de base](chapitre_04_operations_base.md) | [Chapitre 6 : Statistiques et agrégations](chapitre_06_statistiques_agregations.md) →
