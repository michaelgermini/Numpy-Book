# 5.2 Arrondis et Valeurs Absolues : Contrôle de la Précision

## Introduction

**Les fonctions d'arrondi et de valeur absolue** sont essentielles pour contrôler la précision des calculs numériques en NumPy. Elles permettent de gérer les erreurs d'arrondi, de normaliser les données et de préparer les valeurs pour l'affichage ou les comparaisons.

## 🎯 Qu'est-ce que l'Arrondi Numérique ?

**L'arrondi consiste à remplacer un nombre par sa valeur approchée la plus proche selon certaines règles.** NumPy offre plusieurs fonctions d'arrondi adaptées à différents contextes mathématiques et pratiques.

### 📝 Types d'Arrondi :
- **Arrondi standard** : au nombre entier le plus proche
- **Arrondi inférieur** (floor) : vers -∞
- **Arrondi supérieur** (ceil) : vers +∞
- **Troncature** : suppression des décimales
- **Arrondi avec précision** : contrôle du nombre de décimales

### 💡 Exemples Fondamentaux :

```python
import numpy as np

# Valeurs de test avec différents signes et décimales
values = np.array([1.234, 2.567, -3.891, 4.999, -5.001])
print("=== TYPES D'ARRONDIS ===")
print("Valeurs originales :", values)

# Arrondi standard (au plus proche)
rounded = np.round(values)
print("Arrondi standard :", rounded)

# Arrondi à l'entier inférieur
floored = np.floor(values)
print("Floor (inférieur) :", floored)

# Arrondi à l'entier supérieur
ceiled = np.ceil(values)
print("Ceil (supérieur) :", ceiled)

# Troncature (suppression décimales)
truncated = np.trunc(values)
print("Troncature :", truncated)

# Comparaison détaillée
print("\nComparaison détaillée :")
for val in values:
    print("6")
```

## 🔧 Fonctions d'Arrondi Avancées

### **Arrondi avec Précision Contrôlée**

```python
print("=== ARRONDIS AVEC PRÉCISION ===")

decimal_values = np.array([1.23456, 2.789123, -3.14159, 4.99999])
print("Valeurs décimales :", decimal_values)

# Arrondi à différentes précisions
print("Arrondi à 0 décimale :", np.round(decimal_values, 0))
print("Arrondi à 1 décimale :", np.round(decimal_values, 1))
print("Arrondi à 2 décimales :", np.round(decimal_values, 2))
print("Arrondi à 3 décimales :", np.round(decimal_values, 3))

# Effet des décimales sur les calculs
precise_calc = np.pi * 2
print(f"\nπ × 2 = {precise_calc}")
for decimals in [0, 1, 2, 5, 10]:
    rounded = np.round(precise_calc, decimals)
    print(f"Arrondi à {decimals} décimales : {rounded}")
```

### **Arrondi Bancaire (Banker's Rounding)**

```python
print("=== ARRONDIS BANCAIRE ===")

# Exemples de rounding bancaire
test_cases = np.array([1.5, 2.5, 3.5, 4.5, 1.5000000001, 2.4999999999])

print("Cas de test :", test_cases)
print("Arrondi standard :", np.round(test_cases))

print("\nRègle bancaire :")
print("- .5 → pair le plus proche")
print("- 1.5 → 2 (pair)")
print("- 2.5 → 2 (pair)")
print("- 3.5 → 4 (pair)")

# Cas spéciaux
special_cases = np.array([0.5, 1.5, 2.5, 3.5, 0.5000000001, 1.4999999999])
print("\nCas spéciaux :")
for val in special_cases:
    rounded = np.round(val)
    print(".1f")
```

## 🔢 Valeurs Absolues et Fonctions Connexes

### **Valeur Absolue de Base**

```python
print("=== VALEURS ABSOLUES ===")

signed_values = np.array([-5, -3.14, 0, 2.71, 10, -0.001])
print("Valeurs signées :", signed_values)

# Valeur absolue
abs_values = np.abs(signed_values)
print("Valeur absolue :", abs_values)

# Variante plus rapide pour float
abs_fabs = np.fabs(signed_values.astype(float))
print("fabs (float) :", abs_fabs)

# Comparaison performance
import time

large_array = np.random.randn(1000000)

start = time.time()
for _ in range(10):
    result1 = np.abs(large_array)
time_abs = time.time() - start

start = time.time()
for _ in range(10):
    result2 = np.fabs(large_array)
time_fabs = time.time() - start

print(".6f")
print(".6f")
print(".2f")
```

### **Signe des Nombres**

```python
print("=== SIGNE DES NOMBRES ===")

test_values = np.array([-10, -0.5, 0, 0.001, 5, 100])
print("Valeurs de test :", test_values)

# Fonction signe
signs = np.sign(test_values)
print("Signes :", signs)

# Interprétation
print("\nInterprétation des signes :")
for val, sign_val in zip(test_values, signs):
    if sign_val == -1:
        desc = "négatif"
    elif sign_val == 0:
        desc = "zéro"
    elif sign_val == 1:
        desc = "positif"
    print("6")

# Propriétés mathématiques
print("\nPropriétés :")
print("sign(x) * |x| = x :", np.allclose(signs * np.abs(test_values), test_values))
print("sign(-x) = -sign(x) :", np.allclose(np.sign(-test_values), -signs))
```

### **Partie Fractionnaire**

```python
print("=== PARTIE FRACTIONNAIRE ===")

real_values = np.array([3.14159, -2.71828, 1.41421, -0.57721, 2.30258])
print("Valeurs réelles :", real_values)

# Séparation partie entière/partie fractionnaire
fractional_parts = np.modf(real_values)[0]  # Retourne (fractional, integer)
integer_parts = np.modf(real_values)[1]

print("Parties fractionnaires :", fractional_parts)
print("Parties entières :", integer_parts)

# Vérification
reconstructed = integer_parts + fractional_parts
print("Reconstruction :", reconstructed)
print("Identique à l'original :", np.allclose(reconstructed, real_values))

# Propriétés
print("\nPropriétés :")
print("Partie fractionnaire ∈ [-1, 1[ :", np.all((fractional_parts >= -1) & (fractional_parts < 1)))
print("Partie entière = trunc(valeur) :", np.allclose(integer_parts, np.trunc(real_values)))
```

## 🎯 Applications Pratiques

### **1️⃣ Contrôle de Précision dans les Calculs Financiers**

```python
print("=== APPLICATION : CALCULS FINANCIERS ===")

# Prix avec précision excessive
raw_prices = np.array([19.995, 29.985, 9.995, 49.995])
quantities = np.array([2, 1, 3, 1])

print("Prix bruts :", raw_prices)
print("Quantités :", quantities)

# Calcul du total sans arrondi
raw_total = np.sum(raw_prices * quantities)
print(f"Total brut : {raw_total}")

# Arrondi des prix à 2 décimales (monnaie)
rounded_prices = np.round(raw_prices, 2)
print("Prix arrondis :", rounded_prices)

# Calcul avec arrondi
rounded_total = np.sum(rounded_prices * quantities)
print(f"Total arrondi : {rounded_total}")

# Différence due à l'arrondi
rounding_difference = abs(raw_total - rounded_total)
print(".10f")

# Impact sur les taxes
tax_rate = 0.20  # 20%
tax_raw = raw_total * tax_rate
tax_rounded = rounded_total * tax_rate

print("
Taxes :")
print(".2f")
print(".2f")
print(".10f")
```

### **2️⃣ Normalisation de Données**

```python
print("=== APPLICATION : NORMALISATION ===")

# Données brutes avec différentes échelles
raw_data = np.array([
    [1000, 25.5, 0.001],   # Prix, âge, précision
    [2000, 30.2, 0.002],
    [500,  45.1, 0.0005],
    [1500, 28.8, 0.0015]
])

print("Données brutes :")
print(raw_data)

# Normalisation min-max
data_min = np.min(raw_data, axis=0)
data_max = np.max(raw_data, axis=0)
normalized_minmax = (raw_data - data_min) / (data_max - data_min)

print("\nNormalisation Min-Max :")
print(normalized_minmax)

# Normalisation Z-score
data_mean = np.mean(raw_data, axis=0)
data_std = np.std(raw_data, axis=0)
normalized_zscore = (raw_data - data_mean) / data_std

print("\nNormalisation Z-score :")
print(normalized_zscore)

# Propriétés après normalisation
print("\nPropriétés :")
print("Min-Max - Range [0,1] :",
      np.allclose(np.min(normalized_minmax, axis=0), 0) and
      np.allclose(np.max(normalized_minmax, axis=0), 1))

print("Z-score - Moyenne ≈ 0 :",
      np.allclose(np.mean(normalized_zscore, axis=0), 0, atol=1e-10))

print("Z-score - Écart-type = 1 :",
      np.allclose(np.std(normalized_zscore, axis=0), 1))
```

### **3️⃣ Traitement d'Images : Quantification**

```python
print("=== APPLICATION : TRAITEMENT D'IMAGES ===")

# Simulation d'une image en niveaux de gris
image = np.random.rand(10, 10) * 255  # 0-255
print("Image simulée (10x10) :")
print("Coin supérieur gauche :")
print(image[:3, :3])

# Quantification (réduction du nombre de niveaux de gris)
def quantize_image(img, levels):
    """Quantifie une image à n niveaux de gris"""

    # Normalisation 0-1
    img_norm = img / 255.0

    # Quantification
    quantized = np.round(img_norm * (levels - 1)) / (levels - 1)

    # Reconstruction
    quantized_img = quantized * 255.0

    return quantized_img

# Différents niveaux de quantification
levels_list = [256, 128, 64, 32, 16, 8, 4, 2]

print("\nQuantification d'image :")
print("Niveaux originaux :", len(np.unique(image)))

for levels in levels_list:
    quantized = quantize_image(image, levels)
    unique_values = len(np.unique(quantized))
    mse = np.mean((image - quantized)**2)

    print("6")

# Effet de l'arrondi sur la qualité
print("\nImpact de la quantification :")
high_quality = quantize_image(image, 64)
low_quality = quantize_image(image, 4)

print(".2f")
print(".2f")
print(".1f")
```

### **4️⃣ Analyse Statistique avec Contrôle de Précision**

```python
print("=== APPLICATION : ANALYSE STATISTIQUE ===")

# Données avec précision variable
measurements = np.array([
    10.123456789, 10.123456780, 10.123456795, 10.123456782,
    10.123456791, 10.123456788, 10.123456783, 10.123456796
])

print("Mesures brutes :", measurements)
print("Précision apparente :", len(str(measurements[0]).split('.')[-1]), "décimales")

# Analyse statistique avec contrôle de précision
def statistical_analysis(data, precision=2):
    """Analyse statistique avec précision contrôlée"""

    results = {}

    # Statistiques de base
    results['mean'] = np.round(np.mean(data), precision)
    results['std'] = np.round(np.std(data), precision)
    results['min'] = np.round(np.min(data), precision)
    results['max'] = np.round(np.max(data), precision)
    results['median'] = np.round(np.median(data), precision)

    # Écart interquartile
    q1, q3 = np.percentile(data, [25, 75])
    results['iqr'] = np.round(q3 - q1, precision)

    # Coefficient de variation
    cv = np.std(data) / np.mean(data) if np.mean(data) != 0 else 0
    results['cv'] = np.round(cv, precision)

    return results

print("\nAnalyse statistique :")
for precision in [1, 2, 3, 6]:
    stats = statistical_analysis(measurements, precision)
    print(f"\nPrécision {precision} décimales :")
    for key, value in stats.items():
        print("8")
```

## ⚠️ Pièges de Précision et Gestion d'Erreurs

### **Erreurs d'Arrondi Accumulées**

```python
print("=== ERREURS D'ARRONDIS ACCUMULÉES ===")

# Somme de petits nombres
small_numbers = np.full(1000000, 0.1)
print("Nombre d'éléments :", len(small_numbers))
print("Valeur individuelle :", small_numbers[0])

# Somme sans arrondi
exact_sum = np.sum(small_numbers)
print("Somme exacte :", exact_sum)

# Somme avec arrondi à chaque étape (simulation)
rounded_sum = 0
for num in small_numbers:
    rounded_sum += np.round(num, 1)  # Arrondi à 1 décimale

print("Somme avec arrondi :", rounded_sum)
print("Erreur d'arrondi :", abs(exact_sum - rounded_sum))
print("Erreur relative :", abs(exact_sum - rounded_sum) / exact_sum)

# Impact sur les calculs financiers
print("\nImpact financier :")
unit_price = 0.1
quantity = 1000000
exact_total = unit_price * quantity
rounded_total = np.round(unit_price, 1) * quantity

print(".6f")
print(".6f")
print(".2f")
```

### **Précision des Nombres Flottants**

```python
print("=== PRÉCISION DES FLOTTANTS ===")

# Problème classique : 0.1 + 0.2 ≠ 0.3
a = 0.1
b = 0.2
c = a + b

print("0.1 + 0.2 =", c)
print("0.3 =", 0.3)
print("Égalité exacte :", c == 0.3)
print("Égalité approximative :", np.isclose(c, 0.3))
print("Différence :", abs(c - 0.3))

# Test avec arrondi
print("\nAvec arrondi :")
rounded_a = np.round(a, 1)
rounded_b = np.round(b, 1)
rounded_sum = rounded_a + rounded_b

print("round(0.1, 1) =", rounded_a)
print("round(0.2, 1) =", rounded_b)
print("round(0.1, 1) + round(0.2, 1) =", rounded_sum)
print("round(0.3, 1) =", np.round(0.3, 1))
print("Égalité :", rounded_sum == np.round(0.3, 1))

# Représentation binaire
print("\nReprésentation binaire :")
print("0.1 en binaire :", format(float.as_integer_ratio(0.1)[0], 'b'))
print("0.2 en binaire :", format(float.as_integer_ratio(0.2)[0], 'b'))
print("0.3 en binaire :", format(float.as_integer_ratio(0.3)[0], 'b'))
```

### **Gestion des NaN et Inf**

```python
print("=== GESTION DES VALEURS SPÉCIALES ===")

# Données avec valeurs problématiques
problematic_data = np.array([1.0, 2.0, np.nan, 4.0, np.inf, -np.inf, 0.0])
print("Données problématiques :", problematic_data)

# Détection des valeurs spéciales
print("\nDétection :")
print("NaN :", np.isnan(problematic_data))
print("Inf :", np.isinf(problematic_data))
print("Fin :", np.isfinite(problematic_data))

# Nettoyage avec arrondi
def safe_round(data, decimals=2, nan_value=0, inf_value=999):
    """Arrondi sécurisé avec gestion des valeurs spéciales"""

    # Remplacement des valeurs spéciales
    cleaned = data.copy()

    # NaN → valeur par défaut
    cleaned = np.where(np.isnan(cleaned), nan_value, cleaned)

    # Inf → valeur limite
    cleaned = np.where(np.isposinf(cleaned), inf_value, cleaned)
    cleaned = np.where(np.isneginf(cleaned), -inf_value, cleaned)

    # Arrondi
    rounded = np.round(cleaned, decimals)

    return rounded

cleaned_data = safe_round(problematic_data)
print("\nDonnées nettoyées :", cleaned_data)

# Statistiques sûres
finite_data = problematic_data[np.isfinite(problematic_data)]
print("\nStatistiques (valeurs finies seulement) :")
print("Moyenne :", np.mean(finite_data))
print("Écart-type :", np.std(finite_data))
print("Min/Max :", np.min(finite_data), np.max(finite_data))
```

## 🚀 Optimisations et Bonnes Pratiques

### **Arrondi Conditionnel**

```python
print("=== ARRONDIS CONDITIONNELS ===")

# Données avec différentes échelles
mixed_scale_data = np.array([0.001, 1.234, 123.456, 123456.789])

print("Données multi-échelles :", mixed_scale_data)

def smart_round(data, max_decimals=2):
    """Arrondi intelligent selon l'échelle des données"""

    rounded_results = []

    for value in data:
        # Détermination du nombre de décimales selon la magnitude
        abs_value = abs(value)

        if abs_value >= 100:
            decimals = 0  # Pas de décimales pour les grands nombres
        elif abs_value >= 10:
            decimals = 1  # 1 décimale pour les nombres moyens
        elif abs_value >= 1:
            decimals = 2  # 2 décimales pour les nombres < 10
        elif abs_value >= 0.1:
            decimals = 3  # 3 décimales pour les petits nombres
        else:
            decimals = max_decimals  # Décimales max pour les très petits

        rounded = np.round(value, decimals)
        rounded_results.append(rounded)

    return np.array(rounded_results)

smart_rounded = smart_round(mixed_scale_data)
print("Arrondi intelligent :", smart_rounded)

# Comparaison avec arrondi uniforme
uniform_rounded = np.round(mixed_scale_data, 2)
print("Arrondi uniforme :", uniform_rounded)
```

### **Performance des Fonctions d'Arrondi**

```python
print("=== PERFORMANCE DES ARRONDIS ===")

import time

# Données de test
large_data = np.random.randn(1000000)

functions = [
    ('round', lambda x: np.round(x)),
    ('floor', lambda x: np.floor(x)),
    ('ceil', lambda x: np.ceil(x)),
    ('trunc', lambda x: np.trunc(x)),
    ('abs', lambda x: np.abs(x)),
    ('sign', lambda x: np.sign(x))
]

print("Benchmark (1 million d'éléments, 10 itérations) :")

for name, func in functions:
    start = time.time()
    for _ in range(10):
        result = func(large_data)
    elapsed = time.time() - start

    print("6")
```

## 🎮 Cas d'Usage Avancés

### **Quantification pour le Machine Learning**

```python
print("=== QUANTIFICATION POUR ML ===")

def quantize_weights(weights, bits=8):
    """Quantification des poids d'un réseau de neurones"""

    # Plage des poids
    w_min, w_max = np.min(weights), np.max(weights)

    # Nombre de niveaux
    levels = 2**bits

    # Normalisation 0-1
    weights_norm = (weights - w_min) / (w_max - w_min)

    # Quantification
    quantized_norm = np.round(weights_norm * (levels - 1)) / (levels - 1)

    # Reconstruction
    quantized_weights = quantized_norm * (w_max - w_min) + w_min

    # Métriques de qualité
    mse = np.mean((weights - quantized_weights)**2)
    compression_ratio = weights.nbytes / quantized_weights.nbytes

    return quantized_weights, mse, compression_ratio

# Poids simulés d'un réseau
weights = np.random.normal(0, 0.5, (1000, 1000))

print("Réseau de neurones :")
print(f"Poids originaux : {weights.shape}, taille : {weights.nbytes} bytes")

# Quantification à différents niveaux
for bits in [16, 8, 4, 2]:
    quantized, mse, ratio = quantize_weights(weights, bits)

    print("6")

# Impact sur la précision
print("\nImpact sur les calculs :")
original_output = np.sum(weights * weights)  # Exemple de calcul
quantized_output = np.sum(quantized * quantized)

print(".6f")
print(".6f")
print(".2f")
```

### **Calculs Financiers à Haute Précision**

```python
print("=== CALCULS FINANCIERS HAUTE PRÉCISION ===")

def precise_financial_calculation(principal, rate, periods, payments=None):
    """Calculs financiers avec haute précision"""

    # Calcul des intérêts composés
    compound_interest = principal * (1 + rate)**periods

    # Calcul du paiement mensuel (si applicable)
    if payments is not None:
        # Formule du paiement d'un prêt
        monthly_rate = rate / 12
        monthly_payment = principal * (monthly_rate * (1 + monthly_rate)**periods) / ((1 + monthly_rate)**periods - 1)

        # Arrondi financier standard (2 décimales)
        monthly_payment_rounded = np.round(monthly_payment, 2)

        # Calcul du coût total
        total_cost = monthly_payment_rounded * periods
        total_interest = total_cost - principal

        return {
            'monthly_payment': monthly_payment_rounded,
            'total_cost': np.round(total_cost, 2),
            'total_interest': np.round(total_interest, 2),
            'precise_monthly': monthly_payment
        }
    else:
        return {
            'final_amount': np.round(compound_interest, 2),
            'total_interest': np.round(compound_interest - principal, 2)
        }

# Exemple : prêt immobilier
loan_amount = 200000  # €
annual_rate = 0.035   # 3.5%
loan_periods = 240    # 20 ans en mois

result = precise_financial_calculation(loan_amount, annual_rate, loan_periods, payments=True)

print("Prêt immobilier :")
print(f"Capital : {loan_amount} €")
print(f"Taux annuel : {annual_rate*100}%")
print(f"Durée : {loan_periods} mois")

print("
Résultats :")
print(".2f")
print(".2f")
print(".2f")
print(".6f")

# Impact de l'arrondi sur les calculs
precise_total = result['precise_monthly'] * loan_periods
rounded_total = result['monthly_payment'] * loan_periods

print("
Impact de l'arrondi :")
print(".2f")
print(".2f")
print(".2f")
```

---

## 🎯 GUIDE DE CHOIX : Quelle Fonction Utiliser ?

### **Choisissez `np.round()` si :**
- Vous voulez l'arrondi standard (au plus proche)
- Vous contrôlez la précision des décimales
- Vous travaillez avec des données financières
- Vous voulez un comportement déterministe

### **Choisissez `np.floor()` si :**
- Vous voulez toujours arrondir vers le bas
- Vous calculez des indices ou des seuils
- Vous travaillez avec des divisions entières
- Vous voulez un comportement conservateur

### **Choisissez `np.ceil()` si :**
- Vous voulez toujours arrondir vers le haut
- Vous calculez des capacités ou des limites supérieures
- Vous voulez éviter les sous-estimations
- Vous travaillez avec des allocations de ressources

### **Choisissez `np.trunc()` si :**
- Vous voulez simplement supprimer les décimales
- Vous voulez un comportement similaire à l'arrondi vers zéro
- Vous travaillez avec des nombres entiers
- Vous voulez la partie entière simple

### **Choisissez `np.abs()` si :**
- Vous voulez la valeur absolue standard
- Vous travaillez avec des nombres réels
- La performance n'est pas critique
- Vous voulez la compatibilité maximale

### **Choisissez `np.fabs()` si :**
- Vous voulez la valeur absolue pour des flottants
- La performance est importante
- Vous travaillez exclusivement avec des float
- Vous voulez éviter les conversions implicites

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : Confusion entre floor, ceil et trunc**

```python
print("=== CONFUSION FLOOR/CEIL/TRUNC ===")

test_values = np.array([-2.7, -2.3, 2.3, 2.7])

print("Valeurs de test :", test_values)
print("floor (vers -∞) :", np.floor(test_values))
print("ceil (vers +∞) :", np.ceil(test_values))
print("trunc (vers zéro) :", np.trunc(test_values))

print("\nDifférences importantes :")
for val in test_values:
    if val < 0:
        print("6")
```

### **Erreur #2 : Précision perdue lors de l'arrondi**

```python
print("=== PRÉCISION PERDUE ===")

# Nombre avec précision élevée
precise_value = 1.23456789012345
print(f"Valeur précise : {precise_value}")

# Arrondi à différentes précisions
for decimals in [0, 1, 2, 5, 10]:
    rounded = np.round(precise_value, decimals)
    print(f"Arrondi à {decimals} décimales : {rounded}")

print("\nLa précision perdue ne peut pas être récupérée !")
```

### **Erreur #3 : Arrondi bancaire inattendu**

```python
print("=== ARRONDIS BANCAIRE ===")

# Cas qui peuvent surprendre
surprising_cases = np.array([0.5, 1.5, 2.5, 3.5, 0.5000000001, 1.4999999999])

print("Cas potentiellement surprenants :")
for val in surprising_cases:
    rounded = np.round(val)
    print("6")

print("\nRappel : .5 arrondit au nombre pair le plus proche")
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Système de Trading Algorithmique**

```python
print("=== EXERCICE : TRADING ALGORITHMIQUE ===")

def implement_trading_strategy(prices, strategy_params):
    """Implémentation d'une stratégie de trading avec précision contrôlée"""

    # Paramètres de la stratégie
    short_window = strategy_params.get('short_window', 5)
    long_window = strategy_params.get('long_window', 20)
    stop_loss_pct = strategy_params.get('stop_loss_pct', 0.05)
    take_profit_pct = strategy_params.get('take_profit_pct', 0.10)

    print(f"Stratégie : Moyennes mobiles {short_window}/{long_window}")
    print(f"Stop-loss : {stop_loss_pct*100}%, Take-profit : {take_profit_pct*100}%")

    # Calcul des moyennes mobiles
    short_ma = []
    long_ma = []

    for i in range(len(prices)):
        if i >= short_window - 1:
            short_avg = np.mean(prices[max(0, i-short_window+1):i+1])
            short_ma.append(np.round(short_avg, 2))  # Précision monétaire
        else:
            short_ma.append(np.nan)

        if i >= long_window - 1:
            long_avg = np.mean(prices[max(0, i-long_window+1):i+1])
            long_ma.append(np.round(long_avg, 2))
        else:
            long_ma.append(np.nan)

    short_ma = np.array(short_ma)
    long_ma = np.array(long_ma)

    # Signaux de trading
    signals = []
    position = 0  # 0: pas de position, 1: long, -1: short
    entry_price = 0

    for i in range(len(prices)):
        current_price = prices[i]
        signal = 0  # Pas de signal

        # Signal d'achat (short_ma > long_ma)
        if (not np.isnan(short_ma[i]) and not np.isnan(long_ma[i]) and
            short_ma[i] > long_ma[i] and position <= 0):

            if position == -1:  # Fermeture de position short
                pnl = np.round(entry_price - current_price, 2)
                print(f"Sortie short à {current_price}, PnL: {pnl}")

            signal = 1  # Signal d'achat
            position = 1
            entry_price = current_price
            print(f"Achat à {current_price}")

        # Signal de vente (short_ma < long_ma)
        elif (not np.isnan(short_ma[i]) and not np.isnan(long_ma[i]) and
              short_ma[i] < long_ma[i] and position >= 0):

            if position == 1:  # Fermeture de position long
                pnl = np.round(current_price - entry_price, 2)
                print(f"Sortie long à {current_price}, PnL: {pnl}")

            signal = -1  # Signal de vente
            position = -1
            entry_price = current_price
            print(f"Vente à {current_price}")

        # Stop-loss
        if position != 0:
            if position == 1 and current_price <= entry_price * (1 - stop_loss_pct):
                pnl = np.round(current_price - entry_price, 2)
                print(f"Stop-loss long à {current_price}, PnL: {pnl}")
                position = 0
                signal = 0

            elif position == -1 and current_price >= entry_price * (1 + stop_loss_pct):
                pnl = np.round(entry_price - current_price, 2)
                print(f"Stop-loss short à {current_price}, PnL: {pnl}")
                position = 0
                signal = 0

        signals.append(signal)

    return np.array(signals), short_ma, long_ma

# Simulation de prix
np.random.seed(42)
n_days = 100
initial_price = 100
daily_returns = np.random.normal(0.001, 0.02, n_days)  # Rendements quotidiens
prices = initial_price * np.cumprod(1 + daily_returns)

# Application de la stratégie
strategy_params = {
    'short_window': 5,
    'long_window': 20,
    'stop_loss_pct': 0.05,
    'take_profit_pct': 0.10
}

signals, short_ma, long_ma = implement_trading_strategy(prices, strategy_params)

print("
Résumé de la simulation :")
print(f"Prix initial : {prices[0]:.2f}")
print(f"Prix final : {prices[-1]:.2f}")
print(f"Rendement total : {(prices[-1]/prices[0] - 1)*100:.2f}%")
print(f"Nombre de signaux : {np.sum(signals != 0)}")
```

### **Exercice 2 : Compression d'Images par Quantification**

```python
print("=== EXERCICE : COMPRESSION D'IMAGES ===")

def image_compression_analysis(original_image, compression_methods):
    """Analyse comparative de méthodes de compression d'images"""

    results = {}

    print(f"Image originale : {original_image.shape}, dtype: {original_image.dtype}")
    print(f"Valeurs : [{np.min(original_image)}, {np.max(original_image)}]")
    print(f"Taille mémoire : {original_image.nbytes} bytes")

    for method_name, compress_func in compression_methods.items():
        print(f"\n--- Méthode : {method_name} ---")

        try:
            # Compression
            compressed, params = compress_func(original_image)

            # Métriques de qualité
            mse = np.mean((original_image.astype(float) - compressed.astype(float))**2)
            psnr = 20 * np.log10(255 / np.sqrt(mse)) if mse > 0 else float('inf')

            # Taux de compression
            original_size = original_image.nbytes
            compressed_size = compressed.nbytes
            compression_ratio = original_size / compressed_size

            print(".2f")
            print(".2f")
            print(".2f")

            results[method_name] = {
                'compressed': compressed,
                'mse': mse,
                'psnr': psnr,
                'compression_ratio': compression_ratio,
                'params': params
            }

        except Exception as e:
            print(f"Erreur avec {method_name}: {e}")
            results[method_name] = None

    return results

# Méthodes de compression
def uniform_quantization(image, levels):
    """Quantification uniforme"""
    normalized = image.astype(float) / 255.0
    quantized = np.round(normalized * (levels - 1)) / (levels - 1)
    reconstructed = (quantized * 255.0).astype(np.uint8)
    return reconstructed, {'levels': levels}

def logarithmic_quantization(image, base):
    """Quantification logarithmique"""
    normalized = image.astype(float) / 255.0
    # Éviter log(0)
    normalized = np.where(normalized == 0, 1e-10, normalized)

    log_transformed = np.log(normalized) / np.log(base)
    quantized = np.round(log_transformed)
    reconstructed = np.power(base, quantized)
    reconstructed = np.clip(reconstructed * 255.0, 0, 255).astype(np.uint8)
    return reconstructed, {'base': base}

def adaptive_quantization(image, regions):
    """Quantification adaptative par régions"""
    h, w = image.shape[:2]
    region_h, region_w = h // regions, w // regions

    reconstructed = np.zeros_like(image)

    for i in range(regions):
        for j in range(regions):
            # Région locale
            region = image[i*region_h:(i+1)*region_h, j*region_w:(j+1)*region_w]

            # Quantification adaptative basée sur la variance locale
            local_std = np.std(region)
            if local_std > 50:  # Région contrastée
                levels = 256
            elif local_std > 25:
                levels = 128
            else:
                levels = 64

            # Quantification uniforme locale
            normalized = region.astype(float) / 255.0
            quantized = np.round(normalized * (levels - 1)) / (levels - 1)
            local_reconstructed = (quantized * 255.0).astype(np.uint8)

            reconstructed[i*region_h:(i+1)*region_h, j*region_w:(j+1)*region_w] = local_reconstructed

    return reconstructed, {'regions': regions}

# Image de test
np.random.seed(42)
test_image = np.random.randint(0, 256, (100, 100), dtype=np.uint8)

# Méthodes à tester
compression_methods = {
    'Quantification uniforme (64 niveaux)': lambda img: uniform_quantization(img, 64),
    'Quantification uniforme (32 niveaux)': lambda img: uniform_quantization(img, 32),
    'Quantification logarithmique (base 2)': lambda img: logarithmic_quantization(img, 2),
    'Quantification adaptative (4 régions)': lambda img: adaptive_quantization(img, 2)
}

# Analyse comparative
results = image_compression_analysis(test_image, compression_methods)

# Résumé
print("
=== RÉSUMÉ DES RÉSULTATS ===")
print("Méthode                          | PSNR (dB) | Ratio compression | MSE")
print("-" * 70)

for method, result in results.items():
    if result:
        method_short = method[:30] + "..." if len(method) > 30 else method
        print("30")
```

### **Exercice 3 : Analyse Statistique Robuste**

```python
print("=== EXERCICE : ANALYSE STATISTIQUE ROBUSTE ===")

def robust_statistical_analysis(data, outlier_threshold=2.0, precision=3):
    """Analyse statistique robuste aux outliers"""

    print("Analyse statistique robuste")
    print(f"Données : {len(data)} points")
    print(f"Seuil outliers : {outlier_threshold} écarts-types")
    print(f"Précision d'affichage : {precision} décimales")

    # Statistiques classiques
    mean_classic = np.mean(data)
    std_classic = np.std(data)

    print("
Statistiques classiques :")
    print(".3f")
    print(".3f")
    print(".3f")
    print(".3f")
    print(".3f")

    # Détection d'outliers
    z_scores = np.abs((data - mean_classic) / std_classic)
    outliers = z_scores > outlier_threshold

    print("
Détection d'outliers :")
    print(f"Nombre d'outliers détectés : {np.sum(outliers)}")
    print(".3f")

    # Données sans outliers
    clean_data = data[~outliers]

    print(f"Données après nettoyage : {len(clean_data)} points")

    # Statistiques robustes
    mean_robust = np.mean(clean_data)
    std_robust = np.std(clean_data)
    median_robust = np.median(clean_data)

    print("
Statistiques robustes :")
    print(".3f")
    print(".3f")
    print(".3f")
    print(".3f")

    # Comparaison
    print("
Comparaison :")
    print(".3f")
    print(".3f")
    print(".3f")

    # Distribution des données
    print("
Analyse de distribution :")
    for percentile in [5, 25, 50, 75, 95]:
        val_classic = np.percentile(data, percentile)
        val_robust = np.percentile(clean_data, percentile)
        print("6")

    # Test de normalité (simplifié)
    skewness_classic = np.mean(((data - mean_classic) / std_classic)**3)
    skewness_robust = np.mean(((clean_data - mean_robust) / std_robust)**3)

    print("
Analyse de forme :")
    print(".3f")
    print(".3f")

    return {
        'original': {
            'mean': mean_classic,
            'std': std_classic,
            'outliers_count': np.sum(outliers),
            'outliers_pct': np.mean(outliers) * 100
        },
        'robust': {
            'mean': mean_robust,
            'std': std_robust,
            'data_points': len(clean_data)
        }
    }

# Génération de données avec outliers
np.random.seed(42)
base_data = np.random.normal(100, 10, 1000)

# Ajout d'outliers
outliers_indices = np.random.choice(len(base_data), 50, replace=False)
base_data[outliers_indices] += np.random.choice([-1, 1], 50) * np.random.uniform(50, 100, 50)

# Analyse
analysis_results = robust_statistical_analysis(base_data, outlier_threshold=2.5, precision=2)

print("
=== RÉSUMÉ ===")
print("Moyenne originale :", analysis_results['original']['mean'])
print("Moyenne robuste :", analysis_results['robust']['mean'])
print("Écart-type original :", analysis_results['original']['std'])
print("Écart-type robust :", analysis_results['robust']['std'])
print("Outliers détectés :", f"{analysis_results['original']['outliers_count']} ({analysis_results['original']['outliers_pct']:.1f}%)")
print("Points conservés :", analysis_results['robust']['data_points'])
```

---

## 🎉 CONCLUSION

**Les fonctions d'arrondi et de valeur absolue sont essentielles** pour contrôler la précision numérique et préparer les données pour les calculs ou l'affichage. Elles permettent de gérer les erreurs d'arrondi, de normaliser les données et d'assurer la robustesse des calculs.

**Règle d'or :**
- **np.round()** pour le contrôle précis de la précision
- **np.abs()** pour les valeurs absolues standard
- **Comprendre les différences** entre floor, ceil et trunc
- **Gérer les cas limites** (NaN, inf, précision flottante)

---

## 📋 POINTS CLÉS À RETENIR

### **Arrondis :**
✅ **np.round()** : Arrondi au plus proche (règle bancaire)
✅ **np.floor()** : Arrondi vers -∞ (entier inférieur)
✅ **np.ceil()** : Arrondi vers +∞ (entier supérieur)
✅ **np.trunc()** : Suppression des décimales (vers zéro)

### **Valeurs Absolues :**
✅ **np.abs()** : Valeur absolue universelle
✅ **np.fabs()** : Optimisée pour les flottants
✅ **np.sign()** : Signe des nombres (-1, 0, 1)
✅ **np.modf()** : Séparation entier/décimal

### **Précision :**
✅ **Contrôle décimal** avec np.round(x, n)
✅ **Gestion des erreurs** d'arrondi accumulées
✅ **Précision flottante** (IEEE 754)
✅ **Domaines de validité** des opérations

### **Applications :**
✅ **Finances** : Calculs monétaires précis
✅ **Images** : Quantification et compression
✅ **Statistiques** : Analyse robuste aux outliers
✅ **ML** : Normalisation et préparation de données

### **Bonnes pratiques :**
✅ **Choisir la fonction** adaptée au contexte
✅ **Comprendre les différences** entre méthodes d'arrondi
✅ **Gérer la précision** selon les besoins métier
✅ **Valider les résultats** après arrondi
✅ **Documenter les choix** de précision

### **Performance :**
✅ **Vectorisation complète** pour toutes les fonctions
✅ **Optimisations BLAS** pour les gros volumes
✅ **Mémoire partagée** quand possible
✅ **Calculs in-place** pour économiser la RAM
