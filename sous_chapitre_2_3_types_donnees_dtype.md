# 2.3 Types de données (dtype) : Le système de classification NumPy

## 🏷️ **Introduction aux types de données : Pourquoi c'est crucial ?**

### 🧠 **Pourquoi les types de données sont importants ?**

Imaginez que vous construisez une bibliothèque. Vous voulez ranger des **livres** (grands), des **magazines** (moyens), et des **cartes postales** (petites). Vous allez utiliser des **étagères adaptées** à chaque taille pour optimiser l'espace !

**NumPy fait pareil avec les nombres :**
- **int8** : Comme une petite boîte pour des nombres entre -128 et +127
- **float64** : Comme une grande étagère pour des nombres très précis
- **bool** : Comme un interrupteur marche/arrêt

```python
# 📚 ANALOGIE VISUELLE
print("=== ANALOGIE DES TYPES DE DONNÉES ===")
print("Livres épais (float64) → Grande étagère")
print("Magazines (float32) → Étage moyenne")
print("Cartes postales (int8) → Petite boîte")
print("Interrupteurs (bool) → Case oui/non")
```

---

## 🔢 **LES TYPES ENTIERS : Pour compter et indexer**

### 🎯 **Types entiers signés (avec négatifs)**

```python
import numpy as np

print("=== TYPES ENTIERS SIGNÉS ===")
print("Comme une balance : peut aller dans les négatifs et positifs")
print("-" * 60)

# Création des tableaux avec différents types
types_entiers = [
    ('int8', np.int8, -2**7, 2**7 - 1, "Petite boîte"),
    ('int16', np.int16, -2**15, 2**15 - 1, "Boîte moyenne"),
    ('int32', np.int32, -2**31, 2**31 - 1, "Grande boîte"),
    ('int64', np.int64, -2**63, 2**63 - 1, "Très grande boîte")
]

for nom, dtype, min_val, max_val, analogie in types_entiers:
    # Création d'un exemple
    exemple = np.array([1, 2, 3], dtype=dtype)
    taille = exemple.itemsize

    print("20"
          f"  📏 Plage: {min_val:,} à {max_val:,}")
    print(f"  📦 Mémoire: {taille} bytes/élément")
    print(f"  🏠 Usage: {analogie}")
    print()
```

#### **🔍 Quand utiliser chaque type ?**
- **int8** : Images en niveaux de gris (0-255), petits compteurs
- **int16** : Images couleur, sons, données médicales
- **int32** : Comptages généraux, index de bases de données
- **int64** : Très grands nombres, timestamps, IDs globaux

### 🎯 **Types entiers non signés (positifs seulement)**

```python
print("=== TYPES ENTIERS NON SIGNÉS ===")
print("Comme un compteur de vitesse : seulement positif")
print("-" * 60)

types_non_signes = [
    ('uint8', np.uint8, 0, 2**8 - 1, "Images, pixels"),
    ('uint16', np.uint16, 0, 2**16 - 1, "Sons, images médicales"),
    ('uint32', np.uint32, 0, 2**32 - 1, "Gros compteurs")
]

for nom, dtype, min_val, max_val, usage in types_non_signes:
    exemple = np.array([1, 2, 3], dtype=dtype)
    taille = exemple.itemsize

    print("20"
          f"  📏 Plage: {min_val:,} à {max_val:,}")
    print(f"  📦 Mémoire: {taille} bytes/élément")
    print(f"  🎯 Usage: {usage}")
    print()
```

---

## 🔢 **LES TYPES FLOTTANTS : Pour les nombres décimaux**

### 🎯 **Précision et compromis**

```python
print("=== TYPES FLOTTANTS : PRÉCISION VS MÉMOIRE ===")
print("Comme une balance de précision : plus précise = plus lourde")
print("-" * 70)

types_flottants = [
    ('float16', np.float16, 2, "~3-4", "Apprentissage automatique léger"),
    ('float32', np.float32, 4, "~6-7", "Images, sons, calculs standards"),
    ('float64', np.float64, 8, "~15", "Calculs scientifiques précis")
]

for nom, dtype, taille, precision, usage in types_flottants:
    exemple = np.array([1.123456789012345], dtype=dtype)

    print("20"
          f"  📏 Précision: {precision} décimales")
    print(f"  📦 Mémoire: {taille} bytes/élément")
    print(f"  🎯 Usage: {usage}")
    print(f"  🔍 Exemple: {exemple[0]}")
    print()
```

### 🎯 **Démonstration de précision**

```python
print("=== DÉMONSTRATION DE PRÉCISION ===")
print("Test avec π (3.141592653589793238462643383279...)")
print("-" * 60)

valeur_pi = 3.141592653589793238462643383279502884197

types_test = [
    ('float16', np.float16),
    ('float32', np.float32),
    ('float64', np.float64)
]

print(".17")
for nom, dtype in types_test:
    approx = dtype(valeur_pi)
    erreur = abs(valeur_pi - approx)
    print("17"
          f"  Erreur: {erreur:.2e}")

print("
💡 CONCLUSION : Plus de précision = plus de mémoire !")
```

---

## 🔄 **CONVERSION ET GESTION DES TYPES**

### 🎯 **Conversion automatique vs manuelle**

```python
print("=== CONVERSION DE TYPES ===")
print("NumPy choisit automatiquement, mais vous pouvez contrôler")
print("-" * 60)

# Conversion automatique (inférence)
print("🎯 CONVERSION AUTOMATIQUE :")
donnees_melangees = [1, 2.5, 3, 4.0]
auto_array = np.array(donnees_melangees)
print(f"Données: {donnees_melangees}")
print(f"Type auto: {auto_array.dtype} (choisi automatiquement)")

print("
🎯 CONVERSION MANUELLE :")
entiers = np.array([1, 2, 3, 4])
convertis = entiers.astype(np.float32)
print(f"Entiers: {entiers} (type: {entiers.dtype})")
print(f"Flottants: {convertis} (type: {convertis.dtype})")
```

### 🎯 **Vérification et inspection des types**

```python
print("=== INSPECTION DES TYPES ===")
print("Outils pour comprendre vos données")
print("-" * 50)

# Création d'un tableau mystère
mystere = np.array([1.5, 2.25, 3.75, 4.0])

print("🔍 INSPECTION DU TABLEAU :")
print(f"Tableau: {mystere}")
print(f"Type: {mystere.dtype}")
print(f"Forme: {mystere.shape}")
print(f"Mémoire: {mystere.nbytes} bytes")
print(f"Par élément: {mystere.itemsize} bytes")
print(f"Nombre d'éléments: {mystere.size}")

# Vérifications utiles
print("
✅ VÉRIFICATIONS UTILES :")
print(f"Est-ce des entiers? {np.issubdtype(mystere.dtype, np.integer)}")
print(f"Est-ce des flottants? {np.issubdtype(mystere.dtype, np.floating)}")
print(f"Y a-t-il des NaN? {np.isnan(mystere).any()}")
print(f"Y a-t-il des infinis? {np.isinf(mystere).any()}")
```

---

## 🎉 **FÉLICITATIONS !**

Vous maîtrisez maintenant le **système de types NumPy** ! 🎊

### 📚 **Ce que vous avez appris :**
- ✅ **Types entiers** signés et non signés avec leurs plages
- ✅ **Types flottants** et leur précision
- ✅ **Conversion automatique** vs manuelle des types
- ✅ **Inspection et vérification** des tableaux

### 🚀 **Prochaines étapes :**
1. **Chapitre 3** : Indexation et slicing (accès aux éléments)
2. **Chapitre 4** : Opérations de base (calculs vectoriels)
3. **Chapitre 5** : Fonctions mathématiques

---

**Navigation :** ← [2.2 Différences listes/tableaux](sous_chapitre_2_2_differences_listes_tableaux.md) | [2.4 Tableaux prédéfinis](sous_chapitre_2_4_tableaux_predefinis.md) →

**Types de données maîtrisés !** 🏷️✨
