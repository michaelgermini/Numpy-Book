# 5.2 Arrondis et valeur absolue

## Fonctions d'arrondi

### Arrondi standard
```python
import numpy as np

values = np.array([1.234, 2.567, -3.891, 4.999, -5.123])

print("Valeurs originales :", values)

# Arrondi au plus proche entier
print("Arrondi standard :", np.round(values))

# Arrondi avec précision
print("Arrondi à 1 décimale :", np.round(values, 1))
print("Arrondi à 2 décimales :", np.round(values, 2))

# Arrondi à 0 décimales (équivalent à round standard)
print("Arrondi à 0 décimales :", np.round(values, 0))
```

### Arrondi vers le bas et le haut
```python
values = np.array([1.234, 2.567, -3.891, 4.999, -5.123])

print("Valeurs originales :", values)

# Floor : arrondi vers le bas (plus petit entier)
print("Floor (vers le bas) :", np.floor(values))

# Ceil : arrondi vers le haut (plus grand entier)
print("Ceil (vers le haut) :", np.ceil(values))

# Trunc : troncature (partie entière)
print("Trunc (troncature) :", np.trunc(values))

# Comparaison
print("\nComparaison détaillée :")
for val in values:
    print(f"{val:6.3f} -> floor: {np.floor(val):6.1f}, ceil: {np.ceil(val):6.1f}, trunc: {np.trunc(val):6.1f}")
```

### Rint et fix
```python
values = np.array([1.5, 2.5, -1.5, -2.5, 1.234, 2.567])

print("Valeurs :", values)

# rint : arrondi à l'entier le plus proche (banquier)
print("rint (arrondi banquier) :", np.rint(values))

# fix : arrondi vers zéro
print("fix (vers zéro) :", np.fix(values))

# Comparaison avec round
print("round standard :", np.round(values))
```

## Valeur absolue et fonctions connexes

### Valeur absolue de base
```python
values = np.array([-3, -2, -1, 0, 1, 2, 3])

print("Valeurs :", values)
print("Valeur absolue :", np.abs(values))
print("fabs (flottants) :", np.fabs(values.astype(float)))

# Pour les nombres complexes
complex_vals = np.array([1+2j, 3-4j, -2+3j])
print("Complexes :", complex_vals)
print("Module (abs) :", np.abs(complex_vals))  # |z| = sqrt(re² + im²)
```

### Signe et fonctions de signe
```python
values = np.array([-3.5, -1.2, 0, 1.2, 3.5])

print("Valeurs :", values)

# Signe : -1, 0, ou 1
print("Signe :", np.sign(values))

# Signbit : bit de signe (True pour négatif)
print("Signbit :", np.signbit(values))

# Copysign : copie le signe d'un nombre vers un autre
magnitudes = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
result = np.copysign(magnitudes, values)
print("Copysign (magnitude + signe de values) :", result)
```

## Fonctions de partie fractionnaire

### Séparation partie entière/partie fractionnaire
```python
values = np.array([3.14159, -2.71828, 1.41421, -0.57721])

print("Valeurs :", values)

# modf : retourne (partie fractionnaire, partie entière)
frac_part, int_part = np.modf(values)
print("Partie fractionnaire :", frac_part)
print("Partie entière :", int_part)

# Vérification
reconstructed = int_part + frac_part
print("Reconstruction :", reconstructed)
print("Identique à original :", np.allclose(reconstructed, values))
```

## Applications financières et commerciales

### Calculs d'arrondi financier
```python
# Prix avant arrondi
prices = np.array([9.99, 19.985, 29.994, 39.999])

print("Prix avant arrondi :", prices)

# Arrondi à 2 décimales (monnaie)
rounded_prices = np.round(prices, 2)
print("Prix arrondis :", rounded_prices)

# Arrondi bancaire (à la décimale paire la plus proche)
banker_round = np.round(prices, 2)  # rint utilise l'arrondi banquier
print("Arrondi banquier :", banker_round)

# Calcul de taxes
tax_rate = 0.20  # 20%
taxes = np.round(prices * tax_rate, 2)
total = prices + taxes
print("Taxes :", taxes)
print("Total arrondi :", np.round(total, 2))
```

### Gestion des erreurs d'arrondi
```python
# Problème classique : 0.1 + 0.2 != 0.3
a = 0.1
b = 0.2
c = 0.3

print("0.1 + 0.2 =", a + b)
print("0.3 =", c)
print("Égalité exacte :", a + b == c)
print("Égalité approximative :", np.isclose(a + b, c))

# Accumulation d'erreurs d'arrondi
sum_exact = np.sum([0.1] * 10)
sum_accumulated = 0.0
for _ in range(10):
    sum_accumulated += 0.1

print("Somme exacte :", sum_exact)
print("Somme accumulée :", sum_accumulated)
print("Différence :", abs(sum_exact - sum_accumulated))
```

## Applications scientifiques

### Analyse d'erreurs expérimentales
```python
# Mesures expérimentales avec erreurs
measurements = np.array([10.1, 9.9, 10.2, 9.8, 10.0])
true_value = 10.0

print("Mesures :", measurements)
print("Valeur vraie :", true_value)

# Erreurs absolues
absolute_errors = np.abs(measurements - true_value)
print("Erreurs absolues :", absolute_errors)

# Erreurs relatives
relative_errors = absolute_errors / true_value
print("Erreurs relatives :", relative_errors)

# Erreur quadratique moyenne (RMSE)
rmse = np.sqrt(np.mean(absolute_errors**2))
print("RMSE :", rmse)

# Précision (inverse de l'erreur)
precision = 1 / (absolute_errors + 1e-10)  # +epsilon pour éviter division par zéro
print("Précision :", precision)
```

### Traitement du signal
```python
# Signal avec bruit
t = np.linspace(0, 10, 1000)
signal_clean = np.sin(2 * np.pi * t)
noise = 0.1 * np.random.randn(len(t))
signal_noisy = signal_clean + noise

print("Signal propre - amplitude max :", np.max(np.abs(signal_clean)))
print("Signal bruité - amplitude max :", np.max(np.abs(signal_noisy)))

# Normalisation
signal_normalized = signal_noisy / np.max(np.abs(signal_noisy))
print("Signal normalisé - amplitude max :", np.max(np.abs(signal_normalized)))

# Seuillage (suppression du bruit faible)
threshold = 0.05
signal_filtered = np.where(np.abs(signal_noisy) > threshold, signal_noisy, 0)
print("Signal filtré - valeurs non-zéro :", np.sum(signal_filtered != 0))
```

## Optimisations et performance

### Comparaison de performance
```python
import time

large_array = np.random.rand(1000000) * 10

# Test 1: Valeur absolue
start = time.time()
result_abs = np.abs(large_array)
time_abs = time.time() - start

start = time.time()
result_fabs = np.fabs(large_array)
time_fabs = time.time() - start

print("Performance valeur absolue :")
print(".6f")
print(".6f")
print("fabs est", time_abs / time_fabs, "fois plus rapide pour float")

# Test 2: Arrondi
start = time.time()
result_round = np.round(large_array)
time_round = time.time() - start

start = time.time()
result_rint = np.rint(large_array)
time_rint = time.time() - start

print("Performance arrondi :")
print(".6f")
print(".6f")
print("rint est", time_round / time_rint, "fois plus rapide")
```

## Points clés à retenir

✅ **Arrondi standard** : `np.round()` au plus proche
✅ **Floor/Ceil** : `np.floor()` vers le bas, `np.ceil()` vers le haut
✅ **Truncation** : `np.trunc()` partie entière, `np.fix()` vers zéro
✅ **Valeur absolue** : `np.abs()` universel, `np.fabs()` optimisé pour float
✅ **Signe** : `np.sign()` retourne -1, 0, 1
✅ **Parties** : `np.modf()` sépare entier/fractionnaire
✅ Applications financières : gestion des décimales et erreurs d'arrondi
✅ Applications scientifiques : analyse d'erreurs, traitement du signal
✅ Performance : `fabs` et `rint` plus rapides que `abs` et `round`
