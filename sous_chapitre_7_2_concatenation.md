# 7.2 Concaténation et Stacking : L'art d'assembler les données

## 🎯 **Introduction : Assembler comme un maître bâtisseur**

### 🧠 **Pourquoi assembler les données ?**

Imaginez que vous êtes un **architecte de données** qui doit construire un bâtiment impressionnant :

- **Concaténation** : Comme assembler des briques pour construire des murs
- **Stacking** : Comme empiler des étages pour construire des tours
- **vstack/hstack** : Comme coller des pièces de puzzle horizontalement/verticalement

**Ces opérations permettent de combiner des données provenant de sources multiples !**

```python
# 📊 ANALOGIE VISUELLE
print("=== ANALOGIE DU MAÎTRE BÂTISSEUR ===")
print("Concaténation = Assemblage de briques")
print("vstack = Empilement vertical d'étages")
print("hstack = Juxtaposition horizontale de pièces")
print("dstack = Empilement en profondeur")
print()
print("Chaque méthode = Une façon différente d'assembler !")
```

---

## 🧱 **CONCATÉNATION : L'assemblage intelligent**

### 🎯 **Principe fondamental : Assembler selon un axe**

```python
import numpy as np

print("=== CONCATÉNATION : L'ASSEMBLAGE INTELLIGENT ===")
print("Comme assembler des pièces de puzzle selon une direction")
print("-" * 80)

# Création de pièces de puzzle
piece_haut = np.array([['A', 'B', 'C']])
piece_bas = np.array([['D', 'E', 'F']])

print("Pièce du haut :")
print(piece_haut)
print("Pièce du bas :")
print(piece_bas)
print()

# Assemblage vertical (axis=0)
puzzle_vertical = np.concatenate([piece_haut, piece_bas], axis=0)
print("Puzzle assemblé verticalement (axis=0) :")
print(puzzle_vertical)
print(f"Forme : {puzzle_vertical.shape}")
print()

# Autres pièces pour assemblage horizontal
piece_gauche = np.array([['A'], ['D']])
piece_droite = np.array([['B'], ['E']])

# Assemblage horizontal (axis=1)
puzzle_horizontal = np.concatenate([piece_gauche, piece_droite], axis=1)
print("Puzzle assemblé horizontalement (axis=1) :")
print(puzzle_horizontal)
print(f"Forme : {puzzle_horizontal.shape}")
```

#### **📊 Visualisation ASCII de l'assemblage :**
```
PIÈCES ORIGINALES :
┌───┐   ┌───┐
│ A │   │ D │
│ B │   │ E │
│ C │   │ F │
└───┘   └───┘

AXIS=0 (vertical) :
┌───┐
│ A │
│ B │
│ C │
│ D │
│ E │
│ F │
└───┘

AXIS=1 (horizontal) :
┌───┬───┐
│ A │ D │
│ B │ E │
│ C │ F │
└───┴───┘
```

---

## 📚 **VSTACK : L'empilement vertical**

### 🎯 **Principe : Empiler comme des livres sur une étagère**

```python
print("=== VSTACK : L'EMPILEMENT VERTICAL ===")
print("Comme empiler des livres les uns sur les autres")
print("-" * 80)

# Simulation de rayons de bibliothèque
rayon_maths = np.array([['Algèbre', 'Géométrie'], ['Analyse', 'Probabilités']])
rayon_physique = np.array([['Mécanique', 'Électromagnétisme'], ['Thermodynamique', 'Optique']])

print("Rayon Maths :")
print(rayon_maths)
print()
print("Rayon Physique :")
print(rayon_physique)
print()

# Empilement vertical (vstack = vertical stack)
bibliotheque = np.vstack([rayon_maths, rayon_physique])
print("Bibliothèque complète (vstack) :")
print(bibliotheque)
print(f"Forme : {bibliotheque.shape}")
print()

# Équivalence avec concatenate
bibliotheque_concat = np.concatenate([rayon_maths, rayon_physique], axis=0)
print("Même résultat avec concatenate(axis=0) :", np.array_equal(bibliotheque, bibliotheque_concat))
```

#### **📊 Visualisation ASCII de vstack :**
```
RAYON MATHS :
┌─────────────┬────────────────┐
│ Algèbre     │ Géométrie      │
│ Analyse     │ Probabilités   │
└─────────────┴────────────────┘

RAYON PHYSIQUE :
┌─────────────┬────────────────┐
│ Mécanique   │ Électromagnétisme│
│ Thermodynamique│ Optique       │
└─────────────┴────────────────┘

VSTACK RÉSULTAT :
┌─────────────┬────────────────┐
│ Algèbre     │ Géométrie      │
│ Analyse     │ Probabilités   │
│ Mécanique   │ Électromagnétisme│
│ Thermodynamique│ Optique       │
└─────────────┴────────────────┘
```

---

## 📏 **HSTACK : La juxtaposition horizontale**

### 🎯 **Principe : Juxtaposer comme des tableaux sur un mur**

```python
print("=== HSTACK : LA JUXTAPOSITION HORIZONTALE ===")
print("Comme accrocher des tableaux côte à côte sur un mur")
print("-" * 80)

# Simulation de tableaux sur un mur
tableau_gauche = np.array([['Monet'], ['Van Gogh']])
tableau_droit = np.array([['Picasso'], ['Dali']])

print("Tableau gauche :")
print(tableau_gauche)
print()
print("Tableau droit :")
print(tableau_droit)
print()

# Juxtaposition horizontale (hstack = horizontal stack)
mur_expo = np.hstack([tableau_gauche, tableau_droit])
print("Mur d'exposition (hstack) :")
print(mur_expo)
print(f"Forme : {mur_expo.shape}")
print()

# Équivalence avec concatenate
mur_concat = np.concatenate([tableau_gauche, tableau_droit], axis=1)
print("Même résultat avec concatenate(axis=1) :", np.array_equal(mur_expo, mur_concat))
```

#### **📊 Visualisation ASCII de hstack :**
```
TABLEAU GAUCHE :
┌─────────┐
│ Monet   │
│ Van Gogh│
└─────────┘

TABLEAU DROIT :
┌─────────┐
│ Picasso │
│ Dali    │
└─────────┘

HSTACK RÉSULTAT :
┌─────────┬─────────┐
│ Monet   │ Picasso │
│ Van Gogh│ Dali    │
└─────────┴─────────┘
```

---

## 📐 **DSTACK : L'empilement en profondeur**

### 🎯 **Principe : Empiler comme des feuilles de papier**

```python
print("=== DSTACK : L'EMPILEMENT EN PROFONDEUR ===")
print("Comme empiler des feuilles de papier les unes sur les autres")
print("-" * 80)

# Simulation de feuilles de papier
feuille1 = np.array([['A', 'B'], ['C', 'D']])
feuille2 = np.array([['1', '2'], ['3', '4']])

print("Feuille 1 (dessus) :")
print(feuille1)
print()
print("Feuille 2 (dessous) :")
print(feuille2)
print()

# Empilement en profondeur (dstack = depth stack)
pile_papier = np.dstack([feuille1, feuille2])
print("Pile de papier (dstack) :")
print(f"Forme : {pile_papier.shape}")
print("Couche 0 (dessus) :")
print(pile_papier[:, :, 0])
print("Couche 1 (dessous) :")
print(pile_papier[:, :, 1])
```

#### **📊 Visualisation ASCII de dstack :**
```
FEUILLE 1 :
┌───┬───┐
│ A │ B │
│ C │ D │
└───┴───┘

FEUILLE 2 :
┌───┬───┐
│ 1 │ 2 │
│ 3 │ 4 │
└───┴───┘

DSTACK RÉSULTAT :
┌───┬───┐     <- Couche 0 (Feuille 1)
│ A │ B │
│ C │ D │
└───┴───┘

┌───┬───┐     <- Couche 1 (Feuille 2)
│ 1 │ 2 │
│ 3 │ 4 │
└───┴───┘
```

---

## 🤖 **APPLICATIONS RÉELLES : Cas concrets**

### 📊 **Exemple 1 : Construction de datasets ML**

```python
print("=== APPLICATION 1 : CONSTRUCTION DE DATASETS ML ===")
print("Assembler des données provenant de sources multiples")
print("-" * 60)

# Simulation de données d'entraînement
np.random.seed(42)

# Features de différentes sources
donnees_demographiques = np.random.randint(18, 80, (1000, 1))  # Âge
donnees_financieres = np.random.rand(1000, 3)  # Revenus, dettes, épargne
donnees_comportement = np.random.rand(1000, 2)  # Achats, visites

print("Sources de données :")
print(f"  • Démographiques : {donnees_demographiques.shape} (âge)")
print(f"  • Financières : {donnees_financieres.shape} (revenus, dettes, épargne)")
print(f"  • Comportement : {donnees_comportement.shape} (achats, visites)")
print()

# Assemblage horizontal des features
features_combinees = np.hstack([donnees_demographiques, donnees_financieres, donnees_comportement])
print("Features combinées :", features_combinees.shape)
print("Aperçu des 3 premières lignes :")
print(features_combinees[:3])
print()

# Labels de différentes classes
clients_fideles = np.ones(600)
clients_occasionnels = np.full(300, 2)
clients_perdus = np.full(100, 3)

# Assemblage vertical des labels
labels_combines = np.concatenate([clients_fideles, clients_occasionnels, clients_perdus])
print("Labels combinés :", labels_combines.shape)
print("Répartition des classes :", np.bincount(labels_combines.astype(int)))
print("  • Fidèles : 600, Occasionnels : 300, Perdus : 100")
```

### 📸 **Exemple 2 : Assemblage d'images (patchwork)**

```python
print("=== APPLICATION 2 : ASSEMBLAGE D'IMAGES ===")
print("Créer des panoramas à partir de patches")
print("-" * 60)

# Simulation d'une image divisée en patches 4x4
taille_patch = 32
image_complete = np.random.rand(128, 128, 3)  # Image 128x128 RGB

# Division en 16 patches (4x4)
patches = []
for i in range(4):
    for j in range(4):
        patch = image_complete[i*taille_patch:(i+1)*taille_patch,
                              j*taille_patch:(j+1)*taille_patch, :]
        patches.append(patch)

print("Image originale :", image_complete.shape)
print("Nombre de patches créés :", len(patches))
print("Taille d'un patch :", patches[0].shape)
print()

# Reconstruction horizontale d'abord (4 lignes de 4 patches)
lignes_image = []
for i in range(4):
    ligne_patches = patches[i*4:(i+1)*4]  # 4 patches par ligne
    ligne_complete = np.hstack(ligne_patches)
    lignes_image.append(ligne_complete)

# Reconstruction verticale
image_reconstruite = np.vstack(lignes_image)

print("Image reconstruite :", image_reconstruite.shape)
print("Reconstruction parfaite :", np.allclose(image_complete, image_reconstruite))
print("Taille mémoire économisée :", f"{(len(patches) * 32*32*3) / (128*128*3):.1f}x")
```

### 📈 **Exemple 3 : Séries temporelles (fenêtrage)**

```python
print("=== APPLICATION 3 : SÉRIES TEMPORELLES ===")
print("Préparation de données pour réseaux de neurones")
print("-" * 60)

# Simulation de données temporelles (prix d'une action sur 1000 jours)
np.random.seed(42)
prix_action = 100 + np.cumsum(np.random.randn(1000) * 2)  # Prix avec tendance

# Paramètres de fenêtrage
taille_fenetre = 30  # 30 jours d'historique
horizon_prediction = 1  # Prédire le lendemain

# Création des fenêtres glissantes
fenetres = []
cibles = []

for i in range(len(prix_action) - taille_fenetre - horizon_prediction + 1):
    fenetre = prix_action[i:i + taille_fenetre]
    cible = prix_action[i + taille_fenetre + horizon_prediction - 1]

    fenetres.append(fenetre)
    cibles.append(cible)

# Conversion en arrays numpy
X = np.array(fenetres)
y = np.array(cibles)

print("Prix d'action original :", prix_action.shape)
print("Fenêtres d'entraînement X :", X.shape)
print("Cibles de prédiction y :", y.shape)
print()
print("Exemple de fenêtre d'entraînement (30 derniers jours) :")
print(f"  Prix : {X[0][:5]}...{X[0][-5:]}")
print(f"  Cible (jour suivant) : {y[0]:.2f}")
```

---

## ⚠️ **PIÈGES À ÉVITER : Les erreurs classiques**

### 🎯 **Erreur #1 : Dimensions incompatibles**

```python
print("=== PIÈGE #1 : DIMENSIONS INCOMPATIBLES ===")
print("-" * 50)

# Matrices de formes différentes
A = np.array([[1, 2, 3], [4, 5, 6]])     # (2, 3)
B = np.array([[7, 8], [9, 10]])          # (2, 2)

print("Matrice A :", A.shape, "Matrice B :", B.shape)

# Tentative de concaténation horizontale
try:
    result = np.concatenate([A, B], axis=1)
except ValueError as e:
    print("❌ Erreur axis=1 :", str(e))
    print("💡 Solution : Vérifier dimensions sauf sur l'axe de concaténation")

# Concaténation verticale réussie
result_vertical = np.concatenate([A, B.T], axis=0)  # B.T = (3, 2) -> (2+3, 2) = (5, 2)
print("✅ Solution axis=0 :", result_vertical.shape)
```

### 🎯 **Erreur #2 : Confusion des axes**

```python
print("=== PIÈGE #2 : CONFUSION DES AXES ===")
print("-" * 50)

# Vecteurs 1D
a = np.array([1, 2, 3])  # (3,)
b = np.array([4, 5, 6])  # (3,)

print("Vecteurs a, b :", a.shape)

# axis=0 fonctionne
result_0 = np.concatenate([a, b], axis=0)
print("✅ concatenate([a, b], axis=0) :", result_0.shape, result_0)

# axis=1 impossible pour 1D
try:
    result_1 = np.concatenate([a, b], axis=1)
except np.AxisError as e:
    print("❌ Erreur axis=1 :", str(e))

# Solutions alternatives
result_vstack = np.vstack([a, b])  # Crée matrice (2, 3)
result_hstack = np.hstack([a, b])  # Concatène en (6,)

print("✅ Alternative vstack :", result_vstack.shape, "→ matrice")
print("✅ Alternative hstack :", result_hstack.shape, "→ vecteur")
```

### 🎯 **Erreur #3 : Performance avec concaténation répétée**

```python
print("=== PIÈGE #3 : PERFORMANCE ===")
print("-" * 50)

import time

# Méthode inefficace : concaténation répétée
def methode_lente(n):
    result = np.array([])
    for i in range(n):
        result = np.concatenate([result, np.array([i])])
    return result

# Méthode efficace : pré-allocation
def methode_rapide(n):
    result = np.empty(n)
    for i in range(n):
        result[i] = i
    return result

# Benchmark
n = 5000

start = time.time()
result_lent = methode_lente(n)
temps_lent = time.time() - start

start = time.time()
result_rapide = methode_rapide(n)
temps_rapide = time.time() - start

print("Méthode lente (concaténation répétée) :", ".4f"print("Méthode rapide (pré-allocation) :", ".4f"print("Amélioration :", ".1f"print("Résultats identiques :", np.array_equal(result_lent, result_rapide))
```

---

## 📊 **GUIDE DE CHOIX : Quelle fonction quand ?**

### 🎯 **Règles de décision**

```python
print("=== GUIDE DE CHOIX : QUELLE FONCTION QUAND ? ===")
print("-" * 80)

scenarios = [
    ("Concaténation verticale de matrices", "vstack() ou concatenate(axis=0)"),
    ("Juxtaposition horizontale de features", "hstack() ou concatenate(axis=1)"),
    ("Ajout de canaux à une image", "dstack() ou concatenate(axis=2)"),
    ("Contrôle précis de l'axe", "concatenate() avec axis explicite"),
    ("Construction modulaire complexe", "block() pour matrices par blocs"),
    ("Assemblage de datasets ML", "hstack() pour features, concatenate() pour labels"),
    ("Création de panoramas", "hstack() puis vstack()"),
    ("Fenêtrage temporel", "array() après list comprehension")
]

for scenario, solution in scenarios:
    print("12")
```

---

## 🚀 **TECHNIQUES AVANCÉES**

### 🎯 **Construction par blocs (block)**

```python
print("=== TECHNIQUE AVANCÉE : CONSTRUCTION PAR BLOCS ===")
print("Assembler des matrices comme un puzzle complexe")
print("-" * 80)

# Création de blocs
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6]])
C = np.array([[7], [8]])

print("Blocs individuels :")
print("A :", A.shape, "B :", B.shape, "C :", C.shape)
print()

# Construction par blocs
matrice_blocs = np.block([[A, B.T], [C, np.array([[9]])]])
print("Matrice par blocs :")
print(matrice_blocs)
print("Forme finale :", matrice_blocs.shape)
```

### 🎯 **Column_stack et row_stack**

```python
print("=== TECHNIQUES AVANCÉES : COLUMN_STACK & ROW_STACK ===")
print("Gestion spécialisée des vecteurs 1D")
print("-" * 80)

# Vecteurs 1D
x = np.array([1, 2, 3])
y = np.array([4, 5, 6])

print("Vecteurs x, y :", x.shape)

# column_stack : traite comme colonnes
col_result = np.column_stack([x, y])
print("column_stack :", col_result.shape, "→ matrice avec colonnes")

# row_stack : traite comme lignes
row_result = np.row_stack([x, y])
print("row_stack :", row_result.shape, "→ matrice avec lignes")

# Équivalences
print("column_stack ≡ hstack avec reshape")
print("row_stack ≡ vstack")
```

---

## 🎉 **FÉLICITATIONS !**

Vous maîtrisez maintenant **la concaténation et le stacking** ! 🎊

### 📚 **Ce que vous avez appris :**
- ✅ **concatenate()** : Assemblage selon un axe précis
- ✅ **vstack()** : Empilement vertical (lignes)
- ✅ **hstack()** : Juxtaposition horizontale (colonnes)
- ✅ **dstack()** : Empilement en profondeur
- ✅ **block()** : Construction modulaire avancée
- ✅ **Applications** : ML datasets, images, séries temporelles
- ✅ **Pièges** : Dimensions, axes, performance

### 🚀 **Prochaines étapes :**
1. **Chapitre 7.3** : Split et tiling
2. **Chapitre 8.1** : Algèbre linéaire
3. **Chapitre 9.1** : NumPy et fichiers

---

**Navigation :** ← [7.1 Reshape et flatten](sous_chapitre_7_1_reshape_flatten.md) | [7.3 Split et tiling](sous_chapitre_7_3_split_tiling.md) →

**Concaténation maîtrisée !** 🧱📏📐