# 3.2 Découpage (Slicing) : L'art de découper vos tableaux

## 🎯 **Introduction : Le pouvoir du découpage**

### 🧠 **Pourquoi le slicing est-il essentiel ?**

Imaginez que vous avez une **longue baguette de pain**. Au lieu de manger toute la baguette, vous voulez juste une **tranche** pour votre sandwich. Le slicing NumPy vous permet de faire exactement ça avec vos tableaux !

**Le slicing c'est comme :**
- 🍞 **Couper une baguette** : prendre seulement la partie qui vous intéresse
- 📏 **Mesurer précisément** : définir exactement ce que vous voulez
- ⚡ **Aller vite** : extraire des parties sans copier tout le tableau

```python
# 🍞 ANALOGIE VISUELLE
print("=== ANALOGIE DU SLICING ===")
print("Baguette entière = Tableau NumPy")
print("Tranche [2:7] = Partie du tableau")
print("Tranche [::2] = Un élément sur deux")
print("Tranche [::-1] = Baguette retournée")
```

---

## 📏 **SYNTAXE DE BASE : La formule magique**

### 🎯 **La syntaxe complète : `[début:fin:pas]`**

```python
import numpy as np

print("=== SYNTAXE DU SLICING ===")
print("Formule : [début:fin:pas]")
print("-" * 50)

# Création d'un tableau exemple
mon_tableau = np.arange(12)  # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
print(f"🍞 Tableau complet : {mon_tableau}")
print(f"📏 Longueur : {len(mon_tableau)} éléments")
print()

# Les 3 paramètres de la formule
print("🎯 LES 3 PARAMÈTRES :")
print("  début : indice où commencer (inclus)")
print("  fin   : indice où arrêter (exclus)")
print("  pas   : intervalle entre éléments")
print()

# Exemples de base
print("📊 EXEMPLES DE BASE :")
print(f"  Tout [:]     : {mon_tableau[:]}")
print(f"  Tout [::]    : {mon_tableau[::]}")
print(f"  Tout [::1]   : {mon_tableau[::1]} (pas explicite)")
```

#### **📊 Représentation visuelle :**
```
Indices :  0  1  2  3  4  5  6  7  8  9 10 11
Tableau : [0, 1, 2, 3, 4, 5, 6, 7, 8, 9,10,11]

Slicing [2:8:2] signifie :
- Commencer à l'indice 2 (inclus)
- Aller jusqu'à l'indice 8 (exclus)
- Prendre un élément tous les 2 pas

Résultat : [2, 4, 6]
```

### 🎯 **Exemples pratiques : Applications concrètes**

```python
print("=== APPLICATIONS CONCRÈTES ===")
print("Comme découper une baguette pour différents usages")
print("-" * 60)

tableau = np.arange(12)
print(f"📊 Tableau original : {tableau}")
print()

# Différentes façons de découper
print("🍞 DIFFÉRENTES TRANCHES :")

# Partie du milieu
milieu = tableau[3:8]  # Indices 3 à 7
print(f"  Milieu [3:8]     : {milieu} (éléments centraux)")

# Début seulement
debut = tableau[:5]   # 5 premiers éléments
print(f"  Début [:5]       : {debut} (début de la baguette)")

# Fin seulement
fin = tableau[7:]     # À partir de l'indice 7
print(f"  Fin [7:]         : {fin} (fin de la baguette)")

# Un élément sur deux
alternes = tableau[::2]  # Tous les éléments pairs
print(f"  Alternés [::2]   : {alternes} (un sur deux)")

# À partir du deuxième, un sur deux
alternes2 = tableau[1::2]  # Tous les éléments impairs
print(f"  Alternés [1::2]  : {alternes2} (un sur deux, décalé)")
```

---

## 🔄 **SLICING AVANCÉ : Les tours de magie**

### 🎯 **Le pas négatif : Inverser et reculer**

```python
print("=== SLICING AVANCÉ : PAS NÉGATIF ===")
print("Comme remonter le temps dans votre tableau")
print("-" * 60)

original = np.arange(10)  # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(f"📊 Original : {original}")
print()

# Inversion complète
inverse = original[::-1]  # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
print(f"🔄 Inverse [::-1]     : {inverse}")

# Partie inversée
partie_inverse = original[7:2:-1]  # [7, 6, 5, 4, 3]
print(f"🔄 Partie [7:2:-1]   : {partie_inverse}")

# Un sur deux en arrière
alternes_inverse = original[::-2]  # [9, 7, 5, 3, 1]
print(f"🔄 Alternés [::-2]   : {alternes_inverse}")
```

#### **📊 Comment ça marche ?**
```
Tableau : [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

Avec [::-1] :
- Commencer à la fin (indice 9)
- Aller vers le début (indice 0)
- Pas de -1 (vers l'arrière)

Résultat : [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
```

### 🎯 **Slicing avec modifications : Changer plusieurs valeurs**

```python
print("=== MODIFICATION PAR SLICING ===")
print("Changer plusieurs valeurs d'un coup")
print("-" * 50)

# Tableau de base
base = np.arange(10)
copie = base.copy()
print(f"📋 Original : {copie}")

# Changer une tranche
copie[2:7] = [200, 300, 400, 500, 600]
print(f"🔄 Après [2:7] = [...] : {copie}")

# Changer un élément sur deux
copie[::2] = 999
print(f"🔄 Après [::2] = 999 : {copie}")

# Changer avec un autre tableau
copie[3:6] = np.array([111, 222, 333])
print(f"🔄 Après [3:6] = array : {copie}")
```

---

## 📐 **SLICING 2D : Matrices et grilles**

### 🎯 **Découper des matrices : Lignes et colonnes**

```python
print("=== SLICING 2D : MATRICES ===")
print("Comme découper une pizza en parts")
print("-" * 70)

# Création d'une matrice 6x4
matrice = np.arange(24).reshape(6, 4)
print("🍕 MATRICE 6x4 :")
print(matrice)
print()

# Découper des lignes
print("📋 DÉCOUPAGE DE LIGNES :")
print(f"  Lignes [1:4]   : {matrice[1:4]}")     # Lignes 1, 2, 3
print(f"  Lignes [::2]   : {matrice[::2]}")     # Une ligne sur deux
print(f"  Lignes [::-1]  : {matrice[::-1]}")    # Lignes inversées
print()

# Découper des colonnes (avec toutes les lignes)
print("📊 DÉCOUPAGE DE COLONNES :")
print(f"  Colonnes [:, 1:3] : {matrice[:, 1:3]}")  # Colonnes 1 et 2
print(f"  Colonnes [:, ::2] : {matrice[:, ::2]}")  # Une colonne sur deux
print()

# Sous-matrices (lignes ET colonnes)
print("🎯 SOUS-MATRICES :")
sous_mat = matrice[1:4, 1:3]  # Lignes 1-3, colonnes 1-2
print(f"  Sous-matrice [1:4, 1:3] : {sous_mat}")
```

#### **📊 Représentation visuelle d'une matrice :**
```
Matrice 6x4 :
[[ 0,  1,  2,  3],   ← Ligne 0
 [ 4,  5,  6,  7],   ← Ligne 1
 [ 8,  9, 10, 11],   ← Ligne 2
 [12, 13, 14, 15],   ← Ligne 3
 [16, 17, 18, 19],   ← Ligne 4
 [20, 21, 22, 23]]   ← Ligne 5

Slicing [1:4, 1:3] :
- Lignes 1 à 3 (4 exclus)
- Colonnes 1 à 2 (3 exclus)
Résultat : [[5, 6], [9, 10], [13, 14]]
```

### 🎯 **Applications pratiques de slicing 2D**

```python
print("=== APPLICATIONS PRATIQUES 2D ===")
print("Exemples concrets d'utilisation")
print("-" * 50)

# Matrice exemple (image simplifiée)
image = np.arange(20).reshape(4, 5)
print("🖼️ MATRICE IMAGE :")
print(image)
print()

# Extraire une région d'intérêt
region = image[1:3, 2:4]  # Partie centrale
print(f"🎯 Région [1:3, 2:4] : {region}")

# Extraire les bords
bord_haut = image[0, :]     # Première ligne
bord_gauche = image[:, 0]   # Première colonne
print(f"⬆️ Bord haut [0, :] : {bord_haut}")
print(f"⬅️ Bord gauche [:, 0] : {bord_gauche}")

# Extraire des diagonales approximatives
diagonale1 = image[::1, ::1]  # Tous les éléments
diagonale2 = image[::-1, ::-1]  # Rotation 180°
print(f"🔄 Rotation 180° : {diagonale2}")
```

---

## 🎉 **FÉLICITATIONS !**

Vous maîtrisez maintenant le **découpage (slicing)** dans NumPy ! 🎊

### 📚 **Ce que vous avez appris :**
- ✅ **Syntaxe `[début:fin:pas]`** : la formule magique du slicing
- ✅ **Slicing 1D** : découper des lignes avec précision
- ✅ **Pas négatif** : inverser et reculer dans les tableaux
- ✅ **Modification par slicing** : changer plusieurs valeurs d'un coup
- ✅ **Slicing 2D** : découper des matrices et sous-matrices
- ✅ **Applications pratiques** : extraction de régions d'intérêt

### 🚀 **Prochaines étapes :**
1. **Chapitre 3.3** : Indexation avancée (booléenne, listes)
2. **Chapitre 4.1** : Opérations de base (addition, soustraction)
3. **Chapitre 4.2** : Différences entre opérations

---

**Navigation :** ← [3.1 Accès aux éléments](sous_chapitre_3_1_acces_elements.md) | [3.3 Indexation avancée](sous_chapitre_3_3_indexation_avancee.md) →

**Découpage maîtrisé !** 🍞✨
