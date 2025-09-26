# 15.1 Traitement d'Images Avancé avec NumPy

## Introduction

**Le traitement d'images avec NumPy permet d'implémenter des algorithmes sophistiqués** en exploitant pleinement les capacités vectorielles et matricielles. Des filtres avancés aux algorithmes de segmentation, NumPy offre les outils pour des applications professionnelles.

## 🎯 Qu'est-ce que le Traitement d'Images Avancé ?

**Le traitement d'images avancé comprend des techniques sophistiquées** : détection de caractéristiques, segmentation, morphologie mathématique, et analyse spectrale. NumPy permet d'implémenter ces algorithmes de manière efficace et vectorisée.

### 📝 Objectifs du Traitement d'Images :
- **Extraire des caractéristiques** pertinentes des images
- **Segmenter intelligemment** les régions d'intérêt
- **Détecter automatiquement** les contours et bords
- **Analyser la texture** et les patterns
- **Optimiser les performances** pour le traitement temps réel

### 💡 Applications Industrielles :
- **Vision par ordinateur** : reconnaissance d'objets
- **Imagerie médicale** : analyse d'IRM, radiographies
- **Contrôle qualité** : inspection automatique
- **Photographie computationnelle** : retouche intelligente
- **Robotique** : navigation et perception

## 🔍 Détection de Caractéristiques et Bords

### **Opérateurs de Gradient Avancés**

```python
print("=== OPÉRATEURS DE GRADIENT AVANCÉS ===")

import numpy as np
import matplotlib.pyplot as plt

def advanced_gradient_operators():
    """Opérateurs de gradient sophistiqués pour la détection de bords"""

    print("OPÉRATEURS DE GRADIENT POUR DÉTECTION DE BORDS")
    print("=" * 60)

    # Génération d'une image de test avec différentes structures
    np.random.seed(42)
    image_size = 256

    # Création d'une image synthétique avec différents patterns
    x = np.linspace(-2*np.pi, 2*np.pi, image_size)
    y = np.linspace(-2*np.pi, 2*np.pi, image_size)
    X, Y = np.meshgrid(x, y)

    # Image avec ondes, step edges, et bruit
    image = (
        np.sin(2*X) * np.cos(2*Y) +  # Ondes
        0.5 * np.sign(np.sin(X)) +   # Step edges
        0.2 * np.random.randn(image_size, image_size)  # Bruit
    )

    # Normalisation
    image = (image - np.min(image)) / (np.max(image) - np.min(image))

    print(f"Image de test générée: {image.shape}")

    # Définition des opérateurs de gradient
    # Sobel amélioré
    sobel_x = np.array([
        [-1, 0, 1],
        [-2, 0, 2],
        [-1, 0, 1]
    ], dtype=float)

    sobel_y = np.array([
        [-1, -2, -1],
        [0, 0, 0],
        [1, 2, 1]
    ], dtype=float)

    # Prewitt
    prewitt_x = np.array([
        [-1, 0, 1],
        [-1, 0, 1],
        [-1, 0, 1]
    ], dtype=float)

    prewitt_y = np.array([
        [-1, -1, -1],
        [0, 0, 0],
        [1, 1, 1]
    ], dtype=float)

    # Scharr (plus sensible aux diagonales)
    scharr_x = np.array([
        [-3, 0, 3],
        [-10, 0, 10],
        [-3, 0, 3]
    ], dtype=float)

    scharr_y = np.array([
        [-3, -10, -3],
        [0, 0, 0],
        [3, 10, 3]
    ], dtype=float)

    def apply_gradient_operator(image, kernel_x, kernel_y, name):
        """Application d'un opérateur de gradient"""

        # Convolution avec padding
        def convolve2d(image, kernel):
            """Convolution 2D optimisée"""
            kernel_h, kernel_w = kernel.shape
            pad_h, pad_w = kernel_h // 2, kernel_w // 2

            # Padding réfléchi
            padded = np.pad(image, ((pad_h, pad_h), (pad_w, pad_w)),
                          mode='reflect')

            # Convolution vectorisée
            result = np.zeros_like(image)
            for i in range(image.shape[0]):
                for j in range(image.shape[1]):
                    region = padded[i:i+kernel_h, j:j+kernel_w]
                    result[i, j] = np.sum(region * kernel)

            return result

        # Application des gradients
        grad_x = convolve2d(image, kernel_x)
        grad_y = convolve2d(image, kernel_y)

        # Magnitude et direction du gradient
        magnitude = np.sqrt(grad_x**2 + grad_y**2)
        direction = np.arctan2(grad_y, grad_x)

        return magnitude, direction, grad_x, grad_y

    # Application des différents opérateurs
    operators = [
        (sobel_x, sobel_y, "Sobel"),
        (prewitt_x, prewitt_y, "Prewitt"),
        (scharr_x, scharr_y, "Scharr")
    ]

    results = {}

    for kernel_x, kernel_y, name in operators:
        magnitude, direction, grad_x, grad_y = apply_gradient_operator(
            image, kernel_x, kernel_y, name
        )
        results[name] = {
            'magnitude': magnitude,
            'direction': direction,
            'grad_x': grad_x,
            'grad_y': grad_y
        }

        print("6")

    # Analyse comparative
    print("\nANALYSE COMPARATIVE DES OPÉRATEURS:")

    # Métriques de performance
    for name, result in results.items():
        magnitude = result['magnitude']

        # Métriques
        mean_magnitude = np.mean(magnitude)
        std_magnitude = np.std(magnitude)
        max_magnitude = np.max(magnitude)

        # Détection de bords (seuillage adaptatif)
        threshold = np.mean(magnitude) + np.std(magnitude)
        edges = magnitude > threshold
        edge_density = np.mean(edges)

        print("10")

    # Visualisation comparative
    plt.figure(figsize=(18, 12))

    # Image originale
    plt.subplot(3, 4, 1)
    plt.imshow(image, cmap='gray')
    plt.title('Image Originale')
    plt.colorbar()

    # Résultats pour chaque opérateur
    for idx, (name, result) in enumerate(results.items()):
        # Magnitude
        plt.subplot(3, 4, idx*3 + 2)
        plt.imshow(result['magnitude'], cmap='hot')
        plt.title(f'{name} - Magnitude')
        plt.colorbar()

        # Direction (normalisée)
        direction_norm = (result['direction'] + np.pi) / (2 * np.pi)
        plt.subplot(3, 4, idx*3 + 3)
        plt.imshow(direction_norm, cmap='hsv')
        plt.title(f'{name} - Direction')
        plt.colorbar()

        # Bords détectés
        threshold = np.mean(result['magnitude']) + 0.5 * np.std(result['magnitude'])
        edges = result['magnitude'] > threshold
        plt.subplot(3, 4, idx*3 + 4)
        plt.imshow(edges, cmap='binary')
        plt.title(f'{name} - Bords')
        plt.colorbar()

    plt.tight_layout()
    plt.show()

    # Comparaison quantitative
    print("\nCOMPARAISON QUANTITATIVE:")

    # Mesure de similarité entre opérateurs
    magnitudes = [results[name]['magnitude'] for name in results.keys()]
    names = list(results.keys())

    print("Corrélations entre opérateurs:")
    for i in range(len(magnitudes)):
        for j in range(i+1, len(magnitudes)):
            correlation = np.corrcoef(magnitudes[i].flatten(),
                                    magnitudes[j].flatten())[0, 1]
            print(".3f")

advanced_gradient_operators()
```

### **Détection de Coins et Points d'Intérêt**

```python
print("=== DÉTECTION DE COINS ET POINTS D'INTÉRÊT ===")

def corner_detection_algorithms():
    """Algorithmes avancés de détection de coins"""

    print("ALGORITHMES DE DÉTECTION DE COINS")
    print("=" * 50)

    # Génération d'une image avec coins et structures
    np.random.seed(42)
    image_size = 200

    # Image de base
    image = np.zeros((image_size, image_size))

    # Ajout de carrés et rectangles (coins)
    # Carré en haut à gauche
    image[20:80, 20:80] = 1

    # Rectangle diagonal
    for i in range(120, 170):
        for j in range(120, 170):
            if (i - 120) + (j - 120) < 25:  # Triangle
                image[i, j] = 1

    # Lignes se croisant
    image[50:150, 100:105] = 1  # Ligne verticale
    image[100:105, 30:170] = 1  # Ligne horizontale

    # Ajout de bruit
    image += 0.1 * np.random.randn(*image.shape)
    image = np.clip(image, 0, 1)

    print(f"Image de test générée: {image.shape}")

    def harris_corner_detection(image, k=0.04, window_size=3):
        """Détection de coins avec l'algorithme de Harris"""

        # Calcul des gradients
        sobel_x = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], dtype=float)
        sobel_y = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]], dtype=float)

        def convolve2d(img, kernel):
            kernel_h, kernel_w = kernel.shape
            pad_h, pad_w = kernel_h // 2, kernel_w // 2
            padded = np.pad(img, ((pad_h, pad_h), (pad_w, pad_w)), mode='edge')

            result = np.zeros_like(img)
            for i in range(img.shape[0]):
                for j in range(img.shape[1]):
                    region = padded[i:i+kernel_h, j:j+kernel_w]
                    result[i, j] = np.sum(region * kernel)
            return result

        Ix = convolve2d(image, sobel_x)
        Iy = convolve2d(image, sobel_y)

        # Produits des gradients
        Ix2 = Ix ** 2
        Iy2 = Iy ** 2
        Ixy = Ix * Iy

        # Lissage gaussien des produits
        def gaussian_kernel(size, sigma):
            x = np.arange(size) - size // 2
            kernel_1d = np.exp(-x**2 / (2 * sigma**2))
            kernel_1d /= np.sum(kernel_1d)
            kernel_2d = np.outer(kernel_1d, kernel_1d)
            return kernel_2d

        gaussian = gaussian_kernel(window_size, sigma=1.0)
        Sx2 = convolve2d(Ix2, gaussian)
        Sy2 = convolve2d(Iy2, gaussian)
        Sxy = convolve2d(Ixy, gaussian)

        # Mesure de Harris
        det_M = Sx2 * Sy2 - Sxy**2
        trace_M = Sx2 + Sy2
        R = det_M - k * (trace_M**2)

        return R, Ix, Iy

    def shi_tomasi_corner_detection(image, window_size=3, max_corners=100):
        """Détection de coins Shi-Tomasi (amélioration de Harris)"""

        # Calcul des gradients (même que Harris)
        sobel_x = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], dtype=float)
        sobel_y = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]], dtype=float)

        def convolve2d(img, kernel):
            kernel_h, kernel_w = kernel.shape
            pad_h, pad_w = kernel_h // 2, kernel_w // 2
            padded = np.pad(img, ((pad_h, pad_h), (pad_w, pad_w)), mode='edge')

            result = np.zeros_like(img)
            for i in range(img.shape[0]):
                for j in range(img.shape[1]):
                    region = padded[i:i+kernel_h, j:j+kernel_w]
                    result[i, j] = np.sum(region * kernel)
            return result

        Ix = convolve2d(image, sobel_x)
        Iy = convolve2d(image, sobel_y)

        # Matrice M pour chaque pixel
        Ix2 = Ix ** 2
        Iy2 = Iy ** 2
        Ixy = Ix * Iy

        # Lissage
        def gaussian_kernel(size, sigma):
            x = np.arange(size) - size // 2
            kernel_1d = np.exp(-x**2 / (2 * sigma**2))
            kernel_1d /= np.sum(kernel_1d)
            kernel_2d = np.outer(kernel_1d, kernel_1d)
            return kernel_2d

        gaussian = gaussian_kernel(window_size, sigma=1.0)
        Sx2 = convolve2d(Ix2, gaussian)
        Sy2 = convolve2d(Iy2, gaussian)
        Sxy = convolve2d(Ixy, gaussian)

        # Valeurs propres de M (approximation Shi-Tomasi)
        # R = min(λ1, λ2) où λ1, λ2 sont les valeurs propres
        trace_M = Sx2 + Sy2
        det_M = Sx2 * Sy2 - Sxy**2

        # Valeurs propres: [trace ± sqrt(trace² - 4*det)] / 2
        discriminant = trace_M**2 - 4 * det_M
        discriminant = np.maximum(discriminant, 0)  # Évite valeurs négatives

        lambda1 = (trace_M + np.sqrt(discriminant)) / 2
        lambda2 = (trace_M - np.sqrt(discriminant)) / 2

        # Mesure Shi-Tomasi: minimum des valeurs propres
        R = np.minimum(lambda1, lambda2)

        return R, lambda1, lambda2

    # Application des algorithmes
    print("\nAPPLICATION DES ALGORITHMES:")

    # Harris
    harris_response, Ix, Iy = harris_corner_detection(image, k=0.04)
    print("Harris corner detection appliqué")

    # Shi-Tomasi
    shi_response, lambda1, lambda2 = shi_tomasi_corner_detection(image)
    print("Shi-Tomasi corner detection appliqué")

    # Détection des coins (seuillage adaptatif)
    def detect_corners(response_matrix, threshold_percentile=95):
        """Détection des coins avec seuillage adaptatif"""

        threshold = np.percentile(response_matrix, threshold_percentile)
        corners = response_matrix > threshold

        # Suppression des voisins (Non-Maximum Suppression)
        corners_suppressed = corners.copy()

        window_size = 5
        pad_size = window_size // 2

        for i in range(pad_size, corners.shape[0] - pad_size):
            for j in range(pad_size, corners.shape[1] - pad_size):
                if corners[i, j]:
                    window = response_matrix[i-pad_size:i+pad_size+1,
                                           j-pad_size:j+pad_size+1]
                    if response_matrix[i, j] != np.max(window):
                        corners_suppressed[i, j] = False

        return corners_suppressed

    harris_corners = detect_corners(harris_response)
    shi_corners = detect_corners(shi_response)

    print(f"Coin Harris détectés: {np.sum(harris_corners)}")
    print(f"Coin Shi-Tomasi détectés: {np.sum(shi_corners)}")

    # Visualisation
    plt.figure(figsize=(16, 12))

    # Image originale
    plt.subplot(2, 4, 1)
    plt.imshow(image, cmap='gray')
    plt.title('Image Originale')
    plt.colorbar()

    # Réponse Harris
    plt.subplot(2, 4, 2)
    plt.imshow(harris_response, cmap='hot')
    plt.title('Réponse Harris')
    plt.colorbar()

    # Coins Harris
    plt.subplot(2, 4, 3)
    plt.imshow(image, cmap='gray')
    harris_coords = np.where(harris_corners)
    plt.scatter(harris_coords[1], harris_coords[0], c='red', s=50, marker='x',
               linewidth=2, label='Coins Harris')
    plt.title('Coins Harris')
    plt.legend()

    # Réponse Shi-Tomasi
    plt.subplot(2, 4, 4)
    plt.imshow(shi_response, cmap='hot')
    plt.title('Réponse Shi-Tomasi')
    plt.colorbar()

    # Coins Shi-Tomasi
    plt.subplot(2, 4, 5)
    plt.imshow(image, cmap='gray')
    shi_coords = np.where(shi_corners)
    plt.scatter(shi_coords[1], shi_coords[0], c='blue', s=50, marker='o',
               linewidth=2, label='Coins Shi-Tomasi')
    plt.title('Coins Shi-Tomasi')
    plt.legend()

    # Comparaison
    plt.subplot(2, 4, 6)
    plt.imshow(image, cmap='gray')
    if len(harris_coords[0]) > 0:
        plt.scatter(harris_coords[1], harris_coords[0], c='red', s=30,
                   marker='x', linewidth=2, label='Harris')
    if len(shi_coords[0]) > 0:
        plt.scatter(shi_coords[1], shi_coords[0], c='blue', s=30,
                   marker='o', linewidth=2, label='Shi-Tomasi')
    plt.title('Comparaison')
    plt.legend()

    # Statistiques
    plt.subplot(2, 4, 7)
    methods = ['Harris', 'Shi-Tomasi']
    counts = [np.sum(harris_corners), np.sum(shi_corners)]
    bars = plt.bar(methods, counts, color=['red', 'blue'], alpha=0.7)
    plt.ylabel('Nombre de coins')
    plt.title('Comparaison quantitative')

    for bar, count in zip(bars, counts):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
                f'{count}', ha='center', va='bottom')

    # Distribution des réponses
    plt.subplot(2, 4, 8)
    plt.hist(harris_response.flatten(), bins=50, alpha=0.5,
            label='Harris', density=True)
    plt.hist(shi_response.flatten(), bins=50, alpha=0.5,
            label='Shi-Tomasi', density=True)
    plt.xlabel('Réponse')
    plt.ylabel('Densité')
    plt.title('Distribution des réponses')
    plt.legend()

    plt.tight_layout()
    plt.show()

    # Analyse des performances
    print("\nANALYSE DES PERFORMANCES:")

    # Précision des détections
    print("Analyse qualitative:")
    print("• Harris: sensible aux coins et aux changements de contraste")
    print("• Shi-Tomasi: plus robuste, privilégie les bons coins")
    print("• Différences: Shi-Tomasi détecte moins de faux positifs")

    # Métriques quantitatives
    harris_density = np.sum(harris_corners) / (image.shape[0] * image.shape[1])
    shi_density = np.sum(shi_corners) / (image.shape[0] * image.shape[1])

    print(".6f")
    print(".6f")

corner_detection_algorithms()
```

## 🎨 Segmentation d'Images et Morphologie

### **Segmentation par Watershed**

```python
print("=== SEGMENTATION PAR WATERSHED ===")

def watershed_segmentation():
    """Segmentation d'images par watershed avec NumPy"""

    print("SEGMENTATION PAR WATERSHED")
    print("=" * 50)

    # Génération d'une image avec plusieurs régions
    np.random.seed(42)
    image_size = 150

    # Création d'une image avec des "bassins" et des "montagnes"
    x = np.linspace(-2, 2, image_size)
    y = np.linspace(-2, 2, image_size)
    X, Y = np.meshgrid(x, y)

    # Fonction de terrain complexe
    terrain = (
        np.exp(-(X**2 + Y**2)) * 2 +  # Pic central
        np.exp(-((X-1)**2 + (Y-1)**2)) * 1.5 +  # Pic secondaire
        np.exp(-((X+1)**2 + (Y+1)**2)) * 1.2 +  # Troisième pic
        0.5 * np.sin(3*X) * np.cos(3*Y) +  # Ondulations
        0.2 * np.random.randn(image_size, image_size)  # Bruit
    )

    # Normalisation
    terrain = (terrain - np.min(terrain)) / (np.max(terrain) - np.min(terrain))

    print(f"Image de terrain générée: {terrain.shape}")

    def watershed_basic(terrain, markers=None):
        """Implémentation basique de watershed"""

        # Gradient (approximation simple)
        gradient = np.zeros_like(terrain)

        # Calcul du gradient avec différences finies
        gradient[1:-1, 1:-1] = (
            np.abs(terrain[1:-1, 2:] - terrain[1:-1, :-2]) +
            np.abs(terrain[2:, 1:-1] - terrain[:-2, 1:-1])
        ) / 2

        # Normalisation du gradient
        gradient = (gradient - np.min(gradient)) / (np.max(gradient) - np.min(gradient))

        # Si pas de marqueurs, utiliser des minima locaux
        if markers is None:
            # Détection des minima locaux (approximation)
            markers = np.zeros_like(terrain, dtype=int)
            marker_id = 1

            for i in range(1, terrain.shape[0]-1):
                for j in range(1, terrain.shape[1]-1):
                    # Vérifier si c'est un minimum local
                    neighborhood = terrain[i-1:i+2, j-1:j+2]
                    if terrain[i, j] == np.min(neighborhood):
                        markers[i, j] = marker_id
                        marker_id += 1

        # Simulation simplifiée du watershed
        # Dans une vraie implémentation, ceci serait plus complexe
        labels = markers.copy()

        # Propagation simple (approximation)
        max_iter = 10
        for iteration in range(max_iter):
            new_labels = labels.copy()

            for i in range(1, labels.shape[0]-1):
                for j in range(1, labels.shape[1]-1):
                    if labels[i, j] == 0:  # Pixel non assigné
                        # Vérifier les voisins
                        neighbors = labels[i-1:i+2, j-1:j+2]
                        neighbor_labels = neighbors[neighbors > 0]

                        if len(neighbor_labels) > 0:
                            # Assigner au label le plus fréquent
                            unique_labels, counts = np.unique(neighbor_labels, return_counts=True)
                            new_labels[i, j] = unique_labels[np.argmax(counts)]

            labels = new_labels

            # Vérifier convergence
            if np.sum(labels == 0) == 0:
                break

        return labels, gradient

    # Application du watershed
    labels, gradient = watershed_basic(terrain)

    print("Watershed appliqué:")
    print(f"  Labels uniques: {len(np.unique(labels))}")
    print(f"  Pixels non assignés: {np.sum(labels == 0)}")

    # Analyse des bassins
    unique_labels = np.unique(labels)
    basin_sizes = []

    for label in unique_labels:
        if label > 0:  # Ignorer le fond
            size = np.sum(labels == label)
            basin_sizes.append(size)

    basin_sizes = np.array(basin_sizes)

    print("Analyse des bassins:")
    print(".1f")
    print(".1f")
    print(".1f")

    # Visualisation
    plt.figure(figsize=(16, 8))

    # Terrain original
    plt.subplot(2, 3, 1)
    plt.imshow(terrain, cmap='terrain')
    plt.title('Terrain Original')
    plt.colorbar()

    # Gradient
    plt.subplot(2, 3, 2)
    plt.imshow(gradient, cmap='hot')
    plt.title('Gradient')
    plt.colorbar()

    # Labels watershed
    plt.subplot(2, 3, 3)
    plt.imshow(labels, cmap='tab20')
    plt.title('Segmentation Watershed')
    plt.colorbar()

    # Superposition
    plt.subplot(2, 3, 4)
    plt.imshow(terrain, cmap='terrain', alpha=0.7)
    boundaries = (gradient > 0.3)  # Seuillage du gradient
    plt.imshow(boundaries, cmap='Reds', alpha=0.3)
    plt.title('Superposition Gradient')
    plt.colorbar()

    # Histogrammes des bassins
    plt.subplot(2, 3, 5)
    plt.hist(basin_sizes, bins=20, alpha=0.7, color='blue', edgecolor='black')
    plt.xlabel('Taille du bassin')
    plt.ylabel('Fréquence')
    plt.title('Distribution des bassins')
    plt.grid(True, alpha=0.3)

    # Profils de terrain
    plt.subplot(2, 3, 6)
    # Profil le long de la diagonale
    diagonal_profile = np.diag(terrain)
    plt.plot(diagonal_profile, 'b-', linewidth=2, label='Terrain')
    plt.xlabel('Position diagonale')
    plt.ylabel('Hauteur')
    plt.title('Profil diagonal')
    plt.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()

    print("Watershed terminé avec succès !")

watershed_segmentation()
```

### **Morphologie Mathématique Avancée**

```python
print("=== MORPHOLOGIE MATHÉMATIQUE AVANCÉE ===")

def advanced_morphological_operations():
    """Opérations morphologiques sophistiquées"""

    print("OPÉRATIONS MORPHOLOGIQUES AVANCÉES")
    print("=" * 50)

    # Génération d'une image binaire avec structures complexes
    np.random.seed(42)
    image_size = 200

    # Création d'une image avec différentes formes
    image = np.zeros((image_size, image_size), dtype=bool)

    # Ajout de cercles
    center_x, center_y = image_size // 4, image_size // 4
    radius = 20
    y, x = np.ogrid[:image_size, :image_size]
    circle_mask = (x - center_x)**2 + (y - center_y)**2 <= radius**2
    image[circle_mask] = True

    # Ajout de rectangles
    image[50:100, 120:180] = True

    # Ajout de lignes brisées
    image[150:155, 20:180] = True
    image[20:180, 150:155] = True

    # Ajout de bruit
    noise_mask = np.random.rand(*image.shape) < 0.05
    image[noise_mask] = ~image[noise_mask]  # Inversion du bruit

    print(f"Image binaire générée: {image.shape}")
    print(f"Proportion de pixels blancs: {np.mean(image):.3f}")

    def morphological_operation(image, kernel, operation='erosion'):
        """Opération morphologique de base"""

        kernel_h, kernel_w = kernel.shape
        pad_h, pad_w = kernel_h // 2, kernel_w // 2

        padded = np.pad(image, ((pad_h, pad_h), (pad_w, pad_w)),
                       mode='constant', constant_values=False)

        result = np.zeros_like(image)

        for i in range(image.shape[0]):
            for j in range(image.shape[1]):
                region = padded[i:i+kernel_h, j:j+kernel_w]

                if operation == 'erosion':
                    result[i, j] = np.all(region[kernel.astype(bool)])
                elif operation == 'dilation':
                    result[i, j] = np.any(region[kernel.astype(bool)])
                elif operation == 'opening':
                    # Erosion puis dilation
                    eroded = np.all(region[kernel.astype(bool)])
                    # Pour simplifier, on fait juste erosion ici
                    result[i, j] = eroded

        return result

    # Définition des éléments structurants
    # Carré 3x3
    kernel_square = np.ones((3, 3), dtype=bool)

    # Croix
    kernel_cross = np.zeros((3, 3), dtype=bool)
    kernel_cross[1, :] = True  # Ligne horizontale
    kernel_cross[:, 1] = True  # Ligne verticale

    # Cercle (approximation)
    y_k, x_k = np.ogrid[:5, :5]
    center_k = 2
    kernel_circle = (x_k - center_k)**2 + (y_k - center_k)**2 <= 2.5**2

    kernels = {
        'Carré': kernel_square,
        'Croix': kernel_cross,
        'Cercle': kernel_circle
    }

    # Application des opérations morphologiques
    operations = ['erosion', 'dilation']
    results = {}

    for kernel_name, kernel in kernels.items():
        results[kernel_name] = {}

        for operation in operations:
            result = morphological_operation(image, kernel, operation)
            results[kernel_name][operation] = result

            print("10")

    # Opérations composées
    print("\nOPÉRATIONS COMPOSÉES:")

    # Opening: erosion puis dilation (enlève le bruit)
    def morphological_opening(image, kernel):
        eroded = morphological_operation(image, kernel, 'erosion')
        opened = morphological_operation(eroded, kernel, 'dilation')
        return opened

    # Closing: dilation puis erosion (remplit les trous)
    def morphological_closing(image, kernel):
        dilated = morphological_operation(image, kernel, 'dilation')
        closed = morphological_operation(dilated, kernel, 'erosion')
        return closed

    # Application
    opened = morphological_opening(image, kernel_square)
    closed = morphological_closing(image, kernel_square)

    print("Opening appliqué (réduction du bruit)")
    print("Closing appliqué (remplissage des trous)")

    # Analyse quantitative
    print("\nANALYSE QUANTITATIVE:")

    operations_results = {
        'Original': image,
        'Opened': opened,
        'Closed': closed
    }

    for name, result in operations_results.items():
        white_pixels = np.sum(result)
        proportion = white_pixels / result.size

        print("10")

    # Skeletonization (squelettisation)
    print("\nSQUELETTISATION:")

    def skeletonize_basic(image, max_iter=10):
        """Squelettisation basique (approximation)"""

        skeleton = image.copy()

        for iteration in range(max_iter):
            # Érosion
            eroded = morphological_operation(skeleton, kernel_cross, 'erosion')

            # Ouverture du résultat érodé
            opened = morphological_opening(eroded, kernel_cross)

            # Différence
            diff = eroded & ~opened

            # Mise à jour du squelette
            skeleton = skeleton & ~diff

            # Arrêt si plus de changements
            if np.sum(diff) == 0:
                break

        return skeleton

    skeleton = skeletonize_basic(image)

    print("Squelettisation appliquée")
    print(f"Pixels dans le squelette: {np.sum(skeleton)}")

    # Visualisation complète
    plt.figure(figsize=(18, 12))

    # Image originale
    plt.subplot(3, 4, 1)
    plt.imshow(image, cmap='binary')
    plt.title('Image Originale')
    plt.axis('off')

    # Résultats des opérations de base
    col = 2
    for kernel_name, ops in results.items():
        for op_name, result in ops.items():
            plt.subplot(3, 4, col)
            plt.imshow(result, cmap='binary')
            plt.title(f'{kernel_name}\n{op_name}')
            plt.axis('off')
            col += 1

    # Opérations composées
    plt.subplot(3, 4, 9)
    plt.imshow(opened, cmap='binary')
    plt.title('Opening\n(Réduction bruit)')
    plt.axis('off')

    plt.subplot(3, 4, 10)
    plt.imshow(closed, cmap='binary')
    plt.title('Closing\n(Remplissage trous)')
    plt.axis('off')

    # Squelette
    plt.subplot(3, 4, 11)
    plt.imshow(skeleton, cmap='binary')
    plt.title('Squelettisation')
    plt.axis('off')

    # Analyse morphologique
    plt.subplot(3, 4, 12)

    # Calcul des propriétés morphologiques
    from scipy import ndimage

    # Nombre de régions connectées
    labeled_image, num_features = ndimage.label(image)
    print(f"Nombre de régions connectées: {num_features}")

    # Tailles des régions
    region_sizes = ndimage.sum(image, labeled_image, range(1, num_features + 1))

    plt.hist(region_sizes, bins=20, alpha=0.7, color='blue', edgecolor='black')
    plt.xlabel('Taille de région')
    plt.ylabel('Fréquence')
    plt.title('Distribution\n des tailles')
    plt.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()

    # Analyse finale
    print("\nANALYSE FINALE:")
    print("• Erosion: réduit les structures")
    print("• Dilation: agrandit les structures")
    print("• Opening: enlève le bruit fin")
    print("• Closing: remplit les petits trous")
    print("• Squelettisation: réduit aux lignes centrales")
    print("• Chaque élément structurant a un effet différent")

advanced_morphological_operations()
```

---

## 🎯 GUIDE DE CHOIX : Quelle Technique pour Quel Cas ?

### **Choisissez les opérateurs de gradient quand :**
- **Détection de contours** simple et rapide
- **Applications temps réel** nécessitant de la vitesse
- **Bords nets** dans des images propres
- **Implémentation simple** sans dépendances externes

### **Choisissez la détection de coins quand :**
- **Points d'intérêt** pour l'appariement d'images
- **Suivi d'objets** dans des séquences vidéo
- **Stabilisation d'images** et recalage
- **Compression d'images** basée sur les caractéristiques

### **Choisissez le watershed quand :**
- **Segmentation multi-régions** automatique
- **Images avec bassins** et lignes de partage
- **Séparation d'objets** touchants
- **Analyse de textures** complexes

### **Choisissez la morphologie quand :**
- **Nettoyage d'images** binaires
- **Extraction de formes** géométriques
- **Analyse de textures** binaires
- **Préparation** pour d'autres algorithmes

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : Seuillage Incorrect des Gradients**

```python
print("=== PIÈGE : SEUILLAGE INCORRECT ===")

# ❌ MAUVAIS : Seuillage fixe
def bad_thresholding(gradient_magnitude):
    # Seuillage arbitraire
    bad_edges = gradient_magnitude > 0.5  # Valeur magique !

    return bad_edges

# ✅ BON : Seuillage adaptatif
def good_thresholding(gradient_magnitude):
    # Seuillage basé sur les statistiques
    mean_grad = np.mean(gradient_magnitude)
    std_grad = np.std(gradient_magnitude)

    # Seuillage adaptatif
    adaptive_threshold = mean_grad + 1.5 * std_grad
    good_edges = gradient_magnitude > adaptive_threshold

    # Ou seuillage par percentiles
    percentile_threshold = np.percentile(gradient_magnitude, 95)
    percentile_edges = gradient_magnitude > percentile_threshold

    return good_edges, percentile_edges

print("Seuillage adaptatif recommandé:")
print("• Basé sur les statistiques de l'image")
print("• Utilise percentiles pour la robustesse")
print("• S'adapte automatiquement au contenu")
```

### **Erreur #2 : Éléments Structurants Inappropriés**

```python
print("=== PIÈGE : ÉLÉMENTS STRUCTURANTS ===")

# ❌ MAUVAIS : Élément structurant trop grand
large_kernel = np.ones((15, 15), dtype=bool)  # Trop grand !

# ✅ BON : Taille adaptée à l'échelle des structures
def choose_kernel_size(image):
    """Choix automatique de la taille du kernel"""

    # Analyse de l'échelle des structures
    # Méthode simple: analyse de la transformée de Fourier
    fft_image = np.fft.fft2(image)
    fft_shifted = np.fft.fftshift(fft_image)
    magnitude = np.abs(fft_shifted)

    # Fréquences dominantes
    center_row, center_col = magnitude.shape[0] // 2, magnitude.shape[1] // 2
    profile = magnitude[center_row, :]

    # Estimation de la taille typique des structures
    peak_indices = np.where(profile > np.max(profile) * 0.1)[0]
    if len(peak_indices) > 1:
        structure_size = np.abs(peak_indices[-1] - peak_indices[0])
        kernel_size = max(3, min(15, structure_size // 10))
    else:
        kernel_size = 5  # Défaut

    kernel = np.ones((kernel_size, kernel_size), dtype=bool)
    return kernel

print("Choix intelligent de l'élément structurant:")
print("• Analyse automatique de l'échelle des structures")
print("• Adaptation à la taille des objets dans l'image")
print("• Évite le sur/sous-filtrage")
```

### **Erreur #3 : Détection de Coins Sans Filtrage**

```python
print("=== PIÈGE : DÉTECTION SANS FILTRAGE ===")

# ❌ MAUVAIS : Détection directe sur image bruitée
def bad_corner_detection(image):
    # Harris directement sur l'image bruitée
    corners = harris_corner_detection(image)  # Trop de faux positifs !

    return corners

# ✅ BON : Prétraitement avant détection
def good_corner_detection(image):
    # 1. Débruitage
    from scipy import ndimage
    smoothed = ndimage.gaussian_filter(image, sigma=1.0)

    # 2. Amélioration du contraste
    smoothed = (smoothed - np.min(smoothed)) / (np.max(smoothed) - np.min(smoothed))

    # 3. Détection de coins
    corners = harris_corner_detection(smoothed)

    # 4. Filtrage des coins (suppression des isolés)
    from scipy import ndimage
    # Érosion pour supprimer les coins isolés
    kernel = np.ones((3, 3))
    corners_filtered = ndimage.binary_erosion(corners, kernel)

    return corners_filtered

print("Pipeline complet pour la détection de coins:")
print("• Débruitage préalable")
print("• Amélioration du contraste")
print("• Détection de coins")
print("• Filtrage des résultats")
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Pipeline de Traitement d'Images Médicales**

```python
print("=== EXERCICE : IMAGES MÉDICALES ===")

def medical_image_pipeline():
    """Pipeline complet de traitement d'images médicales"""

    print("PIPELINE TRAITEMENT D'IMAGES MÉDICALES")
    print("=" * 50)

    # Simulation d'une image médicale (IRM cérébrale)
    np.random.seed(42)
    image_size = 256

    # Création d'une image synthétique représentant une coupe cérébrale
    x = np.linspace(-1, 1, image_size)
    y = np.linspace(-1, 1, image_size)
    X, Y = np.meshgrid(x, y)

    # Forme de base du cerveau
    brain_mask = X**2 + Y**2 < 0.8

    # Tissus différents (matière grise, blanche, liquide céphalorachidien)
    gray_matter = np.exp(-(X**2 + Y**2) / 0.5) * 0.8
    white_matter = np.exp(-(X**2 + Y**2) / 0.3) * 0.6
    csf = (X**2 + Y**2 < 0.1) * 1.0  # Liquide céphalorachidien

    # Anomalie simulée (tumeur)
    tumor_center = [0.3, 0.3]
    tumor_mask = ((X - tumor_center[0])**2 + (Y - tumor_center[1])**2) < 0.15
    tumor = tumor_mask * 0.9

    # Image finale avec bruit
    medical_image = brain_mask * (gray_matter + white_matter + csf + tumor)
    medical_image += 0.05 * np.random.randn(*medical_image.shape)
    medical_image = np.clip(medical_image, 0, 1)

    print(f"Image médicale synthétique générée: {medical_image.shape}")
    print("Structures simulées: matière grise, blanche, LCR, tumeur")

    # 1. Prétraitement
    print("\n1. PRÉTRAITEMENT:")

    # Correction du biais d'intensité (approximation)
    def bias_field_correction(image, sigma=5):
        """Correction du biais d'intensité"""
        from scipy import ndimage

        # Lissage pour estimer le biais
        smoothed = ndimage.gaussian_filter(image, sigma=sigma)

        # Correction
        bias_corrected = image / (smoothed + 1e-8)
        bias_corrected = (bias_corrected - np.min(bias_corrected)) / \
                        (np.max(bias_corrected) - np.min(bias_corrected))

        return bias_corrected

    preprocessed = bias_field_correction(medical_image)

    # Normalisation
    preprocessed = (preprocessed - np.mean(preprocessed)) / np.std(preprocessed)

    print("Prétraitement appliqué:")
    print("• Correction du biais d'intensité")
    print("• Normalisation des intensités")

    # 2. Segmentation
    print("\n2. SEGMENTATION:")

    def medical_segmentation(image, n_classes=4):
        """Segmentation spécialisée pour images médicales"""

        # Approche simplifiée: seuillage multi-niveaux
        thresholds = np.percentile(image, [25, 50, 75])

        segmented = np.zeros_like(image, dtype=int)

        # Classe 1: intensités basses (CSF)
        segmented[image <= thresholds[0]] = 1

        # Classe 2: intensités moyennes-basses (matière blanche)
        segmented[(image > thresholds[0]) & (image <= thresholds[1])] = 2

        # Classe 3: intensités moyennes-hautes (matière grise)
        segmented[(image > thresholds[1]) & (image <= thresholds[2])] = 3

        # Classe 4: intensités hautes (tumeur/anomalies)
        segmented[image > thresholds[2]] = 4

        return segmented, thresholds

    segmented, thresholds = medical_segmentation(preprocessed)

    print("Segmentation appliquée:")
    print(f"• Seuils: {thresholds}")
    print(f"• Classes: {np.unique(segmented)}")

    # Analyse des régions segmentées
    for class_id in range(1, 5):
        class_pixels = np.sum(segmented == class_id)
        class_percentage = class_pixels / segmented.size * 100

        if class_id == 1:
            tissue_type = "CSF (liquide)"
        elif class_id == 2:
            tissue_type = "Matière blanche"
        elif class_id == 3:
            tissue_type = "Matière grise"
        else:
            tissue_type = "Anomalie/Tumeur"

        print(".1f")

    # 3. Détection d'anomalies
    print("\n3. DÉTECTION D'ANOMALIES:")

    # Méthode: détection basée sur les statistiques locales
    def anomaly_detection(image, window_size=15):
        """Détection d'anomalies par statistiques locales"""

        # Calcul de la moyenne locale
        from scipy import ndimage

        local_mean = ndimage.uniform_filter(image, size=window_size)
        local_std = ndimage.generic_filter(image,
                                         lambda x: np.std(x),
                                         size=window_size)

        # Score d'anomalie: écart à la moyenne locale normalisé
        anomaly_score = np.abs(image - local_mean) / (local_std + 1e-8)

        # Seuillage adaptatif
        threshold = np.percentile(anomaly_score, 99)  # Top 1%
        anomalies = anomaly_score > threshold

        return anomalies, anomaly_score

    anomalies, anomaly_score = anomaly_detection(preprocessed)

    print("Détection d'anomalies:")
    print(f"• Pixels anormaux détectés: {np.sum(anomalies)}")
    print(".3f")

    # 4. Extraction de caractéristiques
    print("\n4. EXTRACTION DE CARACTÉRISTIQUES:")

    # Caractéristiques morphologiques de la tumeur détectée
    if np.sum(anomalies) > 0:
        # Masque de la région anormale
        anomaly_mask = anomalies

        # Propriétés morphologiques
        from scipy import ndimage

        # Étiquetage des régions connectées
        labeled_anomalies, num_regions = ndimage.label(anomaly_mask)

        print(f"Régions anormales détectées: {num_regions}")

        # Analyse de chaque région
        for region_id in range(1, num_regions + 1):
            region_mask = labeled_anomalies == region_id

            # Propriétés
            area = np.sum(region_mask)
            perimeter = np.sum(ndimage.binary_erosion(region_mask) != region_mask)

            # Centre de masse
            center_of_mass = ndimage.center_of_mass(region_mask)

            # Circularité (forme ronde)
            if perimeter > 0:
                circularity = 4 * np.pi * area / (perimeter ** 2)
            else:
                circularity = 0

            print("
Région {}:".format(region_id))
            print(".3f")
            print(".1f")
            print(".3f")

            if circularity > 0.7:
                shape_desc = "forme ronde (possible kyste)"
            elif circularity > 0.4:
                shape_desc = "forme irrégulière (possible tumeur)"
            else:
                shape_desc = "forme très irrégulière"

            print(f"  Interprétation: {shape_desc}")

    # 5. Visualisation médicale
    print("\n5. VISUALISATION MÉDICALE:")

    plt.figure(figsize=(18, 12))

    # Image originale
    plt.subplot(2, 4, 1)
    plt.imshow(medical_image, cmap='gray')
    plt.title('Image Originale\n(Coupe cérébrale)')
    plt.colorbar()
    plt.axis('off')

    # Image prétraitée
    plt.subplot(2, 4, 2)
    plt.imshow(preprocessed, cmap='gray')
    plt.title('Image Prétraitée\n(Biais corrigé)')
    plt.colorbar()
    plt.axis('off')

    # Segmentation
    plt.subplot(2, 4, 3)
    colors = ['black', 'blue', 'green', 'red', 'yellow']
    cmap = plt.matplotlib.colors.ListedColormap(colors[:len(np.unique(segmented))])
    plt.imshow(segmented, cmap=cmap)
    plt.title('Segmentation\n(4 tissus)')
    plt.colorbar(ticks=range(len(colors)))
    plt.axis('off')

    # Anomalies
    plt.subplot(2, 4, 4)
    plt.imshow(medical_image, cmap='gray', alpha=0.8)
    plt.imshow(anomalies, cmap='Reds', alpha=0.6)
    plt.title('Détection d\'Anomalies\n(Régions surlignées)')
    plt.axis('off')

    # Histogrammes
    plt.subplot(2, 4, 5)
    plt.hist(medical_image.flatten(), bins=50, alpha=0.7, color='blue', density=True)
    plt.xlabel('Intensité')
    plt.ylabel('Densité')
    plt.title('Histogramme Original')
    plt.grid(True, alpha=0.3)

    plt.subplot(2, 4, 6)
    plt.hist(preprocessed.flatten(), bins=50, alpha=0.7, color='green', density=True)
    plt.xlabel('Intensité')
    plt.ylabel('Densité')
    plt.title('Histogramme Prétraité')
    plt.grid(True, alpha=0.3)

    # Score d'anomalie
    plt.subplot(2, 4, 7)
    plt.imshow(anomaly_score, cmap='hot')
    plt.title('Score d\'Anomalie\n(Échelle de chaleur)')
    plt.colorbar(label='Score')
    plt.axis('off')

    # Statistiques
    plt.subplot(2, 4, 8)
    tissues = ['Background', 'CSF', 'White Matter', 'Gray Matter', 'Anomaly']
    sizes = [np.sum(segmented == i) for i in range(5)]

    bars = plt.bar(tissues, sizes, color=['gray', 'blue', 'white', 'pink', 'red'], alpha=0.7)
    plt.ylabel('Nombre de pixels')
    plt.title('Composition Tissulaire')
    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)

    # Ajout des valeurs sur les barres
    for bar, size in zip(bars, sizes):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
                f'{size:,}', ha='center', va='bottom', fontsize=8)

    plt.tight_layout()
    plt.show()

    # 6. Rapport diagnostique
    print("\n6. RAPPORT DIAGNOSTIQUE:")

    print("=" * 50)
    print("RAPPORT D'ANALYSE D'IMAGE MÉDICALE")
    print("=" * 50)

    print("
PATIENT: Simulation cérébrale synthétique"
    print(f"IMAGE: {medical_image.shape} pixels")

    print("
RÉSULTATS DE SEGMENTATION:")
    for i, tissue in enumerate(['Background', 'CSF', 'Matière Blanche', 'Matière Grise', 'Anomalie']):
        pixels = np.sum(segmented == i)
        percentage = pixels / segmented.size * 100
        print("10")

    print("
ANALYSE D'ANOMALIES:")
    anomaly_pixels = np.sum(anomalies)
    anomaly_percentage = anomaly_pixels / anomalies.size * 100
    print(".3f")

    if anomaly_pixels > 0:
        print("⚠️  ANOMALIE DÉTECTÉE - RECOMMANDATION: examen complémentaire")
    else:
        print("✅ Aucune anomalie détectée")

    print("
RECOMMANDATIONS:")
    print("• Vérifier les résultats avec un radiologue")
    print("• Considérer une analyse 3D si disponible")
    print("• Surveiller l'évolution des anomalies détectées")

    print("\n" + "=" * 50)
    print("FIN DU RAPPORT DIAGNOSTIQUE")
    print("=" * 50)

medical_image_pipeline()
```

---

## 🎉 CONCLUSION

**Le traitement d'images avancé avec NumPy permet d'implémenter des algorithmes sophistiqués** pour l'analyse d'images médicales, la vision par ordinateur, et l'inspection industrielle.

**Règle d'or :**
- **Comprendre les hypothèses** des algorithmes de traitement d'images
- **Choisir les bonnes primitives** (gradients, morphologie, segmentation)
- **Valider visuellement** chaque étape du pipeline
- **Optimiser les performances** pour les applications temps réel
- **Combiner NumPy** avec scikit-image pour des fonctionnalités avancées

---

## 📋 POINTS CLÉS À RETENIR

### **Opérateurs de Gradient :**
✅ **Sobel/Prewitt/Scharr** : Détection de bords directionnels
✅ **Harris/Shi-Tomasi** : Détection de coins robuste
✅ **Seuillage adaptatif** : Basé sur statistiques locales
✅ **Combinaisons** : Magnitude + direction du gradient

### **Morphologie Mathématique :**
✅ **Érosion/Dilation** : Modification de la taille des objets
✅ **Opening/Closing** : Nettoyage et remplissage
✅ **Éléments structurants** : Formes adaptées aux objets
✅ **Squelettisation** : Réduction aux lignes centrales

### **Segmentation :**
✅ **Watershed** : Segmentation basée sur bassins
✅ **Seuillage multi-niveaux** : Classification par intensité
✅ **Connexité** : Analyse des régions connectées
✅ **Validation** : Métriques de qualité de segmentation

### **Applications Médicales :**
✅ **Prétraitement** : Correction de biais, normalisation
✅ **Segmentation** : Identification des tissus
✅ **Détection d'anomalies** : Analyse statistique locale
✅ **Caractérisation** : Propriétés morphologiques

### **Optimisations :**
✅ **Vectorisation complète** : Élimination des boucles
✅ **Broadcasting intelligent** : Opérations efficaces
✅ **Types de données optimaux** : Précision vs mémoire
✅ **Cache-friendly** : Accès mémoire séquentiel

### **Bonnes Pratiques :**
✅ **Validation visuelle** : Inspection de chaque étape
✅ **Métriques quantitatives** : PSNR, SSIM, Dice coefficient
✅ **Robustesse** : Gestion du bruit et des artefacts
✅ **Performance** : Benchmark vs implémentations standard
✅ **Documentation** : Paramètres et résultats tracés
