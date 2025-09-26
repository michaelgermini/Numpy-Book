# 3.3 Indexation avancée : La sélection intelligente

## 🎯 **Introduction : L'intelligence artificielle de la sélection**

### 🔧 **Pourquoi l'indexation avancée ?**

Imaginez que vous êtes un **chef cuisinier** dans une cuisine avec 100 ingrédients différents. Au lieu de prendre les ingrédients un par un, vous voulez :

- **Sélectionner plusieurs ingrédients** spécifiques d'un coup
- **Filtrer selon des critères** (tous les légumes verts, tous les épices fortes)
- **Réorganiser l'ordre** selon votre recette
- **Créer des combinaisons** complexes

**L'indexation avancée NumPy vous permet exactement ça !**

```python
# 👨‍🍳 ANALOGIE VISUELLE
print("=== ANALOGIE DU CHEF CUISINIER ===")
print("Cuisine = Tableau NumPy")
print("Ingrédients = Éléments du tableau")
print("Liste d'indices = Liste de courses")
print("Masque booléen = Critères de sélection")
print("Indexation fancy = Recette personnalisée")
```

---

## 📝 **MÉTHODE #1 : Indexation par listes d'indices**

### 🎯 **La liste de courses : Sélection personnalisée**

```python
import numpy as np

# Tableau d'exemple (comme une étagère de cuisine)
ingredients = np.array(['tomate', 'oignon', 'ail', 'persil', 'basilic',
                       'carotte', 'poivron', 'courgette', 'aubergine', 'champignon'])

print("=== ÉTAGÈRE À ÉPICES ===")
print("Ingrédients disponibles :", ingredients)
print("Indices correspondants :", np.arange(len(ingredients)))
print()

# Liste de courses : on veut les ingrédients aux indices 1, 3, 7, 9
liste_courses = [1, 3, 7, 9]

print("=== LISTE DE COURSES ===")
print("Indices demandés :", liste_courses)
selection = ingredients[liste_courses]
print("Ingrédients sélectionnés :", selection)

# Vérification
print("\n=== VÉRIFICATION ===")
for i, idx in enumerate(liste_courses):
    print(f"Indice {idx} → Ingrédient '{selection[i]}'")
```

---

## 🎭 **MÉTHODE #2 : Indexation booléenne (filtrage intelligent)**

### 🎨 **Le masque magique : Garder seulement ce qui nous intéresse**

```python
import numpy as np

# Données d'exemple : notes d'étudiants
notes = np.array([12, 15, 8, 18, 14, 16, 10, 13, 17, 11])
noms = np.array(['Alice', 'Bob', 'Charlie', 'Diana', 'Eve',
                'Frank', 'Grace', 'Henry', 'Ivy', 'Jack'])

print("=== CLASSE D'ÉTUDIANTS ===")
print("Noms :", noms)
print("Notes :", notes)
print()

# Masque booléen : Qui a plus de 15 ?
masque_excellents = notes >= 15
print("=== MASQUE : NOTES ≥ 15 ===")
print("Masque booléen :", masque_excellents)
print("Étudiants excellents :", noms[masque_excellents])
print("Leurs notes :", notes[masque_excellents])
print()

# Masque complexe : Entre 10 et 15 (compris)
masque_moyen = (notes >= 10) & (notes <= 15)
print("=== MASQUE : 10 ≤ NOTES ≤ 15 ===")
print("Masque booléen :", masque_moyen)
print("Étudiants moyens :", noms[masque_moyen])
print("Leurs notes :", notes[masque_moyen])
```

---

## 🔄 **MÉTHODE #3 : Indexation fancy (combinaisons avancées)**

### 🎪 **L'orchestre symphonique : Plusieurs sélections simultanées**

```python
import numpy as np

# Matrice 2D : Catalogue de produits (lignes = rayons, colonnes = produits)
catalogue = np.array([['Pain', 'Lait', 'Beurre', 'Fromage'],  # Rayon frais
                      ['Riz', 'Pâtes', 'Farine', 'Sucre'],    # Rayon épicerie
                      ['Savon', 'Shampooing', 'Dentifrice', 'Déodorant'],  # Rayon hygiène
                      ['Jus', 'Soda', 'Eau', 'Café']])        # Rayon boissons

print("=== SUPERMARCHÉ 2D ===")
print("Catalogue complet :")
for i, rayon in enumerate(catalogue):
    print(f"Rayon {i} :", rayon)
print()

# Indexation fancy : On veut des produits spécifiques de rayons spécifiques
rayons_voulus = [0, 2, 3]    # Rayons frais, hygiène, boissons
produits_voulus = [1, 3, 0]  # Produits aux positions 1, 3, 0

selection = catalogue[rayons_voulus, produits_voulus]
print("=== SÉLECTION FANCY ===")
print("Rayons sélectionnés :", rayons_voulus)
print("Positions dans rayons :", produits_voulus)
print("Produits choisis :", selection)
print()

# Explication détaillée
print("=== EXPLICATION DÉTAILLÉE ===")
for i, (rayon_idx, produit_idx) in enumerate(zip(rayons_voulus, produits_voulus)):
    produit = catalogue[rayon_idx, produit_idx]
    print(f"Sélection {i+1}: Rayon {rayon_idx}, Position {produit_idx} → {produit}")
```

---

## 🎭 **COMPARAISON DES MÉTHODES D'INDEXATION**

### 📊 **Tableau comparatif**

| **Méthode** | **Syntaxe** | **Utilisation** | **Avantages** | **Limites** |
|-------------|-------------|-----------------|---------------|-------------|
| **Simple** | `arr[5]` | Un élément | Simple, rapide | Un seul élément |
| **Tranche** | `arr[2:8]` | Plage continue | Efficace | Seulement contigu |
| **Liste** | `arr[[1,3,5]]` | Éléments spécifiques | Flexible | Préparer la liste |
| **Booléen** | `arr[arr > 10]` | Condition logique | Puissant | Masque obligatoire |
| **Fancy** | `arr[[i,j],[x,y]]` | Multi-dimensionnel | Complexe | Syntaxe élaborée |

---

## 🎯 **EXEMPLES PRATIQUES AVANCÉS**

### 🏥 **Exemple 1 : Analyse médicale**

```python
import numpy as np

# Données médicales : patients (lignes) × mesures (colonnes)
patients = np.array([
    [75, 180, 85, 120],  # Patient 1: âge, taille, poids, tension
    [45, 165, 65, 110],  # Patient 2
    [62, 175, 78, 135],  # Patient 3
    [58, 168, 72, 125],  # Patient 4
    [71, 182, 88, 140],  # Patient 5
    [39, 160, 58, 105],  # Patient 6
    [83, 178, 92, 145]   # Patient 7
])

noms_patients = np.array(['Dupont', 'Martin', 'Dubois', 'Garcia', 'Lopez', 'Rossi', 'Schmidt'])

print("=== CLINIQUE MÉDICALE ===")
print("Données des patients (âge, taille, poids, tension) :")
for i, (nom, data) in enumerate(zip(noms_patients, patients)):
    print(f"{nom}: {data}")
print()

# 1. Patients avec hypertension (tension > 130)
hypertendus = patients[:, 3] > 130  # Colonne 3 = tension
print("=== PATIENTS HYPERTENDUS (tension > 130) ===")
print("Masque :", hypertendus)
print("Noms :", noms_patients[hypertendus])
print("Tension :", patients[hypertendus, 3])
print()

# 2. Patients "à risque" : âge > 60 ET poids > 80
risque = (patients[:, 0] > 60) & (patients[:, 2] > 80)
print("=== PATIENTS À RISQUE (âge > 60 ET poids > 80) ===")
print("Masque :", risque)
print("Noms :", noms_patients[risque])
print("Données complètes :")
for nom, data in zip(noms_patients[risque], patients[risque]):
    print(f"  {nom}: âge={data[0]}, poids={data[2]}kg")
```

### 📈 **Exemple 2 : Analyse financière**

```python
import numpy as np

# Portefeuille d'actions : évolution sur 10 jours
actions = np.array(['AAPL', 'GOOGL', 'MSFT', 'AMZN', 'TSLA'])
cours = np.array([
    [150.2, 152.1, 149.8, 153.5, 148.9, 151.2, 154.3, 152.8, 155.1, 153.7],  # AAPL
    [2800.5, 2821.3, 2789.2, 2845.6, 2812.4, 2834.7, 2867.8, 2843.2, 2876.9, 2854.1],  # GOOGL
    [305.8, 308.2, 303.9, 311.5, 307.3, 309.8, 314.2, 312.1, 316.5, 313.7],  # MSFT
    [3400.2, 3421.8, 3389.5, 3445.3, 3412.7, 3434.9, 3467.2, 3443.8, 3476.5, 3454.3],  # AMZN
    [245.6, 248.9, 243.2, 251.5, 247.8, 249.3, 253.7, 251.4, 254.8, 252.1]   # TSLA
])

print("=== PORTEFEUILLE BOURSIER ===")
print("Actions suivies :", actions)
print("Évolution sur 10 jours :")
for i, action in enumerate(actions):
    print(f"{action}: {cours[i][:5]}...")  # Premiers 5 jours
print()

# 1. Actions qui ont dépassé 300$ au moins un jour
masque_300 = np.any(cours > 300, axis=1)
print("=== ACTIONS AYANT DÉPASSÉ 300$ ===")
print("Masque :", masque_300)
print("Actions :", actions[masque_300])
print()

# 2. Jours où TOUTES les actions ont monté
evolution = np.diff(cours, axis=1)  # Variation jour à jour
jours_montants = np.all(evolution > 0, axis=0)
print("=== JOURS OÙ TOUTES LES ACTIONS ONT MONTÉ ===")
print("Masque :", jours_montants)
if np.any(jours_montants):
    jours_indices = np.where(jours_montants)[0] + 1  # +1 car diff réduit d'1
    print("Jours :", jours_indices)
    print("Évolution moyenne :", evolution[:, jours_montants].mean(axis=0))
else:
    print("Aucun jour trouvé")

# 3. Action la plus volatile (plus grande variation)
volatilite = np.max(cours, axis=1) - np.min(cours, axis=1)
action_plus_volatile = np.argmax(volatilite)
print(f"\\n=== ACTION LA PLUS VOLATILE ===")
print(f"Action : {actions[action_plus_volatile]}")
print(f"Variation : {volatilite[action_plus_volatile]:.1f}$")
print(f"Min : {np.min(cours[action_plus_volatile]):.1f}$, Max : {np.max(cours[action_plus_volatile]):.1f}$")
```

---

## ⚡ **PERFORMANCE : Comparaisons**

### 🏁 **Benchmark : Indexation vs Boucles**

```python
import numpy as np
import time

# Données de test
taille = 1000000
data = np.random.rand(taille)

print("=== COMPARAISON PERFORMANCE ===")
print(f"Données : {taille:,} éléments")
print()

# Méthode 1 : Indexation booléenne NumPy
start = time.time()
resultat_numpy = data[data > 0.5]
temps_numpy = time.time() - start

# Méthode 2 : Boucle Python équivalente
start = time.time()
resultat_python = []
for valeur in data:
    if valeur > 0.5:
        resultat_python.append(valeur)
temps_python = time.time() - start

print("Résultats :")
print(f"NumPy (vectorisé) : {temps_numpy:.4f}s")
print(f"Python (boucle)   : {temps_python:.4f}s")
print(f"Accélération       : {temps_python/temps_numpy:.0f}x")
print(f"Éléments filtrés   : {len(resultat_numpy):,}")
print(f"Vérification       : {np.allclose(resultat_numpy, np.array(resultat_python))}")
```

---

## 🎯 **RÈGLES D'OR DE L'INDEXATION AVANCÉE**

### ✅ **Bonnes pratiques**

1. **Préférez l'indexation vectorisée** aux boucles
2. **Utilisez les masques booléens** pour les conditions complexes
3. **Combinez les méthodes** pour des sélections puissantes
4. **Vérifiez les dimensions** avant l'indexation fancy
5. **Utilisez `np.where()`** pour les indices conditionnels

### ⚠️ **Pièges à éviter**

```python
import numpy as np

arr = np.array([10, 20, 30, 40, 50])

# PIÈGE 1 : IndexError avec liste vide
try:
    resultat = arr[[]]  # Liste vide
    print("Résultat liste vide :", resultat)
except IndexError as e:
    print("❌ Erreur avec liste vide :", e)

# PIÈGE 2 : Types mélangés
indices_mauvais = [1, '2', 3.0]  # Mélange de types
try:
    resultat = arr[indices_mauvais]
except (TypeError, ValueError) as e:
    print("❌ Erreur types mélangés :", e)

# BONNE PRATIQUE
indices_bons = np.array([1, 2, 3])  # Types homogènes
resultat = arr[indices_bons]
print("✅ Bonne pratique :", resultat)
```

---

## 🎨 **VISUALISATION DES CONCEPTS**

### 🧠 **Diagramme mental : Hiérarchie de l'indexation**

```
INDEXATION NUMPY
├── Simple
│   ├── arr[5]           # Un élément
│   └── arr[2:8]         # Plage continue
├── Avancée
│   ├── Liste
│   │   ├── arr[[1,3,5]]    # Éléments spécifiques
│   │   └── arr[[-1,-2]]    # Depuis la fin
│   ├── Booléenne
│   │   ├── arr[masque]     # Condition vraie
│   │   ├── arr[arr > 10]   # Comparaison
│   │   └── arr[(arr > 5) & (arr < 15)]  # Complexe
│   └── Fancy
│       ├── arr[rows, cols]  # 2D spécifique
│       ├── arr[indices]     # Multi-sélection
│       └── arr[rows][cols]  # Chaînage
```

### 📊 **Résumé visuel des méthodes**

| **Méthode** | **Icône** | **Utilité** | **Complexité** | **Performance** |
|-------------|-----------|-------------|----------------|-----------------|
| Simple | 🎯 | Accès direct | ⭐ | ⭐⭐⭐⭐⭐ |
| Liste | 📝 | Sélection spécifique | ⭐⭐ | ⭐⭐⭐⭐ |
| Booléenne | 🎭 | Filtrage conditionnel | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| Fancy | 🎪 | Multi-dimensionnel | ⭐⭐⭐⭐ | ⭐⭐⭐ |

---

## 🚀 **PROCHAINES ÉTAPES**

Maintenant que vous maîtrisez l'**indexation avancée**, vous pouvez explorer :

- **Chapitre 4.1** : Opérations arithmétiques de base
- **Chapitre 4.2** : Différences opérations matricielles
- **Chapitre 4.3** : Broadcasting automatique

---

**Navigation :** ← [3.2 Découpage (:)](sous_chapitre_3_2_decoupage.md) | [4.1 Opérations arithmétiques](sous_chapitre_4_1_addition_soustraction.md) →

**Indexation avancée maîtrisée !** 🎯🎭🎪