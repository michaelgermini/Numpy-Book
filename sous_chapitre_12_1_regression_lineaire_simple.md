# 12.1 Régression linéaire simple

---

## 🧠 **SCHÉMAS DE RÉSEAUX DE NEURONES SIMPLES**

### 🧠 **Schéma 1 : Neurone Artificiel**

```
NEURONE ARTIFICIEL - BRIQUE DE BASE
═══════════════════════════════════════════════════════════════

ENTRÉES :                    POIDS :
x₁ = 2.0                     w₁ = 0.5
x₂ = 3.0                     w₂ = -0.3
                              b = 0.1 (biais)

CALCUL INTERNE :
─────────────────────────────────────────────────────────────
z = (x₁ × w₁) + (x₂ × w₂) + b
  = (2.0 × 0.5) + (3.0 × -0.3) + 0.1
  = 1.0 - 0.9 + 0.1
  = 0.2

FONCTION D'ACTIVATION :
─────────────────────────────────────────────────────────────
σ(z) = 1 / (1 + e^(-z))    # Sigmoïde pour classification
  = 1 / (1 + e^(-0.2))
  = 1 / (1 + 0.8187)
  = 1 / 1.8187
  = 0.55

SORTIE : ŷ = 0.55
```

### 🧠 **Schéma 2 : Réseau de Neurones Simple**

```
RÉSEAU DE NEURONES - ARCHITECTURE 2-3-1
═══════════════════════════════════════════════════════════════

COUCHE D'ENTRÉE          COUCHE CACHÉE           COUCHE DE SORTIE
   (2 neurones)            (3 neurones)            (1 neurone)
┌───┐                   ┌───┐                   ┌───┐
│ x₁│                   │ h₁│                   │ ŷ │
├───┼──────────────────▶├───┼──────────────────▶├───┤
│ x₂│   ┌───┬───┬───┐   │ h₂│   ┌───┬───┬───┐   └───┘
└───┘   │0.5│-0.2│0.8│   ├───┼──▶│0.3│-0.1│0.6│
        ├───┼───┼───┤   │ h₃│   └─────────────┘
        │-0.3│0.7│-0.1│   └───┘
        └───┴───┴───┘

MATRICES DE POIDS :
W₁ (2×3) :                W₂ (3×1) :
[[0.5, -0.2, 0.8],        [[0.3],
 [-0.3, 0.7, -0.1]]        [-0.1],
                           [0.6]]

PROPAGATION AVANT :
1. h = σ(X × W₁ + b₁)
2. ŷ = σ(h × W₂ + b₂)
```

### 🧠 **Schéma 3 : Apprentissage par Rétropropagation**

```
RÉTROPROPAGATION - ALGORITHME D'APPRENTISSAGE
═══════════════════════════════════════════════════════════════

DONNÉES D'ENTRAÎNEMENT :
X = [1, 0]     y = 1     (Classe positive)

PROPAGATION AVANT :
───────────────────
z₁ = x₁×w₁ + x₂×w₂ + b = 1×0.2 + 0×0.3 + 0.1 = 0.3
a₁ = σ(z₁) = 1/(1+e^(-0.3)) = 0.57

ERREUR : E = (y - a₁)² = (1 - 0.57)² = 0.184

RÉTROPROPAGATION :
───────────────────
δ₁ = (y - a₁) × σ'(z₁) = 0.43 × 0.57 × (1-0.57) = 0.105

MISE À JOUR DES POIDS :
───────────────────────
Δw₁ = η × δ₁ × x₁ = 0.1 × 0.105 × 1 = 0.0105
Δw₂ = η × δ₁ × x₂ = 0.1 × 0.105 × 0 = 0.0
Δb = η × δ₁ = 0.1 × 0.105 = 0.0105

NOUVEAUX POIDS :
w₁ = 0.2 + 0.0105 = 0.2105
w₂ = 0.3 + 0.0 = 0.3
b = 0.1 + 0.0105 = 0.1105
```

### 🧠 **Schéma 4 : Perceptron Simple**

```
PERCEPTRON - CLASSIFICATEUR LINÉAIRE
═══════════════════════════════════════════════════════════════

DONNÉES D'ENTRAÎNEMENT :
Classe A: ■ ■ ■ ■ ■      Classe B: ▲ ▲ ▲ ▲ ▲
         (x<3, y>3)             (x>3, y<3)

PERCEPTRON :
┌───┐     ┌───┬───┐     ┌───┐
│ x │ ──▶ │ w₁│ w₂│ ──▶ │ z │ ──▶ │ ŷ │
├───┤     ├───┼───┤     └───┘     └───┘
│ y │ ──▶ │ b │   │
└───┘     └───┴───┘

FONCTION DE DÉCISION :
z = w₁×x + w₂×y + b
ŷ = sign(z)  # +1 ou -1

APPRENTISSAGE :
• Si erreur positive : augmenter poids du côté correct
• Si erreur négative : diminuer poids du côté incorrect
• Convergence garantie pour données linéairement séparables
```

### 🧠 **Schéma 5 : Réseau Multi-Couches**

```
RÉSEAU MULTI-COUCHES - DEEP LEARNING SIMPLE
═══════════════════════════════════════════════════════════════

ARCHITECTURE : 4-5-5-1
┌─────────────────────────────────────────────────────────────┐
│ COUCHE D'ENTRÉE (4)                                        │
│ ┌───┐ ┌───┐ ┌───┐ ┌───┐                                     │
│ │ x₁│ │ x₂│ │ x₃│ │ x₄│                                     │
│ └───┘ └───┘ └───┘ └───┘                                     │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│ COUCHE CACHÉE 1 (5)                                        │
│ ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐                              │
│ │ h₁│ │ h₂│ │ h₃│ │ h₄│ │ h₅│                              │
│ └───┘ └───┘ └───┘ └───┘ └───┘                              │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│ COUCHE CACHÉE 2 (5)                                        │
│ ┌───┐ ┌───┐ ┌───┐ ┌───┐ ┌───┐                              │
│ │ h₆│ │ h₇│ │ h₈│ │ h₉│ │ h₁₀│                             │
│ └───┘ └───┘ └───┘ └───┘ └───┘                              │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│ COUCHE DE SORTIE (1)                                       │
│ ┌───┐                                                      │
│ │ ŷ │                                                      │
│ └───┘                                                      │
└─────────────────────────────────────────────────────────────┘

PARAMÈTRES :
• Couche 1→2 : 4×5 = 20 poids + 5 biais = 25 paramètres
• Couche 2→3 : 5×5 = 25 poids + 5 biais = 30 paramètres
• Couche 3→4 : 5×1 = 5 poids + 1 biais = 6 paramètres
• TOTAL : 25 + 30 + 6 = 61 paramètres à apprendre
```

### 🧠 **Schéma 6 : Fonctions d'Activation**

```
FONCTIONS D'ACTIVATION - TRANSFORMATIONS NON-LINÉAIRES
═══════════════════════════════════════════════════════════════

SIGMOÏDE σ(x) = 1/(1+e^(-x)) :
   ↑
 1 │           ..........
   │         ••        ••
   │        •            •
   │       •              •
   │     •                  •
 0 │   •                      •
   │  •                        •
   │ •                          •
   │•                            •
   └─────────────────────────────────►
    -5   -3   -1    0    1    3    5

   • Sortie ∈ [0,1]
   • Dérivée : σ(x)×(1-σ(x))
   • Utilisé pour classification binaire

TANH(x) = 2σ(2x) - 1 :
   ↑
 1 │         •••••••••••••••
   │       ••              ••
   │     ••                  ••
   │   ••                      ••
 0 │ •••                        •••
   │   ••                      ••
   │     ••                  ••
   │       ••              ••
 -1 │         •••••••••••••••
   └─────────────────────────────────►
    -5   -3   -1    0    1    3    5

   • Sortie ∈ [-1,1]
   • Centrée en 0 (moyenne = 0)
   • Plus forte que la sigmoïde

ReLU(x) = max(0,x) :
   ↑
   │                        ███████
   │                      ███
   │                    ███
   │                  ███
   │                ███
   │              ███
   │            ███
   │          ███
   │        ███
   │      ███
   │    ███
   │  ███
 0 │███
   └─────────────────────────────────►
    -5   -3   -1    0    1    3    5

   • Sortie ∈ [0,∞]
   • Linéaire pour x > 0
   • Accélère l'apprentissage
   • Évite le vanishing gradient
```

---

## 🧠 **RÉSEAUX DE NEURONES SIMPLES**

### Génération de données
```python
import numpy as np
import matplotlib.pyplot as plt

# Données d'exemple
np.random.seed(42)
X = np.random.rand(100, 1) * 10
y = 2.5 * X.ravel() + 1.0 + np.random.normal(0, 1, 100)

print("X shape:", X.shape, "y shape:", y.shape)
```

### Méthode des moindres carrés
```python
def linear_regression_fit(X, y):
    """Ajustement d'une régression linéaire"""
    # Ajout du biais (intercept)
    X_b = np.c_[np.ones((X.shape[0], 1)), X]  # Ajoute colonne de 1s
    
    # Solution analytique : (X^T X)^(-1) X^T y
    weights = np.linalg.inv(X_b.T.dot(X_b)).dot(X_b.T).dot(y)
    
    return weights

# Entraînement
weights = linear_regression_fit(X, y)
intercept, slope = weights

print("Coefficients estimés:")
print(f"Intercept (biais): {intercept:.3f}")
print(f"Pente (slope): {slope:.3f}")
print("Valeurs réelles: intercept=1.0, slope=2.5")
```

### Prédictions
```python
def predict(X, weights):
    X_b = np.c_[np.ones((X.shape[0], 1)), X]
    return X_b.dot(weights)

y_pred = predict(X, weights)
print("Prédictions shape:", y_pred.shape)
```

### Évaluation
```python
def r_squared(y_true, y_pred):
    ss_res = np.sum((y_true - y_pred) ** 2)
    ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
    return 1 - (ss_res / ss_tot)

r2 = r_squared(y, y_pred)
print(f"Coefficient de détermination R²: {r2:.4f}")

# Erreur quadratique moyenne
mse = np.mean((y - y_pred) ** 2)
print(f"Erreur quadratique moyenne: {mse:.4f}")
```

### Visualisation
```python
plt.figure(figsize=(10, 6))
plt.scatter(X, y, alpha=0.6, label='Données réelles')
plt.plot(X, y_pred, 'r-', linewidth=2, label='Prédictions')
plt.xlabel('X')
plt.ylabel('y')
plt.title('Régression linéaire simple')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()
```

## Régression linéaire multiple

### Données multidimensionnelles
```python
np.random.seed(42)
n_samples, n_features = 200, 3
X_multi = np.random.rand(n_samples, n_features) * 10

# Coefficients réels
true_weights = np.array([2.0, -1.5, 3.0])
true_intercept = 1.0

# Génération de y avec bruit
y_multi = X_multi.dot(true_weights) + true_intercept + np.random.normal(0, 0.5, n_samples)

print("X_multi shape:", X_multi.shape, "y_multi shape:", y_multi.shape)
print("Coefficients réels:", true_weights)
print("Intercept réel:", true_intercept)
```

### Entraînement et évaluation
```python
weights_multi = linear_regression_fit(X_multi, y_multi)
intercept_multi, *slopes_multi = weights_multi

print("Coefficients estimés:")
print(f"Intercept: {intercept_multi:.3f}")
print(f"Pentes: {slopes_multi}")

# Prédictions et R²
y_pred_multi = predict(X_multi, weights_multi)
r2_multi = r_squared(y_multi, y_pred_multi)
print(f"R² pour régression multiple: {r2_multi:.4f}")
```

## Points clés à retenir

✅ Solution analytique avec moindres carrés
✅ Ajout de biais (colonne de 1s) pour l'intercept
✅ R² mesure la qualité de l'ajustement
✅ Extension naturelle à plusieurs variables
✅ Visualisation pour valider le modèle
