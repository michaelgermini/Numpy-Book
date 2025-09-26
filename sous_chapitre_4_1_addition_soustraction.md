# 4.1 Opérations arithmétiques de base : Addition, Soustraction, Multiplication, Division

## 🎯 **Introduction : Les opérations mathématiques dans NumPy**

### 🔧 **Pourquoi les opérations arithmétiques sont-elles importantes ?**

Imaginez que vous êtes un **caissier dans un supermarché**. Au lieu de calculer chaque article un par un, vous voulez pouvoir :

- **Additionner plusieurs paniers** d'un coup
- **Multiplier des prix** par des quantités
- **Calculer des remises** sur tous les articles
- **Faire des statistiques** sur les ventes

**Les opérations arithmétiques NumPy vous permettent exactement ça !**

```python
# 🛒 ANALOGIE VISUELLE
print("=== ANALOGIE DU CAISSIER ===")
print("Client individuel = Calcul manuel")
print("File d'attente = Tableau NumPy")
print("Calcul automatique = Opérations vectorielles")
print("Toutes les additions d'un coup = a + b")
```

---

## ➕ **OPÉRATION #1 : ADDITION (+)**

### 🎯 **Addition élément par élément**

```python
import numpy as np

# Création de deux paniers de courses
panier_alice = np.array([2.5, 1.8, 3.2, 0.9])  # Prix des articles d'Alice
panier_bob = np.array([1.5, 2.2, 4.1, 1.3])    # Prix des articles de Bob

print("=== PANIERS DE COURSES ===")
print("Alice :", panier_alice)
print("Bob   :", panier_bob)
print()

# Addition élément par élément
total_par_article = panier_alice + panier_bob
print("=== ADDITION PAR ARTICLE ===")
print("Alice + Bob :", total_par_article)
print()

# Vérification manuelle
print("=== VÉRIFICATION MANUELLE ===")
for i in range(len(panier_alice)):
    manuel = panier_alice[i] + panier_bob[i]
    numpy_result = total_par_article[i]
    print(f"Article {i+1}: {panier_alice[i]} + {panier_bob[i]} = {manuel} (NumPy: {numpy_result})")
```

---

## ➖ **OPÉRATION #2 : SOUSTRACTION (-)**

### 💰 **Calcul des économies et différences**

```python
import numpy as np

# Prix normaux et prix soldés
prix_normal = np.array([10.0, 15.5, 8.9, 12.3, 6.7])
prix_solde = np.array([8.5, 12.4, 7.1, 9.8, 5.4])

print("=== PRIX AVANT/APRÈS SOLDES ===")
print("Prix normal :", prix_normal)
print("Prix soldé  :", prix_solde)
print()

# Calcul des économies
economies = prix_normal - prix_solde
print("=== ÉCONOMIES PAR ARTICLE ===")
print("Économies   :", economies)
print("Total économisé :", economies.sum(), "€")
print()

# Pourcentage d'économie
pourcentage = (economies / prix_normal) * 100
print("=== POURCENTAGE D'ÉCONOMIE ===")
for i, pct in enumerate(pourcentage):
    print(".1f")
```

---

## ✖️ **OPÉRATION #3 : MULTIPLICATION (*)**

### 🛒 **Calcul des totaux avec quantités**

```python
import numpy as np

# Prix unitaires et quantités
prix_unitaires = np.array([2.5, 3.1, 1.8, 4.2, 0.9])
quantites = np.array([3, 1, 5, 2, 4])

print("=== CALCUL DES TOTAUX ===")
print("Prix unitaires :", prix_unitaires)
print("Quantités      :", quantites)
print()

# Calcul des sous-totaux
sous_totaux = prix_unitaires * quantites
print("=== SOUS-TOTAUX PAR ARTICLE ===")
print("Sous-totaux    :", sous_totaux)
print()

# Total de la commande
total_commande = sous_totaux.sum()
print("=== TOTAL DE LA COMMANDE ===")
print(".2f"print()

# Détail par article
print("=== DÉTAIL PAR ARTICLE ===")
articles = ['Pommes', 'Pain', 'Lait', 'Fromage', 'Bananes']
for article, prix, qte, sous_total in zip(articles, prix_unitaires, quantites, sous_totaux):
    print("8")
```

---

## ➗ **OPÉRATION #4 : DIVISION (/)**

### 📊 **Calcul des moyennes et pourcentages**

```python
import numpy as np

# Données de ventes
ventes_jour1 = np.array([120, 85, 95, 110, 75])
ventes_jour2 = np.array([135, 92, 88, 125, 82])

print("=== VENTES DE LA SEMAINE ===")
print("Jour 1 :", ventes_jour1)
print("Jour 2 :", ventes_jour2)
print()

# Moyenne par article
moyennes = (ventes_jour1 + ventes_jour2) / 2
print("=== MOYENNES PAR ARTICLE ===")
print("Moyennes :", moyennes)
print()

# Évolution en pourcentage
evolution = ((ventes_jour2 - ventes_jour1) / ventes_jour1) * 100
print("=== ÉVOLUTION EN POURCENTAGE ===")
for i, pct in enumerate(evolution):
    tendance = "📈" if pct > 0 else "📉" if pct < 0 else "➡️"
    print(".1f")
print()

# Articles qui ont progressé
progression = evolution > 0
articles_en_progres = np.where(progression)[0]
print("=== ARTICLES EN PROGRÈS ===")
print("Indices :", articles_en_progres)
print("Évolution :", evolution[progression])
```

---

## 🔄 **OPÉRATIONS AVANCÉES**

### 🎯 **Opérations avec scalaires**

```python
import numpy as np

# Tableau de base
prix = np.array([10.0, 15.5, 8.9, 12.3, 6.7])

print("=== OPÉRATIONS AVEC SCALAIRES ===")
print("Prix de base :", prix)
print()

# Multiplication par scalaire (remise de 10%)
remise_10pct = prix * 0.9
print("Après remise 10% :", remise_10pct)

# Addition d'un frais fixe
avec_frais_port = prix + 2.5
print("Avec frais port   :", avec_frais_port)

# Division par scalaire (prix au kg)
prix_au_kg = prix / 0.5  # Si chaque article pèse 500g
print("Prix au kg       :", prix_au_kg)

# Puissance (calcul des carrés)
carres = prix ** 2
print("Prix au carré    :", carres)
```

### 🧮 **Fonctions mathématiques intégrées**

```python
import numpy as np

# Données de test
angles = np.array([0, 30, 45, 60, 90]) * np.pi / 180  # Conversion en radians

print("=== FONCTIONS MATHÉMATIQUES ===")
print("Angles (radians) :", angles)
print()

print("Sinus    :", np.sin(angles))
print("Cosinus  :", np.cos(angles))
print("Tangente :", np.tan(angles))
print("Exponentielle :", np.exp(angles[:3]))  # Premiers 3 seulement
print("Logarithme    :", np.log(angles[1:]))  # À partir du 2ème (éviter log(0))
print("Racine carrée :", np.sqrt(np.abs(angles)))  # Valeur absolue pour éviter erreurs
```

---

## ⚡ **PERFORMANCE : NumPy vs Python pur**

### 🏁 **Course de vitesse : 1 million d'opérations**

```python
import numpy as np
import time

# Préparation des données
TAILLE = 1000000
liste_a = list(range(TAILLE))
liste_b = list(range(0, TAILLE*2, 2))

array_a = np.arange(TAILLE)
array_b = np.arange(0, TAILLE*2, 2)

print("=== COURSE DE PERFORMANCE ===")
print(f"Données : {TAILLE:,} éléments")
print()

# Test ADDITION
print("=== TEST ADDITION ===")

# Version Python
start = time.time()
resultat_python = []
for i in range(TAILLE):
    resultat_python.append(liste_a[i] + liste_b[i])
temps_python = time.time() - start

# Version NumPy
start = time.time()
resultat_numpy = array_a + array_b
temps_numpy = time.time() - start

print(".4f"print(".4f"print(".1f"print("Vérification :", np.array_equal(resultat_python, resultat_numpy))
print()

# Test MULTIPLICATION
print("=== TEST MULTIPLICATION ===")

start = time.time()
resultat_python_mult = [x * 2 for x in liste_a]
temps_python_mult = time.time() - start

start = time.time()
resultat_numpy_mult = array_a * 2
temps_numpy_mult = time.time() - start

print(".4f"print(".4f"print(".1f"print("Vérification :", np.array_equal(resultat_python_mult, resultat_numpy_mult))
```

---

## 🎨 **VISUALISATION DES OPÉRATIONS**

### 📊 **Tableau comparatif des opérations**

| **Opération** | **Symbole** | **Exemple NumPy** | **Équivalent Python** | **Description** |
|---------------|-------------|-------------------|----------------------|-----------------|
| Addition | `+` | `a + b` | `[x + y for x, y in zip(a, b)]` | Élément par élément |
| Soustraction | `-` | `a - b` | `[x - y for x, y in zip(a, b)]` | Élément par élément |
| Multiplication | `*` | `a * b` | `[x * y for x, y in zip(a, b)]` | Élément par élément |
| Division | `/` | `a / b` | `[x / y for x, y in zip(a, b)]` | Élément par élément |
| Puissance | `**` | `a ** 2` | `[x ** 2 for x in a]` | Élément par élément |
| Modulo | `%` | `a % b` | `[x % y for x, y in zip(a, b)]` | Reste de division |

### 🧠 **Diagramme des opérations vectorielles**

```
OPÉRATIONS NUMPY
├── Arithmétiques
│   ├── Élément par élément
│   │   ├── a + b  → [a₁+b₁, a₂+b₂, ...]
│   │   ├── a - b  → [a₁-b₁, a₂-b₂, ...]
│   │   ├── a * b  → [a₁×b₁, a₂×b₂, ...]
│   │   └── a / b  → [a₁÷b₁, a₂÷b₂, ...]
│   └── Avec scalaires
│       ├── a + 5  → [a₁+5, a₂+5, ...]
│       ├── a * 2  → [a₁×2, a₂×2, ...]
│       └── a ** 2 → [a₁², a₂², ...]
└── Mathématiques
    ├── np.sin(a)   → [sin(a₁), sin(a₂), ...]
    ├── np.exp(a)   → [e^a₁, e^a₂, ...]
    └── np.sqrt(a)  → [√a₁, √a₂, ...]
```

---

## ⚠️ **PIÈGES COURANTS À ÉVITER**

### 🚨 **Erreur #1 : Dimensions incompatibles**

```python
import numpy as np

a = np.array([1, 2, 3])      # Shape: (3,)
b = np.array([[1, 2, 3]])    # Shape: (1, 3)

print("Tableaux de formes différentes :")
print("a.shape :", a.shape)
print("b.shape :", b.shape)

try:
    resultat = a + b  # Broadcasting automatique
    print("Résultat broadcasting :", resultat)
    print("Nouvelle forme :", resultat.shape)
except ValueError as e:
    print("Erreur :", e)
```

### 🚨 **Erreur #2 : Division par zéro**

```python
import numpy as np

# Division par zéro
numerateur = np.array([10, 20, 30])
denominateur = np.array([2, 0, 5])  # Zéro à la position 1

print("Division avec zéro :")
print("Numérateur   :", numerateur)
print("Dénominateur :", denominateur)

resultat = numerateur / denominateur
print("Résultat     :", resultat)
print("Avertissement: inf = division par zéro")

# Solution : Vérifier avant
masque_non_zero = denominateur != 0
resultat_safe = np.zeros_like(numerateur, dtype=float)
resultat_safe[masque_non_zero] = numerateur[masque_non_zero] / denominateur[masque_non_zero]
print("Résultat safe:", resultat_safe)
```

### 🚨 **Erreur #3 : Types incompatibles**

```python
import numpy as np

# Types mélangés
entiers = np.array([1, 2, 3])
flottants = np.array([1.5, 2.5, 3.5])

print("Types différents :")
print("Entiers  :", entiers, entiers.dtype)
print("Flottants:", flottants, flottants.dtype)

resultat = entiers + flottants
print("Addition :", resultat, resultat.dtype)
print("Note : NumPy convertit automatiquement vers le type le plus général")
```

---

## 🎯 **EXERCICES PRATIQUES**

### 💡 **Exercice 1 : Calcul de facture**

```python
import numpy as np

# Prix des articles
prix = np.array([12.5, 8.9, 15.3, 6.7, 9.2])

# Quantités commandées
quantites = np.array([2, 3, 1, 4, 2])

# Calcul du total
total = prix * quantites

print("=== FACTURE DE COURSES ===")
articles = ['Pain', 'Lait', 'Fromage', 'Pommes', 'Bananes']
for article, p, q, t in zip(articles, prix, quantites, total):
    print("8")

print(".2f"print(".2f")
```

### 💡 **Exercice 2 : Statistiques de ventes**

```python
import numpy as np

# Ventes de 5 produits sur 7 jours
ventes = np.array([
    [120, 135, 128, 142, 138, 145, 152],  # Produit A
    [85, 92, 88, 95, 89, 98, 102],        # Produit B
    [95, 88, 92, 105, 99, 108, 115],      # Produit C
    [110, 125, 118, 132, 128, 135, 142],  # Produit D
    [75, 82, 78, 85, 81, 88, 92]          # Produit E
])

print("=== ANALYSE DES VENTES ===")

# Total par produit
total_par_produit = ventes.sum(axis=1)
print("Total par produit :", total_par_produit)

# Moyenne par jour
moyenne_par_jour = ventes.mean(axis=0)
print("Moyenne par jour  :", moyenne_par_jour)

# Produit le plus vendu
produit_top = np.argmax(total_par_produit)
produits = ['A', 'B', 'C', 'D', 'E']
print(f"Produit le plus vendu : {produits[produit_top]} ({total_par_produit[produit_top]} unités)")

# Jours de forte vente (> 130 unités total)
ventes_totales_jour = ventes.sum(axis=0)
jours_forts = ventes_totales_jour > 130
print("Jours de forte vente :", np.where(jours_forts)[0] + 1)  # +1 pour numéroter de 1
```

---

## 🚀 **RÉSUMÉ DES OPÉRATIONS ARITHMÉTIQUES**

### ✅ **Points clés à retenir :**

1. **Élément par élément** : Toutes les opérations (+, -, *, /) se font automatiquement
2. **Broadcasting** : Opérations entre tableaux de formes différentes
3. **Performance** : 50-100x plus rapide que les boucles Python
4. **Syntaxe simple** : `a + b` au lieu de boucles complexes
5. **Fonctions mathématiques** : `np.sin()`, `np.exp()`, etc.

### 🎯 **Prochaines étapes :**
- **Chapitre 4.2** : Différences entre opérations élément par élément et matricielles
- **Chapitre 4.3** : Broadcasting automatique
- **Chapitre 5.1** : Fonctions mathématiques avancées

---

**Navigation :** ← [3.3 Indexation avancée](sous_chapitre_3_3_indexation_avancee.md) | [4.2 Opérations matricielles](sous_chapitre_4_2_differences_operations.md) →

**Opérations arithmétiques maîtrisées !** ➕➖✖️➗