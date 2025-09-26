# 6.3 Application par axes : L'analyse multidimensionnelle

## 🏢 **Introduction : Analyser par étages**

### 🧠 **Pourquoi les axes sont-ils importants ?**

Imaginez que vous êtes le **gérant d'un immeuble de bureaux** avec 10 étages et 5 bureaux par étage. Vous voulez analyser :

- **Par étage** : Chiffre d'affaires total de chaque étage
- **Par bureau** : Performance de chaque bureau
- **Global** : Performance de tout l'immeuble

**L'axe (axis) vous permet de choisir le "point de vue" de votre analyse !**

```python
# 🏢 ANALOGIE VISUELLE
print("=== ANALOGIE DE L'IMMEUBLE ===")
print("Immeuble 3D : [étages][bureaux][métriques]")
print("Analyse axis=0 : Par étage (moyenne verticale)")
print("Analyse axis=1 : Par bureau (moyenne horizontale)")
print("Analyse axis=2 : Par métrique (moyenne en profondeur)")
print()
print("CHOISISSEZ VOTRE POINT DE VUE D'ANALYSE !")
```

---

## 📊 **PRINCIPE DE BASE : Les dimensions**

### 🎯 **Comprendre les axes dans un tableau**

```python
import numpy as np

# Immeuble de bureaux : [étages, bureaux, métriques]
performance = np.array([
    # Étage 0
    [[120, 85, 95], [135, 92, 88], [142, 95, 91], [138, 89, 93], [128, 91, 87]],
    # Étage 1
    [[115, 88, 92], [142, 96, 89], [149, 93, 95], [133, 87, 90], [126, 94, 86]],
    # Étage 2
    [[118, 91, 94], [139, 94, 92], [145, 97, 96], [136, 92, 91], [129, 93, 88]]
])

print("=== STRUCTURE 3D DE L'IMMEUBLE ===")
print("Shape :", performance.shape)
print("Dimensions : (3 étages, 5 bureaux, 3 métriques)")
print()

# Métriques : [chiffre_affaires, clients, satisfaction]
metriques = ['CA (€)', 'Clients', 'Satisfaction']

# Affichage par étage
for etage in range(performance.shape[0]):
    print(f"ÉTAGE {etage} :")
    for bureau in range(performance.shape[1]):
        print(f"  Bureau {bureau} : {performance[etage, bureau]}")
    print()
```

---

## 📈 **ANALYSE PAR AXES : Les différents points de vue**

### 🎯 **Axe 0 : Analyse verticale (par étages)**

```python
import numpy as np

# Reprise du tableau performance
performance = np.array([
    [[120, 85, 95], [135, 92, 88], [142, 95, 91], [138, 89, 93], [128, 91, 87]],
    [[115, 88, 92], [142, 96, 89], [149, 93, 95], [133, 87, 90], [126, 94, 86]],
    [[118, 91, 94], [139, 94, 92], [145, 97, 96], [136, 92, 91], [129, 93, 88]]
])

print("=== ANALYSE AXE 0 : PAR ÉTAGES ===")
print("axis=0 : Moyenne de tous les bureaux de chaque étage")
print()

# Moyenne par étage (pour chaque métrique)
moyenne_par_etage = np.mean(performance, axis=0)
print("Moyenne par étage (5 bureaux × 3 métriques) :")
print("Shape :", moyenne_par_etage.shape)
for i, metri in enumerate(['CA moyen', 'Clients moyens', 'Satisfaction moyenne']):
    print(f"{metri} : {moyenne_par_etage[:, i]}")
print()

# Total par étage
total_par_etage = np.sum(performance, axis=(1, 2))  # Somme sur bureaux ET métriques
print("Total par étage :", total_par_etage)
print("Étage le plus performant :", np.argmax(total_par_etage))
```

---

## 🏢 **AXE 1 : ANALYSE HORIZONTALE (PAR BUREAUX)**

### 🎯 **Performance par position dans l'étage**

```python
print("=== ANALYSE AXE 1 : PAR BUREAUX ===")
print("axis=1 : Moyenne de tous les étages pour chaque bureau")
print()

# Moyenne par bureau (pour chaque métrique)
moyenne_par_bureau = np.mean(performance, axis=1)
print("Moyenne par bureau (3 étages × 3 métriques) :")
print("Shape :", moyenne_par_bureau.shape)
for i, metri in enumerate(['CA moyen', 'Clients moyens', 'Satisfaction moyenne']):
    print(f"{metri} : {moyenne_par_bureau[:, i]}")
print()

# Classement des bureaux
ca_par_bureau = np.mean(moyenne_par_bureau, axis=1)  # Moyenne des 3 métriques
classement = np.argsort(ca_par_bureau)[::-1]  # Du meilleur au pire
print("Classement des bureaux (par CA moyen) :")
for i, bureau_idx in enumerate(classement):
    print(f"{i+1}. Bureau {bureau_idx} : {ca_par_bureau[bureau_idx]:.1f}")
```

---

## 📊 **AXE 2 : ANALYSE EN PROFONDEUR (PAR MÉTRIQUES)**

### 🎯 **Évolution de chaque métrique**

```python
print("=== ANALYSE AXE 2 : PAR MÉTRIQUES ===")
print("axis=2 : Moyenne de tous les bureaux de tous les étages pour chaque métrique")
print()

# Moyenne par métrique
moyenne_par_metri = np.mean(performance, axis=2)
print("Moyenne par métrique (3 étages × 5 bureaux) :")
print("Shape :", moyenne_par_metri.shape)
print("Chaque valeur = moyenne des 3 métriques pour chaque [étage, bureau]")
print()

# Statistiques globales par métrique
stats_globales = np.mean(performance, axis=(0, 1))  # Moyenne sur tous les étages et bureaux
print("Statistiques globales :")
for i, (metri, valeur) in enumerate(zip(['CA moyen global', 'Clients moyens globaux', 'Satisfaction moyenne globale'], stats_globales)):
    print(f"{metri} : {valeur:.1f}")
```

---

## 🎨 **VISUALISATION DES AXES**

### 🧠 **Représentation mentale 3D**

```
TABLEAU 3D : performance[étages, bureaux, métriques]
            (3, 5, 3)

   Métriques (axis=2) → CA, Clients, Satisfaction
        ↑
   Bureaux (axis=1) → Bureau 0, 1, 2, 3, 4
        ↑
   Étages (axis=0) → Étage 0, 1, 2
        ↑

ANALYSE axis=0 : "Que se passe-t-il à chaque étage ?"
ANALYSE axis=1 : "Que se passe-t-il dans chaque bureau ?"
ANALYSE axis=2 : "Que se passe-t-il pour chaque métrique ?"
```

### 📐 **Schéma 1 : Axe 0 (Analyse verticale)**

```
DONNÉES 3D : (3 étages × 5 bureaux × 3 métriques)
═══════════════════════════════════════════════════════════════

ÉTAGE 0 (axis=0, index=0) :     ┌───┬───┬───┬───┬───┐
                               │120│135│142│138│128│ ← CA
                               ├───┼───┼───┼───┼───┤
                               │ 85│ 92│ 95│ 89│ 91│ ← Clients
                               ├───┼───┼───┼───┼───┤
                               │ 95│ 88│ 91│ 93│ 87│ ← Satisfaction
                               └───┴───┴───┴───┴───┘

ÉTAGE 1 (axis=0, index=1) :     ┌───┬───┬───┬───┬───┐
                               │115│142│149│133│126│
                               ├───┼───┼───┼───┼───┤
                               │ 88│ 96│ 93│ 87│ 94│
                               ├───┼───┼───┼───┼───┤
                               │ 92│ 89│ 95│ 90│ 86│
                               └───┴───┴───┴───┴───┘

ÉTAGE 2 (axis=0, index=2) :     ┌───┬───┬───┬───┬───┐
                               │118│139│145│136│129│
                               ├───┼───┼───┼───┼───┤
                               │ 91│ 94│ 97│ 92│ 93│
                               ├───┼───┼───┼───┼───┤
                               │ 94│ 92│ 96│ 91│ 88│
                               └───┴───┴───┴───┴───┘

OPÉRATION : np.mean(data, axis=0)
RÉSULTAT : (5 bureaux × 3 métriques) - Moyenne de tous les étages
```

### 📐 **Schéma 2 : Axe 1 (Analyse horizontale)**

```
DONNÉES 3D : (3 étages × 5 bureaux × 3 métriques)
═══════════════════════════════════════════════════════════════

BUREAU 0 (axis=1, index=0) :    ┌───┬───┬───┐
                               │120│ 85│ 95│ ← Étage 0
                               ├───┼───┼───┤
                               │115│ 88│ 92│ ← Étage 1
                               ├───┼───┼───┤
                               │118│ 91│ 94│ ← Étage 2
                               └───┴───┴───┘

BUREAU 1 (axis=1, index=1) :    ┌───┬───┬───┐
                               │135│ 92│ 88│
                               ├───┼───┼───┤
                               │142│ 96│ 89│
                               ├───┼───┼───┤
                               │139│ 94│ 92│
                               └───┴───┴───┘

OPÉRATION : np.mean(data, axis=1)
RÉSULTAT : (3 étages × 3 métriques) - Moyenne de tous les bureaux
```

### 📐 **Schéma 3 : Axe 2 (Analyse en profondeur)**

```
DONNÉES 3D : (3 étages × 5 bureaux × 3 métriques)
═══════════════════════════════════════════════════════════════

MÉTRIQUE CA (axis=2, index=0) : ┌───┬───┬───┬───┬───┐
                                │120│135│142│138│128│ ← Étage 0
                                ├───┼───┼───┼───┼───┤
                                │115│142│149│133│126│ ← Étage 1
                                ├───┼───┼───┼───┼───┤
                                │118│139│145│136│129│ ← Étage 2
                                └───┴───┴───┴───┴───┘

MÉTRIQUE Clients (axis=2, index=1) :
                                ┌───┬───┬───┬───┬───┐
                                │ 85│ 92│ 95│ 89│ 91│
                                ├───┼───┼───┼───┼───┤
                                │ 88│ 96│ 93│ 87│ 94│
                                ├───┼───┼───┼───┼───┤
                                │ 91│ 94│ 97│ 92│ 93│
                                └───┴───┴───┴───┴───┘

OPÉRATION : np.mean(data, axis=2)
RÉSULTAT : (3 étages × 5 bureaux) - Moyenne des 3 métriques
```

### 📐 **Schéma 4 : Multi-axes**

```
MULTI-AXES : axis=(0,1) - Moyenne par métrique
═══════════════════════════════════════════════════════════════

DONNÉES : (3 étages × 5 bureaux × 3 métriques)

ÉTAPE 1 : Supprimer axis=0 (étages)
┌───┬───┬───┬───┬───┐     ┌───┬───┬───┬───┬───┐     ┌───┬───┬───┬───┬───┐
│120│135│142│138│128│     │ 85│ 92│ 95│ 89│ 91│     │ 95│ 88│ 91│ 93│ 87│
├───┼───┼───┼───┼───┤     ├───┼───┼───┼───┼───┤     ├───┼───┼───┼───┼───┤
│115│142│149│133│126│  +  │ 88│ 96│ 93│ 87│ 94│  +  │ 92│ 89│ 95│ 90│ 86│
├───┼───┼───┼───┼───┤     ├───┼───┼───┼───┼───┤     ├───┼───┼───┼───┼───┤
│118│139│145│136│129│     │ 91│ 94│ 97│ 92│ 93│     │ 94│ 92│ 96│ 91│ 88│
└───┴───┴───┴───┴───┘     └───┴───┴───┴───┴───┘     └───┴───┴───┴───┴───┘
  CA (axis=2=0)            Clients (axis=2=1)        Satisfaction (axis=2=2)

ÉTAPE 2 : Supprimer axis=1 (bureaux)
┌─────────────────────────────────────────────────────────────────────────┐
│ (120+115+118 + 135+142+139 + 142+149+145 + 138+133+136 + 128+126+129)/15 │
├─────────────────────────────────────────────────────────────────────────┤
│ (85+88+91 + 92+96+94 + 95+93+97 + 89+87+92 + 91+94+93)/15                │
├─────────────────────────────────────────────────────────────────────────┤
│ (95+92+94 + 88+89+92 + 91+95+96 + 93+90+91 + 87+86+88)/15                │
└─────────────────────────────────────────────────────────────────────────┘

RÉSULTAT : (3,) - Moyenne de chaque métrique sur tous étages et bureaux
```

### 📐 **Schéma 5 : Résumé visuel**

```
RÉSUMÉ DES AXES :
═══════════════════════════════════════════════════════════════

DONNÉES ORIGINALES : (3, 5, 3)
═══════════════╦═══════════════════════════════╦═══════════════════════════════
AXIS          │ OPÉRATION                     │ RÉSULTAT
═══════════════╬═══════════════════════════════╬═══════════════════════════════
axis=0        │ np.mean(data, axis=0)         │ (5, 3) - Par bureaux
axis=1        │ np.mean(data, axis=1)         │ (3, 3) - Par étages
axis=2        │ np.mean(data, axis=2)         │ (3, 5) - Par métriques
axis=(0,1)    │ np.mean(data, axis=(0,1))    │ (3,) - Par métriques seulement
axis=(1,2)    │ np.mean(data, axis=(1,2))    │ (3,) - Par étages seulement
axis=(0,1,2)  │ np.mean(data, axis=(0,1,2)) │ () - Valeur scalaire

LÉGENDE :
• axis=0 : Supprime la première dimension
• axis=1 : Supprime la deuxième dimension
• axis=2 : Supprime la troisième dimension
• Multi-axis : Supprime plusieurs dimensions simultanément
```

### 🧠 **Représentation mentale 3D**

```
TABLEAU 3D : performance[étages, bureaux, métriques]
            (3, 5, 3)

   Métriques (axis=2) → CA, Clients, Satisfaction
        ↑
   Bureaux (axis=1) → Bureau 0, 1, 2, 3, 4
        ↑
   Étages (axis=0) → Étage 0, 1, 2
        ↑

ANALYSE axis=0 : "Que se passe-t-il à chaque étage ?"
ANALYSE axis=1 : "Que se passe-t-il dans chaque bureau ?"
ANALYSE axis=2 : "Que se passe-t-il pour chaque métrique ?"
```

---

## 📈 **APPLICATIONS AVANCÉES**

### 🏥 **Exemple 1 : Analyse hospitalière**

```python
import numpy as np

# Hôpital : [services, chambres, mesures]
# Mesures : [température, tension, fréquence_cardiaque]
hopital = np.random.rand(4, 20, 3) * np.array([5, 40, 30]) + np.array([36, 80, 60])

print("=== ANALYSE HOSPITALIÈRE ===")
print("Structure : 4 services × 20 chambres × 3 mesures")
print("Mesures : Température(°C), Tension(mmHg), Fréquence(cardiaque)")
print()

# Analyse par service (axis=1 : moyenne sur chambres)
moyenne_par_service = np.mean(hopital, axis=1)
print("Moyenne par service (4×3) :")
print("Service 0 :", moyenne_par_service[0])
print("Service 1 :", moyenne_par_service[1])
print()

# Température moyenne par chambre (axis=2 : moyenne sur mesures)
temp_par_chambre = np.mean(hopital, axis=2)
print("Température par chambre (4×20) :")
print("Premières chambres service 0 :", temp_par_chambre[0, :5])
print()

# Patients critiques (température > 38°C)
temp_par_patient = hopital[:, :, 0]  # Température seulement
critiques = np.sum(temp_par_patient > 38, axis=1)  # Par service
print("Patients critiques par service :", critiques)
```

---

## 📊 **EXEMPLE 2 : ANALYSE COMMERCIALE**

```python
import numpy as np

# Magasin : [magasins, rayons, produits, métriques]
# Métriques : [ventes, stock, satisfaction]
ventes = np.random.rand(5, 8, 10, 3) * np.array([1000, 50, 5]) + np.array([500, 25, 3])

print("=== ANALYSE COMMERCIALE ===")
print("Structure : 5 magasins × 8 rayons × 10 produits × 3 métriques")
print()

# Analyse par magasin (axis=(1,2) : moyenne sur rayons et produits)
moyenne_par_magasin = np.mean(ventes, axis=(1, 2))
print("Moyenne par magasin (5×3) :")
for i in range(5):
    print(f"Magasin {i} : Ventes={moyenne_par_magasin[i,0]:.0f}, Stock={moyenne_par_magasin[i,1]:.0f}, Satisfaction={moyenne_par_magasin[i,2]:.1f}")
print()

# Meilleur rayon par magasin (axis=2 : moyenne sur produits)
moyenne_rayons = np.mean(ventes, axis=2)
meilleur_rayon = np.argmax(moyenne_rayons[:, :, 0], axis=1)  # Par ventes
print("Meilleur rayon par magasin (par ventes) :")
for i in range(5):
    print(f"Magasin {i} : Rayon {meilleur_rayon[i]}")
print()

# Produit le plus rentable globalement
rentabilite = ventes[:, :, :, 0] / ventes[:, :, :, 1]  # Ventes / Stock
produit_top = np.unravel_index(np.argmax(rentabilite), rentabilite.shape)
print(f"Produit le plus rentable : Magasin {produit_top[0]}, Rayon {produit_top[1]}, Produit {produit_top[2]}")
```

---

## ⚡ **PERFORMANCE ET OPTIMISATION**

### 🏁 **Comparaison avec boucles**

```python
import numpy as np
import time

# Données de test
data = np.random.rand(100, 50, 20)

print("=== COMPARAISON PERFORMANCE ===")
print("Données : 100×50×20 =", data.size, "éléments")
print()

# Version NumPy avec axis
start = time.time()
resultat_numpy = np.mean(data, axis=1)
temps_numpy = time.time() - start

# Version boucle équivalente
start = time.time()
resultat_boucle = np.zeros((data.shape[0], data.shape[2]))
for i in range(data.shape[0]):
    for k in range(data.shape[2]):
        resultat_boucle[i, k] = np.mean(data[i, :, k])
temps_boucle = time.time() - start

print("=== RÉSULTATS ===")
print(".4f"print(".4f"print(".1f"print("Résultats identiques :", np.allclose(resultat_numpy, resultat_boucle))
```

---

## 🎯 **RÈGLES D'OR POUR LES AXES**

### ✅ **Bonnes pratiques**

```python
import numpy as np

arr = np.random.rand(3, 4, 5)  # Tableau 3D

print("=== RÈGLES POUR LES AXES ===")
print("Tableau shape :", arr.shape)
print()

# Règle 1 : L'axe correspond à la dimension que vous "supprimez"
print("axis=0 : Supprime dimension 0, résultat shape :", np.mean(arr, axis=0).shape)
print("axis=1 : Supprime dimension 1, résultat shape :", np.mean(arr, axis=1).shape)
print("axis=2 : Supprime dimension 2, résultat shape :", np.mean(arr, axis=2).shape)
print()

# Règle 2 : Plusieurs axes entre parenthèses
print("axis=(0,1) : Supprime dimensions 0 et 1 :", np.mean(arr, axis=(0,1)).shape)
print("axis=(1,2) : Supprime dimensions 1 et 2 :", np.mean(arr, axis=(1,2)).shape)
print()

# Règle 3 : Axe négatif = compter depuis la fin
print("axis=-1 : Dernière dimension :", np.mean(arr, axis=-1).shape)
print("axis=-2 : Avant-dernière dimension :", np.mean(arr, axis=-2).shape)
```

---

## 🎨 **EXERCICES PRATIQUES**

### 💡 **Exercice 1 : Analyse temporelle**

```python
import numpy as np

# Données temporelles : [années, mois, indicateurs]
economie = np.random.rand(5, 12, 4) * np.array([100, 10, 5, 1000]) + np.array([50, 2, 1, 500])

print("=== ANALYSE TEMPORELLE ===")
print("Structure : 5 années × 12 mois × 4 indicateurs")
print("Indicateurs : PIB, Inflation, Chômage, Exportations")
print()

# Évolution annuelle (axis=1 : moyenne sur mois)
evolution_annuelle = np.mean(economie, axis=1)
print("Évolution annuelle (5×4) :")
annees = [2019, 2020, 2021, 2022, 2023]
for i, annee in enumerate(annees):
    print(f"{annee} : PIB={evolution_annuelle[i,0]:.0f}, Inflation={evolution_annuelle[i,1]:.1f}%")
print()

# Indicateur le plus variable (axis=0 : moyenne sur années)
variabilite = np.std(economie, axis=0)
indicateur_variable = np.argmax(np.mean(variabilite, axis=0))
indicateurs = ['PIB', 'Inflation', 'Chômage', 'Exportations']
print(f"Indicateur le plus variable : {indicateurs[indicateur_variable]}")
```

---

## 🚀 **RÉSUMÉ DES AXES**

### ✅ **Les concepts clés :**

1. **📊 AXE 0** : Analyse verticale (première dimension)
2. **🏢 AXE 1** : Analyse horizontale (deuxième dimension)
3. **📈 AXE 2** : Analyse en profondeur (troisième dimension)
4. **🎯 MULTI-AXES** : Combinaisons pour analyses complexes
5. **⚡ PERFORMANCE** : Calculs vectorisés ultra-rapides

### 🎯 **Prochaines étapes :**
- **Chapitre 7.1** : Reshape et flatten
- **Chapitre 7.2** : Concaténation et stacking
- **Chapitre 7.3** : Split et tiling

---

**Navigation :** ← [6.2 Dispersion](sous_chapitre_6_2_mesures_dispersion.md) | [7.1 Reshape](sous_chapitre_7_1_reshape_flatten.md) →

**Axes maîtrisés !** 🏢📊📈