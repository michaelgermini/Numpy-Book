# 2.1 Création de tableaux NumPy

## 🏗️ **Création de vos premiers tableaux : La base de tout !**

### 🎯 **Objectif de ce chapitre**
Apprendre à **créer des tableaux NumPy** de différentes manières. C'est comme apprendre à construire des maisons : vous devez maîtriser les fondations !

---

## 🐍 **MÉTHODE #1 : Conversion depuis les listes Python**

### 🔧 **Pourquoi convertir des listes en tableaux ?**
```python
# 📚 ANALOGIE : Liste Python = Boîte en carton
#               Tableau NumPy = Coffre-fort blindé

liste_simple = [1, 2, 3, 4, 5]  # Flexible mais fragile
tableau_puissant = np.array(liste_simple)  # Robuste et rapide
```

---

## 🏗️ **STRUCTURES MÉMOIRE NDARRAY**

### 🧱 **Layout Mémoire C-order (Row-major)**

```
TABLEAU 2D : arr = np.array([[1, 2, 3], [4, 5, 6]])
═══════════════════════════════════════════════════════════════

REPRÉSENTATION VISUELLE :
┌───┬───┬───┐     ┌───┬───┬───┐
│ 1 │ 2 │ 3 │     │ 1 │ 2 │ 3 │
├───┼───┼───┤     ├───┼───┼───┤
│ 4 │ 5 │ 6 │     │ 4 │ 5 │ 6 │
└───┴───┴───┘     └───┴───┴───┘

STOCKAGE EN MÉMOIRE (C-order) :
┌───┬───┬───┬───┬───┬───┬───┬───┬───┬───┬───┬───┐
│ 1 │ 2 │ 3 │ 4 │ 5 │ 6 │ ░ │ ░ │ ░ │ ░ │ ░ │ ░ │
└───┴───┴───┴───┴───┴───┴───┴───┴───┴───┴───┴───┘
  ↑   ↑   ↑   ↑   ↑   ↑
Ligne 0     Ligne 1

ACCÈS RAPIDE :
• arr[0,0] → position mémoire 0
• arr[0,1] → position mémoire 1
• arr[1,0] → position mémoire 3 (saut de ligne)
```

### 🧱 **Layout Mémoire F-order (Column-major)**

```
TABLEAU 2D : arr = np.array([[1, 2, 3], [4, 5, 6]], order='F')
═══════════════════════════════════════════════════════════════

REPRÉSENTATION VISUELLE :
┌───┬───┬───┐     ┌───┬───┬───┐
│ 1 │ 2 │ 3 │     │ 1 │ 2 │ 3 │
├───┼───┼───┤     ├───┼───┼───┤
│ 4 │ 5 │ 6 │     │ 4 │ 5 │ 6 │
└───┴───┴───┘     └───┴───┴───┘

STOCKAGE EN MÉMOIRE (F-order) :
┌───┬───┬───┬───┬───┬───┬───┬───┬───┬───┬───┬───┐
│ 1 │ 4 │ 2 │ 5 │ 3 │ 6 │ ░ │ ░ │ ░ │ ░ │ ░ │ ░ │
└───┴───┴───┴───┴───┴───┴───┴───┴───┴───┴───┴───┘
  ↑   ↑   ↑   ↑   ↑   ↑
Colonne 0  Colonne 1

ACCÈS RAPIDE :
• arr[0,0] → position mémoire 0
• arr[1,0] → position mémoire 1
• arr[0,1] → position mémoire 2 (saut de colonne)
```

### 🧱 **Structure Interne d'un ndarray**

```
STRUCTURE MÉMOIRE D'UN TABLEAU NUMPY
═══════════════════════════════════════════════════════════════

TABLEAU : arr = np.array([1, 2, 3, 4, 5, 6]).reshape(2, 3)
═══════════════╦═══════════════════════════════════════════════
MÉTA-DONNÉES  │ CONTENU DES DONNÉES
═══════════════╬═══════════════════════════════════════════════
• dtype       │ ┌───┬───┬───┬───┬───┬───┐
• shape       │ │ 1 │ 2 │ 3 │ 4 │ 5 │ 6 │
• strides     │ └───┴───┴───┴───┴───┴───┘
• ndim        │
• size        │
• nbytes      │
═══════════════╬═══════════════════════════════════════════════

DÉTAIL DES MÉTA-DONNÉES :
• dtype   : int64 (8 bytes par élément)
• shape   : (2, 3) - 2 lignes, 3 colonnes
• strides : (24, 8) - 24 bytes par ligne, 8 bytes par colonne
• ndim    : 2 (dimensions)
• size    : 6 (éléments totaux)
• nbytes  : 48 (mémoire totale)

CALCUL DES STRIDES :
• stride[0] = 3 × 8 = 24 bytes (saut d'une ligne)
• stride[1] = 1 × 8 = 8 bytes (saut d'une colonne)
```

### 🧱 **Comparaison Mémoire : Python vs NumPy**

```
COMPARAISON MÉMOIRE : LISTE PYTHON vs TABLEAU NUMPY
═══════════════════════════════════════════════════════════════

DONNÉES : [1, 2, 3, 4, 5] (5 entiers)
═══════════════════════════════════════════════════════════════

LISTE PYTHON :
┌─────────────────────────────────────────────────────────────┐
│ ┌─────────┬─────────┬─────────┬─────────┬─────────┐        │
│ │  OBJET  │  OBJET  │  OBJET  │  OBJET  │  OBJET  │        │
│ │  int(1) │  int(2) │  int(3) │  int(4) │  int(5) │        │
│ │ 28 bytes│ 28 bytes│ 28 bytes│ 28 bytes│ 28 bytes│        │
│ └─────────┴─────────┴─────────┴─────────┴─────────┘        │
│                           ↑                                 │
│                    + overhead liste (~64 bytes)
│                           ↑
│                  TOTAL : ~164 bytes
└─────────────────────────────────────────────────────────────┘

TABLEAU NUMPY :
┌─────────────────────────────────────────────────────────────┐
│ ┌───┬───┬───┬───┬───┐                                       │
│ │ 1 │ 2 │ 3 │ 4 │ 5 │ ← Données contiguës (40 bytes)      │
│ └───┴───┴───┴───┴───┘                                       │
│                           ↑                                 │
│                + méta-données (~96 bytes)
│                           ↑
│                  TOTAL : ~136 bytes
└─────────────────────────────────────────────────────────────┘

AVANTAGES NUMPY :
• ✅ Mémoire contiguë = accès plus rapide
• ✅ Pas d'objets Python = moins d'overhead
• ✅ Calcul vectoriel optimisé
• ✅ Cache CPU plus efficace
```

### 🧱 **Représentations 3D en Mémoire**

```
TABLEAU 3D : arr = np.zeros((2, 3, 4))
═══════════════════════════════════════════════════════════════

REPRÉSENTATION VISUELLE (2 × 3 × 4) :
ÉTAGE 0:          ÉTAGE 1:
┌───┬───┬───┬───┐  ┌───┬───┬───┬───┐
│0,0│0,1│0,2│0,3│  │1,0│1,1│1,2│1,3│
├───┼───┼───┼───┤  ├───┼───┼───┼───┤
│0,4│0,5│0,6│0,7│  │1,4│1,5│1,6│1,7│
├───┼───┼───┼───┤  ├───┼───┼───┼───┤
│0,8│0,9│0,10│0,11│ │1,8│1,9│1,10│1,11│
└───┴───┴───┴───┘  └───┴───┴───┴───┘

STOCKAGE LINÉAIRE (C-order) :
┌─────────────────────────────────────────────────────────────────┐
│ 0,0 │ 0,1 │ 0,2 │ 0,3 │ 0,4 │ 0,5 │ 0,6 │ 0,7 │ 0,8 │ 0,9 │...
│ 1,0 │ 1,1 │ 1,2 │ 1,3 │ 1,4 │ 1,5 │ 1,6 │ 1,7 │ 1,8 │ 1,9 │...
└─────────────────────────────────────────────────────────────────┘

STRIDES POUR 3D :
• stride[0] : 3 × 4 × 8 = 96 bytes (saut d'étage)
• stride[1] : 4 × 8 = 32 bytes (saut de ligne)
• stride[2] : 8 bytes (saut d'élément)
```

---

## 🏗️ **STRUCTURES MÉMOIRE NDARRAY**
```

### 🎯 **Création d'un tableau 1D (vecteur)**
```python
import numpy as np

# 🚀 Création basique
liste_python = [1, 2, 3, 4, 5]
mon_tableau = np.array(liste_python)

print("🎯 LISTE PYTHON :", liste_python)
print("🔢 TABLEAU NUMPY :", mon_tableau)
print("🏗️ Type de l'objet :", type(mon_tableau).__name__)
print("📏 Forme (shape) :", mon_tableau.shape)
print("🔢 Type des éléments :", mon_tableau.dtype)
print("💾 Mémoire utilisée :", mon_tableau.nbytes, "bytes")

# ✅ Vérification
print("\n🔍 PROPRIÉTÉS DU TABLEAU :")
print(f"Nombre de dimensions : {mon_tableau.ndim}D")
print(f"Nombre total d'éléments : {mon_tableau.size}")
print(f"Premier élément : {mon_tableau[0]}")
print(f"Dernier élément : {mon_tableau[-1]}")
```

#### **📊 Comparaison visuelle :**
```
Liste Python [1, 2, 3, 4, 5]
    ↓ Conversion
Tableau NumPy [1 2 3 4 5]
    ↓ Propriétés
- Type : <class 'numpy.ndarray'>
- Forme : (5,)
- Type des éléments : int64
- Mémoire : 40 bytes
```

### 🎯 **Création d'un tableau 2D (matrice)**
```python
# 📐 Création d'une matrice 2×3
liste_2d = [[1, 2, 3],
            [4, 5, 6]]

matrice = np.array(liste_2d)

print("📐 MATRICE 2D :")
print(matrice)
print("📏 Forme :", matrice.shape)
print("🔢 Type :", matrice.dtype)
print("📊 Nombre de dimensions :", matrice.ndim)
```

---

## 🎲 **MÉTHODE #2 : Tableaux prédéfinis**

### 🔄 **Tableau de zéros : np.zeros()**
```python
# 🏗️ Création d'un tableau rempli de zéros
zeros_1d = np.zeros(5)        # Vecteur de 5 zéros
zeros_2d = np.zeros((3, 4))   # Matrice 3×4 de zéros
zeros_3d = np.zeros((2, 3, 4)) # Tenseur 2×3×4 de zéros

print("🌀 TABLEAUX DE ZÉROS :")
print("1D :", zeros_1d)
print("2D :", zeros_2d)
print("3D shape :", zeros_3d.shape)

# 💡 Cas d'usage : Initialisation de matrices pour stocker des résultats
scores = np.zeros(10)  # Tableau pour 10 scores d'étudiants
print("📈 Scores initialisés :", scores)
```

### 🔄 **Tableau de uns : np.ones()**
```python
# 🎯 Création d'un tableau rempli de uns
uns_1d = np.ones(4)          # Vecteur de 4 uns
uns_2d = np.ones((2, 3))     # Matrice 2×3 de uns
uns_3d = np.ones((2, 2, 2))  # Cube 2×2×2 de uns

print("🎯 TABLEAUX DE UNS :")
print("1D :", uns_1d)
print("2D :", uns_2d)

# 🔢 Multiplication par un scalaire
dix_2d = 10 * np.ones((2, 3))
print("🔟 Multiplié par 10 :", dix_2d)
```

### 🎯 **Tableau identité : np.eye()**
```python
# 👁️ Matrice identité (1 sur la diagonale, 0 ailleurs)
identite_3x3 = np.eye(3)
identite_4x4 = np.eye(4)

print("👁️ MATRICES IDENTITÉ :")
print("3×3 :")
print(identite_3x3)
print("4×4 :")
print(identite_4x4)

# ⚡ Propriété : A × I = A (pas de changement)
A = np.array([[2, 1], [1, 3]])
I = np.eye(2)
produit = A @ I
print("⚖️ A × I = A :", np.array_equal(produit, A))
```

---

## 🔢 **MÉTHODE #3 : Séquences et plages**

### 📈 **Plage arithmétique : np.arange()**
```python
# 🚀 Création de séquences arithmétiques
sequence_1 = np.arange(10)        # 0 à 9
sequence_2 = np.arange(5, 15)     # 5 à 14
sequence_3 = np.arange(0, 10, 2)  # 0, 2, 4, 6, 8

print("📈 SÉQUENCES ARITHMÉTIQUES :")
print("arange(10) :", sequence_1)
print("arange(5, 15) :", sequence_2)
print("arange(0, 10, 2) :", sequence_3)

# 💰 Cas d'usage : Indices pour les années
annees = np.arange(2020, 2030)
print("📅 Années :", annees)
```

### 📏 **Plage linéaire : np.linspace()**
```python
# 📐 Création de points régulièrement espacés
ligne_1 = np.linspace(0, 1, 5)      # 5 points entre 0 et 1
ligne_2 = np.linspace(0, 10, 11)    # 11 points entre 0 et 10
ligne_3 = np.linspace(-5, 5, 21)    # 21 points entre -5 et 5

print("📏 POINTS RÉGULIÈREMENT ESPACÉS :")
print("linspace(0, 1, 5) :", ligne_1)
print("linspace(0, 10, 11) :", ligne_2)

# 🎯 Cas d'usage : Échantillonnage temporel
temps = np.linspace(0, 60, 61)  # 61 points pour 60 secondes
print("⏱️ Temps d'échantillonnage :", temps[:10], "...")
```

---

## 🏗️ **RÉSUMÉ DÉTAILLÉ : Les méthodes de création**

### 📊 **GUIDE DE CHOIX : Quelle méthode utiliser ?**

| **Situation** | **Méthode** | **Exemple** | **Avantages** |
|---------------|-------------|-------------|---------------|
| **Liste existante** | `np.array()` | `np.array([1,2,3])` | Conversion directe |
| **Initialisation** | `np.zeros()` | `np.zeros((3,3))` | Valeurs par défaut |
| **Multiplication** | `np.ones()` | `5 * np.ones(10)` | Valeur constante |
| **Matrices carrées** | `np.eye()` | `np.eye(4)` | Diagonale principale |
| **Séquences** | `np.arange()` | `np.arange(0,100,5)` | Pas constant |
| **Échantillonnage** | `np.linspace()` | `np.linspace(0,1,50)` | Nombre de points |

### 🎯 **Exemples pratiques complets :**

```python
# 🏢 EXEMPLE 1 : Système de notation scolaire
print("=== SYSTÈME DE NOTATION SCOLAIRE ===")
nb_eleves = 25
nb_matieres = 4

# Initialisation des notes
notes = np.zeros((nb_eleves, nb_matieres))
print("📊 Matrice des notes initialisée :", notes.shape)

# Ajout de quelques notes
notes[0, :] = [15, 12, 14, 16]  # Élève 1
notes[1, :] = [18, 17, 16, 15]  # Élève 2
print("🎯 Notes des 2 premiers élèves :")
print(notes[:2])

# Calcul des moyennes
moyennes_matieres = np.mean(notes, axis=0)
moyennes_eleves = np.mean(notes, axis=1)
print("📈 Moyennes par matière :", moyennes_matieres)
print("📊 Moyennes par élève :", moyennes_eleves[:5])
```

```python
# 🌡️ EXEMPLE 2 : Simulation de températures
print("\n=== SIMULATION DE TEMPÉRATURES ===")
# Simulation d'une semaine de températures (7 jours × 24 heures)
temperatures = np.zeros((7, 24))

# Températures de base (15°C la nuit, 25°C le jour)
for jour in range(7):
    temperatures[jour, 6:22] = 25  # Jour : 6h-22h
    temperatures[jour, [0,1,2,3,4,5,22,23]] = 15  # Nuit

print("🌡️ Températures simulées (premier jour) :", temperatures[0])

# Analyse statistique
temp_min = np.min(temperatures)
temp_max = np.max(temperatures)
temp_moyenne = np.mean(temperatures)
print("📊 Analyse :")
print(".1f"print(".1f"print(".1f")
```

---

## ⚡ **PERFORMANCE : Comparaisons concrètes**

### 🏁 **Benchmark : Création de grands tableaux**
```python
import time

# 📏 Test avec un grand tableau (1 million d'éléments)
taille = 1000000

# Méthode 1 : Liste Python puis conversion
start = time.time()
liste_python = list(range(taille))
array_methode1 = np.array(liste_python)
temps_methode1 = time.time() - start

# Méthode 2 : np.arange() direct
start = time.time()
array_methode2 = np.arange(taille)
temps_methode2 = time.time() - start

print("⚡ COMPARAISON DE PERFORMANCE :")
print(".4f"print(".4f"print(".1f"print("   → np.arange() est", temps_methode1/temps_methode2, "fois plus rapide !")

# Vérification de l'équivalence
print("✅ Résultats identiques :", np.array_equal(array_methode1, array_methode2))
```

---

## 🎯 **EXERCICES PRATIQUES**

### **Exercice 1 : Création de matrices spéciales**
```python
# 🎯 OBJECTIF : Créer une matrice "damier" 8×8
print("=== EXERCICE : MATRICE DAMIER ===")

# Solution avec np.zeros et np.ones
damier = np.zeros((8, 8), dtype=int)

# Cases noires (1) sur les positions impaires
for i in range(8):
    for j in range(8):
        if (i + j) % 2 == 1:
            damier[i, j] = 1

print("♟️ Damier 8×8 :")
print(damier)

# Vérification
nb_cases_noires = np.sum(damier)
print("♟️ Nombre de cases noires :", nb_cases_noires)
```

### **Exercice 2 : Génération de signaux**
```python
# 🎵 OBJECTIF : Créer un signal sinusoidal
print("\n=== EXERCICE : SIGNAL SINUSOIDAL ===")

# Paramètres du signal
frequence = 5  # Hz
duree = 2      # secondes
fech = 1000    # Hz (fréquence d'échantillonnage)

# Génération du temps
t = np.linspace(0, duree, int(duree * fech))

# Génération du signal
signal = np.sin(2 * np.pi * frequence * t)

print("🎵 Signal sinusoidal généré :")
print("   Durée :", duree, "secondes")
print("   Fréquence :", frequence, "Hz")
print("   Points :", len(signal))
print("   Valeurs (début) :", signal[:10])
```

---

## 🔑 **POINTS CLEFS À RETENIR**

### ✅ **Les 3 méthodes essentielles :**
1. **`np.array()`** : Conversion depuis Python
2. **`np.zeros()` / `np.ones()`** : Initialisation
3. **`np.arange()` / `np.linspace()`** : Séquences

### ✅ **Propriétés importantes :**
- **`shape`** : Dimensions du tableau
- **`dtype`** : Type des éléments
- **`ndim`** : Nombre de dimensions
- **`size`** : Nombre total d'éléments

### ✅ **Bonnes pratiques :**
- Spécifier le `dtype` quand nécessaire
- Utiliser les bonnes méthodes selon le cas d'usage
- Préférer `np.arange()` pour les entiers
- Préférer `np.linspace()` pour les flottants

---

## 🚀 **PROCHAINES ÉTAPES**

Maintenant que vous maîtrisez la **création de tableaux**, vous pouvez passer à :

- **Chapitre 2.2** : Différences entre listes et tableaux
- **Chapitre 2.3** : Types de données (dtype)
- **Chapitre 3.1** : Indexation et accès aux éléments

---

**Félicitations ! 🎉** Vous venez de maîtriser les **fondations de NumPy**. La création de tableaux est désormais votre super-pouvoir ! 🦸‍♂️

**Navigation :** ← [2.1 Création de tableaux](sous_chapitre_2_1_creation_tableaux.md) | [2.2 Différences listes/tableaux](sous_chapitre_2_2_differences_listes_tableaux.md) →

**Création de tableaux maîtrisée !** 🏗️🔢✨