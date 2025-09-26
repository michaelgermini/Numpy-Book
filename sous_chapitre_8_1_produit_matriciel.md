# 8.1 Produit matriciel : La puissance de l'algèbre linéaire

## 🎯 **Introduction : Les matrices comme chaînes de production**

### 🧠 **Pourquoi le produit matriciel est-il si puissant ?**

Imaginez que vous êtes **directeur d'une chaîne de production automobile** :

- **Matrice A** : Les ingrédients (acier, pneus, moteurs) nécessaires par modèle
- **Matrice B** : Les prix de chaque ingrédient
- **A × B** : Le coût total de production pour chaque modèle

**Le produit matriciel transforme vos données en informations stratégiques !**

```python
# 📊 ANALOGIE VISUELLE
print("=== ANALOGIE DE LA CHAÎNE DE PRODUCTION ===")
print("Matrice A × Matrice B = Nouvelles perspectives")
print("Comme assembler des pièces pour créer des voitures")
print()
print("Chaque élément du résultat = Une combinaison stratégique !")
```

---

## 🎨 **SCHÉMAS DU PRODUIT MATRICIEL**

### 📐 **Schéma 1 : Principe fondamental**

```
PRODUIT MATRICIEL : A × B = C
═══════════════════════════════════════════════════════════════

MATRICE A (m×n) :   MATRICE B (n×p) :   RÉSULTAT C (m×p) :
┌───┬───┬───┐       ┌───┬───┐           ┌───┬───┐
│a11│a12│a13│       │b11│b12│           │c11│c12│
├───┼───┼───┤       ├───┼───┤           ├───┼───┤
│a21│a22│a23│       │b21│b22│           │c21│c22│
└───┴───┴───┘       └───┴───┘           └───┴───┘
  (2×3)               (3×2)               (2×2)

CALCUL DÉTAILLÉ :
c11 = a11×b11 + a12×b21 + a13×b31
c12 = a11×b12 + a12×b22 + a13×b32
c21 = a21×b11 + a22×b21 + a23×b31
c22 = a21×b12 + a22×b22 + a23×b32

RÈGLE : colonnes_A = lignes_B
```

### 📐 **Schéma 2 : Visualisation étape par étape**

```
ÉTAPE PAR ÉTAPE : A(2×3) × B(3×2) = C(2×2)
═══════════════════════════════════════════════════════════════

ÉTAPE 1 : ALIGNEMENT DES MATRICES
A (2×3) :           B (3×2) :
┌───┬───┬───┐       ┌───┬───┐
│ 2 │ 3 │ 1 │       │ 4 │ 2 │
├───┼───┼───┤       ├───┼───┤
│ 1 │ 2 │ 3 │       │ 3 │ 1 │
└───┴───┴───┘       ├───┼───┤
                    │ 1 │ 2 │
                    └───┴───┘

ÉTAPE 2 : CALCUL DE CHAQUE ÉLÉMENT
C[0,0] = 2×4 + 3×3 + 1×1 = 8 + 9 + 1 = 18
C[0,1] = 2×2 + 3×1 + 1×2 = 4 + 3 + 2 = 9
C[1,0] = 1×4 + 2×3 + 3×1 = 4 + 6 + 3 = 13
C[1,1] = 1×2 + 2×1 + 3×2 = 2 + 2 + 6 = 10

ÉTAPE 3 : MATRICE RÉSULTAT
C (2×2) :
┌────┬────┐
│ 18 │  9 │
├────┼────┤
│ 13 │ 10 │
└────┴────┘
```

### 📐 **Schéma 3 : Interprétation géométrique**

```
INTERPRÉTATION GÉOMÉTRIQUE :
═══════════════════════════════════════════════════════════════

POINT DE VUE LIGNE :      POINT DE VUE COLONNE :
Chaque ligne de C =        Chaque colonne de C =
combinaison des lignes de A  combinaison des colonnes de B
avec coefficients de B       avec coefficients de A

LIGNE 1 DE C :           COLONNE 1 DE C :
2×[4,3,1] + 3×[2,1,2]   2×[4,3] + 1×[2,1] = [8+6, 6+3] = [14, 9]
+ 1×[1,2,?]

ANALOGIE :
• Lignes A : Recettes de cuisine
• Colonnes B : Ingrédients disponibles
• Résultat C : Coût total de chaque recette
```

### 📐 **Schéma 4 : Applications pratiques**

```
APPLICATION 1 : SYSTÈME ÉCONOMIQUE
═══════════════════════════════════════════════════════════════

SECTEURS ÉCONOMIQUES :    CONSOMMATION PAR SECTEUR :
Agriculture (100€)       │ 0.2 │ Agriculture
├───┬───┬───┐            ├───┼───┤
│0.3│0.1│0.2│ ← Indus   │ 0.4 │ Industrie
├───┼───┼───┤            ├───┼───┤
│0.2│0.3│0.1│ ← Serv    │ 0.3 │ Services
└───┴───┴───┘            └───┴───┘

PRODUCTION TOTALE = ÉCONOMIE × CONSOMMATION
Résultat : Valeur ajoutée par secteur

APPLICATION 2 : CHAÎNE DE PRODUCTION
═══════════════════════════════════════════════════════════════

MODÈLES :                PIÈCES NÉCESSAIRES :
SUV │4 roues│1 moteur│   │50€│ ← Roue
├───┬───┬───┤          ├───┼───┤
│2 │4 │1 │ ← Berline  │200€│ ← Moteur
├───┬───┬───┤          ├───┼───┤
│4 │4 │2 │ ← Camion   │100€│ ← Carrosserie
└───┴───┴───┘          └───┴───┘

COÛT TOTAL = MODÈLES × PRIX DES PIÈCES
```

### 📐 **Schéma 5 : Comparaison avec autres opérations**

```
COMPARAISON DES OPÉRATIONS :
═══════════════════════════════════════════════════════════════

MULTIPLICATION ÉLÉMENT (*) :    PRODUIT MATRICIEL (@) :
┌───┬───┐   ┌───┬───┐           ┌───┬───┐   ┌───┬───┐
│1│2│  ×  │3│4│  =           │1│2│  @  │3│4│  =
├───┼───┤   ├───┼───┤           ├───┼───┤   ├───┼───┤
│3│4│     │1│2│                │3│4│     │1│2│
└───┴───┘   └───┴───┘           └───┴───┘   └───┴───┘
                                    │5│6│
┌───┬───┐                          ├───┼───┤
│3│8│                            │11│14│
├───┼───┤                          └───┴───┘
│3│8│
└───┴───┘

CARACTÉRISTIQUES :
* : Même dimensions, éléments × éléments
@ : Dimensions compatibles, combinaisons linéaires
```

### 🔺 **Schéma 1 : Transformation Géométrique de Base**

```
TRANSFORMATION LINÉAIRE : Rotation de 90°
═══════════════════════════════════════════════════════════════

POINT ORIGINAL :     MATRICE DE ROTATION :     POINT TRANSFORMÉ :
┌───┐                ┌───┬───┐                ┌───┐
│ x │                │ 0 │-1 │                │-y │
├───┼───┐   ×        ├───┼───┤       =        ├───┼───┐
│ y │                │ 1 │ 0 │                │ x │
└───┘                └───┴───┘                └───┘

VISUALISATION :
   y ▲           y ▲
     │             │
     │   ● (x,y)   │   ● (-y,x)
     │             │
   x ──────►     x ──────►

EFFET : Rotation horaire de 90° autour de l'origine
```

### 🔺 **Schéma 2 : Homothétie (Mise à l'échelle)**

```
HOMOTHÉTIE : Agrandissement/Réduction
═══════════════════════════════════════════════════════════════

POINT ORIGINAL :     MATRICE D'HOMOTHÉTIE :     POINT TRANSFORMÉ :
┌───┐                ┌───┬───┐                 ┌───┐
│ x │                │ k │ 0 │                 │k*x│
├───┼───┐   ×        ├───┼───┤        =        ├───┼───┐
│ y │                │ 0 │ k │                 │k*y│
└───┘                └───┴───┘                 └───┘

VISUALISATION :
   y ▲           y ▲
     │             │
     │   ● (x,y)   │   ● (k*x,k*y)
     │             │
   x ──────►     x ──────►

EFFET :
• k > 1 : Agrandissement
• k < 1 : Réduction
• k = -1 : Symétrie centrale
```

### 🔺 **Schéma 3 : Cisaillement (Shear)**

```
CISAILLEMENT : Déformation oblique
═══════════════════════════════════════════════════════════════

POINT ORIGINAL :     MATRICE DE CISAILLEMENT :     POINT TRANSFORMÉ :
┌───┐                ┌───┬───┐                   ┌───┐
│ x │                │ 1 │ k │                   │ x │
├───┼───┐   ×        ├───┼───┤          =        ├───┼───┐
│ y │                │ 0 │ 1 │                   │k*x+y│
└───┘                └───┴───┘                   └───┘

VISUALISATION :
   y ▲           y ▲
     │             │
     │   ● (x,y)   │   ● (x,k*x+y)
     │             │
   x ──────►     x ──────►

EFFET : Décalage horizontal proportionnel à x
```

### 🔺 **Schéma 4 : Projection orthogonale**

```
PROJECTION ORTHOGONALE : Sur un axe
═══════════════════════════════════════════════════════════════

POINT 3D :           PROJECTION SUR XY :          POINT 2D :
┌───┐                ┌───┬───┬───┐                ┌───┐
│ x │                │ 1 │ 0 │ 0 │                │ x │
├───┼───┐   ×        ├───┼───┼───┤       =        ├───┼───┐
│ y │                │ 0 │ 1 │ 0 │                │ y │
├───┼───┤            ├───┼───┼───┤                └───┘
│ z │                │ 0 │ 0 │ 0 │
└───┘                └───┴───┴───┘

VISUALISATION 3D :
     z ▲
       │   ● (x,y,z)
       │  /
       │ /
     y ──────►
      /
     /
   x

EFFET : Projection parallèle sur le plan XY
```

### 🔺 **Schéma 5 : Composition de transformations**

```
COMPOSITION DE TRANSFORMATIONS : A × B × v
═══════════════════════════════════════════════════════════════

ÉTAPE 1 : HOMOTHÉTIE (×2)      ÉTAPE 2 : ROTATION (90°)
┌───┐   ┌───┬───┐   ┌───┐      ┌───┐   ┌───┬───┐   ┌───┐
│ x │   │ 2 │ 0 │   │2x│      │2x│    │ 0 │-1 │   │-2y│
├───┼───┼───┼───┤   ├───┼───┼  ├───┼───┼───┼───┤   ├───┼───┼
│ y │ × │ 0 │ 2 │ = │2y│      │2y│ ×  │ 1 │ 0 │ = │ 2x│
└───┘   └───┴───┘   └───┘      └───┘   └───┴───┘   └───┘

RÉSULTAT FINAL : (ROTATION ∘ HOMOTHÉTIE)(v) = (-2y, 2x)

VISUALISATION :
   y ▲           y ▲
     │   ●         │   ●
     │  (x,y)      │  (2x,2y)
     │             │
   x ──────►     x ──────►

   y ▲           y ▲
     │   ●         │   ●
     │ (2x,2y)     │ (-2y,2x)
     │             │
   x ──────►     x ──────►

EFFET : Agrandissement suivi de rotation
```

### 🔺 **Schéma 6 : Espace vectoriel et transformations**

```
ESPACE VECTORIEL AVEC BASE TRANSFORMÉE
═══════════════════════════════════════════════════════════════

BASE CANONIQUE :    MATRICE DE CHANGEMENT :    NOUVELLE BASE :
┌───┐   ┌───┐       ┌───┬───┐                   ┌───┐   ┌───┐
│ 1 │   │ 0 │       │ a │ c │                   │ a │   │ c │
├───┼───┼───┤       ├───┼───┤                   ├───┼───┼───┤
│ 0 │   │ 1 │       │ b │ d │                   │ b │   │ d │
└───┘   └───┘       └───┴───┘                   └───┘   └───┘
  e₁     e₂           M                             e₁'    e₂'

COORDONNÉES D'UN POINT :
• Dans l'ancienne base : v = x*e₁ + y*e₂
• Dans la nouvelle base : v = x'*e₁' + y'*e₂'
• Relation : [x', y']ᵀ = M⁻¹ × [x, y]ᵀ

VISUALISATION :
   y ▲           y ▲
     │             │
     │   ● (x,y)   │   ● (x',y')
     │             │
   x ──────►     x ──────►

EFFET : Changement de repère
```

### 🔺 **Schéma 7 : Applications graphiques**

```
APPLICATIONS GRAPHIQUES : Transformations 2D
═══════════════════════════════════════════════════════════════

FORME ORIGINALE :   HOMOTHÉTIE ×2 :          ROTATION 45° :
┌───┬───┬───┐       ┌───┬───┬───┐           ┌───┬───┬───┐
│ • │   │   │       │ • │   │   │           │   │ • │   │
├───┼───┼───┤       ├───┼───┼───┤           ├───┼───┼───┤
│   │ • │   │       │   │   │   │           │ • │   │ • │
├───┼───┼───┤       ├───┼───┼───┤           ├───┼───┼───┤
│   │   │ • │       │   │   │   │           │   │ • │   │
└───┴───┴───┘       └───┴───┴───┘           └───┴───┴───┘

SYSTÈME DE COORDONNÉES :
• Origine (0,0) : Coin inférieur gauche
• Axe X : Vers la droite
• Axe Y : Vers le haut
• Transformation affine : Translation + Linéaire

EFFETS VISUELS :
• Homothétie : Agrandissement uniforme
• Rotation : Pivotement autour d'un point
• Cisaillement : Déformation oblique
• Projection : Réduction de dimension
```

---

## 🔺 **GÉOMÉTRIE DES TRANSFORMATIONS LINÉAIRES**

### 🎯 **Principe fondamental : Combinaison linéaire des colonnes**

```python
import numpy as np

print("=== PRODUIT MATRICIEL : L'ASSEMBLAGE INTELLIGENT ===")
print("Comme combiner des ingrédients pour créer des plats")
print("-" * 80)

# Simulation d'une chaîne de production
print("🏭 CHAÎNE DE PRODUCTION AUTOMOBILE :")
print()

# Matrice des besoins : (modèles × ingrédients)
besoins = np.array([
    [2, 4, 1, 8],  # Modèle A : acier, pneus, moteurs, électronique
    [3, 4, 1, 6],  # Modèle B
    [1, 4, 2, 10]  # Modèle C
])

# Matrice des prix : (ingrédients × prix)
prix = np.array([
    [50],   # Prix acier
    [100],  # Prix pneus
    [5000], # Prix moteurs
    [200]   # Prix électronique
])

modeles = ['Modèle A', 'Modèle B', 'Modèle C']
ingredients = ['Acier', 'Pneus', 'Moteurs', 'Électronique']

print("📋 BESOINS PAR MODÈLE :")
for i, modele in enumerate(modeles):
    print(f"   {modele} : {besoins[i]}")

print("
💰 PRIX PAR INGRÉDIENT :")
for i, ingredient in enumerate(ingredients):
    print("6")

print()
print("🔢 CALCUL DU COÛT TOTAL PAR MODÈLE :")

# Produit matriciel : besoins × prix
cout_total = besoins @ prix

print("besoins @ prix = Coût total par modèle")
print(f"Forme : {besoins.shape} × {prix.shape} = {cout_total.shape}")
print()

for i, modele in enumerate(modeles):
    print("8")

print()
print("✅ LE PRODUIT MATRICIEL RÉVÈLE LES COÛTS CACHÉS !")
```

#### **📊 Visualisation ASCII du produit matriciel :**
```
BESOINS (3×4) :
┌─────────┬─────────┬─────────┬─────────┐
│ Modèle A│ Modèle B│ Modèle C│         │
├─────────┼─────────┼─────────┼─────────┤
│   2     │   3     │   1     │ ← Acier │
│   4     │   4     │   4     │ ← Pneus │
│   1     │   1     │   2     │ ← Moteurs│
│   8     │   6     │  10     │ ← Électr│
└─────────┴─────────┴─────────┴─────────┘

PRIX (4×1) :
┌─────────┐
│  50     │ ← Acier
│ 100     │ ← Pneus
│5000     │ ← Moteurs
│ 200     │ ← Électr
└─────────┘

RÉSULTAT (3×1) :
┌─────────┐
│ 6500    │ ← Coût Modèle A
│ 7300    │ ← Coût Modèle B
│ 9500    │ ← Coût Modèle C
└─────────┘
```

---

## 🎯 **LES OPÉRATEURS : @ vs np.dot() vs np.matmul()**

### 🎯 **L'opérateur @ : Moderne et intuitif**

```python
print("=== L'OPÉRATEUR @ : MODERNE ET INTUITIF ===")
print("Comme utiliser une calculatrice dernier cri")
print("-" * 80)

# Matrices de test
A = np.array([[1, 2, 3],
              [4, 5, 6]])

B = np.array([[7, 8],
              [9, 10],
              [11, 12]])

print("Matrice A (2×3) :")
print(A)
print()
print("Matrice B (3×2) :")
print(B)
print()

# Produit matriciel avec @
resultat_at = A @ B
print("A @ B = PRODUIT MATRICIEL :")
print(resultat_at)
print(f"Forme : {resultat_at.shape}")
print()

# Comparaison avec calcul manuel de l'élément (0,0)
element_00_manuel = (A[0,0] * B[0,0] + A[0,1] * B[1,0] + A[0,2] * B[2,0])
print("Vérification élément (0,0) :")
print(f"   Calcul manuel : {element_00_manuel}")
print(f"   Avec @ : {resultat_at[0,0]}")
print(f"   Cohérent : {element_00_manuel == resultat_at[0,0]}")
```

### 🎯 **np.dot() : Historique et flexible**

```python
print("=== NP.DOT() : HISTORIQUE ET FLEXIBLE ===")
print("Comme utiliser un vieux calculateur fiable")
print("-" * 80)

# Même matrices
resultat_dot = np.dot(A, B)
print("np.dot(A, B) = PRODUIT MATRICIEL :")
print(resultat_dot)
print()

# np.dot() avec vecteurs (produit scalaire)
vecteur_u = np.array([1, 2, 3])
vecteur_v = np.array([4, 5, 6])

produit_scalaire = np.dot(vecteur_u, vecteur_v)
print("Produit scalaire avec np.dot() :")
print(f"   {vecteur_u} • {vecteur_v} = {produit_scalaire}")
print(f"   Vérification : {np.sum(vecteur_u * vecteur_v)}")
print()

# Comparaison des méthodes
print("🔄 COMPARAISON DES MÉTHODES :")
print("   • @ : Syntaxe moderne, claire")
print("   • np.dot() : Historique, flexible")
print(f"   • Résultats identiques : {np.array_equal(resultat_at, resultat_dot)}")
```

### 🎯 **np.matmul() : Fonction claire**

```python
print("=== NP.MATMUL() : FONCTION CLAIRE ===")
print("Comme appeler une fonction spécialisée")
print("-" * 80)

resultat_matmul = np.matmul(A, B)
print("np.matmul(A, B) = PRODUIT MATRICIEL :")
print(resultat_matmul)
print()

# Avantages de np.matmul() pour les dimensions élevées
A_3d = np.random.rand(2, 3, 4)
B_3d = np.random.rand(2, 4, 5)

print("Tenseurs 3D :")
print(f"   A shape : {A_3d.shape}")
print(f"   B shape : {B_3d.shape}")
print()

# np.matmul() gère parfaitement les dimensions élevées
resultat_3d = np.matmul(A_3d, B_3d)
print("Produit tensoriel :")
print(f"   Résultat shape : {resultat_3d.shape}")
print("   → (2×3×4) × (2×4×5) = (2×3×5)")
```

---

## 📊 **PRODUITS SPÉCIALISÉS : Au-delà du classique**

### 🎯 **Produit scalaire : Projection d'un vecteur sur l'autre**

```python
print("=== PRODUIT SCALAIRE : PROJECTION VECTORIELLE ===")
print("Comme mesurer la similarité entre deux directions")
print("-" * 80)

# Vecteurs représentant des directions
vent_direction = np.array([1, 0])  # Vent vers l'est
maison_direction = np.array([0.5, 0.866])  # Maison à 60° nord-est

# Produit scalaire
similarite = np.dot(vent_direction, maison_direction)
print("🔄 SIMILARITÉ ENTRE DIRECTIONS :")
print(f"   Vent : {vent_direction} (vers l'est)")
print(f"   Maison : {maison_direction} (à 60° nord-est)")
print(f"   Produit scalaire : {similarite:.3f}")
print()

# Interprétation géométrique
norme_vent = np.linalg.norm(vent_direction)
norme_maison = np.linalg.norm(maison_direction)
cos_angle = similarite / (norme_vent * norme_maison)
angle_radians = np.arccos(np.clip(cos_angle, -1, 1))
angle_degrees = np.degrees(angle_radians)

print("📐 INTERPRÉTATION GÉOMÉTRIQUE :")
print(f"   Angle entre directions : {angle_degrees:.1f}°")
print("   → Plus l'angle est petit, plus les directions sont similaires"
```

### 🎯 **Produit vectoriel : Création d'une nouvelle dimension**

```python
print("=== PRODUIT VECTORIEL : NOUVELLE DIMENSION ===")
print("Comme créer une force perpendiculaire")
print("-" * 80)

# Vecteurs 3D (forces)
force_1 = np.array([1, 0, 0])  # Force vers l'est
force_2 = np.array([0, 1, 0])  # Force vers le nord

# Produit vectoriel
force_resultante = np.cross(force_1, force_2)
print("🔄 PRODUIT VECTORIEL 3D :")
print(f"   Force 1 : {force_1} (vers l'est)")
print(f"   Force 2 : {force_2} (vers le nord)")
print(f"   Résultante : {force_resultante} (vers le haut)")
print()

# Vérification manuelle
rx = force_1[1]*force_2[2] - force_1[2]*force_2[1]  # i
ry = force_1[2]*force_2[0] - force_1[0]*force_2[2]  # j
rz = force_1[0]*force_2[1] - force_1[1]*force_2[0]  # k

verification = np.array([rx, ry, rz])
print("🔍 VÉRIFICATION MANUELLE :")
print(f"   Calcul manuel : {verification}")
print(f"   Avec np.cross : {force_resultante}")
print(f"   Cohérent : {np.allclose(force_resultante, verification)}")
```

---

## 🤖 **APPLICATIONS RÉELLES : Cas concrets**

### 📊 **Exemple 1 : Réseau de neurones (Forward Pass)**

```python
print("=== APPLICATION 1 : RÉSEAU DE NEURONES ===")
print("Propagation avant des données dans un réseau")
print("-" * 60)

# Architecture : 4 entrées → 3 neurones cachés → 2 sorties
np.random.seed(42)

# Couche d'entrée (4 features)
X = np.array([[0.5, 0.8, 0.2, 0.9]])  # 1 échantillon, 4 features
print("📥 DONNÉES D'ENTRÉE :")
print(f"   Shape : {X.shape}")
print(f"   Valeurs : {X.flatten()}")
print()

# Poids couche cachée (4 entrées × 3 neurones)
W1 = np.random.randn(4, 3)
b1 = np.random.randn(3)

print("🔗 COUCHE CACHÉE :")
print(f"   Poids W1 : {W1.shape}")
print(f"   Biais b1 : {b1.shape}")
print()

# Propagation avant couche cachée
Z1 = X @ W1 + b1  # Produit matriciel + biais
A1 = np.maximum(0, Z1)  # ReLU activation

print("   Calcul Z1 = X @ W1 + b1 :")
print(f"   Z1 shape : {Z1.shape}")
print(f"   A1 (ReLU) : {A1.flatten()}")
print()

# Poids couche sortie (3 neurones × 2 sorties)
W2 = np.random.randn(3, 2)
b2 = np.random.randn(2)

print("🎯 COUCHE SORTIE :")
print(f"   Poids W2 : {W2.shape}")
print(f"   Biais b2 : {b2.shape}")
print()

# Propagation avant couche sortie
Z2 = A1 @ W2 + b2
A2 = 1 / (1 + np.exp(-Z2))  # Sigmoid activation

print("   Calcul Z2 = A1 @ W2 + b2 :")
print(f"   Z2 shape : {Z2.shape}")
print(f"   A2 (sigmoid) : {A2.flatten()}")
print()

prob_classe_0 = A2[0, 0]
prob_classe_1 = A2[0, 1]
prediction = np.argmax(A2, axis=1)[0]

print("🎲 PRÉDICTION FINALE :")
print(".3f"print(".3f"print(f"   Classe prédite : {prediction} ({'Classe 0' if prediction == 0 else 'Classe 1'})")
```

### 🎬 **Exemple 2 : Transformations géométriques 3D**

```python
print("=== APPLICATION 2 : TRANSFORMATIONS 3D ===")
print("Rotation et translation d'objets 3D")
print("-" * 60)

def matrice_rotation_3d(angle_x, angle_y, angle_z):
    """Création d'une matrice de rotation 3D composite"""

    # Rotation autour de X
    Rx = np.array([
        [1, 0, 0],
        [0, np.cos(angle_x), -np.sin(angle_x)],
        [0, np.sin(angle_x), np.cos(angle_x)]
    ])

    # Rotation autour de Y
    Ry = np.array([
        [np.cos(angle_y), 0, np.sin(angle_y)],
        [0, 1, 0],
        [-np.sin(angle_y), 0, np.cos(angle_y)]
    ])

    # Rotation autour de Z
    Rz = np.array([
        [np.cos(angle_z), -np.sin(angle_z), 0],
        [np.sin(angle_z), np.cos(angle_z), 0],
        [0, 0, 1]
    ])

    # Matrice composite (ordre : Z × Y × X)
    return Rz @ Ry @ Rx

# Points d'un cube
cube_points = np.array([
    [0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0],  # Face avant
    [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1]   # Face arrière
])

print("📦 POINTS DU CUBE ORIGINAL :")
for i, point in enumerate(cube_points):
    print("6")
print()

# Angles de rotation
angle_x, angle_y, angle_z = np.radians([30, 45, 60])

# Matrice de rotation composite
matrice_rotation = matrice_rotation_3d(angle_x, angle_y, angle_z)
print("🔄 MATRICE DE ROTATION COMPOSITE :")
print("   Rotation X 30° × Y 45° × Z 60°")
print(f"   Shape : {matrice_rotation.shape}")
print()

# Application de la transformation
points_transformes = (matrice_rotation @ cube_points.T).T

print("🎯 POINTS APRÈS TRANSFORMATION :")
for i, point in enumerate(points_transformes):
    print("6")
print()

# Vérification : le centre géométrique doit être préservé
centre_original = np.mean(cube_points, axis=0)
centre_transforme = np.mean(points_transformes, axis=0)

print("⚖️ VÉRIFICATION DE LA TRANSFORMATION :")
print(".3f"print(".3f"print(".3f"print("   → Centre préservé : rotation pure")
```

### 📈 **Exemple 3 : Système de recommandation**

```python
print("=== APPLICATION 3 : SYSTÈME DE RECOMMANDATION ===")
print("Prédiction des préférences utilisateur-item")
print("-" * 60)

np.random.seed(42)

# Dimensions du système
n_utilisateurs = 100
n_items = 50
n_factors = 10  # Facteurs latents

# Matrices de facteurs latents
facteurs_utilisateur = np.random.randn(n_utilisateurs, n_factors)
facteurs_item = np.random.randn(n_items, n_factors)

print("👥 SYSTÈME DE RECOMMANDATION :")
print(f"   Utilisateurs : {n_utilisateurs}")
print(f"   Items : {n_items}")
print(f"   Facteurs latents : {n_factors}")
print()

# Prédiction complète des ratings
predictions_completes = facteurs_utilisateur @ facteurs_item.T
print("🔮 PRÉDICTIONS COMPLETES :")
print(f"   Matrice shape : {predictions_completes.shape}")
print("   → Tous les ratings utilisateur-item prédits"
print()

# Recommandations pour un utilisateur spécifique
utilisateur_id = 5
ratings_utilisateur = predictions_completes[utilisateur_id]

# Top 5 recommandations
top_5_indices = np.argsort(ratings_utilisateur)[-5:][::-1]
top_5_scores = ratings_utilisateur[top_5_indices]

print("🎯 TOP 5 RECOMMANDATIONS POUR L'UTILISATEUR 5 :")
for i, (item_idx, score) in enumerate(zip(top_5_indices, top_5_scores)):
    print("6")
print()

# Similarité entre items
similarites_items = facteurs_item @ facteurs_item.T
print("🔗 SIMILARITÉS ENTRE ITEMS :")
print(f"   Matrice shape : {similarites_items.shape}")
print("   → Mesure de similarité entre chaque paire d'items"
print()

# Items similaires à l'item 10
item_cible = 10
similarites_avec_cible = similarites_items[item_cible]
items_similaires = np.argsort(similarites_avec_cible)[-6:-1][::-1]  # Top 5 sauf lui-même

print("🔍 ITEMS SIMILAIRES À L'ITEM 10 :")
for i, item_idx in enumerate(items_similaires):
    similarite = similarites_avec_cible[item_idx]
    print("6")
```

---

## ⚠️ **PIÈGES À ÉVITER : Les erreurs classiques**

### 🎯 **Erreur #1 : Dimensions incompatibles**

```python
print("=== PIÈGE #1 : DIMENSIONS INCOMPATIBLES ===")
print("-" * 50)

A = np.array([[1, 2, 3], [4, 5, 6]])     # (2, 3)
B = np.array([[7, 8], [9, 10]])          # (2, 2)

print(f"Matrice A : {A.shape}")
print(f"Matrice B : {B.shape}")

try:
    result = A @ B  # (2, 3) × (2, 2) = IMPOSSIBLE
    print("✅ Produit réussi :", result.shape)
except ValueError as e:
    print("❌ Erreur :", str(e))
    print("💡 Règle : colonnes(A) = lignes(B)")

# Correction
C = B.T  # Transposée de B : (2, 2) → (2, 2) mais colonnes(A)=3 ≠ lignes(B.T)=2
D = np.random.rand(3, 4)  # (3, 4) - maintenant compatible
result_correct = A @ D
print("✅ Correction :", f"{A.shape} × {D.shape} = {result_correct.shape}")
```

### 🎯 **Erreur #2 : Confusion * vs @**

```python
print("=== PIÈGE #2 : * vs @ ===")
print("-" * 50)

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("Matrices A et B (2×2) :")
print("A =", A.flatten())
print("B =", B.flatten())
print()

produit_element_wise = A * B
produit_matriciel = A @ B

print("❌ A * B (élément-par-élément) :")
print(produit_element_wise)
print()

print("✅ A @ B (produit matriciel) :")
print(produit_matriciel)
print()

print("🔍 Différences :")
print("   • A * B : chaque élément multiplié séparément")
print("   • A @ B : combinaison linéaire selon les règles matricielles")
print(f"   • Résultats différents : {not np.array_equal(produit_element_wise, produit_matriciel)}")
```

### 🎯 **Erreur #3 : Mauvaise interprétation des résultats**

```python
print("=== PIÈGE #3 : INTERPRÉTATION ERRONÉE ===")
print("-" * 50)

# Exemple avec des ventes et prix
ventes_mensuelles = np.array([[100, 200, 150],  # Produit A
                              [80, 250, 120]])   # Produit B

prix_produits = np.array([[10], [15], [20]])     # Prix par produit

print("📊 DONNÉES DE VENTES :")
print("   Ventes mensuelles (2 produits × 3 mois) :")
print(f"   {ventes_mensuelles}")
print("   Prix (3 produits × 1) :")
print(f"   {prix_produits.flatten()}")
print()

# Calcul des revenus
revenus = ventes_mensuelles @ prix_produits
print("💰 REVENUS PAR PRODUIT :")
print(f"   {revenus.flatten()}")
print()

# Interprétation correcte
print("✅ INTERPRÉTATION CORRECTE :")
print("   • Produit A : 100×10 + 200×15 + 150×20 = 100×10 + 200×15 + 150×20")
print("   • Produit B : 80×10 + 250×15 + 120×20 = 80×10 + 250×15 + 120×20")
print()

calcul_manuel_A = 100*10 + 200*15 + 150*20
calcul_manuel_B = 80*10 + 250*15 + 120*20
print("🔍 VÉRIFICATION MANUELLE :")
print(f"   Produit A : {calcul_manuel_A}")
print(f"   Produit B : {calcul_manuel_B}")
print(f"   Cohérent : {np.array_equal(revenus.flatten(), [calcul_manuel_A, calcul_manuel_B])}")
```

---

## 📊 **GUIDE DE CHOIX : Quelle méthode quand ?**

### 🎯 **Règles de décision stratégiques**

```python
print("=== GUIDE DE CHOIX : QUELLE MÉTHODE QUAND ? ===")
print("-" * 80)

strategies = [
    ("Code moderne Python 3.5+", "@", "Syntaxe intuitive, performances optimales"),
    ("Vecteurs 1D (produit scalaire)", "np.dot(u, v)", "Fonction historique dédiée"),
    ("Tenseurs multidimensionnels", "np.matmul(A, B)", "Gestion claire des dimensions élevées"),
    ("Compatibilité legacy", "np.dot(A, B)", "Code existant, rétrocompatibilité"),
    ("Fonction dans expressions", "np.matmul(A, B)", "Lisibilité dans les pipelines"),
    ("Calculs vectoriels simples", "u @ v", "Concision maximale"),
    ("Matrices carrées standard", "A @ B", "Performance optimale"),
    ("Debug et pédagogie", "np.matmul(A, B)", "Clarté maximale")
]

for contexte, methode, avantage in strategies:
    print("20")
```

---

## 🚀 **PERFORMANCE : Comparaisons détaillées**

### 🎯 **Benchmark des différentes méthodes**

```python
print("=== BENCHMARK : PERFORMANCE COMPARÉE ===")
print("-" * 80)

import time

tailles = [(10, 10), (50, 50), (100, 100)]

for taille in tailles:
    A = np.random.rand(*taille)
    B = np.random.rand(*taille)

    print(f"📏 MATRICES {taille[0]}×{taille[0]} :")

    # Test @
    start = time.time()
    for _ in range(100):
        C1 = A @ B
    temps_at = time.time() - start

    # Test np.dot()
    start = time.time()
    for _ in range(100):
        C2 = np.dot(A, B)
    temps_dot = time.time() - start

    # Test np.matmul()
    start = time.time()
    for _ in range(100):
        C3 = np.matmul(A, B)
    temps_matmul = time.time() - start

    print(".4f")
    print(".4f")
    print(".4f")
    print(".1f")
    print(".1f")
    print()
```

---

## 🎉 **FÉLICITATIONS !**

Vous maîtrisez maintenant **le produit matriciel** ! 🎊

### 📚 **Ce que vous avez appris :**
- ✅ **Produit matriciel** : Combinaison linéaire des colonnes
- ✅ **Opérateur @** : Moderne, intuitif, performant
- ✅ **np.dot()** : Historique, flexible, scalaire
- ✅ **np.matmul()** : Fonction claire, multidimensionnel
- ✅ **Applications** : ML, géométrie, recommandations
- ✅ **Pièges** : Dimensions, interprétation, performance

### 🚀 **Prochaines étapes :**
1. **Chapitre 8.2** : Valeurs propres et vecteurs propres
2. **Chapitre 8.3** : Déterminants et inverses
3. **Chapitre 9.1** : NumPy et fichiers

---

**Navigation :** ← [7.3 Split et tiling](sous_chapitre_7_3_split_tiling.md) | [8.2 Valeurs propres](sous_chapitre_8_2_valeurs_propres.md) →

**Produit matriciel maîtrisé !** 🧮📐🔢