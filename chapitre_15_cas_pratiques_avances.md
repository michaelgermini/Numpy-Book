# Chapitre 15 : Cas Pratiques Avancés

## 🎯 **INTRODUCTION AU CHAPITRE 15**

### 🧠 **Pourquoi les cas pratiques avancés ?**

**Ce chapitre est le couronnement de votre apprentissage de NumPy.** Il transforme les concepts théoriques des chapitres précédents en applications concrètes et sophistiquées.

**Vous allez découvrir comment NumPy :**
- 🚀 **Résout des problèmes complexes** du monde réel
- 🎯 **S'intègre dans des workflows avancés** de data science
- ⚡ **Optimise les performances** pour les gros volumes de données
- 🌟 **Collabore avec d'autres bibliothèques** (SciPy, scikit-learn, etc.)
- 📈 **Évolue vers des applications professionnelles**

---

## 📚 **DÉFINITIONS FONDAMENTALES DES APPLICATIONS AVANCÉES**

### 🎯 **Traitement d'Images : Définition Complète**

```
TRAITEMENT D'IMAGES AVEC NUMPY : SCIENCE DU PIXEL
═══════════════════════════════════════════════════════════════

DÉFINITION :
───────────
Le traitement d'images numériques consiste à analyser et modifier des images
représentées sous forme de tableaux multidimensionnels, en utilisant des
techniques mathématiques et statistiques pour extraire des informations
utiles ou améliorer la qualité visuelle.

REPRÉSENTATION NUMPY :
─────────────────────
• Image couleur : shape (hauteur, largeur, 3) - RGB
• Image niveaux de gris : shape (hauteur, largeur) - intensité 0-255
• Volume 3D : shape (profondeur, hauteur, largeur) - scanner médical
• Séquence vidéo : shape (frames, hauteur, largeur, 3) - temporelle

TECHNIQUES PRINCIPALES :
───────────────────────
• Filtres de convolution (Gaussien, Sobel, Laplacien)
• Analyse de texture (entropie, statistiques locales)
• Segmentation (seuillage, régions connexes)
• Transformation (FFT, ondelettes)
• Morphologie mathématique (érosion, dilatation)
```

### 🎲 **Méthodes Monte Carlo : Simulation Stochastique**

```
MÉTHODES MONTE CARLO : SIMULATION PAR TIRAGES ALÉATOIRES
═══════════════════════════════════════════════════════════════

PRINCIPE FONDAMENTAL :
─────────────────────
Les méthodes Monte Carlo consistent à résoudre des problèmes déterministes
en utilisant des tirages aléatoires répétés, en s'appuyant sur la loi des
grands nombres pour converger vers la solution exacte.

APPLICATIONS NUMPY :
───────────────────
• Intégration numérique : approximation par moyennes
• Équations différentielles stochastiques
• Optimisation combinatoire (recuit simulé)
• Finance : pricing d'options, Value at Risk
• Physique : simulation de particules

AVANTAGES :
──────────
• Applicable à des problèmes complexes sans solution analytique
• Convergence garantie (loi des grands nombres)
• Parallélisation naturelle des tirages
• Estimation de l'incertitude incluse
```

### 🔍 **Analyse Exploratoire Avancée : Au-delà des Bases**

```
ANALYSE EXPLORATOIRE AVANCÉE : DÉCOUVERTE DE PATTERNS COMPLEXES
═══════════════════════════════════════════════════════════════

COMPOSANTES AVANCÉES :
─────────────────────
• Dépendance non-linéaire (corrélation de distance, mutual information)
• Détection d'anomalies multivariées (LOF, Isolation Forest)
• Feature engineering automatique
• Tests de normalité robustes
• Clustering spectral et hiérarchique
• Analyse de séries temporelles

TECHNIQUES STATISTIQUES :
────────────────────────
• Distance correlation (détection de dépendance non-monotone)
• Information mutuelle (mesure d'indépendance)
• Tests de normalité (Shapiro-Wilk, Kolmogorov-Smirnov)
• Analyse en composantes principales (PCA)
• Réduction de dimension (t-SNE, UMAP)
```

### 🧬 **Convolution : Opération Fondamentale**

```
CONVOLUTION : TRANSFORMATION LOCALE DES DONNÉES
═══════════════════════════════════════════════════════════════

DÉFINITION MATHÉMATIQUE :
────────────────────────
La convolution est l'intégrale du produit de deux fonctions après avoir
fait subir à l'une d'elles une translation et un retournement.

FORMULE DISCRÈTE :
─────────────────
(y * h)[n] = Σₖ x[k] × h[n-k]

APPLICATIONS NUMPY :
───────────────────
• Filtres d'images (Gaussien, Médian, Laplacien)
• Traitement du signal (filtrage, débruitage)
• Apprentissage profond (couches convolutionnelles)
• Analyse spectrale (transformée de Fourier)

OPTIMISATION NUMPY :
───────────────────
• Utilisation de np.convolve() pour 1D
• Broadcasting pour filtres 2D
• FFT pour convolution rapide (np.fft)
• Optimisation mémoire avec strides
```

---

## 🎨 **RÉSUMÉS PÉDAGOGIQUES PAR SECTION**

### 📋 **Résumé Section 15.1 : Traitement d'Images Avancé**

**🎯 OBJECTIF : Maîtriser le traitement d'images avec NumPy**

**CONCEPTS FONDAMENTAUX :**
- 🖼️ **Image = Tableau 3D** : (hauteur, largeur, canaux_couleur)
- 🔄 **Convolution** : Transformation locale via filtres
- 📊 **Histogrammes** : Distribution des intensités
- 🎯 **Segmentation** : Séparation des régions d'intérêt
- ⚡ **FFT** : Analyse fréquentielle des images

**APPLICATIONS PRATIQUES :**
- 📸 **Filtrage** : Débruitage, accentuation, lissage
- 🔍 **Détection** : Contours, formes, textures
- 🎨 **Amélioration** : Contraste, luminosité, saturation
- 🏷️ **Classification** : Reconnaissance de patterns
- 📈 **Analyse** : Statistiques spatiales

---

### 📋 **Résumé Section 15.2 : Simulations Complexes**

**🎯 OBJECTIF : Implémenter des simulations stochastiques avancées**

**TECHNIQUES MAÎTRISÉES :**
- 🎲 **Monte Carlo** : Simulation par tirages aléatoires
- 🔄 **Équations différentielles** : Résolution numérique
- 📊 **Processus stochastiques** : Chaînes de Markov, files d'attente
- 🎯 **Optimisation** : Recuit simulé, algorithmes évolutionnaires
- 📈 **Validation** : Tests statistiques, intervalles de confiance

**DOMAINES D'APPLICATION :**
- 💰 **Finance** : Pricing d'options, gestion du risque
- 🧬 **Biologie** : Modèles de population, épidémiologie
- ⚙️ **Physique** : Simulation de particules, mécanique statistique
- 🚗 **Ingénierie** : Fiabilité des systèmes, optimisation
- 🌡️ **Climatologie** : Modèles météorologiques

---

### 📋 **Résumé Section 15.3 : Analyse Exploratoire Avancée**

**🎯 OBJECTIF : Découvrir des patterns complexes dans les données**

**MÉTHODES STATISTIQUES :**
- 🔗 **Corrélation non-linéaire** : Distance correlation, mutual information
- 🚨 **Détection d'anomalies** : LOF, Isolation Forest, One-Class SVM
- 🧬 **Feature engineering** : Transformations polynomiales, interactions
- 📊 **Tests de normalité** : Shapiro-Wilk, Anderson-Darling
- 🎯 **Clustering avancé** : Spectral, DBSCAN, HDBSCAN

**OUTILS NUMPY AVANCÉS :**
- 📈 **Analyse spectrale** : Décomposition en valeurs singulières
- 🔍 **Statistiques robustes** : Médiane, MAD, quantiles
- 🎨 **Visualisations** : Scatter plots 2D/3D, matrices de corrélation
- ⚡ **Calculs vectorisés** : Opérations sur millions de points
- 💾 **Gestion mémoire** : Views et copies optimisées

---

## 📊 **RÉSUMÉ EXÉCUTIF DU CHAPITRE 15**

**🎯 MISSION : Appliquer NumPy à des problèmes complexes du monde réel**

**COMPÉTENCES ACQUISES :**
- 🖼️ **Traitement d'images** : Filtres, segmentation, analyse de texture
- 🎲 **Simulations stochastiques** : Monte Carlo, équations différentielles
- 🔍 **Analyse exploratoire** : Détection d'anomalies, feature engineering
- ⚡ **Optimisations avancées** : Vectorisation, mémoire, parallélisation
- 🔧 **Intégration** : NumPy avec SciPy, scikit-learn, autres bibliothèques

**IMPACT PROFESSIONNEL :**
- 🚀 **Résolution de problèmes complexes** : Applications industrielles
- 💼 **Employabilité renforcée** : Compétences data science avancées
- 🎯 **Performance optimale** : Traitement de gros volumes de données
- 🌟 **Innovation** : Développement de nouvelles méthodes
- 📈 **Leadership technique** : Expertise NumPy de niveau expert

**VALEUR AJOUTÉE DE CE CHAPITRE :**
- 🎨 **Vision holistique** : De la théorie à la pratique
- 🏗️ **Architecture logicielle** : Design de systèmes complexes
- 📊 **Validation rigoureuse** : Tests et métriques de qualité
- 🔄 **Maintenance évolutive** : Code adaptable et maintenable
- 💡 **Innovation méthodologique** : Nouvelles approches de résolution

---

## 🏆 **PROJETS CAPSTONE RECOMMANDÉS**

### **Projet 1 : Système de Vision Artificielle**
- 📸 **Traitement d'images médicales** (segmentation de tumeurs)
- 🔍 **Classification automatique** d'images
- 📊 **Analyse de performance** avec métriques médicales
- ⚡ **Optimisation temps réel** pour diagnostic rapide

### **Projet 2 : Plateforme de Trading Algorithmique**
- 📈 **Simulation Monte Carlo** pour stratégies de trading
- 🎯 **Backtesting** sur données historiques
- 📊 **Analyse de risque** (Value at Risk, stress testing)
- ⚡ **Calcul haute fréquence** optimisé

### **Projet 3 : Laboratoire de Recherche Scientifique**
- 🧬 **Simulation de systèmes biologiques** (modèles épidémiologiques)
- 🔬 **Analyse de données expérimentales** massives
- 📊 **Visualisation scientifique** publication-ready
- 🔄 **Workflows reproductibles** et automatisés

---

## 🎯 **PARCOURS D'APPRENTISSAGE AVANCÉ**

### **Niveau Expert : Spécialisation**
1. **🔬 Spécialiste Images** : OpenCV, scikit-image, computer vision
2. **💰 Quant Finance** : Risk management, pricing, time series
3. **🧬 Bioinformatique** : Séquence analysis, genomics, proteomics
4. **⚡ HPC Scientist** : Parallélisation, GPU computing, big data
5. **🎨 Data Artist** : Visualisation avancée, storytelling with data

### **Niveau Maître : Innovation**
1. **🚀 Research Scientist** : Développement de nouvelles méthodes
2. **🏗️ System Architect** : Design de plateformes data massives
3. **👨‍🏫 Educator** : Transmission des connaissances avancées
4. **💼 Consultant Expert** : Conseil stratégique en data science
5. **🎯 Entrepreneur** : Création de startups data-driven

---

## 🏆 **CERTIFICATIONS ET RECONNAISSANCE**

### **Compétences Validées**
- ✅ **NumPy Expert** : Maîtrise complète de la bibliothèque
- ✅ **Scientific Computing** : Calcul scientifique avancé
- ✅ **Data Engineering** : Architecture de systèmes de données
- ✅ **Performance Optimization** : Optimisation pour big data
- ✅ **Research Methods** : Méthodologie de recherche appliquée

### **Titres Reconnus**
- 🎓 **NumPy Certified Expert** (niveau professionnel)
- 🏅 **Scientific Python Developer** (compétence reconnue)
- 💎 **Data Science Architect** (expertise système)
- 🌟 **High-Performance Computing Specialist** (optimisation)
- 🏆 **Research Software Engineer** (développement méthodologique)

---

**🎊 FÉLICITATIONS ! VOUS AVEZ ATTEINT LE NIVEAU EXPERT NUMPY !**

**Ce chapitre marque votre passage du statut d'apprenti à celui de maître NumPy.** 
**Vous êtes maintenant capable de résoudre des problèmes complexes du monde réel** 
**en utilisant NumPy de manière optimale et professionnelle.**

**🎯 Votre voyage NumPy est terminé, mais votre aventure data science ne fait que commencer !**

---

## 🎯 Objectifs du Chapitre

- **Maîtriser les techniques avancées** de NumPy
- **Comprendre les optimisations** pour les gros volumes de données
- **Savoir intégrer NumPy** avec d'autres bibliothèques
- **Appliquer NumPy** à des problèmes concrets

## 📚 Structure du Chapitre

Le chapitre est divisé en trois sous-chapitres détaillés :

### 15.1 Traitement d'Images Avancé
- Manipulation d'images avec NumPy
- Filtres de convolution
- Analyse d'images
- Segmentation
- Exemples pratiques avec filtres Gaussien, Sobel, etc.

### 15.2 Simulations Complexes et Monte Carlo
- Méthodes Monte Carlo financières
- Simulations de systèmes dynamiques (masse-ressort, Lotka-Volterra)
- Files d'attente et processus stochastiques
- Optimisation stochastique (recuit simulé, algorithmes génétiques)
- Validation et réduction de variance

### 15.3 Analyse Exploratoire Avancée
- Analyse de dépendance non-linéaire (distance correlation, information mutuelle)
- Détection d'anomalies sophistiquées (LOF, Isolation Forest, One-Class SVM)
- Feature engineering avancé
- Tests de normalité et transformations
- Validation statistique et clustering

## 🔧 Techniques Avancées Couvertes

### **Calcul Scientifique :**
- **Optimisation numérique** : recuit simulé, algorithmes évolutionnaires
- **Méthodes Monte Carlo** : simulation stochastique, réduction de variance
- **Équations différentielles** : résolution numérique de systèmes dynamiques
- **Analyse spectrale** : décomposition, valeurs propres

### **Traitement d'Images :**
- **Filtres de convolution** : Gaussien, Sobel, Laplacien
- **Analyse de texture** : statistiques locales, entropie
- **Segmentation** : seuillage, régions connexes
- **Transformation** : normalisation, égalisation d'histogramme

### **Analyse de Données :**
- **Dépendance non-linéaire** : distance correlation, information mutuelle
- **Détection d'anomalies** : méthodes univariées et multivariées
- **Feature engineering** : création de variables composites
- **Clustering avancé** : validation et interprétation

### **Optimisation et Performance :**
- **Vectorisation** : élimination des boucles Python
- **Broadcasting intelligent** : optimisation mémoire
- **Types de données optimaux** : float32 vs float64
- **Profiling** : identification des goulots d'étranglement

## 💡 Applications Industrielles

### **Finance :**
- Pricing d'options avec Monte Carlo
- Gestion de risque (VaR, stress testing)
- Optimisation de portefeuille
- Détection de fraude

### **Ingénierie :**
- Simulation de structures
- Analyse de signaux
- Contrôle de processus
- Optimisation de design

### **Data Science :**
- Préprocessing avancé
- Feature engineering
- Détection d'anomalies
- Validation de modèles

### **Imagerie Médicale :**
- Filtrage d'images
- Segmentation d'organes
- Analyse de texture
- Détection de pathologies

## 🛠️ Outils et Bibliothèques Associés

### **Intégration NumPy :**
- **SciPy** : optimisation, statistiques, traitement du signal
- **Matplotlib** : visualisation avancée
- **Scikit-learn** : machine learning
- **Pandas** : manipulation de données tabulaires

### **Bonnes Pratiques :**
- **Validation** : tests unitaires et validation croisée
- **Performance** : profiling et optimisation
- **Robustesse** : gestion d'erreurs et valeurs aberrantes
- **Documentation** : commentaires et exemples d'usage

---

## 📖 Navigation dans le Chapitre

- **[15.1 Traitement d'Images Avancé](sous_chapitre_15_1_traitement_images_avance.md)** : Techniques de manipulation et d'analyse d'images
- **[15.2 Simulations Complexes et Monte Carlo](sous_chapitre_15_2_simulations_complexes.md)** : Méthodes de simulation stochastique et optimisation
- **[15.3 Analyse Exploratoire Avancée](sous_chapitre_15_3_analyse_exploratoire_avancee.md)** : Analyse statistique sophistiquée et feature engineering

Chaque sous-chapitre contient des exemples détaillés, des exercices pratiques et des études de cas réels.

---

## 🚀 Points Clés à Retenir

- **Performance** : optimisation des calculs vectoriels
- **Intégration** : compatibilité avec SciPy, Matplotlib, etc.
- **Robustesse** : gestion des erreurs et valeurs spéciales
- **Évolutivité** : adaptation aux gros volumes de données
- **Innovation** : applications à des problèmes complexes

---

## 15.1 Traitement d'images

### Manipulation de base d'images
```python
import numpy as np
import matplotlib.pyplot as plt

# Simulation d'une image en niveaux de gris
np.random.seed(42)
image = np.random.rand(100, 100)

print(f"Image shape: {image.shape}")
print(f"Type de données: {image.dtype}")
print(f"Valeurs min/max: {image.min():.3f} / {image.max():.3f}")

# Visualisation
plt.figure(figsize=(10, 4))

plt.subplot(1, 3, 1)
plt.imshow(image, cmap='gray')
plt.title('Image originale')
plt.colorbar()

# Normalisation entre 0 et 255
image_normalized = (image * 255).astype(np.uint8)

plt.subplot(1, 3, 2)
plt.imshow(image_normalized, cmap='gray')
plt.title('Image normalisée (0-255)')
plt.colorbar()

# Binarisation
threshold = 0.5
image_binary = (image > threshold).astype(np.uint8)

plt.subplot(1, 3, 3)
plt.imshow(image_binary, cmap='gray')
plt.title('Image binarisée')
plt.colorbar()

plt.tight_layout()
plt.show()
```

### Filtres de convolution
```python
def apply_convolution(image, kernel):
    """
    Applique une convolution 2D avec un kernel
    """
    # Dimensions
    image_h, image_w = image.shape
    kernel_h, kernel_w = kernel.shape

    # Padding pour maintenir la taille
    pad_h, pad_w = kernel_h // 2, kernel_w // 2
    padded_image = np.pad(image, ((pad_h, pad_h), (pad_w, pad_w)), mode='edge')

    # Image de sortie
    output = np.zeros_like(image)

    # Convolution
    for i in range(image_h):
        for j in range(image_w):
            region = padded_image[i:i+kernel_h, j:j+kernel_w]
            output[i, j] = np.sum(region * kernel)

    return output

# Filtres courants
# Filtre moyenneur (blur)
mean_kernel = np.ones((3, 3)) / 9

# Filtre Gaussien
gaussian_kernel = np.array([[1, 2, 1],
                           [2, 4, 2],
                           [1, 2, 1]], dtype=float) / 16

# Filtre Sobel horizontal (détection de bords)
sobel_x = np.array([[-1, 0, 1],
                   [-2, 0, 2],
                   [-1, 0, 1]])

# Application des filtres
blurred = apply_convolution(image, mean_kernel)
gaussian_blurred = apply_convolution(image, gaussian_kernel)
edges_x = apply_convolution(image, sobel_x)

# Visualisation des résultats
plt.figure(figsize=(15, 5))

plt.subplot(1, 4, 1)
plt.imshow(image, cmap='gray')
plt.title('Originale')

plt.subplot(1, 4, 2)
plt.imshow(blurred, cmap='gray')
plt.title('Flou moyen')

plt.subplot(1, 4, 3)
plt.imshow(gaussian_blurred, cmap='gray')
plt.title('Flou Gaussien')

plt.subplot(1, 4, 4)
plt.imshow(np.abs(edges_x), cmap='gray')
plt.title('Bords horizontaux')

plt.tight_layout()
plt.show()

print("Filtres appliqués avec succès")
```

### Analyse d'images avec NumPy
```python
def image_statistics(image):
    """Calcule des statistiques détaillées d'une image"""
    stats = {}

    # Statistiques de base
    stats['mean'] = np.mean(image)
    stats['std'] = np.std(image)
    stats['min'] = np.min(image)
    stats['max'] = np.max(image)
    stats['median'] = np.median(image)

    # Histogramme
    hist, bins = np.histogram(image.flatten(), bins=256, range=(0, 1))
    stats['histogram'] = hist
    stats['bins'] = bins

    # Contraste (écart-type normalisé)
    stats['contrast'] = stats['std'] / (stats['max'] - stats['min'] + 1e-10)

    # Entropie (mesure de l'information)
    hist_norm = hist / np.sum(hist)
    hist_norm = hist_norm[hist_norm > 0]  # Évite log(0)
    stats['entropy'] = -np.sum(hist_norm * np.log2(hist_norm))

    return stats

# Analyse de l'image originale et filtrée
original_stats = image_statistics(image)
blurred_stats = image_statistics(blurred)

print("=== Statistiques de l'image originale ===")
for key, value in original_stats.items():
    if key not in ['histogram', 'bins']:
        print(f"{key}: {value:.4f}")

print("\n=== Statistiques de l'image floutée ===")
for key, value in blurred_stats.items():
    if key not in ['histogram', 'bins']:
        print(f"{key}: {value:.4f}")

# Comparaison des histogrammes
plt.figure(figsize=(12, 4))

plt.subplot(1, 3, 1)
plt.hist(image.flatten(), bins=50, alpha=0.7, label='Originale')
plt.hist(blurred.flatten(), bins=50, alpha=0.7, label='Floutée')
plt.title('Histogrammes')
plt.legend()

plt.subplot(1, 3, 2)
plt.plot(original_stats['bins'][:-1], original_stats['histogram'], label='Originale')
plt.plot(blurred_stats['bins'][:-1], blurred_stats['histogram'], label='Floutée')
plt.title('Distribution des pixels')
plt.legend()

plt.subplot(1, 3, 3)
plt.imshow(np.abs(image - blurred), cmap='hot')
plt.title('Différence (Originale - Floutée)')
plt.colorbar()

plt.tight_layout()
plt.show()
```

## 15.2 Simulation

### Générateur de nombres aléatoires avancés
```python
import numpy as np

# Configuration de la graine
np.random.seed(42)

print("=== Générateurs de nombres aléatoires ===")

# Distributions continues
n_samples = 10000

# Normale
normal_data = np.random.normal(loc=5, scale=2, size=n_samples)
print(f"Normale - Moyenne: {np.mean(normal_data):.3f}, Écart-type: {np.std(normal_data):.3f}")

# Exponentielle
exp_data = np.random.exponential(scale=2, size=n_samples)
print(f"Exponentielle - Moyenne: {np.mean(exp_data):.3f}")

# Beta
beta_data = np.random.beta(a=2, b=5, size=n_samples)
print(f"Beta(2,5) - Moyenne: {np.mean(beta_data):.3f}")

# Distributions discrètes
# Binomiale
binom_data = np.random.binomial(n=10, p=0.3, size=n_samples)
print(f"Binomiale(10,0.3) - Moyenne: {np.mean(binom_data):.3f}")

# Poisson
poisson_data = np.random.poisson(lam=3, size=n_samples)
print(f"Poisson(3) - Moyenne: {np.mean(poisson_data):.3f}")

# Visualisation des distributions
import matplotlib.pyplot as plt

plt.figure(figsize=(15, 10))

plt.subplot(2, 3, 1)
plt.hist(normal_data, bins=50, alpha=0.7, density=True)
plt.title('Distribution normale')
plt.grid(True, alpha=0.3)

plt.subplot(2, 3, 2)
plt.hist(exp_data, bins=50, alpha=0.7, density=True)
plt.title('Distribution exponentielle')
plt.grid(True, alpha=0.3)

plt.subplot(2, 3, 3)
plt.hist(beta_data, bins=50, alpha=0.7, density=True)
plt.title('Distribution Beta')
plt.grid(True, alpha=0.3)

plt.subplot(2, 3, 4)
plt.hist(binom_data, bins=np.arange(12)-0.5, alpha=0.7, density=True)
plt.title('Distribution binomiale')
plt.grid(True, alpha=0.3)

plt.subplot(2, 3, 5)
plt.hist(poisson_data, bins=np.arange(15)-0.5, alpha=0.7, density=True)
plt.title('Distribution de Poisson')
plt.grid(True, alpha=0.3)

plt.subplot(2, 3, 6)
# Q-Q plot pour vérifier la normalité
from scipy.stats import probplot
probplot(normal_data, dist="norm", plot=plt)
plt.title('Q-Q plot (normalité)')

plt.tight_layout()
plt.show()
```

### Simulation de Monte Carlo
```python
def monte_carlo_pi(n_points):
    """
    Estimation de π par la méthode de Monte Carlo
    """
    # Points aléatoires dans le carré [0,1] x [0,1]
    x = np.random.rand(n_points)
    y = np.random.rand(n_points)

    # Distance au centre (0.5, 0.5)
    distances = np.sqrt((x - 0.5)**2 + (y - 0.5)**2)

    # Points dans le cercle (rayon 0.5)
    inside_circle = distances <= 0.5

    # Estimation de π
    pi_estimate = 4 * np.sum(inside_circle) / n_points

    # Erreur
    error = abs(pi_estimate - np.pi)

    return pi_estimate, error, inside_circle

# Simulation avec différentes tailles d'échantillon
sample_sizes = [100, 1000, 10000, 100000]

print("=== Estimation de π par Monte Carlo ===")
print("Valeur réelle de π:", np.pi)

for n in sample_sizes:
    pi_est, error, _ = monte_carlo_pi(n)
    print(f"n={n:6d}: π≈{pi_est:.6f}, Erreur={error:.6f}")

# Simulation détaillée
n_large = 100000
pi_estimate, error, inside_circle = monte_carlo_pi(n_large)

print(f"\nSimulation finale (n={n_large}):")
print(f"π estimé: {pi_estimate:.6f}")
print(f"Erreur absolue: {error:.6f}")
print(f"Erreur relative: {error/np.pi*100:.4f}%")

# Visualisation
x = np.random.rand(n_large)
y = np.random.rand(n_large)
distances = np.sqrt((x - 0.5)**2 + (y - 0.5)**2)
inside_circle = distances <= 0.5

plt.figure(figsize=(12, 5))

# Graphique des points
plt.subplot(1, 2, 1)
plt.scatter(x[inside_circle], y[inside_circle], c='blue', s=1, alpha=0.5, label='Dans le cercle')
plt.scatter(x[~inside_circle], y[~inside_circle], c='red', s=1, alpha=0.5, label='Hors du cercle')

# Cercle théorique
circle = plt.Circle((0.5, 0.5), 0.5, fill=False, color='green', linewidth=2, label='Cercle théorique')
plt.gca().add_artist(circle)

plt.axis('equal')
plt.title(f'Estimation de π: {pi_estimate:.6f}')
plt.legend()
plt.grid(True, alpha=0.3)

# Convergence
plt.subplot(1, 2, 2)
n_values = np.logspace(2, 5, 20, dtype=int)
errors = []

for n in n_values:
    pi_est, err, _ = monte_carlo_pi(n)
    errors.append(err)

plt.loglog(n_values, errors, 'bo-', label='Erreur observée')
plt.loglog(n_values, 1/np.sqrt(n_values), 'r--', label='Erreur théorique (1/√n)')
plt.xlabel('Nombre de points')
plt.ylabel('Erreur absolue')
plt.title('Convergence de Monte Carlo')
plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()
```

### Simulation de processus stochastiques
```python
def random_walk(n_steps, n_simulations=1):
    """
    Simulation d'une marche aléatoire
    """
    # Pas aléatoires (+1 ou -1)
    steps = np.random.choice([-1, 1], size=(n_simulations, n_steps))

    # Positions cumulées
    positions = np.cumsum(steps, axis=1)

    return positions

# Simulation de marches aléatoires
n_steps = 1000
n_simulations = 100

walks = random_walk(n_steps, n_simulations)

print(f"Simulation de {n_simulations} marches aléatoires de {n_steps} pas")

# Statistiques
final_positions = walks[:, -1]
print(f"Position finale - Moyenne: {np.mean(final_positions):.3f}")
print(f"Position finale - Écart-type: {np.std(final_positions):.3f}")
print(f"Distance moyenne du départ: {np.mean(np.abs(final_positions)):.3f}")

# Visualisation
plt.figure(figsize=(15, 5))

plt.subplot(1, 3, 1)
plt.plot(walks[:10].T)  # 10 premières marches
plt.xlabel('Temps')
plt.ylabel('Position')
plt.title('Évolution de 10 marches')
plt.grid(True, alpha=0.3)

plt.subplot(1, 3, 2)
plt.hist(final_positions, bins=30, alpha=0.7, density=True)
plt.xlabel('Position finale')
plt.ylabel('Densité')
plt.title('Distribution des positions finales')
plt.grid(True, alpha=0.3)

plt.subplot(1, 3, 3)
# Distance quadratique moyenne
mean_squared_distance = np.mean(walks**2, axis=0)
plt.plot(mean_squared_distance, 'b-', linewidth=2, label='Observée')
plt.plot(np.arange(1, n_steps+1), 'r--', linewidth=2, label='Théorique (t)')
plt.xlabel('Temps')
plt.ylabel('<x²>')
plt.title('Distance quadratique moyenne')
plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()
```

## 15.3 Analyse de données

### Analyse en composantes principales (ACP)
```python
def pca_manual(X, n_components=None):
    """
    Implémentation manuelle d'ACP avec NumPy
    """
    # Centrage des données
    X_centered = X - np.mean(X, axis=0)

    # Matrice de covariance
    cov_matrix = np.cov(X_centered.T)

    # Valeurs et vecteurs propres
    eigenvals, eigenvecs = np.linalg.eigh(cov_matrix)

    # Tri décroissant
    idx = np.argsort(eigenvals)[::-1]
    eigenvals = eigenvals[idx]
    eigenvecs = eigenvecs[:, idx]

    # Nombre de composantes
    if n_components is None:
        n_components = len(eigenvals)

    # Composantes principales
    components = eigenvecs[:, :n_components]

    # Projection
    X_pca = X_centered @ components

    # Variance expliquée
    explained_variance = eigenvals[:n_components] / np.sum(eigenvals)
    cumulative_variance = np.cumsum(explained_variance)

    return X_pca, components, explained_variance, cumulative_variance

# Application sur données simulées
np.random.seed(42)
n_samples, n_features = 200, 4

# Données corrélées
X_original = np.random.randn(n_samples, 2)
X_with_correlation = np.column_stack([
    X_original[:, 0],
    2 * X_original[:, 0] + 0.5 * np.random.randn(n_samples),
    np.random.randn(n_samples),
    X_original[:, 1] - X_original[:, 0] + 0.3 * np.random.randn(n_samples)
])

print(f"Données shape: {X_with_correlation.shape}")

# ACP
X_pca, components, explained_var, cumulative_var = pca_manual(X_with_correlation, n_components=4)

print("Variance expliquée par composante:")
for i, var in enumerate(explained_var):
    print(".3f")

print("Variance cumulative:")
for i, var in enumerate(cumulative_var):
    print(".3f")

# Visualisation
plt.figure(figsize=(15, 5))

plt.subplot(1, 3, 1)
plt.scatter(X_with_correlation[:, 0], X_with_correlation[:, 1], alpha=0.6)
plt.xlabel('Feature 1')
plt.ylabel('Feature 2')
plt.title('Données originales')
plt.grid(True, alpha=0.3)

plt.subplot(1, 3, 2)
plt.scatter(X_pca[:, 0], X_pca[:, 1], alpha=0.6)
plt.xlabel('PC1')
plt.ylabel('PC2')
plt.title('Projection PCA')
plt.grid(True, alpha=0.3)

plt.subplot(1, 3, 3)
plt.plot(range(1, len(explained_var)+1), cumulative_var, 'bo-', linewidth=2)
plt.xlabel('Nombre de composantes')
plt.ylabel('Variance cumulative expliquée')
plt.title('Variance expliquée')
plt.grid(True, alpha=0.3)
plt.ylim(0, 1.1)

plt.tight_layout()
plt.show()
```

### Clustering avec k-means
```python
def kmeans_manual(X, k, max_iters=100, tol=1e-4):
    """
    Implémentation manuelle de k-means avec NumPy
    """
    n_samples, n_features = X.shape

    # Initialisation aléatoire des centroids
    np.random.seed(42)
    centroids = X[np.random.choice(n_samples, k, replace=False)]

    for iteration in range(max_iters):
        # Calcul des distances
        distances = np.zeros((n_samples, k))
        for i in range(k):
            distances[:, i] = np.sum((X - centroids[i])**2, axis=1)

        # Attribution des clusters
        labels = np.argmin(distances, axis=1)

        # Mise à jour des centroids
        new_centroids = np.zeros_like(centroids)
        for i in range(k):
            if np.sum(labels == i) > 0:  # Évite division par zéro
                new_centroids[i] = np.mean(X[labels == i], axis=0)
            else:
                new_centroids[i] = centroids[i]

        # Vérification de convergence
        centroid_shift = np.sum((new_centroids - centroids)**2)
        if centroid_shift < tol:
            break

        centroids = new_centroids

    # Calcul de l'inertie (somme des distances au carré)
    inertia = 0
    for i in range(k):
        cluster_points = X[labels == i]
        if len(cluster_points) > 0:
            inertia += np.sum((cluster_points - centroids[i])**2)

    return centroids, labels, inertia

# Application sur données 2D
np.random.seed(42)

# Génération de 3 clusters
n_per_cluster = 100
centers = np.array([[1, 1], [5, 5], [1, 5]])

X_clusters = np.vstack([
    np.random.randn(n_per_cluster, 2) + centers[0],
    np.random.randn(n_per_cluster, 2) + centers[1],
    np.random.randn(n_per_cluster, 2) + centers[2]
])

print(f"Données de clustering shape: {X_clusters.shape}")

# Application k-means
k = 3
centroids, labels, inertia = kmeans_manual(X_clusters, k)

print(f"Centroids trouvés:")
for i, centroid in enumerate(centroids):
    print(f"  Cluster {i}: ({centroid[0]:.3f}, {centroid[1]:.3f})")

print(f"Inertie finale: {inertia:.3f}")

# Visualisation
plt.figure(figsize=(10, 8))

colors = ['red', 'blue', 'green']
for i in range(k):
    cluster_points = X_clusters[labels == i]
    plt.scatter(cluster_points[:, 0], cluster_points[:, 1],
               c=colors[i], alpha=0.6, label=f'Cluster {i}')

# Centroids
plt.scatter(centroids[:, 0], centroids[:, 1],
           c='black', marker='x', s=200, linewidth=3, label='Centroids')

plt.xlabel('Feature 1')
plt.ylabel('Feature 2')
plt.title('Clustering k-means')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()
```

## Exercices pratiques

### Exercice 15.1 : Traitement d'images
- Implémentez différents filtres de convolution
- Créez une fonction de débruitage d'image
- Détectez les bords avec des opérateurs de Sobel/Prewitt

### Exercice 15.2 : Simulation avancée
- Simulez un processus de diffusion
- Implémentez une marche aléatoire avec barrières
- Créez une simulation de file d'attente

### Exercice 15.3 : Analyse de données
- Implémentez une ACP complète avec visualisation
- Créez un algorithme de clustering hiérarchique
- Analysez des séries temporelles avec FFT

### Exercice 15.4 : Applications intégrées
- Combinez traitement d'images et ML
- Créez un système de recommandation simple
- Implémentez une analyse de sentiment basique

## Points clés à retenir

✅ NumPy permet l'implémentation d'algorithmes avancés from scratch
✅ Le traitement d'images utilise intensivement les opérations matricielles
✅ Les simulations Monte Carlo sont naturelles avec NumPy
✅ L'ACP et le clustering peuvent être implémentés efficacement
✅ La visualisation est cruciale pour comprendre les résultats
✅ Les applications pratiques combinent souvent plusieurs concepts
