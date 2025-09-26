# 5.1 Fonctions Trigonométriques et Exponentielles : La Base Mathématique

## Introduction

Les **fonctions trigonométriques et exponentielles** constituent le cœur des calculs mathématiques en NumPy. Ces fonctions sont essentielles pour le traitement du signal, l'analyse de données, la physique, l'ingénierie et de nombreux autres domaines scientifiques.

## 🎯 Qu'est-ce que les Fonctions Trigonométriques ?

**Les fonctions trigonométriques relient les angles d'un triangle aux longueurs de ses côtés.** NumPy les implémente de manière vectorielle et optimisée pour travailler avec des tableaux.

### 📝 Rappels Mathématiques :
- **Sinus** : sin(θ) = opposé/hypoténuse
- **Cosinus** : cos(θ) = adjacent/hypoténuse  
- **Tangente** : tan(θ) = sin(θ)/cos(θ) = opposé/adjacent

### 💡 Exemples Fondamentaux :

```python
import numpy as np

# Angles importants (en radians)
angles = np.array([0, np.pi/6, np.pi/4, np.pi/3, np.pi/2, np.pi])
angle_names = ['0', 'π/6', 'π/4', 'π/3', 'π/2', 'π']

print("=== FONCTIONS TRIGONOMÉTRIQUES DE BASE ===")
print("Angles (radians) :", angles)
print("Angles (degrés)  :", np.degrees(angles))
```

---

## 🎨 **VISUALISATIONS ASCII DES FONCTIONS TRIGONOMÉTRIQUES**

### 📐 **Cercle Trigonométrique ASCII**

```
CERCLE TRIGONOMÉTRIQUE - UNITÉ CIRCLE
═══════════════════════════════════════════════════════════════

          90° (π/2)
           │
           │
    135°   │   45°
    (3π/4) │ (π/4)
           │
180° ──────┼────── 0°
 (π)       │      (0)
           │
    225°   │   315°
    (5π/4) │ (7π/4)
           │
          270° (3π/2)
           │

COORDONNÉES DES POINTS PRINCIPAUX :
• (1,0)   : cos(0°) = 1,   sin(0°) = 0
• (0,1)   : cos(90°) = 0,  sin(90°) = 1
• (-1,0)  : cos(180°) = -1, sin(180°) = 0
• (0,-1)  : cos(270°) = 0,  sin(270°) = -1
• (0.707,0.707) : cos(45°) ≈ 0.707, sin(45°) ≈ 0.707
```

### 📈 **Courbe du Sinus (ASCII Art)**

```
FONCTION SINUS : sin(x) de 0 à 2π
═══════════════════════════════════════════════════════════════

     1.0 │      .......                      .......
         │     /       \                    /       \
         │    /         \                  /         \
         │   /           \                /           \
         │  /             \              /             \
     0.0 │./───────────────\.────────────/───────────────\.───── x
         │                  \            /
         │                   \          /
         │                    \        /
         │                     \      /
    -1.0 │                      \....../
         │
         └─────────────────────────────────────────────────
           0    π/2   π   3π/2  2π
          (0)  (1.57)(3.14)(4.71)(6.28)

VALEURS CLÉS :
• sin(0) = 0      • sin(π/2) = 1    • sin(π) = 0
• sin(π) = 0      • sin(3π/2) = -1  • sin(2π) = 0
```

### 📈 **Courbe du Cosinus (ASCII Art)**

```
FONCTION COSINUS : cos(x) de 0 à 2π
═══════════════════════════════════════════════════════════════

     1.0 │................                      ................
         │                \                    /
         │                 \                  /
         │                  \                /
         │                   \              /
     0.0 │────────────────────\────────────/────────────────── x
         │                     \
         │                      \
         │                       \
         │                        \
    -1.0 │                         \...........................
         │
         └─────────────────────────────────────────────────
           0    π/2   π   3π/2  2π
          (0)  (1.57)(3.14)(4.71)(6.28)

VALEURS CLÉS :
• cos(0) = 1      • cos(π/2) = 0    • cos(π) = -1
• cos(π) = -1     • cos(3π/2) = 0   • cos(2π) = 1
```

### 📈 **Courbe de la Tangente (ASCII Art)**

```
FONCTION TANGENTE : tan(x) de 0 à π
═══════════════════════════════════════════════════════════════

     5.0 │                     │
         │                     │
         │                     │
     2.0 │                    /
         │                   /
         │                  /
     0.0 │─────────────────┼───────────────── x
         │                /
         │               /
         │              /
    -2.0 │             /
         │            /
         │           /
    -5.0 │          /│
         │
         └─────────────────────────────────────
           0    π/4  π/2  3π/4  π
          (0)  (0.78)(1.57)(2.35)(3.14)

ASYMPTOTES : x = π/2, x = 3π/2, x = 5π/2, ...
VALEURS CLÉS :
• tan(0) = 0      • tan(π/4) = 1    • tan(π/2) = ∞
• tan(π/4) = 1    • tan(3π/4) = -1  • tan(π) = 0
```

### 📊 **Table de Valeurs Trigonométriques Visuelle**

```
TABLE DES VALEURS TRIGONOMÉTRIQUES (0° à 90°)
═══════════════════════════════════════════════════════════════

ANGLE │ DEGRÉS │ RADIANS │   SIN   │   COS   │   TAN   │ RELATION
──────┼────────┼─────────┼─────────┼─────────┼─────────┼──────────
  0°  │   0°   │   0.00  │   0.00  │   1.00  │   0.00  │ sin=0, cos=1
 15°  │  15°   │   0.26  │   0.26  │   0.97  │   0.27  │ petit angle
 30°  │  30°   │   0.52  │   0.50  │   0.87  │   0.58  │ sin=cos/√3
 45°  │  45°   │   0.79  │   0.71  │   0.71  │   1.00  │ sin=cos
 60°  │  60°   │   1.05  │   0.87  │   0.50  │   1.73  │ cos=sin/√3
 75°  │  75°   │   1.31  │   0.97  │   0.26  │   3.73  │ grand angle
 90°  │  90°   │   1.57  │   1.00  │   0.00  │   ∞     │ asymptote
──────┴────────┴─────────┴─────────┴─────────┴─────────┴──────────

IDENTITÉS PYTHAGORICIENNES :
• sin²(θ) + cos²(θ) = 1    ✓ TOUJOURS VRAI
• tan(θ) = sin(θ)/cos(θ)   ✓ SAUF QUAND cos(θ)=0
```

### 🔢 **Unités Cercle Interactif**

```
UNITÉ CERCLE AVEC ANGLES (Rayon = 1)
═══════════════════════════════════════════════════════════════

                    (0,1)
                   90° •
                     │
                     │
          (-0.707,0.707) │ (0.707,0.707)
             135° •──────┼──────• 45°
                     │
                     │
   (-1,0) ──────────┼───────── (1,0)
          180° •     │     • 0°
                     │
                     │
          (-0.707,-0.707)│ (0.707,-0.707)
             225° •──────┼──────• 315°
                     │
                     │
                   (-0.707,-0.707)
                   270° •

COORDONNÉES PRÉCISES :
• 0°   (1.000, 0.000)   • 90°  (0.000, 1.000)
• 45°  (0.707, 0.707)   • 135° (-0.707, 0.707)
• 180° (-1.000, 0.000)  • 270° (0.000, -1.000)
```

---

## 📊 **VISUALISATIONS DES FONCTIONS EXPONENTIELLES**

### 📈 **Fonction Exponentielle e^x**

```
FONCTION EXPONENTIELLE : e^x (x de -2 à 2)
═══════════════════════════════════════════════════════════════

     7.0 │             .......
         │            /
         │           /
         │          /
     4.0 │         /
         │        /
         │       /
     2.0 │      /
         │     /
         │    /
     1.0 │   /
         │  /
         │ /
     0.5 │./───────────────── x
         │
         └────────────────────────────────────
          -2   -1    0    1    2
          (e⁻²) (e⁻¹) (e⁰) (e¹) (e²)
         (0.14)(0.37)(1.0)(2.7)(7.4)

PROPRIÉTÉS :
• e⁰ = 1 (point d'intersection avec y=1)
• Croissance rapide pour x > 0
• Décroissance rapide pour x < 0
• Asymptote horizontale y = 0
```

### 📈 **Fonction Logarithme Naturel ln(x)**

```
FONCTION LOGARITHME : ln(x) (x de 0.1 à 5)
═══════════════════════════════════════════════════════════════

     2.0 │                    /
         │                   /
         │                  /
     1.0 │                 /
         │               /
         │              /
     0.0 │─────────────/───────────────────── x
         │            /
         │           /
    -1.0 │          /
         │         /
         │        /
    -2.0 │       /
         │      /
         │     /
    -3.0 │   ./
         │
         └────────────────────────────────────
          0.1  0.5  1.0  2.0  5.0
          (-2.3)(-0.7)(0.0)(0.7)(1.6)

PROPRIÉTÉS :
• ln(1) = 0 (point d'intersection avec x=1)
• Défini seulement pour x > 0
• Croissance lente
• Asymptote verticale x = 0
```

### 📊 **Relation exp/ln (Fonctions Inverses)**

```
EXP ET LN : FONCTIONS INVERSES
═══════════════════════════════════════════════════════════════

     7.0 │             .........          SYMÉTRIE PAR RAPPORT
         │            /        \         À LA DIAGONALE y=x
         │           /          \
         │          /            \
     4.0 │         /              \
         │        /                \
         │       /                  \
     2.0 │      /                    \
         │     /                      \
         │    /                        \
     1.0 │   /                          \
         │  /                            \
         │ /                              \
     0.5 │./                                \
         │                                  \
         │                                   \
    -1.0 │                                    \
         │                                     \
         │                                      \
    -2.0 │                                       \
         │                                        \
         │                                         \
    -3.0 │                                         ./
         │                                           │
         └───────────────────────────────────────────┼──────────
          0.1  0.5  1.0  2.0  5.0                  │
          (-2.3)(-0.7)(0.0)(0.7)(1.6)              y=x

LÉGENDE :
• —— exp(x) : Croissance exponentielle
• /// ln(x) : Croissance logarithmique
• ••• y=x : Diagonale de symétrie

RELATION : exp(ln(x)) = x et ln(exp(x)) = x
```

---

## 🎯 **EXERCICES VISUELS**

### 🧩 **Exercice 1 : Identification de Courbes**

```
IDENTIFIEZ CES COURBES :
═══════════════════════════════════════════════════════════════

COURBE A :     COURBE B :
     │              │
   1 │••••        1 │
     │    •         │   •••
     │      •       │  •
   0 │────────   0 │────────
     │        •     │        •
     │          •   │          •
  -1 │            • │            •
     └────────────  └────────────

COURBE C :     COURBE D :
     │              │
   5 │    •       2 │           •
     │   •          │          •
     │  •           │         •
   0 │────────   0 │────────
     │ •            │        •
     │•             │       •
  -5 │              │      •
     └────────────  └────────────

RÉPONSES :
A: sin(x)    B: cos(x)    C: tan(x)    D: exp(x)
```

### 🧩 **Exercice 2 : Calcul Mental Visuel**

```
CALCULEZ MENTALEMENT :
═══════════════════════════════════════════════════════════════

1. sin(0°) = ?     2. cos(90°) = ?     3. tan(45°) = ?
   │                │                   │
   •                •                   •
   └─ 0°           └─ 90°             └─ 45°

4. sin(180°) = ?   5. cos(0°) = ?      6. tan(0°) = ?
   │                │                   │
   •                •                   •
   └─ 180°         └─ 0°               └─ 0°

RÉPONSES : 0, 0, 1, 0, 1, 0
```

---

## ⚡ **PERFORMANCE ET OPTIMISATION**

### 🏁 **Benchmark : Fonctions Trigonométriques**

```python
print("=== FONCTIONS TRIGONOMÉTRIQUES DE BASE ===")
print("Angles (radians) :", angles)
print("Angles (degrés)  :", np.degrees(angles))

# Fonctions de base
sin_values = np.sin(angles)
cos_values = np.cos(angles)
tan_values = np.tan(angles)

for i, (name, sin_val, cos_val, tan_val) in enumerate(zip(angle_names, sin_values, cos_values, tan_values)):
    print("6")
```

## 🔄 Fonctions Trigonométriques Inverses

### **Arcsin, Arccos, Arctan**

```python
print("=== FONCTIONS TRIGONOMÉTRIQUES INVERSes ===")

# Valeurs de sinus entre -1 et 1
sin_inputs = np.array([0, 0.5, np.sqrt(2)/2, np.sqrt(3)/2, 1.0])
print("Valeurs de sinus :", sin_inputs)

# Fonctions inverses (résultats en radians)
arcsin_results = np.arcsin(sin_inputs)
arccos_results = np.arccos(sin_inputs)
arctan_results = np.arctan(sin_inputs)

print("\nRésultats (en radians) :")
for i, val in enumerate(sin_inputs):
    print("6")

# Conversion en degrés pour lisibilité
print("\nRésultats (en degrés) :")
for i, val in enumerate(sin_inputs):
    print("6")

# Vérifications : les fonctions inverses sont bien inverses
print("\nVérifications (devraient être proches de l'entrée) :")
print("sin(arcsin(x)) :", np.sin(arcsin_results))
print("cos(arccos(x)) :", np.cos(arccos_results))
```

### **Arctan2 : Angle dans le Plan**

```python
print("=== ARCTAN2 : ANGLE DANS LE PLAN ===")

# Points dans le plan
points = np.array([
    [1, 0],    # Axe X positif
    [0, 1],    # Axe Y positif
    [-1, 0],   # Axe X négatif
    [0, -1],   # Axe Y négatif
    [1, 1],    # Premier quadrant
    [-1, 1],   # Deuxième quadrant
    [-1, -1],  # Troisième quadrant
    [1, -1]    # Quatrième quadrant
])

print("Points (x, y) :")
for i, (x, y) in enumerate(points):
    angle_rad = np.arctan2(y, x)
    angle_deg = np.degrees(angle_rad)
    print("6")

# Propriétés importantes d'arctan2
print("\nPropriétés d'arctan2 :")
print("- Résultat entre -π et π (-180° à 180°)")
print("- Gère correctement tous les quadrants")
print("- Plus robuste que arctan(y/x) près des axes")
```

## 🔵 Fonctions Hyperboliques

### **Sinh, Cosh, Tanh**

```python
print("=== FONCTIONS HYPERBOLIQUES ===")

# Valeurs de x
x = np.linspace(-2, 2, 9)
print("Valeurs de x :", x)

# Fonctions hyperboliques
sinh_vals = np.sinh(x)
cosh_vals = np.cosh(x)
tanh_vals = np.tanh(x)

print("\nFonctions hyperboliques :")
for i, val in enumerate(x):
    print("6")

# Identité fondamentale : cosh²(x) - sinh²(x) = 1
identity_check = cosh_vals**2 - sinh_vals**2
print("
Vérification identité cosh² - sinh² = 1 :")
print("Résultats :", identity_check)
print("Proches de 1 :", np.allclose(identity_check, 1.0))

# Lien avec l'exponentielle : cosh(x) = (e^x + e^-x)/2, sinh(x) = (e^x - e^-x)/2
exp_x = np.exp(x)
cosh_manual = (exp_x + 1/exp_x) / 2
sinh_manual = (exp_x - 1/exp_x) / 2

print("
Vérification avec exponentielle :")
print("cosh(x) = (e^x + e^-x)/2 :", np.allclose(cosh_vals, cosh_manual))
print("sinh(x) = (e^x - e^-x)/2 :", np.allclose(sinh_vals, sinh_manual))
```

### **Fonctions Hyperboliques Inverses**

```python
print("=== FONCTIONS HYPERBOLIQUES INVERSes ===")

# Valeurs d'entrée
y_vals = np.array([0, 1, 2, 3, 5])

print("Valeurs d'entrée y :", y_vals)

# Fonctions inverses
arcsinh_vals = np.arcsinh(y_vals)
arccosh_vals = np.arccosh(y_vals + 1)  # arccosh(x) pour x >= 1
arctanh_vals = np.arctanh(np.array([0, 0.3, 0.5, 0.8, 0.9]))  # |x| < 1

print("\nRésultats :")
for i, y in enumerate(y_vals):
    print("6")
    if i < len(arctanh_vals):
        print("6")
```

## ⚡ Fonctions Exponentielles et Logarithmiques

### **Exponentielles : exp, exp2, expm1**

```python
print("=== FONCTIONS EXPONENTIELLES ===")

x = np.array([0, 0.5, 1.0, 2.0, -1.0, -0.5])
print("Valeurs de x :", x)

# Différentes exponentielles
exp_vals = np.exp(x)        # e^x
exp2_vals = np.exp2(x)      # 2^x
expm1_vals = np.expm1(x)    # e^x - 1 (plus précis pour x≈0)

print("\nExponentielles :")
for i, val in enumerate(x):
    print("6")

# expm1 est plus précis pour x proche de 0
x_small = np.array([1e-10, 1e-8, 1e-6, 1e-4, 1e-2])
print("
Précision pour x proche de 0 :")
print("x :", x_small)
print("exp(x) - 1 :", np.exp(x_small) - 1)
print("expm1(x)   :", np.expm1(x_small))
print("Différences :", (np.exp(x_small) - 1) - np.expm1(x_small))
```

### **Logarithmes : log, log2, log10, log1p**

```python
print("=== FONCTIONS LOGARITHMIQUES ===")

x = np.array([0.1, 0.5, 1.0, 2.0, 10.0, 100.0])
print("Valeurs de x :", x)

# Différents logarithmes
log_vals = np.log(x)        # ln(x)
log2_vals = np.log2(x)      # log2(x)
log10_vals = np.log10(x)    # log10(x)
log1p_vals = np.log1p(x)    # ln(1+x) (plus précis pour x≈0)

print("\nLogarithmes :")
for i, val in enumerate(x):
    print("6")

# Propriétés des logarithmes
print("
Propriétés des logarithmes :")
print("ln(xy) = ln(x) + ln(y) :", np.log(x[1] * x[2]), "=", np.log(x[1]) + np.log(x[2]))
print("ln(x^y) = y*ln(x) :", np.log(x[2]**3), "=", 3 * np.log(x[2]))

# log1p est plus précis pour x proche de 0
x_small = np.array([1e-10, 1e-8, 1e-6, 1e-4])
print("
Précision pour x proche de 0 :")
print("x :", x_small)
print("ln(1+x) direct :", np.log(1 + x_small))
print("log1p(x)       :", np.log1p(x_small))
```

## 🎯 Applications Pratiques

### **1️⃣ Génération d'Ondes et Signaux**

```python
print("=== APPLICATION : GÉNÉRATION DE SIGNAUX ===")

# Paramètres
frequence = 2.0  # Hz
duree = 2.0      # secondes
fe = 1000        # fréquence d'échantillonnage

# Temps
t = np.linspace(0, duree, int(fe * duree))

# Différents signaux
sinus = np.sin(2 * np.pi * frequence * t)
cosinus = np.cos(2 * np.pi * frequence * t)

# Signal complexe (pour analyse spectrale)
signal_complexe = np.exp(1j * 2 * np.pi * frequence * t)

print(f"Signal sinusoïdal ({frequence} Hz) :")
print(f"  Durée : {duree} s")
print(f"  Échantillons : {len(t)}")
print(f"  Valeurs (premières 10) : {sinus[:10]}")

# Propriétés
print(f"\nPropriétés du signal :")
print(f"  Moyenne : {np.mean(sinus):.6f} (doit être ≈ 0)")
print(f"  Variance : {np.var(sinus):.6f} (doit être ≈ 0.5)")
print(f"  Valeur efficace : {np.sqrt(np.mean(sinus**2)):.6f}")

# Vérification identité trigonométrique
identity_sin = np.sin(t)**2 + np.cos(t)**2
print(f"\nVérification sin² + cos² = 1 (moyenne) : {np.mean(identity_sin):.10f}")
```

### **2️⃣ Transformations Géométriques**

```python
print("=== APPLICATION : TRANSFORMATIONS GÉOMÉTRIQUES ===")

def rotation_matrix_2d(angle_deg):
    """Matrice de rotation 2D"""
    theta = np.radians(angle_deg)
    return np.array([[np.cos(theta), -np.sin(theta)],
                     [np.sin(theta),  np.cos(theta)]])

def scale_matrix_2d(sx, sy):
    """Matrice de mise à l'échelle"""
    return np.array([[sx, 0],
                     [0,  sy]])

# Points d'un carré
square = np.array([[0, 0], [1, 0], [1, 1], [0, 1], [0, 0]])
print("Carré original :")
for point in square:
    print(f"  ({point[0]}, {point[1]})")

# Rotation de 45 degrés
rot_matrix = rotation_matrix_2d(45)
rotated_square = (rot_matrix @ square.T).T

print("\nCarré après rotation de 45° :")
for point in rotated_square:
    print("6")

# Mise à l'échelle
scale_matrix = scale_matrix_2d(2, 0.5)  # Étirement horizontal, compression verticale
scaled_square = (scale_matrix @ square.T).T

print("\nCarré après mise à l'échelle (2x, 0.5x) :")
for point in scaled_square:
    print("6")

# Combinaison : rotation + mise à l'échelle
combined_transform = rot_matrix @ scale_matrix
transformed_square = (combined_transform @ square.T).T

print("\nCarré après transformation combinée :")
for point in transformed_square:
    print("6")
```

### **3️⃣ Modélisation de Phénomènes Physiques**

```python
print("=== APPLICATION : MODÉLISATION PHYSIQUE ===")

# Oscillateur harmonique amorti
def damped_harmonic_oscillator(t, omega0, gamma, A0):
    """
    Solution de l'équation : ÿ + 2γẏ + ω₀²y = 0
    Avec conditions initiales y(0) = A0, ẏ(0) = 0
    """
    discriminant = gamma**2 - omega0**2

    if discriminant > 0:  # Amortissement fort
        r1 = -gamma + np.sqrt(discriminant)
        r2 = -gamma - np.sqrt(discriminant)
        y = A0 * (np.exp(r1 * t) - np.exp(r2 * t)) / (r1 - r2)
    elif discriminant < 0:  # Amortissement faible
        omega = np.sqrt(omega0**2 - gamma**2)
        y = A0 * np.exp(-gamma * t) * np.cos(omega * t)
    else:  # Amortissement critique
        y = A0 * t * np.exp(-gamma * t)

    return y

# Paramètres
t = np.linspace(0, 10, 1000)
omega0 = 2.0  # Fréquence propre
A0 = 1.0      # Amplitude initiale

# Différents niveaux d'amortissement
gamma_weak = 0.1     # Amortissement faible
gamma_critical = 2.0 # Amortissement critique
gamma_strong = 3.0   # Amortissement fort

y_weak = damped_harmonic_oscillator(t, omega0, gamma_weak, A0)
y_critical = damped_harmonic_oscillator(t, omega0, gamma_critical, A0)
y_strong = damped_harmonic_oscillator(t, omega0, gamma_strong, A0)

print("Oscillateur harmonique amorti :")
print(f"Fréquence propre ω₀ = {omega0} rad/s")
print(f"Amplitude initiale A₀ = {A0}")

print("
Statistiques des signaux :")
for name, signal in [("Faible", y_weak), ("Critique", y_critical), ("Fort", y_strong)]:
    print("6")
```

### **4️⃣ Calcul de Champs Électromagnétiques**

```python
print("=== APPLICATION : CHAMPS ÉLECTROMAGNÉTIQUES ===")

def electromagnetic_wave(E0, k, omega, t, z):
    """
    Onde électromagnétique plane
    E(z,t) = E₀ cos(kz - ωt)
    """
    return E0 * np.cos(k * z - omega * t)

# Paramètres
E0 = 1.0        # Amplitude du champ électrique
c = 3e8         # Vitesse de la lumière
frequence = 1e9 # 1 GHz
lambda_wave = c / frequence
k = 2 * np.pi / lambda_wave  # Nombre d'onde
omega = 2 * np.pi * frequence # Fréquence angulaire

# Points d'observation
z = np.linspace(0, lambda_wave, 1000)  # Une longueur d'onde
t = np.linspace(0, 1/frequence, 1000)  # Une période

# Champ à z fixe, t variable
Z, T = np.meshgrid(z, t)
field_vs_time = electromagnetic_wave(E0, k, omega, T, lambda_wave/4)

# Champ à t fixe, z variable
field_vs_position = electromagnetic_wave(E0, k, omega, 0, z)

print("Onde électromagnétique :")
print(f"Fréquence : {frequence/1e9:.1f} GHz")
print(f"Longueur d'onde : {lambda_wave:.2f} m")
print(f"Nombre d'onde k : {k:.2f} rad/m")

print("
Propriétés du champ :")
print(".6f")
print(".6f")
print(f"Valeur efficace : {np.sqrt(np.mean(field_vs_position**2)):.6f}")
print(f"Phase (rad) : {np.angle(field_vs_position[:5])}")
```

## ⚠️ Pièges Courants et Précision

### **Problèmes de Précision Numérique**

```python
print("=== PROBLÈMES DE PRÉCISION ===")

# Problème classique : cancellation catastrophique
x = 1e-8
print(f"x = {x}")

# Mauvaise façon : exp(x) - 1
bad_result = np.exp(x) - 1
print(f"exp(x) - 1 = {bad_result}")

# Bonne façon : expm1(x)
good_result = np.expm1(x)
print(f"expm1(x) = {good_result}")

print(f"Différence relative : {abs(good_result - bad_result) / abs(good_result):.2e}")

# Problème avec les logarithmes
y = 1 + 1e-15
print(f"\ny = 1 + 1e-15 = {y}")

# Mauvaise façon : log(y)
bad_log = np.log(y)
print(f"log(y) = {bad_log}")

# Bonne façon : log1p(y-1)
good_log = np.log1p(y - 1)
print(f"log1p(y-1) = {good_log}")

print(f"log(1+x) - log1p(x) = {bad_log - good_log}")
```

### **Domaines de Définition**

```python
print("=== DOMAINES DE DÉFINITION ===")

# Test des domaines
test_values = np.array([-2, -1, -0.5, 0, 0.5, 1, 2])

print("Valeurs de test :", test_values)

# Fonctions avec restrictions
print("\nDomaines de validité :")

# Arccos : [-1, 1]
valid_arccos = (test_values >= -1) & (test_values <= 1)
print("arccos valide :", test_values[valid_arccos])

# Arctanh : ]-1, 1[
valid_arctanh = (test_values > -1) & (test_values < 1)
print("arctanh valide :", test_values[valid_arctanh])

# Logarithmes : ]0, +∞[
valid_log = test_values > 0
print("logarithmes valides :", test_values[valid_log])

# Arccosh : [1, +∞[
valid_arccosh = test_values >= 1
print("arccosh valide :", test_values[valid_arccosh])

# Gestion des erreurs
print("\nGestion des erreurs :")
try:
    result = np.arccos(2)  # Hors domaine
    print("Erreur non détectée")
except ValueError as e:
    print(f"Erreur détectée : {e}")

# Avec gestion silencieuse (NaN)
result_nan = np.arccos(2 + 0j)  # Nombre complexe
print(f"Résultat complexe : {result_nan}")
```

## 🚀 Optimisations et Benchmarks

### **Performance des Fonctions Trigonométriques**

```python
print("=== BENCHMARK PERFORMANCE ===")

import time

sizes = [1000, 10000, 100000]

for size in sizes:
    x = np.random.rand(size)

    print(f"\nTaille : {size} éléments")

    # Test sinus
    start = time.time()
    for _ in range(10):
        result = np.sin(x)
    time_sin = (time.time() - start) / 10

    # Test exponentielle
    start = time.time()
    for _ in range(10):
        result = np.exp(x)
    time_exp = (time.time() - start) / 10

    # Test logarithme
    x_pos = x + 1  # Pour éviter log(0)
    start = time.time()
    for _ in range(10):
        result = np.log(x_pos)
    time_log = (time.time() - start) / 10

    print(".6f")
    print(".6f")
    print(".6f")
```

### **Calculs Vectoriels vs Boucles**

```python
print("=== VECTORIEL VS BOUCLES ===")

def trigonometric_loop(angles):
    """Version avec boucle (INEFFICACE)"""
    sin_vals = []
    cos_vals = []
    for angle in angles:
        sin_vals.append(np.sin(angle))
        cos_vals.append(np.cos(angle))
    return np.array(sin_vals), np.array(cos_vals)

def trigonometric_vectorized(angles):
    """Version vectorisée (RECOMMANDÉE)"""
    return np.sin(angles), np.cos(angles)

# Test de performance
test_angles = np.random.rand(10000)

# Version boucle
start = time.time()
sin_loop, cos_loop = trigonometric_loop(test_angles)
time_loop = time.time() - start

# Version vectorisée
start = time.time()
sin_vec, cos_vec = trigonometric_vectorized(test_angles)
time_vec = time.time() - start

print(".4f")
print(".4f")
print(".1f")

# Vérification des résultats
print("Résultats identiques :")
print("Sinus :", np.allclose(sin_loop, sin_vec))
print("Cosinus :", np.allclose(cos_loop, cos_vec))
```

## 🎮 Cas d'Usage Avancés

### **Analyse Harmonique**

```python
print("=== ANALYSE HARMONIQUE ===")

def fourier_series_square_wave(t, n_terms=10):
    """Décomposition en série de Fourier d'une onde carrée"""

    result = np.zeros_like(t)

    for n in range(1, n_terms + 1, 2):  # Nombres impairs seulement
        result += (4 / (np.pi * n)) * np.sin(n * 2 * np.pi * t)

    return result

# Signal carré
t = np.linspace(0, 2, 1000)
square_wave = np.sign(np.sin(2 * np.pi * t))

# Approximation par série de Fourier
fourier_approx_5 = fourier_series_square_wave(t, 5)
fourier_approx_20 = fourier_series_square_wave(t, 20)

print("Analyse harmonique d'une onde carrée :")
print(f"Termes de Fourier : 5 vs 20")

# Erreur quadratique moyenne
mse_5 = np.mean((square_wave - fourier_approx_5)**2)
mse_20 = np.mean((square_wave - fourier_approx_20)**2)

print(".6f")
print(".6f")

# Coefficients spectraux
print("Coefficients spectraux (premiers 10) :")
for n in range(1, 11):
    if n % 2 == 1:  # Nombres impairs
        coeff = 4 / (np.pi * n)
        print(".6f")
    else:
        print(".6f")
```

### **Propagation d'Ondes**

```python
print("=== PROPAGATION D'ONDES ===")

def wave_equation_solution(x, t, c=1.0, k=2*np.pi):
    """Solution de l'équation des ondes : ∂²u/∂t² = c²∂²u/∂x²"""

    # Solution analytique : u(x,t) = f(x - ct) + g(x + ct)
    # Ici : onde progressive sinusoïdale

    # Onde vers la droite
    wave_right = np.sin(k * (x - c * t))

    # Onde vers la gauche
    wave_left = np.sin(k * (x + c * t))

    # Superposition
    total_wave = wave_right + 0.5 * wave_left

    return total_wave, wave_right, wave_left

# Paramètres
x = np.linspace(0, 10, 1000)
t_values = [0, 0.5, 1.0, 1.5]

print("Propagation d'ondes :")
print(f"Domaine spatial : x ∈ [{x[0]}, {x[-1]}]")
print(f"Vitesse c = 1.0")
print(f"Nombre d'onde k = {2*np.pi:.2f}")

for t in t_values:
    total, right, left = wave_equation_solution(x, t)

    # Propriétés
    energy = np.mean(total**2)  # Énergie moyenne
    amplitude_max = np.max(np.abs(total))

    print("6")

# Conservation de l'énergie
t1, t2 = 0, 2
wave1 = wave_equation_solution(x, t1)[0]
wave2 = wave_equation_solution(x, t2)[0]

energy1 = np.mean(wave1**2)
energy2 = np.mean(wave2**2)

print("
Conservation de l'énergie :")
print(".6f")
print(".6f")
print(".6f")
```

---

## 🎯 GUIDE DE CHOIX : Quelle Fonction Utiliser ?

### **Choisissez les fonctions trigonométriques si :**
- Vous travaillez avec des angles et des rotations
- Vous analysez des signaux périodiques
- Vous faites des transformations géométriques
- Vous modélisez des phénomènes ondulatoires

### **Choisissez les fonctions hyperboliques si :**
- Vous résolvez des équations différentielles
- Vous travaillez avec des coordonnées hyperboliques
- Vous modélisez des systèmes physiques non linéaires
- Vous faites des calculs en relativité

### **Choisissez exp/expm1 si :**
- Vous calculez des probabilités (loi normale, Poisson)
- Vous résolvez des équations différentielles
- Vous faites du traitement d'images (contraste)
- Vous avez besoin de précision pour x≈0

### **Choisissez log/log1p si :**
- Vous analysez des données avec large dynamique
- Vous calculez des entropies et divergences
- Vous faites de la compression de données
- Vous avez besoin de précision pour x≈1

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : Angles en Degrés au Lieu de Radians**

```python
# ❌ Angles en degrés (mauvaise pratique)
angle_deg = 90
sin_wrong = np.sin(angle_deg)  # Erreur !
print("sin(90°) avec radians :", np.sin(np.radians(90)))

# ✅ Conversion explicite
sin_correct = np.sin(np.radians(angle_deg))
cos_correct = np.cos(np.radians(angle_deg))

print("Résultats corrects :")
print(f"sin({angle_deg}°) = {sin_correct}")
print(f"cos({angle_deg}°) = {cos_correct}")
```

### **Erreur #2 : Domaine des Fonctions Inverses**

```python
# ❌ Hors domaine
try:
    result = np.arcsin(2)  # |2| > 1
    print("Erreur non détectée")
except ValueError:
    print("arcsin(2) hors domaine [-1, 1]")

# ✅ Vérification du domaine
x = 1.5
if abs(x) <= 1:
    result = np.arcsin(x)
    print(f"arcsin({x}) = {result}")
else:
    print(f"{x} hors domaine pour arcsin")
```

### **Erreur #3 : Précision des Calculs Numériques**

```python
# ❌ Cancellation catastrophique
x = 1e-8
bad_calc = np.exp(x) - 1
good_calc = np.expm1(x)

print("Cancellation catastrophique :")
print(f"exp({x}) - 1 = {bad_calc}")
print(f"expm1({x}) = {good_calc}")
print(f"Erreur relative : {abs(bad_calc - good_calc) / abs(good_calc):.2e}")
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Synthèse de Signaux**

```python
print("=== EXERCICE : SYNTHÈSE DE SIGNAUX ===")

def generate_complex_signal(t, frequencies, amplitudes, phases):
    """Génère un signal complexe à partir de ses harmoniques"""

    signal = np.zeros_like(t)

    for freq, amp, phase in zip(frequencies, amplitudes, phases):
        signal += amp * np.sin(2 * np.pi * freq * t + phase)

    return signal

# Paramètres du signal
t = np.linspace(0, 2, 2000)  # 2 secondes à 1000 Hz

# Harmoniques
frequencies = [1, 3, 5, 7]      # Fréquences (Hz)
amplitudes = [1.0, 0.5, 0.3, 0.1]  # Amplitudes
phases = [0, np.pi/4, np.pi/2, 3*np.pi/4]  # Phases

# Génération du signal
signal = generate_complex_signal(t, frequencies, amplitudes, phases)

print("Signal complexe généré :")
print(f"Durée : {t[-1] - t[0]} s")
print(f"Fréquence d'échantillonnage : {len(t) / (t[-1] - t[0])} Hz")
print(f"Nombre d'harmoniques : {len(frequencies)}")

# Analyse du signal
print("
Analyse spectrale :")
fft_signal = np.fft.fft(signal)
frequencies_fft = np.fft.fftfreq(len(t), t[1] - t[0])

# Puissance spectrale (côté positif seulement)
power_spectrum = np.abs(fft_signal[:len(t)//2])**2
freqs_positive = frequencies_fft[:len(t)//2]

# Trouver les pics spectraux
from scipy.signal import find_peaks
peaks, _ = find_peaks(power_spectrum, height=np.max(power_spectrum)*0.1)

print("Harmoniques détectées :")
for i, peak_idx in enumerate(peaks[:len(frequencies)]):
    freq_detected = freqs_positive[peak_idx]
    power = power_spectrum[peak_idx]
    print(".2f")
```

### **Exercice 2 : Transformations Géométriques 3D**

```python
print("=== EXERCICE : TRANSFORMATIONS 3D ===")

def create_rotation_matrix_3d(axis, angle_deg):
    """Crée une matrice de rotation 3D autour d'un axe"""

    angle = np.radians(angle_deg)
    cos_a = np.cos(angle)
    sin_a = np.sin(angle)

    if axis == 'x':
        return np.array([[1, 0, 0],
                        [0, cos_a, -sin_a],
                        [0, sin_a, cos_a]])
    elif axis == 'y':
        return np.array([[cos_a, 0, sin_a],
                        [0, 1, 0],
                        [-sin_a, 0, cos_a]])
    elif axis == 'z':
        return np.array([[cos_a, -sin_a, 0],
                        [sin_a, cos_a, 0],
                        [0, 0, 1]])

def apply_multiple_transforms(points, transforms):
    """Applique une séquence de transformations"""

    current_points = points.copy()

    for transform_name, transform_matrix in transforms:
        current_points = (transform_matrix @ current_points.T).T
        print(f"Après {transform_name} : centre de gravité = {np.mean(current_points, axis=0)}")

    return current_points

# Cube en 3D
cube_vertices = np.array([
    [0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0],  # Face avant
    [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1]   # Face arrière
])

print("Cube original :")
for i, vertex in enumerate(cube_vertices):
    print(f"  Sommet {i}: {vertex}")

# Séquence de transformations
transforms = [
    ("rotation X 45°", create_rotation_matrix_3d('x', 45)),
    ("rotation Y 30°", create_rotation_matrix_3d('y', 30)),
    ("rotation Z 60°", create_rotation_matrix_3d('z', 60))
]

# Application des transformations
transformed_cube = apply_multiple_transforms(cube_vertices, transforms)

print("
Cube transformé :")
for i, vertex in enumerate(transformed_cube):
    print(".3f")

# Vérifications géométriques
original_center = np.mean(cube_vertices, axis=0)
transformed_center = np.mean(transformed_cube, axis=0)

print("
Propriétés conservées :")
print(".6f")
print(".6f")

# Distances entre sommets (devraient être conservées)
distances_original = []
distances_transformed = []

for i in range(len(cube_vertices)):
    for j in range(i+1, len(cube_vertices)):
        dist_orig = np.linalg.norm(cube_vertices[i] - cube_vertices[j])
        dist_trans = np.linalg.norm(transformed_cube[i] - transformed_cube[j])
        distances_original.append(dist_orig)
        distances_transformed.append(dist_trans)

print(".6f")
print(".6f")
```

### **Exercice 3 : Simulation de Systèmes Dynamiques**

```python
print("=== EXERCICE : SYSTÈMES DYNAMIQUES ===")

def lorenz_attractor(sigma=10, rho=28, beta=8/3, dt=0.01, n_steps=5000):
    """
    Simulation de l'attracteur de Lorenz
    Système : dx/dt = σ(y-x), dy/dt = x(ρ-z)-y, dz/dt = xy-βz
    """

    # Conditions initiales
    x, y, z = 1.0, 1.0, 1.0

    # Historique
    trajectory = [(x, y, z)]

    for _ in range(n_steps):
        # Équations de Lorenz
        dx = sigma * (y - x)
        dy = x * (rho - z) - y
        dz = x * y - beta * z

        # Intégration (méthode d'Euler)
        x += dx * dt
        y += dy * dt
        z += dz * dt

        trajectory.append((x, y, z))

    return np.array(trajectory)

def analyze_trajectory(trajectory):
    """Analyse statistique de la trajectoire"""

    x, y, z = trajectory.T

    print("Analyse de l'attracteur de Lorenz :")
    print(f"Points générés : {len(trajectory)}")
    print(f"Temps de simulation : {len(trajectory) * 0.01} unités")

    print("
Statistiques :")
    for name, data in [("X", x), ("Y", y), ("Z", z)]:
        print("6")

    # Analyse spectrale simple
    print("
Analyse fréquentielle (FFT) :")
    for name, data in [("X", x), ("Y", y), ("Z", z)]:
        fft_data = np.fft.fft(data - np.mean(data))
        freqs = np.fft.fftfreq(len(data), 0.01)

        # Fréquence dominante
        power = np.abs(fft_data)**2
        dominant_freq_idx = np.argmax(power[1:len(power)//2]) + 1
        dominant_freq = freqs[dominant_freq_idx]

        print(".4f")

    return x, y, z

# Simulation
trajectory = lorenz_attractor()
x_traj, y_traj, z_traj = analyze_trajectory(trajectory)

print("
Propriétés de l'attracteur :")
print("- Système chaotique (dépendant aux conditions initiales)")
print("- Attracteur étrange (géométrie fractale)")
print("- Présence de trois équilibres instables")
print("- Comportement imprévisible à long terme")

# Calcul de la dimension de corrélation approximative
print("
Estimation de la dimension fractale :")
# Méthode simple : exponentielle de Lyapunov approximative
diff_trajectory = np.diff(trajectory, axis=0)
distances = np.linalg.norm(diff_trajectory, axis=1)

# Taux d'expansion/divergence
lyapunov_exp = np.mean(np.log(distances + 1e-10))
print(".4f")
```

---

## 🎉 CONCLUSION

**Les fonctions trigonométriques et exponentielles sont les piliers des calculs mathématiques en NumPy.** Elles permettent de modéliser des phénomènes périodiques, exponentiels et hyperboliques avec une efficacité remarquable.

**Règle d'or :**
- **Utilisez toujours des radians** pour les fonctions trigonométriques
- **Préférez expm1/log1p** pour les calculs de précision près de 0
- **Vérifiez les domaines de définition** des fonctions inverses
- **Exploitez la vectorisation** pour des calculs optimaux

---

## 📋 POINTS CLÉS À RETENIR

### **Fonctions Trigonométriques :**
✅ **np.sin(), np.cos(), np.tan()** : Fonctions de base (radians !)
✅ **np.arcsin(), np.arccos(), np.arctan()** : Fonctions inverses
✅ **np.arctan2(y, x)** : Angle dans le plan (plus robuste)
✅ **Toutes vectorielles** et optimisées

### **Fonctions Hyperboliques :**
✅ **np.sinh(), np.cosh(), np.tanh()** : Fonctions hyperboliques
✅ **np.arcsinh(), np.arccosh(), np.arctanh()** : Fonctions inverses
✅ **Identité cosh² - sinh² = 1** toujours vérifiée
✅ **Liées aux exponentielles** : cosh(x) = (e^x + e^-x)/2

### **Fonctions Exponentielles :**
✅ **np.exp(x)** : e^x (usage général)
✅ **np.exp2(x)** : 2^x (informatique)
✅ **np.expm1(x)** : e^x - 1 (précision x≈0)
✅ **Toutes vectorielles** et rapides

### **Fonctions Logarithmiques :**
✅ **np.log(x)** : ln(x) (naturel)
✅ **np.log2(x), np.log10(x)** : Autres bases
✅ **np.log1p(x)** : ln(1+x) (précision x≈0)
✅ **Domaine ]0, +∞[** pour toutes

### **Applications :**
✅ **Signaux périodiques** : sin, cos pour ondes
✅ **Transformations géométriques** : rotations, échelles
✅ **Phénomènes physiques** : oscillateurs, ondes
✅ **Analyse spectrale** : FFT, séries de Fourier
✅ **Systèmes dynamiques** : attracteurs, chaos

### **Précision et Performance :**
✅ **Vectorisation automatique** : 10-100x plus rapide que les boucles
✅ **Précision IEEE 754** : double précision par défaut
✅ **Fonctions spéciales** : expm1, log1p pour la précision
✅ **Optimisations BLAS** : accélérations matérielles

### **Bonnes Pratiques :**
✅ **Vérifier les unités** : radians vs degrés
✅ **Valider les domaines** : surtout pour les inverses
✅ **Utiliser les fonctions spéciales** : expm1, log1p
✅ **Exploiter la vectorisation** : éviter les boucles explicites
✅ **Gérer les erreurs numériques** : cancellation catastrophique
