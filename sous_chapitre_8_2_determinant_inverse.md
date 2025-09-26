# 8.2 Déterminant et Inverse : Les clés de l'algèbre linéaire

## 🎯 **Introduction : Les gardiens des matrices**

### 🧠 **Pourquoi déterminant et inverse sont-ils cruciaux ?**

Imaginez que vous êtes un **ingénieur en mécanique** analysant la stabilité d'un pont :

- **Déterminant** : Comme mesurer la "force" de la structure matricielle
- **Inverse** : Comme trouver la "clé" pour résoudre les équations du système
- **Ensemble** : Ils vous disent si votre pont est stable et comment le corriger

**Le déterminant et l'inverse sont les outils fondamentaux pour comprendre et manipuler les matrices !**

```python
# 📊 ANALOGIE VISUELLE
print("=== ANALOGIE DE L'INGÉNIEUR EN MÉCANIQUE ===")
print("Déterminant = Mesure de la stabilité structurelle")
print("Inverse = Outil de correction et d'ajustement")
print("Matrice singulière = Structure instable (déterminant nul)")
print()
print("Ensemble, ils assurent la solidité de vos calculs matriciels !")
```

---

## 🔍 **LE DÉTERMINANT : Mesure de la "force" matricielle**

### 🎯 **Principe fondamental : Volume et inversibilité**

```python
import numpy as np

print("=== LE DÉTERMINANT : MESURE DE LA FORCE MATRICIELLE ===")
print("Comme mesurer la 'puissance' d'une transformation linéaire")
print("-" * 80)

# Exemple avec une matrice de transformation géométrique
print("🔄 MATRICE DE TRANSFORMATION (agrandissement 2x + rotation) :")
transformation = np.array([[2.0, -1.5],
                          [1.5,  2.0]])

print("Matrice T :")
print(transformation)
print()

# Calcul du déterminant
det_T = np.linalg.det(transformation)
print("📏 DÉTERMINANT DE LA TRANSFORMATION :")
print(".3f"print()

# Interprétation géométrique
if det_T > 1:
    print("   → Agrandissement : la transformation ÉTIRE l'espace")
elif 0 < det_T < 1:
    print("   → Rétrécissement : la transformation COMPRESSE l'espace")
elif det_T < 0:
    print("   → Réflexion : la transformation RETOURNE l'espace")
else:
    print("   → Dégénérescence : la transformation APLATIT l'espace")

print(".1f"print()
```

#### **📊 Interprétation visuelle du déterminant :**
```
MATRICE IDENTITÉ (déterminant = 1) :
┌───┬───┐     ┌───┬───┐
│ 1 │ 0 │     │ ■ │   │
│ 0 │ 1 │     │   │ ■ │
└───┴───┘     └───────┘
Aire = 1       Aire préservée

MATRICE AGRANDISSANTE (déterminant = 4) :
┌───┬───┐     ┌─────┬─────┐
│ 2 │ 0 │     │ ■■  │     │
│ 0 │ 2 │     │     │ ■■  │
└───┴───┘     └─────┴─────┘
Aire = 4       Aire multipliée par 4

MATRICE SINGULIÈRE (déterminant = 0) :
┌───┬───┐     ┌─────┐
│ 1 │ 2 │     │ ■───│
│ 2 │ 4 │     │ ■───│
└───┴───┘     └─────┘
Aire = 0       Aire nulle (aplatissement)
```

---

## 🧮 **CALCUL DU DÉTERMINANT : Méthodes et exemples**

### 🎯 **Matrice 2×2 : La formule classique**

```python
print("=== MATRICE 2×2 : FORMULE CLASSIQUE ===")
print("det([[a, b], [c, d]]) = a×d - b×c")
print("-" * 60)

# Exemple concret : système de prix
print("💰 SYSTÈME DE PRIX (matrice 2×2) :")
prix = np.array([[100, 80],   # Produit A chez vendeur 1 & 2
                 [120, 90]])  # Produit B chez vendeur 1 & 2

print("Prix (€) :")
print("         Vendeur 1    Vendeur 2")
print("Produit A     100         80")
print("Produit B     120         90")
print()

# Calcul du déterminant
det_prix = np.linalg.det(prix)
print("🔢 DÉTERMINANT DU SYSTÈME DE PRIX :")
print(".3f"print()

# Calcul manuel pour vérification
det_manuel = prix[0,0] * prix[1,1] - prix[0,1] * prix[1,0]
print("📝 CALCUL MANUEL :")
print(f"   det = ({prix[0,0]} × {prix[1,1]}) - ({prix[0,1]} × {prix[1,0]})")
print(f"   det = ({prix[0,0] * prix[1,1]}) - ({prix[0,1] * prix[1,0]})")
print(f"   det = {prix[0,0] * prix[1,1]} - {prix[0,1] * prix[1,0]} = {det_manuel}")
print()

# Interprétation économique
if det_prix > 0:
    print("✅ SYSTÈME ÉQUILIBRÉ : Les prix sont bien différenciés")
elif det_prix < 0:
    print("⚠️ SYSTÈME PERTURBÉ : Inversion des prix relative")
else:
    print("🚨 SYSTÈME DÉGÉNÉRÉ : Prix parfaitement corrélés")
```

### 🎯 **Matrices plus grandes : NumPy à la rescousse**

```python
print("=== MATRICES PLUS GRANDES : NUMPY À LA RESCOUSSE ===")
print("Calcul automatique pour matrices 3×3 et plus")
print("-" * 60)

# Matrice 3×3 : système de production
print("🏭 SYSTÈME DE PRODUCTION 3×3 :")
production = np.array([[10, 5, 8],   # Usine A : produits X, Y, Z
                       [6, 12, 4],   # Usine B
                       [9, 7, 11]])  # Usine C

print("Production (unités) :")
print("         X     Y     Z")
print("Usine A   10    5     8")
print("Usine B    6   12     4")
print("Usine C    9    7    11")
print()

det_production = np.linalg.det(production)
print("🔢 DÉTERMINANT DU SYSTÈME DE PRODUCTION :")
print(".3f"print()

# Analyse de la diversité de production
if abs(det_production) > 100:
    print("✅ PRODUCTION DIVERSIFIÉE : Bonne répartition des produits")
elif abs(det_production) > 10:
    print("⚠️ PRODUCTION MOYENNEMENT DIVERSIFIÉE")
else:
    print("🚨 PRODUCTION SPÉCIALISÉE : Risque de dépendance")

print()
print("📊 VALEUR ABSOLUE DU DÉTERMINANT :")
print(".1f"print("   → Plus le déterminant est élevé, plus la matrice est 'forte'")
```

---

## 🔄 **LA MATRICE INVERSE : La clé de résolution**

### 🎯 **Principe : L'annulation parfaite**

```python
print("=== LA MATRICE INVERSE : L'ANNULATION PARFAITE ===")
print("Comme trouver l'antidote exact d'une transformation")
print("-" * 80)

# Matrice de transformation
T = np.array([[2.0, 1.0],
              [1.0, 1.0]])

print("🔄 MATRICE DE TRANSFORMATION T :")
print(T)
print()

# Calcul de l'inverse
try:
    T_inverse = np.linalg.inv(T)
    print("🔑 MATRICE INVERSE T⁻¹ :")
    print(T_inverse)
    print()

    # Vérification : T × T⁻¹ = I (matrice identité)
    produit = T @ T_inverse
    identite = np.eye(2)

    print("⚖️ VÉRIFICATION : T × T⁻¹ = I")
    print("Produit T × T⁻¹ :")
    print(produit)
    print()
    print("Matrice identité I :")
    print(identite)
    print()
    print("Résultat correct :", np.allclose(produit, identite))

except np.linalg.LinAlgError as e:
    print("❌ ERREUR :", str(e))
    print("💡 La matrice n'est pas inversible (déterminant nul)")
```

#### **📊 Visualisation de l'inverse :**
```
TRANSFORMATION ORIGINALE T :
┌───┬───┐     ┌───┬───┐
│ 2 │ 1 │     │ ■ │   │  Point (1,0) → (2,1)
│ 1 │ 1 │     │   │ ■ │  Point (0,1) → (1,1)
└───┴───┘     └───────┘

INVERSE T⁻¹ :
┌─────┬─────┐   ┌───┬───┐
│  1  │ -1  │   │ ■ │   │  Point (2,1) → (1,0)
│ -1  │  2  │   │   │ ■ │  Point (1,1) → (0,1)
└─────┴─────┘   └───────┘

COMPOSITION T × T⁻¹ :
┌───┬───┐     ┌───┬───┐
│ 1 │ 0 │     │ ■ │   │  Retour à l'origine !
│ 0 │ 1 │     │   │ ■ │
└───┴───┘     └───────┘
```

---

## 🧮 **PROPRIÉTÉS FONDAMENTALES**

### 🎯 **Déterminant et inverse : Relation intime**

```python
print("=== RELATION DÉTERMINANT-INVERSE ===")
print("Le déterminant contrôle l'inversibilité")
print("-" * 60)

matrices_test = [
    np.array([[4, 2], [3, 1]]),    # Inversible
    np.array([[2, 4], [1, 2]]),    # Non inversible
    np.eye(2),                      # Identité
    np.array([[1, 0], [0, -1]])     # Réflexion
]

noms_matrices = ["Matrice standard", "Matrice singulière", "Matrice identité", "Matrice de réflexion"]

for nom, M in zip(noms_matrices, matrices_test):
    print(f"🔍 {nom} :")
    print(f"   Matrice : {M.flatten()}")

    det_M = np.linalg.det(M)
    print(".6f")

    if abs(det_M) > 1e-10:  # Tolérance numérique
        M_inv = np.linalg.inv(M)
        print("   → Inversible ✓"        print("   → Condition : |det| > 0"
    else:
        print("   → Non inversible ✗"        print("   → Condition : det = 0"

    print()
```

### 🎯 **Propriétés algébriques importantes**

```python
print("=== PROPRIÉTÉS ALGÉBRIQUES IMPORTANTES ===")
print("Les règles qui gouvernent déterminants et inverses")
print("-" * 80)

A = np.array([[2, 1], [1, 1]])
B = np.array([[1, 0], [0, 2]])

print("📐 MATRICES DE TEST :")
print("A =", A.flatten())
print("B =", B.flatten())
print()

# Propriété 1 : det(A×B) = det(A) × det(B)
print("1️⃣ PROPRIÉTÉ : det(A×B) = det(A) × det(B)")
det_A = np.linalg.det(A)
det_B = np.linalg.det(B)
det_AB = np.linalg.det(A @ B)
print(".3f"print(".3f"print(".3f"print("   Cohérent :", np.isclose(det_AB, det_A * det_B))
print()

# Propriété 2 : det(A⁻¹) = 1/det(A)
print("2️⃣ PROPRIÉTÉ : det(A⁻¹) = 1/det(A)")
A_inv = np.linalg.inv(A)
det_A_inv = np.linalg.det(A_inv)
print(".3f"print(".3f"print(".3f"print("   Cohérent :", np.isclose(det_A_inv, 1/det_A))
print()

# Propriété 3 : (A×B)⁻¹ = B⁻¹×A⁻¹
print("3️⃣ PROPRIÉTÉ : (A×B)⁻¹ = B⁻¹×A⁻¹")
AB_inv_manuel = np.linalg.inv(B) @ np.linalg.inv(A)
AB_inv_direct = np.linalg.inv(A @ B)
print("   (A×B)⁻¹ calculé directement :")
print(AB_inv_direct)
print("   B⁻¹×A⁻¹ :")
print(AB_inv_manuel)
print("   Cohérent :", np.allclose(AB_inv_direct, AB_inv_manuel))
```

---

## 🧮 **APPLICATIONS PRATIQUES : Résoudre des systèmes**

### 🎯 **Exemple 1 : Résolution de systèmes d'équations**

```python
print("=== APPLICATION 1 : RÉSOLUTION DE SYSTÈMES ===")
print("Transformer un problème complexe en solution simple")
print("-" * 60)

# Système : 2x + y = 8
#           x + y = 5
print("🔢 SYSTÈME D'ÉQUATIONS :")
print("   2x + y = 8")
print("   x + y = 5")
print()

# Matrice des coefficients
A = np.array([[2, 1],
              [1, 1]])

# Vecteur des constantes
b = np.array([8, 5])

print("📊 MATRICE DU SYSTÈME :")
print("A =", A.flatten())
print("b =", b)
print()

# Solution : x = A⁻¹ × b
try:
    A_inv = np.linalg.inv(A)
    x = A_inv @ b

    print("🎯 SOLUTION DU SYSTÈME :")
    print(".3f"print(".3f"print()

    # Vérification
    verification = A @ x
    print("🔍 VÉRIFICATION : A × x = b")
    print(f"   A × x = {verification}")
    print(f"   b = {b}")
    print("   Cohérent :", np.allclose(verification, b))

except np.linalg.LinAlgError:
    print("❌ SYSTÈME IMPOSSIBLE OU INDÉTERMINÉ")
    print("💡 Le déterminant est nul :", np.linalg.det(A))
```

### 🎯 **Exemple 2 : Transformations géométriques**

```python
print("=== APPLICATION 2 : TRANSFORMATIONS GÉOMÉTRIQUES ===")
print("Corriger et inverser des transformations visuelles")
print("-" * 60)

# Points originaux (triangle)
points_originaux = np.array([[0, 0], [2, 0], [1, 2]])
print("📐 POINTS ORIGINAUX (triangle) :")
for i, point in enumerate(points_originaux):
    print("6")
print()

# Matrice de transformation (rotation + agrandissement)
angle = np.radians(30)
rotation = np.array([[np.cos(angle), -np.sin(angle)],
                     [np.sin(angle),  np.cos(angle)]])

agrandissement = np.array([[1.5, 0], [0, 1.5]])
transformation = agrandissement @ rotation

print("🔄 TRANSFORMATION APPLIQUÉE :")
print("   1. Rotation de 30°")
print("   2. Agrandissement de 1.5x")
print("   Matrice de transformation :")
print(transformation)
print()

# Application de la transformation
points_transformes = (transformation @ points_originaux.T).T
print("🎨 POINTS APRÈS TRANSFORMATION :")
for i, point in enumerate(points_transformes):
    print("6")
print()

# Correction : application de l'inverse
transformation_inverse = np.linalg.inv(transformation)
points_corriges = (transformation_inverse @ points_transformes.T).T

print("🔧 POINTS APRÈS CORRECTION (inverse) :")
for i, point in enumerate(points_corriges):
    print("6")
print()

print("✅ CORRECTION RÉUSSIE :")
print("Distance max entre original et corrigé :", np.max(np.abs(points_originaux - points_corriges)))
```

### 🎯 **Exemple 3 : Analyse de stabilité de systèmes**

```python
print("=== APPLICATION 3 : ANALYSE DE STABILITÉ ===")
print("Déterminer si un système physique est stable")
print("-" * 60)

def analyser_stabilite_systeme(matrice_systeme, nom_systeme):
    """Analyse la stabilité d'un système représenté par une matrice"""

    print(f"🔬 ANALYSE DU SYSTÈME : {nom_systeme}")
    print("Matrice du système :")
    print(matrice_systeme)

    det_systeme = np.linalg.det(matrice_systeme)
    print(".6f")

    # Critères de stabilité
    if abs(det_systeme) < 1e-10:
        stabilite = "❌ SYSTÈME INSTABLE (déterminant nul)"
        explication = "   → Le système est dégénéré, pas de solution unique"
    elif abs(det_systeme) > 10:
        stabilite = "✅ SYSTÈME TRÈS STABLE"
        explication = "   → Bonne condition du système, solutions fiables"
    elif abs(det_systeme) > 1:
        stabilite = "✅ SYSTÈME STABLE"
        explication = "   → Système bien conditionné"
    else:
        stabilite = "⚠️ SYSTÈME PEU STABLE"
        explication = "   → Attention aux erreurs numériques"

    print(stabilite)
    print(explication)

    if abs(det_systeme) > 1e-10:
        try:
            matrice_inverse = np.linalg.inv(matrice_systeme)
            condition_number = np.linalg.cond(matrice_systeme)
            print(".2f"print("   → Plus le nombre est élevé, plus le système est sensible aux erreurs")
        except:
            print("   → Impossible de calculer la matrice inverse")

    return det_systeme

# Test avec différents systèmes
systemes_test = [
    (np.array([[2, 1], [1, 1]]), "Pont suspendu"),
    (np.array([[1, 1], [1, 1]]), "Structure instable"),
    (np.eye(2), "Structure parfaite"),
    (np.array([[100, 99], [99, 100]]), "Structure très corrélée")
]

for matrice, nom in systemes_test:
    analyser_stabilite_systeme(matrice, nom)
    print("-" * 40)
```

---

## ⚠️ **PIÈGES À ÉVITER : Les erreurs classiques**

### 🎯 **Erreur #1 : Matrices non carrées**

```python
print("=== PIÈGE #1 : MATRICES NON CARRÉES ===")
print("-" * 50)

# Matrice rectangulaire (non carrée)
A_rect = np.array([[1, 2, 3],
                   [4, 5, 6]])  # 2×3

print("Matrice rectangulaire (2×3) :")
print(A_rect)
print(f"Shape : {A_rect.shape}")

try:
    det_rect = np.linalg.det(A_rect)
    print("❌ Déterminant :", det_rect)
except np.linalg.LinAlgError as e:
    print("❌ ERREUR :", str(e))

try:
    inv_rect = np.linalg.inv(A_rect)
    print("❌ Inverse :", inv_rect)
except np.linalg.LinAlgError as e:
    print("❌ ERREUR :", str(e))

print("✅ SOLUTION : Utiliser la décomposition SVD pour les matrices rectangulaires")
```

### 🎯 **Erreur #2 : Précision numérique**

```python
print("=== PIÈGE #2 : PRÉCISION NUMÉRIQUE ===")
print("-" * 50)

# Matrice presque singulière
A_presque_sing = np.array([[1.0, 1.0],
                          [1.0, 1.0000000001]])  # Très proche de singulière

print("Matrice presque singulière :")
print(A_presque_sing)

det_presque = np.linalg.det(A_presque_sing)
print(".15f"print("   → Très proche de zéro !")

# Test d'inversibilité avec tolérance
if abs(det_presque) < 1e-10:
    print("❌ CONSIDÉRÉE COMME SINGULIÈRE")
else:
    try:
        inv_presque = np.linalg.inv(A_presque_sing)
        print("✅ Inverse calculée malgré la proximité")
        print("   → Mais résultats peu fiables !")
    except:
        print("❌ Impossible de calculer l'inverse")

print("💡 CONSEIL : Toujours vérifier le nombre de condition")
condition = np.linalg.cond(A_presque_sing)
print(".2f"print("   → > 1e10 = système mal conditionné")
```

### 🎯 **Erreur #3 : Confusion avec la transposée**

```python
print("=== PIÈGE #3 : CONFUSION TRANSPOSÉE vs INVERSE ===")
print("-" * 50)

A = np.array([[1, 2], [3, 4]])
print("Matrice originale A :")
print(A)
print()

# Transposée
A_T = A.T
print("Transposée A.T :")
print(A_T)
print()

# Inverse
A_inv = np.linalg.inv(A)
print("Inverse A⁻¹ :")
print(A_inv)
print()

# Produits différents
produit_T = A @ A_T
produit_inv = A @ A_inv

print("🔍 COMPARAISON DES PRODUITS :")
print("A × A.T (forme quadratique) :")
print(produit_T)
print()
print("A × A⁻¹ (matrice identité) :")
print(produit_inv)
print()

print("✅ RÈGLE À RETENIR :")
print("   • Transposée : symétrie et géométrie")
print("   • Inverse : annulation et résolution")
print("   • Deux concepts différents !")
```

---

## 📊 **GUIDE DE CHOIX : Quand utiliser quoi ?**

### 🎯 **Règles de décision stratégiques**

```python
print("=== GUIDE DE CHOIX : QUAND UTILISER QUOI ? ===")
print("-" * 80)

strategies = [
    ("Vérifier l'inversibilité d'une matrice", "np.linalg.det(A) != 0", "Test rapide de singularité"),
    ("Résoudre un système A×x = b", "np.linalg.inv(A) @ b ou np.linalg.solve(A, b)", "solve() plus efficace et stable"),
    ("Calculer le volume d'une transformation", "np.linalg.det(A)", "Interprétation géométrique"),
    ("Annuler une transformation", "np.linalg.inv(A) @ transformation", "Retour à l'état initial"),
    ("Évaluer la stabilité numérique", "np.linalg.cond(A)", "Nombre de condition"),
    ("Matrices rectangulaires", "np.linalg.pinv(A)", "Pseudo-inverse (Moore-Penrose)"),
    ("Systèmes surdéterminés", "np.linalg.lstsq(A, b)", "Moindres carrés"),
    ("Grande matrice creuse", "Méthodes itératives spécialisées", "Pas d'inverse explicite")
]

for situation, fonction, avantage in strategies:
    print("35")
```

---

## 🚀 **TECHNIQUES AVANCÉES**

### 🎯 **Résolution efficace de systèmes : solve() vs inv()**

```python
print("=== TECHNIQUES AVANCÉES : SOLVE() vs INV() ===")
print("Pourquoi solve() est souvent préférable")
print("-" * 80)

import time

# Système de test
np.random.seed(42)
A = np.random.randn(100, 100)
b = np.random.randn(100)

print("🔢 SYSTÈME 100×100 À RÉSOUDRE")

# Méthode 1 : Inverse explicite (moins efficace)
start = time.time()
x1 = np.linalg.inv(A) @ b
temps_inv = time.time() - start

# Méthode 2 : Solve directe (plus efficace)
start = time.time()
x2 = np.linalg.solve(A, b)
temps_solve = time.time() - start

print(".4f"print(".4f"print(".1f"print()
print("Vérification des résultats :", np.allclose(x1, x2))
print()

print("📚 POURQUOI SOLVE() EST MEILLEUR :")
print("   • Plus rapide : pas de calcul d'inverse explicite")
print("   • Plus stable : meilleure gestion des erreurs numériques")
print("   • Plus économe : moins de mémoire utilisée")
print("   • Plus précis : algorithmes optimisés")
```

### 🎯 **Pseudo-inverse pour matrices rectangulaires**

```python
print("=== TECHNIQUES AVANCÉES : PSEUDO-INVERSE ===")
print("Étendre le concept d'inverse aux matrices rectangulaires")
print("-" * 80)

# Matrice rectangulaire (surdéterminée)
A_rect = np.array([[1, 2, 3],
                   [4, 5, 6],
                   [7, 8, 9],
                   [10, 11, 12]])  # 4×3

b_rect = np.array([1, 2, 3, 4])     # 4×1

print("🔍 SYSTÈME SURDÉTERMINÉ (4 équations, 3 inconnues) :")
print("Matrice A (4×3) :")
print(A_rect)
print("Vecteur b (4×1) :", b_rect)
print()

# Pseudo-inverse (Moore-Penrose)
A_pinv = np.linalg.pinv(A_rect)
print("🔑 PSEUDO-INVERSE A⁺ :")
print(f"Shape : {A_pinv.shape}")
print()

# Solution par moindres carrés
x_solution = A_pinv @ b_rect
print("🎯 SOLUTION PAR MOINDRES CARRÉS :")
print(f"x = {x_solution}")
print()

# Vérification (approximative pour système surdéterminé)
approximation = A_rect @ x_solution
print("🔍 VÉRIFICATION A×x ≈ b :")
print(f"A×x = {approximation}")
print(f"b = {b_rect}")
print("Erreur résiduelle :", np.linalg.norm(approximation - b_rect))
```

---

## 🎉 **FÉLICITATIONS !**

Vous maîtrisez maintenant **le déterminant et l'inverse** ! 🎊

### 📚 **Ce que vous avez appris :**
- ✅ **Déterminant** : Mesure de la "force" et inversibilité des matrices
- ✅ **Inverse** : Outil pour annuler les transformations et résoudre les systèmes
- ✅ **Propriétés** : Relations algébriques entre det et inv
- ✅ **Applications** : Résolution de systèmes, transformations géométriques
- ✅ **Pièges** : Matrices singulières, précision numérique, confusion concepts
- ✅ **Techniques avancées** : solve(), pseudo-inverse, stabilité numérique

### 🚀 **Prochaines étapes :**
1. **Chapitre 8.3** : Valeurs propres et vecteurs propres
2. **Chapitre 9.1** : NumPy et fichiers
3. **Chapitre 9.2** : Lecture/écriture CSV

---

**Navigation :** ← [8.1 Produit matriciel](sous_chapitre_8_1_produit_matriciel.md) | [8.3 Valeurs propres](sous_chapitre_8_3_valeurs_propres.md) →

**Déterminant et inverse maîtrisés !** 🔍🔄🧮