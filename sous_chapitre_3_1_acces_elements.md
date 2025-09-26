# 3.1 Accès aux éléments : Naviguer dans vos tableaux

## 🎯 **Introduction : L'art de l'indexation**

### 🧠 **Pourquoi l'indexation est-elle cruciale ?**

Imaginez que vous avez une **bibliothèque géante** avec des milliers de livres. Pour trouver le livre que vous voulez, vous devez connaître :
- **L'étagère** (ligne)
- **La position** sur l'étagère (colonne)
- **Le numéro** du livre (indice)

**L'indexation NumPy fonctionne pareil !**

```python
# 📚 ANALOGIE VISUELLE
print("=== ANALOGIE DE L'INDEXATION ===")
print("Bibliothèque = Tableau NumPy")
print("Étage = Ligne (premier indice)")
print("Position sur étagère = Colonne (deuxième indice)")
print("Numéro du livre = Indice (valeur)")
```

---

## 📏 **INDEXATION 1D : La ligne droite**

### 🎯 **Accès aux éléments : Les bases**

```python
import numpy as np

print("=== INDEXATION 1D DE BASE ===")
print("Comme une ligne de casiers numérotés")
print("-" * 50)

# Création d'un tableau 1D
ma_ligne = np.array([10, 20, 30, 40, 50, 60])
print(f"📊 Tableau : {ma_ligne}")
print(f"📏 Longueur : {len(ma_ligne)} éléments")
print()

# Accès par indice positif (de gauche à droite)
print("🎯 ACCÈS PAR INDICE POSITIF :")
print(f"  Casier 0 (premier)  : {ma_ligne[0]}")
print(f"  Casier 1 (deuxième) : {ma_ligne[1]}")
print(f"  Casier 2 (troisième): {ma_ligne[2]}")
print()

# Accès par indice négatif (de droite à gauche)
print("🔄 ACCÈS PAR INDICE NÉGATIF :")
print(f"  Casier -1 (dernier)   : {ma_ligne[-1]}")
print(f"  Casier -2 (avant-dernier): {ma_ligne[-2]}")
print(f"  Casier -3 (troisième en partant de la fin): {ma_ligne[-3]}")
```

#### **📊 Représentation visuelle :**
```
Indices positifs :  0   1   2   3   4   5
Tableau :          [10, 20, 30, 40, 50, 60]
Indices négatifs : -6  -5  -4  -3  -2  -1
```

### 🎯 **Modification d'éléments : Changer les valeurs**

```python
print("=== MODIFICATION D'ÉLÉMENTS ===")
print("Comme changer le contenu d'un casier")
print("-" * 50)

# Création d'une copie pour les tests
original = np.array([10, 20, 30, 40, 50, 60])
copie = original.copy()
print(f"📋 Original : {copie}")

# Modification d'un seul élément
copie[0] = 999  # Remplacer le premier élément
print(f"🔄 Après copie[0] = 999 : {copie}")

# Modification avec indice négatif
copie[-1] = 777  # Remplacer le dernier élément
print(f"🔄 Après copie[-1] = 777 : {copie}")

# Modification multiple (slice)
copie[1:4] = [111, 222, 333]  # Remplacer les éléments 1, 2, 3
print(f"🔄 Après copie[1:4] = [111,222,333] : {copie}")

# Remise à zéro
copie[:] = 0  # Tout remettre à zéro
print(f"🔄 Après copie[:] = 0 : {copie}")
```

#### **💡 Astuces importantes :**
- **Les indices négatifs** comptent depuis la fin
- **Les modifications** affectent le tableau original
- **Utilisez `.copy()`** pour préserver l'original
- **Les slices** permettent des modifications multiples

---

## 📐 **INDEXATION 2D : Les matrices**

### 🎯 **Accès aux éléments d'une matrice**

```python
print("=== INDEXATION 2D : MATRICES ===")
print("Comme une grille d'échecs avec lignes et colonnes")
print("-" * 70)

# Création d'une matrice 3x4 (3 lignes, 4 colonnes)
ma_matrice = np.array([
    [1, 2, 3, 4],     # Ligne 0
    [5, 6, 7, 8],     # Ligne 1
    [9, 10, 11, 12]   # Ligne 2
])

print("📊 MATRICE 3x4 :")
print(ma_matrice)
print(f"📏 Forme : {ma_matrice.shape} (lignes × colonnes)")
print()

# Accès par [ligne, colonne]
print("🎯 ACCÈS PAR [LIGNE, COLONNE] :")
print(f"  [0,0] (ligne 0, colonne 0) : {ma_matrice[0, 0]}")
print(f"  [1,2] (ligne 1, colonne 2) : {ma_matrice[1, 2]}")
print(f"  [2,3] (ligne 2, colonne 3) : {ma_matrice[2, 3]}")
print()

# Accès par ligne seulement
print("📋 ACCÈS PAR LIGNE SEULE :")
print(f"  Ligne 0 complète : {ma_matrice[0]}")
print(f"  Ligne 1 complète : {ma_matrice[1]}")
print(f"  Dernière ligne : {ma_matrice[-1]}")
print()

# Accès par colonne (avec slice)
print("📊 ACCÈS PAR COLONNE :")
print(f"  Colonne 0 : {ma_matrice[:, 0]}")
print(f"  Colonne 2 : {ma_matrice[:, 2]}")
print(f"  Colonnes 1-3 : {ma_matrice[:, 1:3]}")
```

#### **📊 Représentation visuelle d'une matrice 3x4 :**
```
         Colonnes
Lignes   0   1   2   3
   0   [1,  2,  3,  4]
   1   [5,  6,  7,  8]
   2   [9, 10, 11, 12]

Accès : matrice[ligne, colonne]
```

### 🎯 **Modification d'éléments dans une matrice**

```python
print("=== MODIFICATION D'UNE MATRICE ===")
print("Changer des valeurs dans la grille")
print("-" * 50)

# Copie pour les tests
matrice_test = ma_matrice.copy()
print(f"📋 Matrice originale :\n{matrice_test}")
print()

# Modification d'un seul élément
matrice_test[0, 0] = 999  # Coin supérieur gauche
print(f"🔄 Après [0,0] = 999 :\n{matrice_test}")
print()

# Modification d'une ligne entière
matrice_test[1] = [111, 222, 333, 444]
print(f"🔄 Après ligne 1 remplacée :\n{matrice_test}")
print()

# Modification d'une colonne entière
matrice_test[:, 2] = [777, 888, 999]
print(f"🔄 Après colonne 2 remplacée :\n{matrice_test}")
print()

# Modification d'une sous-matrice
matrice_test[0:2, 1:3] = [[55, 66], [77, 88]]
print(f"🔄 Après sous-matrice modifiée :\n{matrice_test}")
```

---

## 🎉 **FÉLICITATIONS !**

Vous maîtrisez maintenant l'**accès aux éléments** dans NumPy ! 🎊

### 📚 **Ce que vous avez appris :**
- ✅ **Indexation 1D** : accès par indices positifs et négatifs
- ✅ **Modification d'éléments** : changer des valeurs individuellement
- ✅ **Indexation 2D** : accès par [ligne, colonne]
- ✅ **Modification de matrices** : lignes, colonnes, sous-matrices

### 🚀 **Prochaines étapes :**
1. **Chapitre 3.2** : Découpage (slicing) avancé
2. **Chapitre 3.3** : Indexation avancée (booléenne, listes)
3. **Chapitre 4** : Opérations de base

---

**Navigation :** ← [2.3 Types de données](sous_chapitre_2_3_types_donnees_dtype.md) | [3.2 Découpage](sous_chapitre_3_2_decoupage.md) →

**Indexation maîtrisée !** 🎯✨
