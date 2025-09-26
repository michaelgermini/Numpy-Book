# 7.3 Split et Tiling : Diviser et répéter avec style

## 🎯 **Introduction : L'art de la division et de la répétition**

### 🧠 **Pourquoi diviser et répéter les données ?**

Imaginez que vous êtes un **chef cuisinier** avec une énorme pizza à partager :

- **Split** : Comme découper la pizza en parts égales pour les convives
- **Tiling** : Comme répéter un motif décoratif sur toute la surface
- **Array split** : Comme partager même si les parts ne sont pas parfaitement égales

**Ces opérations permettent de restructurer vos données exactement comme vous le souhaitez !**

```python
# 📊 ANALOGIE VISUELLE
print("=== ANALOGIE DU CHEF CUISINIER ===")
print("Split = Découper la pizza en parts")
print("Array split = Partager même avec parts inégales")
print("Tile = Répéter le motif décoratif")
print("Repeat = Multiplier chaque ingrédient")
print()
print("Chaque technique = Une façon différente de préparer les données !")
```

---

## 🍕 **SPLIT : L'art de découper**

### 🎯 **Principe fondamental : Découper selon des règles précises**

```python
import numpy as np

print("=== SPLIT : L'ART DE LA DÉCOUPE PRÉCISE ===")
print("Comme découper une pizza en parts parfaites")
print("-" * 80)

# Création d'une grande pizza (série de données)
pizza = np.arange(20)
print("🍕 GRANDE PIZZA (20 parts) :")
print(f"   Parts : {pizza}")
print(f"   Total : {len(pizza)} parts")
print()

# Découpe en parts égales (split classique)
parts_egales = np.split(pizza, 4)  # 4 convives
print("🎯 DÉCOUPE EN 4 PARTS ÉGALES :")
for i, part in enumerate(parts_egales):
    print("6")
print("   → Chaque convive reçoit 5 parts"
print()

# Découpe aux positions spécifiques
parts_personnalisees = np.split(pizza, [5, 12, 17])  # Positions de coupe
print("🎨 DÉCOUPE PERSONNALISÉE :")
for i, part in enumerate(parts_personnalisees):
    print("6")
print("   → Parts de tailles différentes selon les appétits"
```

#### **📊 Visualisation ASCII de la découpe :**
```
PIZZA ORIGINALE : [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19]
                    └─────────────────────────────────────────────────┘

SPLIT(4) :
┌─────────────┐  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│ 0 1 2 3 4   │  │ 5 6 7 8 9   │  │10 11 12 13│  │14 15 16 17│
│             │  │             │  │14         │  │18 19      │
└─────────────┘  └─────────────┘  └─────────────┘  └─────────────┘

SPLIT([5,12,17]) :
┌─────────────┐  ┌──────────────────┐  ┌─────────────┐  ┌─────────────┐
│ 0 1 2 3 4   │  │ 5 6 7 8 9 10 11│  │12 13 14 15│  │16 17 18 19│
│             │  │12                │  │16         │  │           │
└─────────────┘  └──────────────────┘  └─────────────┘  └─────────────┘
```

---

## 🍴 **ARRAY_SPLIT : La découpe flexible**

### 🎯 **Principe : Partager même avec parts inégales**

```python
print("=== ARRAY_SPLIT : LA DÉCOUPE FLEXIBLE ===")
print("Comme partager un gâteau même avec appétits différents")
print("-" * 80)

# Gâteau avec 17 parts (pas divisible par 3)
gateau = np.arange(17)
print("🍰 GÂTEAU DE 17 PARTS :")
print(f"   Parts : {gateau}")
print()

# Tentative avec split normal (échoue)
try:
    parts_normal = np.split(gateau, 3)
except ValueError as e:
    print("❌ SPLIT NORMAL IMPOSSIBLE :")
    print(f"   Erreur : {e}")
    print("   → 17 n'est pas divisible par 3")
print()

# Solution avec array_split (flexible)
parts_flexibles = np.array_split(gateau, 3)
print("✅ ARRAY_SPLIT FLEXIBLE :")
for i, part in enumerate(parts_flexibles):
    print("6")
print("   → Parts de tailles légèrement différentes (6, 6, 5)"
print()

# Comparaison détaillée
print("🔄 COMPARAISON SPLIT vs ARRAY_SPLIT :")
print("   • split() : Strict, parties égales uniquement")
print("   • array_split() : Flexible, parties inégales acceptées")
print("   • Résultat : Même interface d'utilisation"
```

---

## 🔪 **VSPLIT, HSPLIT, DSPLIT : Découpes spécialisées**

### 🎯 **Principe : Découper selon les dimensions naturelles**

```python
print("=== SPLIT SPÉCIALISÉS : DÉCOUPES DIMENSIONNELLES ===")
print("Comme découper une matrice selon ses axes naturels")
print("-" * 80)

# Création d'une matrice de photos de famille
famille = np.arange(24).reshape(6, 4)  # 6 rangées × 4 colonnes
print("👨‍👩‍👧‍👦 MATRICE FAMILLE (6×4) :")
print(f"   Membres : {famille.shape}")
print("   Contenu :")
print(famille)
print()

# vsplit : découper verticalement (par rangées)
groupes_vertical = np.vsplit(famille, 3)  # 3 groupes de 2 rangées chacun
print("📏 VSPLIT EN 3 GROUPES VERTICAUX :")
for i, groupe in enumerate(groupes_vertical):
    print("6")
    print("   Contenu :")
    print(groupe)
    print()

# hsplit : découper horizontalement (par colonnes)
groupes_horizontal = np.hsplit(famille, 2)  # 2 groupes de 2 colonnes chacun
print("📐 HSPLIT EN 2 GROUPES HORIZONTAUX :")
for i, groupe in enumerate(groupes_horizontal):
    print("6")
    print("   Contenu :")
    print(groupe)
    print()

# Comparaison des méthodes
print("⚖️ COMPARAISON DES MÉTHODES :")
print("   • vsplit(matrix, n) ≡ split(matrix, n, axis=0)")
print("   • hsplit(matrix, n) ≡ split(matrix, n, axis=1)")
print("   • dsplit(tensor, n) ≡ split(tensor, n, axis=2)")
print("   • Avantage : Syntaxe plus intuitive"
```

#### **📊 Visualisation ASCII des découpes spécialisées :**
```
MATRICE ORIGINALE (6×4) :
┌───┬───┬───┬───┐
│ 0 │ 1 │ 2 │ 3 │
│ 4 │ 5 │ 6 │ 7 │
│ 8 │ 9 │10 │11 │
│12 │13 │14 │15 │
│16 │17 │18 │19 │
│20 │21 │22 │23 │
└───┴───┴───┴───┘

VSPLIT(3) - Découpe verticale :
┌───┬───┬───┬───┐     ┌───┬───┬───┬───┐     ┌───┬───┬───┬───┐
│ 0 │ 1 │ 2 │ 3 │     │ 8 │ 9 │10 │11 │     │16 │17 │18 │19 │
│ 4 │ 5 │ 6 │ 7 │     │12 │13 │14 │15 │     │20 │21 │22 │23 │
└───┴───┴───┴───┘     └───┴───┴───┴───┘     └───┴───┴───┴───┘

HSPLIT(2) - Découpe horizontale :
┌───┬───┐     ┌───┬───┐
│ 0 │ 1 │     │ 2 │ 3 │
│ 4 │ 5 │     │ 6 │ 7 │
│ 8 │ 9 │     │10 │11 │
│12 │13 │     │14 │15 │
│16 │17 │     │18 │19 │
│20 │21 │     │22 │23 │
└───┴───┘     └───┴───┘
```

---

## 🎨 **TILING : L'art de la répétition**

### 🎯 **Principe : Répéter des motifs comme un artiste**

```python
print("=== TILING : L'ART DE LA RÉPÉTITION ===")
print("Comme répéter un motif de mosaïque sur un mur entier")
print("-" * 80)

# Motif de base (tuile décorative)
tuile = np.array([[1, 0], [0, 1]])
print("🎭 MOTIF DE BASE (tuile 2×2) :")
print(tuile)
print()

# Répétition du motif (tiling)
mur_decoratif = np.tile(tuile, (3, 4))  # 3×4 répétitions
print("🖼️ MUR DÉCORATIF CRÉÉ PAR TILING :")
print("   tile(tuile, (3, 4)) → 3 répétitions verticales, 4 horizontales")
print(f"   Forme : {mur_decoratif.shape}")
print("   Motif répété :")
print(mur_decoratif)
print()

# Comparaison avec repeat
tuile_repeated = np.repeat(tuile, 3, axis=None)
print("🔄 COMPARAISON AVEC REPEAT :")
print("   • tile() : Répète le motif complet")
print("   • repeat() : Répète chaque élément individuellement")
print(f"   repeat() donne : {tuile_repeated[:10]}... (éléments individuels)")
```

#### **📊 Visualisation ASCII du tiling :**
```
MOTIF DE BASE :
┌───┬───┐
│ 1 │ 0 │
│ 0 │ 1 │
└───┴───┘

TILING (3,4) :
┌───┬───┬───┬───┬───┬───┬───┬───┐
│ 1 │ 0 │ 1 │ 0 │ 1 │ 0 │ 1 │ 0 │
│ 0 │ 1 │ 0 │ 1 │ 0 │ 1 │ 0 │ 1 │
│ 1 │ 0 │ 1 │ 0 │ 1 │ 0 │ 1 │ 0 │
│ 0 │ 1 │ 0 │ 1 │ 0 │ 1 │ 0 │ 1 │
│ 1 │ 0 │ 1 │ 0 │ 1 │ 0 │ 1 │ 0 │
│ 0 │ 1 │ 0 │ 1 │ 0 │ 1 │ 0 │ 1 │
└───┴───┴───┴───┴───┴───┴───┴───┘
```

---

## 🔁 **REPEAT : La répétition élément par élément**

### 🎯 **Principe : Multiplier chaque ingrédient**

```python
print("=== REPEAT : RÉPÉTITION ÉLÉMENT PAR ÉLÉMENT ===")
print("Comme multiplier chaque ingrédient d'une recette")
print("-" * 80)

# Ingrédients de base
ingredients = np.array(['Farine', 'Oeuf', 'Lait'])
print("🥚 INGRÉDIENTS DE BASE :")
for i, ingredient in enumerate(ingredients):
    print("6")
print()

# Répétition simple (multiplier chaque ingrédient)
ingredients_multiplies = np.repeat(ingredients, 3)
print("🍳 INGRÉDIENTS MULTIPLIÉS (repeat 3x) :")
for i, ingredient in enumerate(ingredients_multiplies):
    print("6")
print()

# Répétition par axe (pour matrices)
recette = np.array([['Farine', 'Sucre'], ['Oeuf', 'Beurre']])
print("📋 RECETTE MATRICIELLE :")
print(recette)
print()

# Répétition par lignes
recette_etendue_lignes = np.repeat(recette, 2, axis=0)
print("🔄 RÉPÉTITION PAR LIGNES (axis=0) :")
print(recette_etendue_lignes)
print()

# Répétition par colonnes
recette_etendue_colonnes = np.repeat(recette, 2, axis=1)
print("🔄 RÉPÉTITION PAR COLONNES (axis=1) :")
print(recette_etendue_colonnes)
```

---

## 🤖 **APPLICATIONS RÉELLES : Cas concrets**

### 📊 **Exemple 1 : Cross-validation pour Machine Learning**

```python
print("=== APPLICATION 1 : CROSS-VALIDATION ML ===")
print("Diviser les données pour entraîner et tester le modèle")
print("-" * 60)

# Simulation de données ML
np.random.seed(42)
X = np.random.randn(100, 5)  # 100 échantillons, 5 features
y = np.random.randint(0, 2, 100)  # Labels binaires

print("📊 DONNÉES ML :")
print(f"   Features X : {X.shape}")
print(f"   Labels y : {y.shape}")
print()

# Cross-validation 5-fold
n_folds = 5
fold_size = len(X) // n_folds

print("🎯 CROSS-VALIDATION 5-FOLD :")
for fold in range(n_folds):
    # Indices pour ce fold
    start = fold * fold_size
    end = start + fold_size

    # Split des données
    X_test = X[start:end]
    y_test = y[start:end]
    X_train = np.concatenate([X[:start], X[end:]])
    y_train = np.concatenate([y[:start], y[end:]])

    print("6")
    print("   → Modèle entraîné, puis évalué"
print()

# Version avec array_split (plus robuste)
folds_X = np.array_split(X, n_folds)
folds_y = np.array_split(y, n_folds)

print("🔄 VERSION AVEC ARRAY_SPLIT :")
for i, (fold_X, fold_y) in enumerate(zip(folds_X, folds_y)):
    print("6")
```

### 📸 **Exemple 2 : Traitement d'images (extraction de patches)**

```python
print("=== APPLICATION 2 : EXTRACTION DE PATCHES D'IMAGES ===")
print("Diviser une image en petits carrés pour l'analyse")
print("-" * 60)

# Simulation d'une image
image = np.random.rand(64, 64, 3)  # Image 64×64 RGB
patch_size = 16  # Patches de 16×16

print("📸 IMAGE ORIGINALE :")
print(f"   Dimensions : {image.shape}")
print()

# Extraction de patches (fenêtrage)
patches = []
for i in range(0, image.shape[0] - patch_size + 1, patch_size):
    for j in range(0, image.shape[1] - patch_size + 1, patch_size):
        patch = image[i:i+patch_size, j:j+patch_size, :]
        patches.append(patch)

patches_array = np.array(patches)
print("🧩 PATCHES EXTRAITS :")
print(f"   Nombre de patches : {len(patches)}")
print(f"   Dimensions par patch : {patches[0].shape}")
print(f"   Array complet : {patches_array.shape}")
print()

# Reconstruction simple (mosaïque)
n_patches_par_ligne = image.shape[1] // patch_size
lignes_image = []

for i in range(n_patches_par_ligne):
    start_idx = i * n_patches_par_ligne
    end_idx = (i + 1) * n_patches_par_ligne
    ligne_patches = patches[start_idx:end_idx]
    ligne_image = np.hstack(ligne_patches)
    lignes_image.append(ligne_image)

image_reconstruite = np.vstack(lignes_image)
print("🔄 RECONSTRUCTION :")
print(f"   Image reconstituée : {image_reconstruite.shape}")
print(f"   Reconstruction parfaite : {np.allclose(image, image_reconstruite)}")
```

### 📈 **Exemple 3 : Séries temporelles (fenêtrage glissant)**

```python
print("=== APPLICATION 3 : FENÊTRAGE DE SÉRIES TEMPORELLES ===")
print("Analyser des fenêtres temporelles avec chevauchement")
print("-" * 60)

# Simulation de données temporelles (prix d'une action)
np.random.seed(42)
prix = 100 + np.cumsum(np.random.randn(200) * 2)
temps = np.arange(len(prix))

print("📈 SÉRIE TEMPORELLE :")
print(f"   Prix sur {len(prix)} jours")
print(f"   Échantillon : {prix[:5]}...")
print()

# Fenêtrage glissant
taille_fenetre = 20
chevauchement = 10  # 10 jours de chevauchement

fenetres = []
indices_fenetres = []

for start in range(0, len(prix) - taille_fenetre + 1, taille_fenetre - chevauchement):
    fenetre = prix[start:start + taille_fenetre]
    fenetres.append(fenetre)
    indices_fenetres.append((start, start + taille_fenetre))

fenetres_array = np.array(fenetres)
print("🔍 FENÊTRES GLISSANTES :")
print(f"   Nombre de fenêtres : {len(fenetres)}")
print(f"   Taille par fenêtre : {fenetres[0].shape}")
print(f"   Array complet : {fenetres_array.shape}")
print()

# Analyse par fenêtre
moyennes_fenetres = np.mean(fenetres_array, axis=1)
ecarts_types_fenetres = np.std(fenetres_array, axis=1)

print("📊 ANALYSE PAR FENÊTRE :")
for i, (moy, std, (start, end)) in enumerate(zip(moyennes_fenetres, ecarts_types_fenetres, indices_fenetres)):
    print("6")
print()

# Détection de tendances
tendance_globale = np.polyfit(temps, prix, 1)[0]
print("📈 TENDANCE GLOBALE :")
print(".4f"print("   → Tendance positive" if tendance_globale > 0 else "   → Tendance négative")
```

---

## ⚠️ **PIÈGES À ÉVITER : Les erreurs classiques**

### 🎯 **Erreur #1 : Dimensions incompatibles**

```python
print("=== PIÈGE #1 : DIMENSIONS INCOMPATIBLES ===")
print("-" * 50)

# Tableau de 10 éléments
arr = np.arange(10)
print(f"Tableau : {arr} (taille {len(arr)})")

# Tentative de division en 3 parts égales
try:
    result = np.split(arr, 3)  # 10 ÷ 3 = 3.33 → impossible
    print("✅ Split réussi :", result)
except ValueError as e:
    print("❌ Erreur :", str(e))

# Solution : array_split
result_flexible = np.array_split(arr, 3)
print("✅ Solution array_split :", [len(part) for part in result_flexible])
print("   → Parts de tailles 4, 3, 3")
```

### 🎯 **Erreur #2 : Confusion entre tile et repeat**

```python
print("=== PIÈGE #2 : TILE vs REPEAT ===")
print("-" * 50)

# Motif de base
base = np.array([[1, 2], [3, 4]])
print("Motif de base :")
print(base)
print()

# Erreur courante : mauvaise utilisation de tile
mauvais_tile = np.tile(base, 3)  # Interprété comme (3,)
print("❌ np.tile(base, 3) :", mauvais_tile.shape)
print("   → Interprété comme (3,) au lieu de (3, 1)")

# Correction
bon_tile = np.tile(base, (3, 1))  # (3, 1) pour 3 répétitions verticales
print("✅ np.tile(base, (3, 1)) :", bon_tile.shape)
print()

# Comparaison avec repeat
repeated = np.repeat(base, 3)  # Répète chaque élément
print("🔄 np.repeat(base, 3) :", len(repeated))
print("   → Répète chaque élément individuellement")
```

### 🎯 **Erreur #3 : Indices hors limites**

```python
print("=== PIÈGE #3 : INDICES HORS LIMITES ===")
print("-" * 50)

arr = np.arange(10)
print(f"Tableau : {arr} (indices 0 à {len(arr)-1})")

# Indices trop grands
try:
    result = np.split(arr, [3, 15])  # 15 > 9
    print("✅ Split réussi :", result)
except IndexError as e:
    print("❌ Erreur :", str(e))

# Correction
result_correct = np.split(arr, [3, 7])  # Indices valides
print("✅ Correction :", [len(part) for part in result_correct])
```

---

## 📊 **GUIDE DE CHOIX : Quelle fonction quand ?**

### 🎯 **Règles de décision stratégiques**

```python
print("=== GUIDE DE CHOIX : QUELLE FONCTION QUAND ? ===")
print("-" * 80)

scenarios = [
    ("Division en parts égales strictes", "split() - contrôle total"),
    ("Division flexible avec parts inégales", "array_split() - robuste"),
    ("Découpage 2D intuitif vertical", "vsplit() - syntaxe claire"),
    ("Découpage 2D intuitif horizontal", "hsplit() - syntaxe claire"),
    ("Répétition de motifs complets", "tile() - motifs 2D/3D"),
    ("Répétition d'éléments individuels", "repeat() - granularité fine"),
    ("Cross-validation ML", "array_split() + shuffle"),
    ("Traitement d'images par patches", "split() + hstack/vstack"),
    ("Fenêtrage temporel", "array_split() avec chevauchement"),
    ("Génération de textures", "tile() avec motifs de base")
]

for scenario, solution in scenarios:
    print("30")
```

---

## 🎉 **FÉLICITATIONS !**

Vous maîtrisez maintenant **le split et le tiling** ! 🎊

### 📚 **Ce que vous avez appris :**
- ✅ **split()** : Division en parts égales (strict)
- ✅ **array_split()** : Division flexible (robuste)
- ✅ **vsplit/hsplit** : Découpes 2D intuitives
- ✅ **tile()** : Répétition de motifs complets
- ✅ **repeat()** : Répétition élément par élément
- ✅ **Applications** : ML, images, séries temporelles
- ✅ **Pièges** : Dimensions, indices, axes

### 🚀 **Prochaines étapes :**
1. **Chapitre 8.1** : Algèbre linéaire
2. **Chapitre 8.2** : Valeurs propres
3. **Chapitre 8.3** : Déterminants

---

**Navigation :** ← [7.2 Concaténation](sous_chapitre_7_2_concatenation.md) | [8.1 Algèbre linéaire](sous_chapitre_8_1_algebre_lineaire.md) →

**Split et tiling maîtrisés !** 🍕🎨🔪