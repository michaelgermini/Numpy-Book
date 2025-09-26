# 5.1 Fonctions mathématiques de base

## 🔢 **Introduction : La boîte à outils mathématiques**

### 🧮 **Pourquoi les fonctions mathématiques ?**

Imaginez que vous êtes un **scientifique** analysant des données expérimentales. Vous devez calculer des sinus, cosinus, exponentielles, logarithmes... NumPy vous offre **toutes les fonctions mathématiques classiques** de façon optimisée.

**Les fonctions mathématiques NumPy s'appliquent automatiquement à tous les éléments d'un tableau** sans écrire de boucles !

```python
# 🧮 ANALOGIE VISUELLE
print("=== ANALOGIE DU SCIENTIFIQUE ===")
print("Données brutes   : [0, 1, 2, 3, 4]")
print("Après sin()      : [sin(0), sin(1), sin(2), sin(3), sin(4)]")
print("Après exp()      : [e⁰, e¹, e², e³, e⁴]")
print()
print("UNE SEULE LIGNE au lieu de 5 calculs séparés !")
```

---

## 📐 **FONCTIONS TRIGONOMÉTRIQUES**

### 🎯 **Sinus, Cosinus, Tangente**

```python
import numpy as np

# Angles en degrés, convertis en radians
angles_degres = np.array([0, 30, 45, 60, 90])
angles_radians = np.radians(angles_degres)

print("=== FONCTIONS TRIGONOMÉTRIQUES ===")
print("Angles (degrés) :", angles_degres)
print("Angles (radians):", angles_radians)
print()

print("Sinus   :", np.sin(angles_radians))
print("Cosinus :", np.cos(angles_radians))
print("Tangente:", np.tan(angles_radians))
print()

# Vérification identité trigonométrique : sin²(x) + cos²(x) = 1
sin_carre = np.sin(angles_radians) ** 2
cos_carre = np.cos(angles_radians) ** 2
identite = sin_carre + cos_carre

print("=== VÉRIFICATION IDENTITÉ ===")
print("sin²(x) + cos²(x) :", identite)
print("Identité vérifiée :", np.allclose(identite, 1.0))
```

---

## 🔄 **FONCTIONS INVERSES**

### 🔍 **Arc sinus, Arc cosinus, Arc tangente**

```python
import numpy as np

# Valeurs entre -1 et 1 pour arcsin et arccos
valeurs_sin = np.array([-1, -0.5, 0, 0.5, 1])
valeurs_cos = np.array([1, 0.5, 0, -0.5, -1])

print("=== FONCTIONS INVERSES ===")
print("Valeurs pour arcsin :", valeurs_sin)
print("Valeurs pour arccos :", valeurs_cos)
print()

# Fonctions inverses (résultats en radians)
arcsin_result = np.arcsin(valeurs_sin)
arccos_result = np.arccos(valeurs_cos)
arctan_result = np.arctan(valeurs_sin)

print("arcsin() :", np.degrees(arcsin_result), "degrés")
print("arccos() :", np.degrees(arccos_result), "degrés")
print("arctan() :", np.degrees(arctan_result), "degrés")
print()

# Vérification : sin(arcsin(x)) = x
verification_sin = np.sin(arcsin_result)
print("Vérification sin(arcsin(x)) :", verification_sin)
print("Égal à l'original :", np.allclose(verification_sin, valeurs_sin))
```

---

## 🔵 **FONCTIONS EXPONENTIELLES ET LOGARITHMIQUES**

### ⚡ **Exponentielle et logarithme naturel**

```python
import numpy as np

# Valeurs de test
valeurs = np.array([0.1, 0.5, 1.0, 2.0, 5.0, 10.0])

print("=== FONCTIONS EXPONENTIELLES ===")
print("Valeurs originales :", valeurs)
print()

print("Exponentielle e^x  :", np.exp(valeurs))
print("Exponentielle 2^x  :", np.power(2, valeurs))
print("Exponentielle 10^x :", np.power(10, valeurs))
print()

# Logarithmes
print("=== LOGARITHMES ===")
exp_vals = np.exp(valeurs)
print("log(e^x) (naturel)  :", np.log(exp_vals))
print("log10(10^x) (base 10):", np.log10(np.power(10, valeurs)))
print("log2(2^x) (base 2)  :", np.log2(np.power(2, valeurs)))
print()

# Vérification : log(exp(x)) = x
verification_log = np.log(np.exp(valeurs))
print("Vérification log(exp(x)) :", verification_log)
print("Égal à l'original :", np.allclose(verification_log, valeurs))
```

---

## 📏 **FONCTIONS DE PUISSANCE ET RACINES**

### 🧮 **Puissance, racine carrée, racine cubique**

```python
import numpy as np

# Nombres positifs et négatifs
nombres = np.array([1, 4, 8, 16, 27, 64, 125])

print("=== PUISSANCES ET RACINES ===")
print("Nombres :", nombres)
print()

# Puissances
print("Carré (x²)     :", np.power(nombres, 2))
print("Cube (x³)      :", np.power(nombres, 3))
print("Quatrième (x⁴) :", np.power(nombres, 4))
print()

# Racines
print("Racine carrée  :", np.sqrt(nombres))
print("Racine cubique :", np.power(nombres, 1/3))
print("Racine quatrième:", np.power(nombres, 1/4))
print()

# Vérification : (√x)² = x
racine_carre = np.sqrt(nombres)
verification_racine = racine_carre ** 2
print("Vérification (√x)² :", verification_racine)
print("Égal à l'original :", np.allclose(verification_racine, nombres))
```

---

## 🔄 **FONCTIONS D'ARRONDISSEMENT**

### 🎯 **Arrondi, plancher, plafond**

```python
import numpy as np

# Nombres décimaux
valeurs_decimales = np.array([1.234, 2.567, 3.891, 4.123, -2.567])

print("=== ARRONDISSEMENT ===")
print("Valeurs originales :", valeurs_decimales)
print()

print("Arrondi standard   :", np.round(valeurs_decimales))
print("Arrondi à 2 décimales :", np.round(valeurs_decimales, 2))
print("Arrondi à 1 décimale  :", np.round(valeurs_decimales, 1))
print()

print("=== PLANCHER ET PLAFOND ===")
print("Plancher (floor)   :", np.floor(valeurs_decimales))
print("Plafond (ceil)     :", np.ceil(valeurs_decimales))
print()

# Troncature (suppression des décimales)
print("Troncature         :", np.trunc(valeurs_decimales))
print()

# Valeur absolue
print("=== VALEUR ABSOLUE ===")
print("Valeur absolue     :", np.abs(valeurs_decimales))
```

---

## 📊 **APPLICATIONS PRATIQUES**

### 🌊 **Exemple 1 : Simulation physique (ondes)**

```python
import numpy as np
import matplotlib.pyplot as plt

# Simulation d'une onde sinusoïdale
t = np.linspace(0, 4*np.pi, 100)  # Temps
frequence = 1.0  # Hz
amplitude = 2.0

# Équation de l'onde : y = A × sin(2πft)
onde = amplitude * np.sin(2 * np.pi * frequence * t)

print("=== SIMULATION D'ONDE ===")
print("Temps (premiers 10) :", t[:10])
print("Onde (premiers 10)  :", onde[:10])
print()

# Analyse de l'onde
print("=== ANALYSE DE L'ONDE ===")
print("Amplitude max :", np.max(np.abs(onde)))
print("Fréquence calculée :", 1 / (t[1] - t[0]) * (np.argmax(onde[1:] < 0) - np.argmax(onde > 0)) / (2*np.pi))
print("Énergie (moyenne des carrés) :", np.mean(onde ** 2))
```

---

## 📈 **EXEMPLE 2 : CROISSANCE EXPONENTIELLE**

```python
import numpy as np

# Simulation de croissance bactérienne
temps_heures = np.arange(0, 24, 2)  # Toutes les 2 heures
constante_croissance = 0.5  # Par heure

# Équation : N(t) = N₀ × e^(kt)
population_initiale = 1000
population = population_initiale * np.exp(constante_croissance * temps_heures)

print("=== CROISSANCE BACTÉRIENNE ===")
print("Temps (heures) :", temps_heures)
print("Population     :", population.astype(int))
print()

# Calcul du taux de croissance
croissance_relative = np.diff(population) / population[:-1]
print("=== ANALYSE DE CROISSANCE ===")
print("Taux de croissance relatif :", croissance_relative)
print("Taux de croissance moyen :", croissance_relative.mean())
print("Doublement de population :", population[-1] / population[0], "fois")
print()

# Prédiction
temps_prediction = 26  # 26 heures
population_predite = population_initiale * np.exp(constante_croissance * temps_prediction)
print(".0f"print(".1f")
```

---

## 🎯 **FONCTIONS SPÉCIALES**

### 🔬 **Fonctions hyperboliques**

```python
import numpy as np

valeurs = np.array([0, 0.5, 1.0, 1.5, 2.0])

print("=== FONCTIONS HYPERBOLIQUES ===")
print("Valeurs :", valeurs)
print()

print("Sinus hyperbolique (sinh) :", np.sinh(valeurs))
print("Cosinus hyperbolique (cosh):", np.cosh(valeurs))
print("Tangente hyperbolique (tanh):", np.tanh(valeurs))
print()

# Identité : cosh²(x) - sinh²(x) = 1
cosh_carre = np.cosh(valeurs) ** 2
sinh_carre = np.sinh(valeurs) ** 2
identite = cosh_carre - sinh_carre

print("=== VÉRIFICATION IDENTITÉ HYPERBOLIQUE ===")
print("cosh²(x) - sinh²(x) :", identite)
print("Égal à 1 :", np.allclose(identite, 1.0))
```

---

## ⚡ **PERFORMANCE COMPARÉE**

### 🏁 **NumPy vs Python pur**

```python
import numpy as np
import time
import math

# Données de test
TAILLE = 1000000
donnees = np.random.rand(TAILLE)

print("=== COMPARAISON DE PERFORMANCE ===")
print(f"Taille des données : {TAILLE:,} éléments")
print()

# NumPy (vectorisé)
start = time.time()
resultat_numpy = np.sin(donnees) + np.cos(donnees) + np.exp(donnees)
temps_numpy = time.time() - start

# Python pur (boucle)
start = time.time()
resultat_python = []
for x in donnees:
    resultat_python.append(math.sin(x) + math.cos(x) + math.exp(x))
temps_python = time.time() - start

print("=== RÉSULTATS ===")
print(".4f"print(".4f"print(".1f"print("Résultats identiques :", np.allclose(resultat_numpy, np.array(resultat_python)))
```

---

## 🎨 **VISUALISATION DES FONCTIONS**

### 📊 **Comparaison visuelle des fonctions**

```python
import numpy as np

# Domaine de définition
x = np.linspace(-2, 2, 100)

print("=== COMPARAISON DES FONCTIONS MATHÉMATIQUES ===")
print(f"Domaine : {x[0]:.1f} à {x[-1]:.1f} ({len(x)} points)")
print()

# Fonctions trigonométriques
print("TRIGONOMÉTRIQUES :")
print("sin(x)  :", np.sin(x)[:10], "...")
print("cos(x)  :", np.cos(x)[:10], "...")
print("tan(x)  :", np.tan(x)[:10], "...")
print()

# Fonctions exponentielles
print("EXPONENTIELLES :")
print("e^x     :", np.exp(x)[:10], "...")
print("2^x     :", np.power(2, x)[:10], "...")
print("log(x)  :", np.log(x[x > 0])[:10], "...")  # Uniquement x > 0
print()

# Fonctions puissance
print("PUISSANCES :")
print("x²      :", np.power(x, 2)[:10], "...")
print("√x      :", np.sqrt(np.abs(x))[:10], "...")  # Valeur absolue
print("|x|     :", np.abs(x)[:10], "...")
```

---

## ⚠️ **PIÈGES COURANTS**

### 🚨 **Erreur #1 : Domaine de définition**

```python
import numpy as np

# Valeurs problématiques
valeurs = np.array([-2, -1, 0, 1, 2])

print("=== PIÈGE : DOMAINE DE DÉFINITION ===")
print("Valeurs testées :", valeurs)
print()

print("=== LOGARITHME ===")
try:
    result_log = np.log(valeurs)
    print("log(x) :", result_log)
except Exception as e:
    print("Erreur avec log :", e)

# Solution : vérifier avant
masque_positif = valeurs > 0
result_log_safe = np.zeros_like(valeurs, dtype=float)
result_log_safe[masque_positif] = np.log(valeurs[masque_positif])
print("log(x) safe :", result_log_safe)
print()

print("=== RACINE CARRÉE ===")
result_sqrt = np.sqrt(valeurs)
print("sqrt(x) :", result_sqrt)
print("Note : NumPy gère automatiquement les négatifs avec NaN")
```

---

## 🎯 **GUIDE DES FONCTIONS PRINCIPALES**

### 📋 **Tableau des fonctions essentielles**

| **Catégorie** | **Fonction** | **Description** | **Domaine** |
|---------------|-------------|-----------------|-------------|
| **Trigonométriques** | `np.sin(x)` | Sinus | Tous réels |
| | `np.cos(x)` | Cosinus | Tous réels |
| | `np.tan(x)` | Tangente | x ≠ π/2 + kπ |
| | `np.arcsin(x)` | Arc sinus | [-1, 1] |
| | `np.arccos(x)` | Arc cosinus | [-1, 1] |
| | `np.arctan(x)` | Arc tangente | Tous réels |
| **Exponentielles** | `np.exp(x)` | e^x | Tous réels |
| | `np.log(x)` | ln(x) | x > 0 |
| | `np.log10(x)` | log₁₀(x) | x > 0 |
| | `np.log2(x)` | log₂(x) | x > 0 |
| **Puissances** | `np.power(x, n)` | x^n | Selon n |
| | `np.sqrt(x)` | √x | x ≥ 0 |
| | `np.abs(x)` | \|x\| | Tous réels |
| **Arrondis** | `np.round(x)` | Arrondi | Tous réels |
| | `np.floor(x)` | Plancher | Tous réels |
| | `np.ceil(x)` | Plafond | Tous réels |

---

## 🚀 **RÉSUMÉ DES FONCTIONS MATHÉMATIQUES**

### ✅ **Points clés :**

1. **Vectorisation automatique** : Applique la fonction à tous les éléments
2. **Performance optimale** : Calculs C optimisés sous le capot
3. **Robustesse** : Gestion automatique des cas particuliers (NaN, inf)
4. **Complétude** : Toutes les fonctions mathématiques classiques
5. **Intégration** : Compatible avec tous les types NumPy

### 🎯 **Prochaines étapes :**
- **Chapitre 5.2** : Fonctions d'arrondis et valeurs absolues
- **Chapitre 6.1** : Mesures de tendance centrale
- **Chapitre 6.2** : Mesures de dispersion

---

**Navigation :** ← [4.3 Broadcasting](sous_chapitre_4_3_broadcasting.md) | [5.2 Arrondis et valeurs absolues](sous_chapitre_5_2_arrondis_valeurs_absolues.md) →

**Fonctions mathématiques maîtrisées !** 🔢🧮⚡