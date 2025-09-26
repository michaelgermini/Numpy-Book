# 6.2 Mesures de dispersion : L'étalement des données

## 📏 **Introduction : Mesurer la variabilité**

### 🎯 **Pourquoi la dispersion est-elle importante ?**

Imaginez que vous êtes un **ingénieur qualité** contrôlant des pièces mécaniques. La moyenne vous dit la taille "typique", mais la dispersion vous dit la **qualité de la production** :

- **Dispersion faible** = Production précise et constante
- **Dispersion élevée** = Production variable, problèmes de qualité

**Les mesures de dispersion quantifient l'"étalement" de vos données autour de la tendance centrale.**

```python
# 🔧 ANALOGIE VISUELLE
print("=== ANALOGIE DE L'INGÉNIEUR QUALITÉ ===")
print("Pièces mesurées : [10.0, 10.1, 9.9, 10.2, 10.0] cm")
print("Moyenne : 10.04 cm (taille typique)")
print("Écart-type : 0.1 cm (qualité de production)")
print()
print("PETITE DISPERSION = BONNE QUALITÉ DE PRODUCTION")
print("GRANDE DISPERSION = PROBLÈMES DE PRODUCTION")
```

---

## 📏 **L'ÉTENDUE : Mesure simple**

### 📊 **Principe : Distance entre extrêmes**

```python
import numpy as np

# Diamètres de pièces (en mm)
diametres = np.array([9.8, 10.1, 9.9, 10.3, 9.7, 10.0, 10.2, 9.8, 10.1, 9.9])

print("=== CALCUL DE L'ÉTENDUE ===")
print("Diamètres mesurés :", diametres)
print()

# Calcul de l'étendue
valeur_min = np.min(diametres)
valeur_max = np.max(diametres)
etendue = valeur_max - valeur_min

print("Valeur minimale :", valeur_min, "mm")
print("Valeur maximale :", valeur_max, "mm")
print("Étendue :", etendue, "mm")
print()

# Interprétation
tolerance = 0.2  # Tolérance de ±0.2mm autour de 10.0mm
if etendue <= 2 * tolerance:
    print("✅ QUALITÉ : Production dans les tolérances")
else:
    print("❌ PROBLÈME : Production hors tolérances")
```

---

## 🎯 **LA VARIANCE : Dispersion au carré**

### 📐 **Principe : Moyenne des écarts au carré**

```python
import numpy as np

# Notes d'un examen
notes = np.array([12, 15, 14, 13, 16, 11, 14, 15, 13, 12])

print("=== CALCUL DE LA VARIANCE ===")
print("Notes obtenues :", notes)
print()

# Calcul étape par étape
moyenne = np.mean(notes)
ecarts = notes - moyenne
ecarts_carres = ecarts ** 2
variance = np.mean(ecarts_carres)

print("Moyenne des notes :", moyenne)
print("Écarts à la moyenne :", ecarts)
print("Écarts au carré :", ecarts_carres)
print("Variance :", variance)
print()

# Variance avec NumPy
variance_numpy = np.var(notes)
print("Variance (NumPy) :", variance_numpy)
print("Calculs identiques :", np.isclose(variance, variance_numpy))
```

---

## 📏 **L'ÉCART-TYPE : Racine de la variance**

### 🎯 **Principe : Dispersion dans les mêmes unités**

```python
import numpy as np

# Temps de réponse d'un système (en millisecondes)
temps_reponse = np.array([120, 135, 118, 142, 125, 138, 122, 140, 128, 136])

print("=== CALCUL DE L'ÉCART-TYPE ===")
print("Temps de réponse (ms) :", temps_reponse)
print()

# Calcul de l'écart-type
variance = np.var(temps_reponse)
ecart_type = np.sqrt(variance)

print("Variance :", variance, "ms²")
print("Écart-type :", ecart_type, "ms")
print()

# Interprétation de la performance
moyenne = np.mean(temps_reponse)
print("ANALYSE DE PERFORMANCE :")
print(".1f"print(".1f"print()

if ecart_type < 10:
    print("✅ PERFORMANCE : Système stable et prévisible")
elif ecart_type < 20:
    print("⚠️ PERFORMANCE : Système avec variations modérées")
else:
    print("❌ PERFORMANCE : Système instable et imprévisible")
```

---

## 📊 **LES QUARTILES ET L'IQR**

### 🎯 **Principe : Divisions en quatre parties**

```python
import numpy as np

# Revenus annuels (en milliers d'euros)
revenus = np.array([35, 42, 38, 55, 48, 41, 52, 39, 45, 58, 37, 51, 44, 49, 43])

print("=== CALCUL DES QUARTILES ===")
print("Revenus (k€) :", np.sort(revenus))
print()

# Calcul des quartiles
q1 = np.percentile(revenus, 25)  # 1er quartile (25ème percentile)
q2 = np.percentile(revenus, 50)  # 2ème quartile = médiane
q3 = np.percentile(revenus, 75)  # 3ème quartile (75ème percentile)

print("Quartiles :")
print(".1f"print(".1f"print(".1f"print()

# Intervalle interquartile (IQR)
iqr = q3 - q1
print("Intervalle interquartile (IQR) :", iqr)
print()

# Analyse de la distribution
print("ANALYSE DE DISTRIBUTION :")
print(".1f"print(".1f"print(".1f"print(".1f"print()
```

---

## 🎭 **COMPARAISON DES MESURES**

### 📊 **Tableau comparatif**

| **Mesure** | **Formule** | **Unité** | **Interprétation** | **Robustesse** |
|------------|-------------|-----------|-------------------|----------------|
| **Étendue** | max - min | Même que données | Dispersion totale | ❌ Sensible aux extrêmes |
| **Variance** | Moyenne(écarts²) | Carré des données | Dispersion au carré | ❌ Sensible aux extrêmes |
| **Écart-type** | √variance | Même que données | Dispersion standard | ❌ Sensible aux extrêmes |
| **IQR** | Q3 - Q1 | Même que données | Dispersion centrale | ✅ Robuste aux extrêmes |

---

## 🧪 **APPLICATIONS PRATIQUES**

### 🏥 **Exemple 1 : Contrôle qualité médical**

```python
import numpy as np

# Taux de glucose (en mmol/L) pour 20 patients diabétiques
glucose = np.array([6.2, 7.1, 5.8, 8.3, 6.9, 7.4, 6.1, 7.8, 5.9, 7.2,
                   6.5, 8.1, 6.8, 7.6, 6.3, 7.9, 6.0, 7.3, 6.7, 7.5])

print("=== CONTRÔLE QUALITÉ MÉDICAL ===")
print("Taux de glucose (20 patients) :", glucose)
print()

# Analyse statistique
moyenne = np.mean(glucose)
ecart_type = np.std(glucose)
coefficient_variation = (ecart_type / moyenne) * 100

print("STATISTIQUES :")
print(".2f"print(".2f"print(".1f"print()

# Évaluation du contrôle
if coefficient_variation < 10:
    print("✅ CONTRÔLE : Excellent (variabilité < 10%)")
elif coefficient_variation < 20:
    print("⚠️ CONTRÔLE : Acceptable (variabilité 10-20%)")
else:
    print("❌ CONTRÔLE : Insuffisant (variabilité > 20%)")

# Patients hors normes
norme_min, norme_max = 4.4, 7.2
hors_normes = np.sum((glucose < norme_min) | (glucose > norme_max))
print(f"Patients hors normes : {hors_normes}/20")
```

---

## 📈 **EXEMPLE 2 : ANALYSE FINANCIÈRE**

```python
import numpy as np

# Rendements quotidiens d'une action (%)
rendements = np.array([1.2, -0.8, 2.1, -1.5, 0.9, 1.8, -0.3, 1.4,
                      -2.1, 0.7, 1.6, -0.9, 2.3, -1.2, 0.5])

print("=== ANALYSE FINANCIÈRE ===")
print("Rendements quotidiens (%) :", rendements)
print()

# Mesures de dispersion
moyenne_rendement = np.mean(rendements)
volatilite = np.std(rendements)  # Écart-type des rendements
etendue_rendements = np.max(rendements) - np.min(rendements)

print("ANALYSE DE RISQUE :")
print(".2f"print(".2f"print(".2f"print()

# Évaluation du risque
if volatilite < 1.0:
    print("✅ RISQUE : Faible volatilité (marché stable)")
elif volatilite < 2.0:
    print("⚠️ RISQUE : Volatilité modérée")
else:
    print("❌ RISQUE : Forte volatilité (marché instable)")

# Jours de pertes
jours_pertes = np.sum(rendements < 0)
pourcentage_pertes = (jours_pertes / len(rendements)) * 100
print(".1f"print()

# Performance ajustée au risque (Sharpe ratio simplifié)
ratio_sharpe = moyenne_rendement / volatilite if volatilite > 0 else 0
print(".3f")
```

---

## 📊 **STATISTIQUES PAR GROUPES**

### 🎯 **Analyse comparative**

```python
import numpy as np

# Notes de deux classes
classe_a = np.array([14, 16, 13, 15, 17, 12, 14, 16, 15, 13])
classe_b = np.array([18, 19, 17, 20, 18, 16, 19, 17, 18, 20])

print("=== COMPARAISON DE GROUPES ===")
print("Classe A :", classe_a)
print("Classe B :", classe_b)
print()

print("STATISTIQUES DE DISPERSION :")
print("Classe A - Écart-type :.2f"print("Classe B - Écart-type :.2f"print()
print("Classe A - Variance :.2f"print("Classe B - Variance :.2f"print()
print("Classe A - Étendue :.1f"print("Classe B - Étendue :.1f"print()

# Test de comparaison
diff_ecart_type = np.std(classe_b) - np.std(classe_a)
if diff_ecart_type > 0:
    print("Classe B plus homogène que Classe A")
else:
    print("Classe A plus homogène que Classe B")
```

---

## 🎨 **VISUALISATION DE LA DISPERSION**

### 📊 **Représentation graphique**

```
DONNÉES : [10, 12, 15, 18, 20]
MOYENNE : 15

REPRÉSENTATION AVEC ÉCARTS :
  10    12    15    18    20
   │     │     │     │     │
   └─────┼─────┼─────┼─────┼─────
         └─────┼─────┼─────┘
               └─────┼─────┘
                     └───

ÉCART-TYPE ≈ 3.8
INTERPRÉTATION : Valeurs réparties autour de la moyenne
```

---

## ⚠️ **PIÈGES ET BONNES PRATIQUES**

### 🚨 **Piège #1 : Échantillon vs Population**

```python
import numpy as np

# Échantillon de données
donnees = np.array([12, 15, 14, 13, 16, 11, 14, 15, 13, 12])

print("=== PIÈGE : ÉCHANTILLON vs POPULATION ===")
print("Données échantillon :", donnees)
print()

# Variance d'échantillon (divisée par n-1)
variance_echantillon = np.var(donnees, ddof=1)  # ddof=1 pour échantillon
variance_population = np.var(donnees, ddof=0)  # ddof=0 pour population

print("Variance échantillon :", variance_echantillon)
print("Variance population :", variance_population)
print("Différence :", variance_population - variance_echantillon)
print()

# Bonne pratique : toujours préciser le contexte
print("CONSEIL : Utilisez ddof=1 pour les échantillons")
print("         Utilisez ddof=0 seulement si vous avez TOUTES les données")
```

---

## 🎯 **GUIDE DE CHOIX DES MESURES**

### 📋 **Quand utiliser quelle mesure ?**

| **Objectif** | **Mesure recommandée** | **Exemple d'usage** |
|--------------|------------------------|-------------------|
| **Dispersion simple** | Étendue | Tolérances de fabrication |
| **Dispersion statistique** | Écart-type | Performance système |
| **Dispersion robuste** | IQR | Revenus (avec valeurs extrêmes) |
| **Analyse risque** | Variance/Écart-type | Finance, qualité |
| **Comparaison groupes** | Coefficient de variation | Tests comparatifs |

---

## 🚀 **RÉSUMÉ DES MESURES DE DISPERSION**

### ✅ **Les mesures essentielles :**

1. **📏 ÉTENDUE** : Distance entre min et max (simple mais sensible)
2. **📊 VARIANCE** : Moyenne des écarts au carré (base statistique)
3. **📏 ÉCART-TYPE** : Racine de la variance (même unité que données)
4. **📈 IQR** : Intervalle interquartile (robuste aux extrêmes)

### 🎯 **Prochaines étapes :**
- **Chapitre 6.3** : Application par axes (axis parameter)
- **Chapitre 7.1** : Reshape et flatten
- **Chapitre 7.2** : Concaténation et stacking

---

**Navigation :** ← [6.1 Tendance centrale](sous_chapitre_6_1_mesures_tendance_centrale.md) | [6.3 Application par axes](sous_chapitre_6_3_application_axes.md) →

**Dispersion maîtrisée !** 📏📊📈