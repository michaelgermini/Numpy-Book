# 7.1 Reshape et Flatten : Sculpter vos données à volonté

## 🎯 **Introduction : La magie de la transformation**

### 🧠 **Pourquoi remodeler les données ?**

Imaginez que vous êtes un **sculpteur de données** avec un bloc d'argile (vos données) :

- **Reshape** : Comme remodeler l'argile pour créer une sculpture différente
- **Flatten** : Comme aplatir la sculpture pour obtenir une plaque uniforme
- **Ravel** : Comme dérouler un rouleau de pâte

**Ces opérations transforment la structure sans perdre une seule donnée !**

```python
# 📊 ANALOGIE VISUELLE
print("=== ANALOGIE DU SCULPTEUR DE DONNÉES ===")
print("Reshape = Remodeler la sculpture")
print("Flatten = Aplatir en plaque uniforme")
print("Ravel = Dérouler le rouleau")
print()
print("Toujours le même volume d'argile, juste une forme différente !")
```

---

## 🎨 **SCHÉMAS DE TRANSFORMATION**

### 📐 **Schéma 1 : Reshape 1D → 2D**

```
RESHAPE : Transformation 1D → 2D
═══════════════════════════════════════════════════════════════

DONNÉES ORIGINALES : [0, 1, 2, 3, 4, 5]
                    Forme : (6,) - Vecteur horizontal
                    ↓ RESHAPE(2, 3)

RÉSULTAT :          ┌───┬───┬───┐
                    │ 0 │ 1 │ 2 │  ← Ligne 0
                    ├───┼───┼───┤
                    │ 3 │ 4 │ 5 │  ← Ligne 1
                    └───┴───┴───┘
                    Forme : (2, 3) - Matrice 2×3

LECTURE :
• Ordre de lecture : gauche → droite, haut → bas
• Position (0,0) = élément 0
• Position (0,1) = élément 1
• Position (1,0) = élément 3
```

### 📐 **Schéma 2 : Reshape 1D → 3D**

```
RESHAPE : Transformation 1D → 3D
═══════════════════════════════════════════════════════════════

DONNÉES ORIGINALES : [0, 1, 2, 3, 4, 5, 6, 7]
                    Forme : (8,) - Vecteur horizontal
                    ↓ RESHAPE(2, 2, 2)

RÉSULTAT :          Étage 0:        Étage 1:
                    ┌───┬───┐       ┌───┬───┐
                    │ 0 │ 1 │       │ 4 │ 5 │
                    ├───┼───┤       ├───┼───┤
                    │ 2 │ 3 │       │ 6 │ 7 │
                    └───┴───┘       └───┴───┘
                    Forme : (2, 2, 2) - Cube 2×2×2

LECTURE 3D :
• (0,0,0) = 0    • (0,0,1) = 1
• (0,1,0) = 2    • (0,1,1) = 3
• (1,0,0) = 4    • (1,0,1) = 5
• (1,1,0) = 6    • (1,1,1) = 7
```

### 📐 **Schéma 3 : Flatten (Aplatissement)**

```
FLATTEN : Transformation N-D → 1D
═══════════════════════════════════════════════════════════════

DONNÉES 2D :        ┌───┬───┬───┐
                    │ 1 │ 2 │ 3 │
                    ├───┼───┼───┤
                    │ 4 │ 5 │ 6 │
                    └───┴───┴───┘
                    Forme : (2, 3)
                    ↓ FLATTEN()

RÉSULTAT :          [1, 2, 3, 4, 5, 6]
                    Forme : (6,) - Vecteur horizontal

ORDRE DE LECTURE :
1. Ligne 0 : 1, 2, 3
2. Ligne 1 : 4, 5, 6
3. Résultat : Tous les éléments dans l'ordre de lecture
```

### 📐 **Schéma 4 : Comparaison Reshape vs Transpose**

```
RESHAPE vs TRANSPOSE :
═══════════════════════════════════════════════════════════════

MATRICE ORIGINALE : ┌───┬───┬───┐       ┌───┬───┬───┐
                    │ 1 │ 2 │ 3 │       │ 1 │ 4 │
                    ├───┼───┼───┤       ├───┼───┤
                    │ 4 │ 5 │ 6 │       │ 2 │ 5 │
                    └───┴───┴───┘       ├───┼───┤
                    (2, 3)              │ 3 │ 6 │
                                        └───┴───┘
                                        (3, 2)

RESHAPE(3, 2) :     TRANSPOSE :
• Réorganise les éléments dans un nouvel ordre
• Conserve l'ordre de lecture (C-order)
• Change seulement la structure

TRANSPOSE :         RESHAPE :
• Échange les axes (lignes deviennent colonnes)
• Conserve les éléments à leur position relative
• Change l'orientation
```

### 📐 **Schéma 5 : Mémoire et Performance**

```
MÉMOIRE ET PERFORMANCE :
═══════════════════════════════════════════════════════════════

RESHAPE :           FLATTEN :
✅ Copie nulle      ✅ Copie nulle (par défaut)
✅ Mémoire partagée ✅ Mémoire partagée
✅ Ultra-rapide     ✅ Ultra-rapide
✅ Pas de calcul    ✅ Pas de calcul

RESHAPE vs COPY :
═══════════════════════════════════════════════
reshape() :         copy() :
• Mémoire partagée  • Nouvelle allocation
• Modifications     • Données indépendantes
  visibles partout   indépendantes
• Performance +++   • Performance +
• Économie mémoire  • Sécurité ++
```

### 🔄 **Workflows de Transformation : Chaînes de Traitement**

```
WORKFLOW 1 : PRÉPARATION DE DONNÉES POUR ML
═══════════════════════════════════════════════════════════════

DONNÉES BRUTES : 1000 images de 28×28 pixels
═══════════════╦═══════════════════════════════════════════════╦═══════════════
ÉTAPE         │ OPÉRATION                                    │ FORME
═══════════════╬═══════════════════════════════╦═══════════════╬═══════════════
1. Chargement │ images = np.load('data.npy')                │ (1000, 28, 28)
              │                                              │
2. Aplatir    │ images_flat = images.reshape(1000, -1)      │ (1000, 784)
              │                                              │
3. Normaliser │ images_norm = images_flat / 255.0           │ (1000, 784)
              │                                              │
4. Pour CNN   │ images_cnn = images.reshape(-1, 28, 28, 1) │ (1000, 28, 28, 1)
═══════════════╧═══════════════════════════════════════════════╧═══════════════

VISUALISATION :
Images 3D → Vecteurs → Normalisation → Images 4D
  ↑          ↑              ↑             ↑
  ┌─┐        ┌─┐            ┌─┐           ┌─┐
  │█│        │█│            │░│           │█│
  │█│        │█│            │░│           │█│
  └─┘        └─┘            └─┘           └─┘
```

```
WORKFLOW 2 : TRAITEMENT DE SÉQUENCES TEMPORELLES
═══════════════════════════════════════════════════════════════

DONNÉES : 100 séquences de 50 timestamps × 3 features
═══════════════╦═══════════════════════════════════════════════╦═══════════════
ÉTAPE         │ OPÉRATION                                    │ FORME
═══════════════╬═══════════════════════════════════════════════╬═══════════════
1. Données    │ sequences = np.random.rand(100, 50, 3)      │ (100, 50, 3)
              │                                              │
2. Aplatir    │ flat_data = sequences.reshape(100, -1)      │ (100, 150)
              │                                              │
3. Standardiser│ mean = flat_data.mean(axis=0)              │ (150,)
              │ std = flat_data.std(axis=0)                  │ (150,)
              │ normalized = (flat_data - mean) / std        │ (100, 150)
              │                                              │
4. Remodeler  │ final_data = normalized.reshape(100, 50, 3) │ (100, 50, 3)
═══════════════╧═══════════════════════════════════════════════╧═══════════════

PIPELINE VISUELLE :
Séquence 3D → Aplatissement → Standardisation → Reconstruction
    │                │              │               │
   ┌─┬─┬─┐           ┌─┐            ┌─┐            ┌─┬─┬─┐
   │•│•│•│           │•│            │○│            │○│○│○│
   │•│•│•│           │•│            │○│            │○│○│○│
   │•│•│•│           │•│            │○│            │○│○│○│
   └─┴─┴─┘           └─┘            └─┘            └─┴─┴─┘
```

```
WORKFLOW 3 : TRAITEMENT D'IMAGES COULEUR
═══════════════════════════════════════════════════════════════

IMAGE RGB : 100 images de 64×64×3 pixels
═══════════════╦═══════════════════════════════════════════════╦═══════════════
ÉTAPE         │ OPÉRATION                                    │ FORME
═══════════════╬═══════════════════════════════════════════════╬═══════════════
1. Images     │ images = np.random.rand(100, 64, 64, 3)     │ (100, 64, 64, 3)
              │                                              │
2. Aplatir    │ flat_rgb = images.reshape(100, -1)           │ (100, 12288)
              │                                              │
3. Séparer    │ red = images[:, :, :, 0]                     │ (100, 64, 64)
              │ green = images[:, :, :, 1]                   │ (100, 64, 64)
              │ blue = images[:, :, :, 2]                    │ (100, 64, 64)
              │                                              │
4. Recomposer │ rgb_flat = np.stack([red, green, blue], axis=-1)│ (100, 64, 64, 3)
═══════════════╧═══════════════════════════════════════════════╧═══════════════

SCHÉMA DE TRAITEMENT :
Images RGB → Aplatissement → Séparation canaux → Recombinaison
    │                │              │               │
   ┌─┬─┬─┐           ┌─┐            ┌─┐┌─┐┌─┐       ┌─┬─┬─┐
   │🔴│🟢│🔵│         │🔴│            │🔴│🟢│🔵│       │🔴│🟢│🔵│
   │🔴│🟢│🔵│         │🟢│            └─┘└─┘└─┘       │🔴│🟢│🔵│
   │🔴│🟢│🔵│         │🔵│                            │🔴│🟢│🔵│
   └─┴─┴─┘           └─┘                            └─┴─┴─┘
```

### 📦 **Chaînes de Traitement Visuelles**

```
CHAÎNE DE TRAITEMENT : Données → Processing → Résultat
═══════════════════════════════════════════════════════════════

DONNÉES BRUTES
      ↓
   ┌─────────┐
   │ CHARGER │ ← np.load(), pd.read_csv()
   └─────────┘
      ↓
   ┌─────────┐
   │ NETTOYER│ ← Supprimer NaN, outliers
   └─────────┘
      ↓
   ┌─────────┐
   │ RESHAPE │ ← reshape(), flatten()
   └─────────┘
      ↓
   ┌─────────┐
   │ TRAITER │ ← Normaliser, standardiser
   └─────────┘
      ↓
   ┌─────────┐
   │ ANALYSER│ ← Modèles ML, statistiques
   └─────────┘
      ↓
RÉSULTATS FINAUX
```

### 🎯 **Diagrammes de Flux des Opérations**

```
DIAGRAMME DE FLUX : Pipeline de Transformation
═══════════════════════════════════════════════════════════════

┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│   DONNÉES       │────▶│   RESHAPE       │────▶│   TRAITEMENT    │
│   BRUTES        │     │   (2, 3)→(6,)  │     │   VECTORIEL     │
│   (2, 3)        │     └─────────────────┘     └─────────────────┘
└─────────────────┘             │                       │
                                ▼                       ▼
                       ┌─────────────────┐     ┌─────────────────┐
                       │   VALIDATION    │     │   OPTIMISATION   │
                       │   (assert)      │     │   (vectorized)   │
                       └─────────────────┘     └─────────────────┘
                                │                       │
                                └───────────────────────┘
                                              ▼
                                     ┌─────────────────┐
                                     │   RÉSULTATS     │
                                     │   OPTIMAL       │
                                     └─────────────────┘
```

---

## 🔄 **WORKFLOWS DE TRANSFORMATION : CHAÎNES DE TRAITEMENT**

### 🎯 **Principe fondamental : Changer la forme sans perdre d'éléments**

```python
import numpy as np

print("=== RESHAPE : LA MAGIE DE LA TRANSFORMATION ===")
print("Comme réorganiser des livres dans une bibliothèque")
print("-" * 80)

# Création d'une séquence de données
donnees_brutes = np.arange(24)
print("📚 DONNÉES BRUTES (comme des livres à ranger) :")
print(f"   Données : {donnees_brutes}")
print(f"   Forme : {donnees_brutes.shape} (ligne horizontale)")
print()

# Transformation 1 : Bibliothèque 2 étages
bibliotheque_2_etages = donnees_brutes.reshape(2, 12)
print("🏛️ RÉORGANISATION EN BIBLIOTHÈQUE 2 ÉTAGES :")
print("   (2 étages × 12 livres par étage)")
print(f"   Forme : {bibliotheque_2_etages.shape}")
print("   Contenu :")
print(bibliotheque_2_etages)
print()

# Transformation 2 : Bibliothèque 3 étages
bibliotheque_3_etages = donnees_brutes.reshape(3, 8)
print("🏛️ RÉORGANISATION EN BIBLIOTHÈQUE 3 ÉTAGES :")
print("   (3 étages × 8 livres par étage)")
print(f"   Forme : {bibliotheque_3_etages.shape}")
print("   Contenu :")
print(bibliotheque_3_etages)
print()

# Transformation 3 : Bibliothèque moderne (4x6)
bibliotheque_moderne = donnees_brutes.reshape(4, 6)
print("🏛️ RÉORGANISATION EN BIBLIOTHÈQUE MODERNE :")
print("   (4 étages × 6 livres par étage)")
print(f"   Forme : {bibliotheque_moderne.shape}")
print("   Contenu :")
print(bibliotheque_moderne)
print()

print("✅ TOUJOURS LES MÊMES 24 LIVRES, JUSTE RÉORGANISÉS DIFFÉREMMENT !")
```

#### **📊 Visualisation ASCII de la transformation :**
```
DONNÉES ORIGINALES (1D) : [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23]
                           └─────────────────────────────────────────────────────────────┘

RESHAPE(4,6) :
┌───┬───┬───┬───┬───┬───┐
│ 0 │ 1 │ 2 │ 3 │ 4 │ 5 │  ← Étage 0
├───┼───┼───┼───┼───┼───┤
│ 6 │ 7 │ 8 │ 9 │10 │11 │  ← Étage 1
├───┼───┼───┼───┼───┼───┤
│12 │13 │14 │15 │16 │17 │  ← Étage 2
├───┼───┼───┼───┼───┼───┤
│18 │19 │20 │21 │22 │23 │  ← Étage 3
└───┴───┴───┴───┴───┴───┘

RESHAPE(2,12) :
┌───┬───┬───┬───┬───┬───┬───┬───┬───┬───┬───┬───┐
│ 0 │ 1 │ 2 │ 3 │ 4 │ 5 │ 6 │ 7 │ 8 │ 9 │10 │11 │
├───┼───┼───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤
│12 │13 │14 │15 │16 │17 │18 │19 │20 │21 │22 │23 │
└───┴───┴───┴───┴───┴───┴───┴───┴───┴───┴───┴───┘
```

---

## 🎯 **LA DIMENSION MAGIQUE : -1**

### 🎯 **Auto-calcul d'une dimension**

```python
print("=== LA DIMENSION MAGIQUE -1 ===")
print("Comme demander à NumPy de calculer automatiquement")
print("-" * 80)

# Exemple avec une image (pixels)
pixels_image = np.arange(3072)  # Image 32x32x3 (RGB)
print("📸 IMAGE BRUTE (3072 pixels) :")
print(f"   Pixels : {pixels_image[:10]}...{pixels_image[-5:]}")
print(f"   Total : {len(pixels_image)} pixels")
print()

# Reconstruction automatique de l'image RGB
image_rgb = pixels_image.reshape(32, 32, -1)
print("🖼️ IMAGE RECONSTRUITE :")
print("   pixels.reshape(32, 32, -1)")
print(f"   Forme : {image_rgb.shape}")
print("   → -1 = 3072 ÷ (32×32) = 3 (canaux RGB)")
print()

# Autre exemple : Série temporelle
donnees_capteurs = np.random.randn(1000)  # 1000 mesures
print("📊 DONNÉES DE CAPTEURS (1000 mesures) :")
print(f"   Mesures : {donnees_capteurs[:5]}...")

# Organisation en matrice (lignes = jours, colonnes = heures)
matrice_capteurs = donnees_capteurs.reshape(25, -1)
print("📈 ORGANISATION EN MATRICE :")
print("   reshape(25, -1)  # 25 jours")
print(f"   Forme : {matrice_capteurs.shape}")
print("   → -1 = 1000 ÷ 25 = 40 (heures par jour)")
```

#### **📊 Avantages de la dimension -1 :**
- ✅ **Calcul automatique** : Pas besoin de calculs manuels
- ✅ **Flexibilité** : S'adapte aux données dynamiques
- ✅ **Lisibilité** : Code plus expressif
- ✅ **Robustesse** : Moins d'erreurs de calcul

---

## 📱 **APPLICATIONS RÉELLES : Cas concrets**

### 📸 **Exemple 1 : Traitement d'images**

```python
print("=== APPLICATION 1 : TRAITEMENT D'IMAGES ===")
print("Transformation d'images pour l'analyse")
print("-" * 60)

# Simulation d'une image couleur (100x100 pixels RGB)
pixels_bruts = np.random.randint(0, 256, 30000)  # 100×100×3 = 30000
print("📸 IMAGE BRUTE (30000 pixels) :")
print(f"   Pixels : {pixels_bruts[:10]}...")

# Reconstruction de l'image
image = pixels_bruts.reshape(100, 100, 3)
print("🖼️ IMAGE RECONSTRUITE :")
print(f"   Forme : {image.shape} (100×100 pixels, 3 canaux)")
print("   Canaux : Rouge, Vert, Bleu")
print()

# Pour l'analyse en niveaux de gris
gris = pixels_bruts.reshape(100, 100, -1)[:, :, 0]  # Garde seulement le rouge
print("🖤 CONVERSION EN NIVEAUX DE GRIS :")
print(f"   Forme : {gris.shape} (100×100 pixels)")
print("   Utilise seulement le canal rouge")
```

### 📊 **Exemple 2 : Analyse temporelle**

```python
print("=== APPLICATION 2 : ANALYSE TEMPORELLE ===")
print("Organisation de séries chronologiques")
print("-" * 60)

# Simulation : 1 an de données météo (365 jours × 24 heures × 3 mesures)
donnees_meteo_brutes = np.random.randn(26280)  # 365×24×3 = 26280
print("🌤️ DONNÉES MÉTÉO BRUTES (26280 mesures) :")
print(f"   Mesures : {donnees_meteo_brutes[:5]}...")

# Organisation temporelle : (jours, heures, mesures)
meteo_structuree = donnees_meteo_brutes.reshape(365, 24, 3)
print("📅 DONNÉES MÉTÉO STRUCTURÉES :")
print(f"   Forme : {meteo_structuree.shape}")
print("   → 365 jours × 24 heures × 3 mesures")
print()

# Analyse par jour (moyenne des 24 heures)
moyenne_quotidienne = np.mean(meteo_structuree, axis=1)
print("📈 MOYENNE QUOTIDIENNE :")
print(f"   Forme : {moyenne_quotidienne.shape} (365 jours × 3 mesures)")
```

### 🧬 **Exemple 3 : Données biologiques**

```python
print("=== APPLICATION 3 : DONNÉES BIOLOGIQUES ===")
print("Analyse de séquences ADN et protéines")
print("-" * 60)

# Simulation : Séquences ADN (1000 gènes × 1000 positions × 4 nucléotides)
sequence_brute = np.random.choice(['A','T','C','G'], 4000000)
print("🧬 SÉQUENCE ADN BRUTE (4 millions de nucléotides) :")
print(f"   Échantillon : {sequence_brute[:20]}...")

# Codage numérique (A=0, T=1, C=2, G=3)
code_numerique = np.array([{'A':0,'T':1,'C':2,'G':3}[nuc] for nuc in sequence_brute])
print("🔢 CODAGE NUMÉRIQUE :")
print(f"   Échantillon : {code_numerique[:20]}...")

# Organisation matricielle : (gènes, positions)
matrice_adn = code_numerique.reshape(1000, 1000, 4)
print("🗂️ MATRICE ADN ORGANISÉE :")
print(f"   Forme : {matrice_adn.shape}")
print("   → 1000 gènes × 1000 positions × 4 nucléotides")
```

---

## 📜 **FLATTEN : L'art d'aplatir**

### 🎯 **Principe : Transformer en 1D**

```python
print("=== FLATTEN : APLATIR TOUT ===")
print("Comme étaler une pâte à pizza")
print("-" * 80)

# Création d'une matrice 3D
matrice_3d = np.arange(24).reshape(2, 3, 4)
print("🏗️ MATRICE 3D ORIGINALE :")
print(f"   Forme : {matrice_3d.shape}")
print("   Contenu :")
print(matrice_3d)
print()

# Flatten : transformation en 1D
vecteur_aplatit = matrice_3d.flatten()
print("📜 FLATTEN : TRANSFORMATION EN VECTEUR :")
print(f"   Forme : {vecteur_aplatit.shape}")
print(f"   Contenu : {vecteur_aplatit}")
print()

# Ravel : alternative (plus économe en mémoire)
vecteur_ravel = matrice_3d.ravel()
print("🔄 RAVEL : ALTERNATIVE MÉMOIRE-EFFICACE :")
print(f"   Forme : {vecteur_ravel.shape}")
print(f"   Contenu : {vecteur_ravel}")
print()

# Comparaison des approches
print("⚖️ COMPARAISON FLATTEN vs RAVEL :")
print("   • Flatten : Crée toujours une copie")
print("   • Ravel : Utilise la vue si possible (plus rapide)")
print("   • Résultat : Identique dans les deux cas")
```

#### **📊 Différences techniques :**
```
FLATTEN :
- ✅ Copie toujours les données
- ✅ Mémoire indépendante
- ✅ Modifications isolées

RAVEL :
- ⚡ Vue si possible (pas de copie)
- 🔗 Partage mémoire avec original
- ⚠️ Modifications affectent l'original
```

---

## 🎉 **FÉLICITATIONS !**

Vous maîtrisez maintenant **le reshape et le flatten** ! 🎊

### 📚 **Ce que vous avez appris :**
- ✅ **Reshape** : Transformer la forme sans perdre d'éléments
- ✅ **Dimension -1** : Calcul automatique d'une dimension
- ✅ **Flatten** : Aplatir en 1D (copie toujours)
- ✅ **Ravel** : Aplatir en 1D (vue si possible)
- ✅ **Applications** : Images, séries temporelles, données biologiques
- ✅ **Pièges** : Gestion des erreurs et bonnes pratiques

### 🚀 **Prochaines étapes :**
1. **Chapitre 7.2** : Concaténation et stacking
2. **Chapitre 7.3** : Split et tiling
3. **Chapitre 8.1** : Algèbre linéaire

---

**Navigation :** ← [6.3 Application par axes](sous_chapitre_6_3_application_axes.md) | [7.2 Concaténation et stacking](sous_chapitre_7_2_concatenation_stacking.md) →

**Reshape et flatten maîtrisés !** 🎨🔄📜