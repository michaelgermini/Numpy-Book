# 6.1 Mesures de tendance centrale : Le cœur des données

## 📊 **Introduction : Comprendre le centre des données**

### 🎯 **Pourquoi la tendance centrale ?**

Imaginez que vous êtes un **médecin** analysant les températures de patients. Vous ne regardez pas chaque température individuellement, vous cherchez la **température moyenne** pour évaluer l'état général.

**Les mesures de tendance centrale vous donnent le "cœur" de vos données :**
- **Moyenne** : Valeur "équilibrée" de l'ensemble
- **Médiane** : Valeur du milieu quand triée
- **Mode** : Valeur la plus fréquente

```python
# 🩺 ANALOGIE VISUELLE
print("=== ANALOGIE DU MÉDECIN ===")
print("Températures individuelles : [36.5, 37.2, 36.8, 38.1, 37.0]")
print("Température moyenne       : 37.1°C (état général)")
print("Température médiane       : 37.0°C (valeur centrale)")
print("Température la plus fréquente : 37.0°C (mode)")
print()
print("UNE VALEUR RÉSUME L'ÉTAT DE TOUS LES PATIENTS !")
```

---

## 📊 **VISUALISATIONS ASCII DES DISTRIBUTIONS**

### 📈 **Histogramme ASCII - Distribution des Notes**

```
HISTOGRAMME DES NOTES D'ÉTUDIANTS
═══════════════════════════════════════════════════════════════

Notes : [12, 15, 8, 18, 14, 16, 10, 13, 17, 11, 15, 9, 14, 16, 12]

      20 │
         │
      15 │               ███
         │               ███  ███
      10 │      ███      ███  ███     ███
         │      ███  ███ ███  ███  ███ ███
       5 │  ███ ███  ███ ███  ███  ███ ███
         │  ███ ███  ███ ███  ███  ███ ███
       0 │────────────────────────────────────────────────
          6  7  8  9 10 11 12 13 14 15 16 17 18 19 20

LÉGENDE :
• Chaque █ représente 1 étudiant
• L'axe X montre les intervalles de notes
• L'axe Y montre le nombre d'étudiants

ANALYSE :
• Note la plus fréquente : 12-13 (3 étudiants)
• Répartition : Plutôt équilibrée autour de 12-16
• Valeurs extrêmes : 8 et 18
```

### 📦 **Boxplot ASCII - Distribution des Salaires**

```
BOXPLOT DES SALAIRES ANNUELS (en milliers €)
═══════════════════════════════════════════════════════════════

Salaires : [35, 42, 38, 55, 47, 39, 41, 58, 36, 44, 52, 40, 37, 49, 43]

   60 │     │
      │     │
   55 │     │                     ● (58k€ - valeur aberrante)
      │     │
   50 │     │                ┌─────┐
      │     │                │     │
   45 │     │           ┌────┼─────┼────┐
      │     │           │    │  Q3 │    │
   40 │     │      ┌────┼────┼─────┼────┼────┐
      │     │      │    │ Q2 │     │ Q1 │    │
   35 │     │  ●   │    │(43)│     │(39)│    │
      │     │      └────┴────┴─────┴────┴────┘
   30 │
      └─────────────────────────────────────────

LÉGENDE :
• Q1 (25ème percentile) : 39k€
• Q2 (Médiane) : 43k€
• Q3 (75ème percentile) : 47k€
• Boîte : Contient 50% des valeurs centrales
• Moustaches : Étendue des valeurs normales
• ● : Valeur aberrante (outlier)

ANALYSE :
• Salaire médian : 43k€
• 50% des salaires entre 39k€ et 47k€
• Valeur aberrante : 58k€ (très élevé)
```

### 📏 **Échelle des Mesures Visuelles**

```
ÉCHELLE VISUELLE DES MESURES STATISTIQUES
═══════════════════════════════════════════════════════════════

DONNÉES : [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
═══════════════════════════════════════════════════════════════

POSITION SUR UNE DROITE NUMÉRIQUE :
    2    4    6    8   10   12   14   16   18   20
    ├────┼────┼────┼────┼────┼────┼────┼────┼────┤

VALEURS CENTRALES :
──────────────────────────────────────────────────
• MINIMUM   : 2     • MAXIMUM    : 20
• MOYENNE   : 11    • MÉDIANE    : 11
• MODE      : N/A   • ÉTENDUE    : 18

VISUALISATION :
    2═══════════════════════════════11═══════════════════════════════20
    ↑                              ↑↑                              ↑
  MIN                            MEDIAN                           MAX
                               (MOYENNE)

POINTS DE RÉFÉRENCE :
• 25% des valeurs ≤ 6.5      • 75% des valeurs ≤ 15.5
• Valeurs entre 6.5 et 15.5 contiennent 50% des données
```

### 🎯 **Diagramme de Dispersion ASCII**

```
DIAGRAMME DE DISPERSION : TAILLE vs POIDS
═══════════════════════════════════════════════════════════════

Données : 10 personnes
Taille (cm) : [160, 165, 170, 175, 180, 160, 170, 175, 165, 180]
Poids (kg)  : [55,  60,  65,  70,  75,  58,  67,  72,  62,  78]

   80 │
      │                                              ● (180cm, 78kg)
   75 │                                    ● (180cm, 75kg)
      │
   70 │                          ● (175cm, 72kg)
      │                ● (175cm, 70kg)
   65 │          ● (170cm, 67kg)
      │    ● (170cm, 65kg)
   60 │      ● (165cm, 62kg)
      │  ● (165cm, 60kg)
   55 │● (160cm, 58kg)
      │● (160cm, 55kg)
   50 │
      └────────────────────────────────────────────────
        155  160  165  170  175  180  185  190  195

LÉGENDE :
• Chaque ● représente une personne
• Axe X : Taille en cm
• Axe Y : Poids en kg
• Tendance : Plus la taille augmente, plus le poids augmente

CORRÉLATION :
• Coefficient de corrélation ≈ 0.95 (forte corrélation positive)
• Ligne de tendance irait du coin inférieur gauche au coin supérieur droit
```

### 📊 **Courbe de Densité ASCII**

```
COURBE DE DENSITE DE PROBABILITÉ
═══════════════════════════════════════════════════════════════

Distribution normale : moyenne = 50, écart-type = 10
═══════════════════════════════════════════════════════════════

   0.04 │                    •••••
        │                  ••     ••
        │                 •         •
        │                •           •
   0.03 │               •             •
        │              •               •
        │             •                 •
   0.02 │            •                   •
        │           •                     •
        │          •                       •
   0.01 │         •                         •
        │       ••                           ••
        │     ••                               ••
   0.00 │••••                                   ••••────────────────────────────────
         20   30   40   50   60   70   80   90  100
         └────────────────────────────────────────────

LÉGENDE :
• •••••••••••••••••••••••••••••••••••••••••••••••••••••••••••••••
• La courbe représente la densité de probabilité
• Aire sous la courbe = 1 (probabilité totale)
• Centre de la courbe = moyenne (50)
• Largeur de la courbe = écart-type (10)

PROPRIÉTÉS :
• 68% des valeurs entre moyenne ± 1 écart-type (40-60)
• 95% des valeurs entre moyenne ± 2 écarts-types (30-70)
• 99.7% des valeurs entre moyenne ± 3 écarts-types (20-80)
```

---

## 📊 **VISUALISATIONS ASCII DES DISTRIBUTIONS**

### 🧮 **Principe fondamental**

```python
import numpy as np

# Températures de patients
temperatures = np.array([36.5, 37.2, 36.8, 38.1, 37.0, 36.9, 37.5, 36.7])

print("=== CALCUL DE LA MOYENNE ===")
print("Températures individuelles :", temperatures)
print()

# Calcul manuel de la moyenne
somme = temperatures.sum()
nombre_valeurs = len(temperatures)
moyenne_manuelle = somme / nombre_valeurs

print("Somme des températures :", somme)
print("Nombre de valeurs :", nombre_valeurs)
print(".2f"print()

# Calcul avec NumPy
moyenne_numpy = np.mean(temperatures)
print(".2f"print()

print("Calculs identiques :", np.isclose(moyenne_manuelle, moyenne_numpy))
```

---

## 🎯 **PROPRIÉTÉS DE LA MOYENNE**

### ⚖️ **Équilibre parfait**

```python
import numpy as np

# Données de test
valeurs = np.array([2, 4, 6, 8, 10])
moyenne = np.mean(valeurs)

print("=== PROPRIÉTÉ D'ÉQUILIBRE ===")
print("Valeurs :", valeurs)
print("Moyenne :", moyenne)
print()

# Calcul des écarts
ecarts = valeurs - moyenne
print("Écarts à la moyenne :", ecarts)
print("Somme des écarts :", ecarts.sum())
print("Somme des écarts = 0 :", np.isclose(ecarts.sum(), 0))
print()

# Représentation visuelle
print("=== REPRÉSENTATION VISUELLE ===")
for i, val in enumerate(valeurs):
    position = ">" if val > moyenne else "<" if val < moyenne else "="
    print("5.1f")
print("      ↑")
print("   MOYENNE")
```

---

## 📊 **LA MÉDIANE : Valeur centrale**

### 🎯 **Principe : Le milieu du classement**

```python
import numpy as np

# Données de test
donnees_impaires = np.array([1, 3, 5, 7, 9])  # Nombre impair de valeurs
donnees_paires = np.array([1, 3, 5, 7, 9, 11])  # Nombre pair de valeurs

print("=== CALCUL DE LA MÉDIANE ===")
print()

print("DONNÉES IMPAIRES (5 valeurs) :")
print("Valeurs triées :", np.sort(donnees_impaires))
mediane_impaires = np.median(donnees_impaires)
print("Médiane :", mediane_impaires)
print("Position : 3ème valeur (milieu)")
print()

print("DONNÉES PAIRES (6 valeurs) :")
print("Valeurs triées :", np.sort(donnees_paires))
mediane_paires = np.median(donnees_paires)
print("Médiane :", mediane_paires)
print("Position : Moyenne des 3ème et 4ème valeurs")
print("(7 + 9) / 2 =", (7 + 9) / 2)
```

---

## 🔍 **COMPARAISON MOYENNE vs MÉDIANE**

### 🎭 **Influence des valeurs extrêmes**

```python
import numpy as np

# Données normales
salaire_normal = np.array([2500, 2800, 2600, 2700, 2900, 2750, 2650])

# Données avec valeur extrême (PDG)
salaire_extreme = np.array([2500, 2800, 2600, 2700, 2900, 2750, 100000])

print("=== INFLUENCE DES VALEURS EXTRÊMES ===")
print()

print("SALAIRES NORMAUX :")
print("Valeurs :", salaire_normal)
print("Moyenne :.0f"print("Médiane :.0f"print()

print("SALAIRES AVEC PDG :")
print("Valeurs :", salaire_extreme)
print("Moyenne :.0f"print("Médiane :.0f"print()

print("=== ANALYSE ===")
moyenne_normale = np.mean(salaire_normal)
moyenne_extreme = np.mean(salaire_extreme)
mediane_normale = np.median(salaire_normal)
mediane_extreme = np.median(salaire_extreme)

print("La moyenne augmente beaucoup :", moyenne_extreme > moyenne_normale * 2)
print("La médiane reste stable :", np.isclose(mediane_normale, mediane_extreme))
print()
print("CONCLUSION : La médiane est ROBUSTE aux valeurs extrêmes !")
```

---

## 🎲 **LE MODE : Valeur la plus fréquente**

### 🎯 **Principe : Fréquence maximale**

```python
import numpy as np

# Notes d'un examen
notes = np.array([12, 15, 14, 12, 16, 13, 12, 14, 15, 12, 13, 14, 12])

print("=== CALCUL DU MODE ===")
print("Notes obtenues :", notes)
print()

# Comptage des fréquences
valeurs_uniques, frequences = np.unique(notes, return_counts=True)

print("Valeurs uniques :", valeurs_uniques)
print("Fréquences :", frequences)
print()

# Trouver le mode
indice_mode = np.argmax(frequences)
mode = valeurs_uniques[indice_mode]
frequence_mode = frequences[indice_mode]

print("Mode (note la plus fréquente) :", mode)
print("Fréquence du mode :", frequence_mode)
print("Pourcentage :", frequence_mode / len(notes) * 100, "%")
```

---

## 📊 **APPLICATIONS PRATIQUES**

### 🏥 **Exemple 1 : Analyse médicale**

```python
import numpy as np

# Tensions artérielles (systolique)
tensions = np.array([120, 135, 118, 142, 125, 138, 122, 140, 128, 136,
                    124, 139, 121, 137, 126, 141, 123, 138, 127, 135])

print("=== ANALYSE MÉDICALE ===")
print("Tensions artérielles (20 patients) :", tensions)
print()

print("STATISTIQUES CENTRALES :")
print("Moyenne :.1f"print("Médiane :.1f"print("Écart-type :.1f"print()

# Classification des tensions
normale = np.sum((tensions >= 90) & (tensions <= 120))
elevee = np.sum((tensions > 120) & (tensions <= 140))
hypertension = np.sum(tensions > 140)

print("CLASSIFICATION :")
print("Normale (90-120) :", normale, "patients")
print("Élevée (121-140) :", elevee, "patients")
print("Hypertension (>140) :", hypertension, "patients")
```

---

## 📈 **EXEMPLE 2 : ANALYSE COMMERCIALE**

```python
import numpy as np

# Ventes mensuelles (en milliers d'euros)
ventes = np.array([45, 52, 48, 61, 55, 49, 58, 62, 51, 57, 54, 59])

print("=== ANALYSE COMMERCIALE ===")
print("Ventes mensuelles (12 mois) :", ventes)
print()

print("ANALYSE CENTRALE :")
moyenne_ventes = np.mean(ventes)
mediane_ventes = np.median(ventes)

print(".1f"print(".1f"print()

# Performance par rapport à la moyenne
au_dessus_moyenne = np.sum(ventes > moyenne_ventes)
en_dessous_moyenne = np.sum(ventes < moyenne_ventes)

print("PERFORMANCE :")
print("Mois au-dessus de la moyenne :", au_dessus_moyenne)
print("Mois en-dessous de la moyenne :", en_dessous_moyenne)
print()

# Mois record
meilleur_mois = np.argmax(ventes) + 1
pire_mois = np.argmin(ventes) + 1

print("RÉCORDS :")
print("Meilleur mois :", meilleur_mois, "(vente :", ventes[meilleur_mois-1], ")")
print("Pire mois :", pire_mois, "(vente :", ventes[pire_mois-1], ")")
```

---

## ⚖️ **QUAND UTILISER QUOI ?**

### 📋 **Guide de choix**

| **Situation** | **Utilisez** | **Raison** | **Exemple** |
|---------------|-------------|------------|-------------|
| **Données symétriques** | **Moyenne** | Représentative | Notes d'examen normales |
| **Valeurs extrêmes** | **Médiane** | Robuste | Salaires avec PDG |
| **Données qualitatives** | **Mode** | Plus fréquent | Tailles de vêtements |
| **Calculs mathématiques** | **Moyenne** | Propriétés algébriques | Analyses statistiques |
| **Distribution asymétrique** | **Médiane** | Centre réel | Revenus (skewed) |

---

## 🧠 **ANALOGIES VISUELLES**

### 📊 **Représentation graphique**

```
DONNÉES : [2, 4, 6, 8, 10]

MOYENNE ARITHMÉTIQUE :
      6
    ┌─┐
  4 ├─┤ 8
  2 └─┘ 10
      ↑
   MOYENNE
   (somme/5)

MÉDIANE :
  2   4   6   8   10
  ├─┬─┼─┬─┬─┤
        ↑
     MÉDIANE
   (valeur centrale)

MODE :
  2   4   6   8   10
  │   │   │   │   │
      ↑   ↑   ↑   ↑   ↑
   Toutes uniques = PAS DE MODE
```

---

## 🎯 **EXERCICES PRATIQUES**

### 💡 **Exercice 1 : Statistiques scolaires**

```python
import numpy as np

# Notes de 25 élèves
notes_classe = np.array([12, 15, 8, 18, 14, 16, 10, 13, 17, 11,
                        14, 9, 16, 13, 15, 12, 17, 14, 11, 13,
                        16, 15, 12, 18, 10])

print("=== STATISTIQUES SCOLAIRES ===")
print("Notes de la classe :", notes_classe)
print()

print("TENDANCE CENTRALE :")
print("Moyenne de classe :.2f"print("Médiane :", np.median(notes_classe))
print("Note la plus fréquente :", np.argmax(np.bincount(notes_classe)))
print()

# Répartition
excellents = np.sum(notes_classe >= 16)
bien = np.sum((notes_classe >= 14) & (notes_classe < 16))
moyen = np.sum((notes_classe >= 12) & (notes_classe < 14))
insuffisant = np.sum(notes_classe < 12)

print("RÉPARTITION :")
print("Excellents (≥16) :", excellents, "élèves")
print("Bien (14-15) :", bien, "élèves")
print("Moyen (12-13) :", moyen, "élèves")
print("Insuffisant (<12) :", insuffisant, "élèves")
```

---

## ⚡ **PERFORMANCE ET PRÉCISION**

### 🏁 **Comparaison avec Python pur**

```python
import numpy as np
import time
import statistics

# Grandes données de test
TAILLE = 1000000
donnees = np.random.rand(TAILLE) * 100

print("=== COMPARAISON DE PERFORMANCE ===")
print(f"Données : {TAILLE:,} valeurs")
print()

# NumPy
start = time.time()
moyenne_numpy = np.mean(donnees)
mediane_numpy = np.median(donnees)
temps_numpy = time.time() - start

# Python pur
start = time.time()
moyenne_python = sum(donnees) / len(donnees)
mediane_python = statistics.median(donnees)
temps_python = time.time() - start

print("=== RÉSULTATS ===")
print(".4f"print(".4f"print(".1f"print()
print("Précision moyenne :", np.isclose(moyenne_numpy, moyenne_python))
print("Précision médiane :", np.isclose(mediane_numpy, mediane_python))
```

---

## 🚀 **RÉSUMÉ DES MESURES**

### ✅ **Les 3 mesures essentielles :**

1. **📈 MOYENNE** : Valeur équilibrée, sensible aux extrêmes
2. **📊 MÉDIANE** : Valeur centrale, robuste aux extrêmes
3. **🎯 MODE** : Valeur la plus fréquente, pour les catégories

### 🎯 **Prochaines étapes :**
- **Chapitre 6.2** : Mesures de dispersion (variance, écart-type)
- **Chapitre 6.3** : Application par axes
- **Chapitre 7.1** : Manipulation de formes (reshape)

---

**Navigation :** ← [5.2 Arrondis](sous_chapitre_5_2_arrondis_valeurs_absolues.md) | [6.2 Dispersion](sous_chapitre_6_2_mesures_dispersion.md) →

**Tendance centrale maîtrisée !** 📊📈🎯