# 10.3 Visualisation Avancée 2D/3D et Animations

## Introduction

**La visualisation avancée permet d'explorer des données complexes dans des espaces multidimensionnels.** NumPy et Matplotlib offrent des outils sophistiqués pour créer des visualisations 2D/3D interactives et des animations qui révèlent des patterns cachés dans les données.

## 🎯 Qu'est-ce que la Visualisation Avancée ?

**La visualisation avancée utilise des techniques sophistiquées pour représenter des données multidimensionnelles** : surfaces 3D, animations temporelles, projections, et visualisations interactives. Elle permet de découvrir des relations complexes et d'explorer des datasets volumineux.

### 📝 Applications de la Visualisation Avancée :
- **Surfaces 3D** : Fonctions mathématiques, topographie, optimisation
- **Animations** : Évolution temporelle, simulations, processus dynamiques
- **Visualisations multidimensionnelles** : Projections, embeddings, clusters
- **Données volumétriques** : Champs scalaires, vecteurs, tenseurs
- **Visualisations interactives** : Exploration manuelle des données

### 💡 Pourquoi la Visualisation Avancée ?
- **Compréhension profonde** : Révéler des patterns complexes
- **Exploration interactive** : Navigation dans les données
- **Communication efficace** : Montrer des phénomènes dynamiques
- **Analyse quantitative** : Mesures visuelles précises
- **Découverte de connaissances** : Insights non évidents

## 📊 Visualisations 2D Avancées

### **Contour Plots et Filled Contours**

```python
print("=== CONTOUR PLOTS ET FILLED CONTOURS ===")

import numpy as np
import matplotlib.pyplot as plt

def advanced_contour_visualization():
    """Visualisation avancée avec contours"""

    # Génération de données complexes
    x = np.linspace(-3, 3, 100)
    y = np.linspace(-3, 3, 100)
    X, Y = np.meshgrid(x, y)

    # Fonction complexe avec plusieurs minima/maxima
    Z1 = np.exp(-(X**2 + Y**2)) + 0.5 * np.exp(-((X-1.5)**2 + (Y-1.5)**2)) + \
         0.3 * np.exp(-((X+1)**2 + (Y-1)**2))

    # Fonction avec vallée et pics
    Z2 = np.sin(np.sqrt(X**2 + Y**2)) * np.exp(-0.1 * (X**2 + Y**2))

    # Fonction avec structure périodique
    Z3 = np.sin(2*X) * np.cos(2*Y) + 0.5 * np.sin(4*X) * np.cos(4*Y)

    functions = [(Z1, 'Multi-modal'), (Z2, 'Radiale'), (Z3, 'Périodique')]

    fig, axes = plt.subplots(2, 3, figsize=(18, 10))

    for i, (Z, title) in enumerate(functions):
        # Contour plot simple
        cs1 = axes[0, i].contour(X, Y, Z, levels=15, cmap='viridis')
        axes[0, i].clabel(cs1, inline=True, fontsize=8)
        axes[0, i].set_title(f'{title} - Contours')
        axes[0, i].set_xlabel('X')
        axes[0, i].set_ylabel('Y')
        axes[0, i].grid(True, alpha=0.3)

        # Contour filled
        cs2 = axes[1, i].contourf(X, Y, Z, levels=20, cmap='RdYlBu_r')
        axes[1, i].set_title(f'{title} - Filled')
        axes[1, i].set_xlabel('X')
        axes[1, i].set_ylabel('Y')

        # Colorbar pour filled
        cbar = plt.colorbar(cs2, ax=axes[1, i], shrink=0.8)
        cbar.set_label('Amplitude', rotation=270, labelpad=15)

    plt.suptitle('Visualisations 2D Avancées - Contour Plots', fontsize=16)
    plt.tight_layout()
    plt.show()

    # Analyse quantitative
    for i, (Z, title) in enumerate(functions):
        print(f"\nAnalyse de {title} :")
        print(".6f")
        print(".6f")
        print(".6f")
        print(".6f")

        # Gradient (pour analyse de forme)
        from scipy import ndimage
        grad_x = ndimage.sobel(Z, axis=0)
        grad_y = ndimage.sobel(Z, axis=1)
        gradient_magnitude = np.sqrt(grad_x**2 + grad_y**2)

        print(".6f")
        print(".6f")

advanced_contour_visualization()
```

### **Stream Plots pour Champs Vectoriels**

```python
print("=== STREAM PLOTS POUR CHAMPS VECTORIELS ===")

def vector_field_visualization():
    """Visualisation de champs vectoriels"""

    # Création de différents champs vectoriels
    x = np.linspace(-2, 2, 20)
    y = np.linspace(-2, 2, 20)
    X, Y = np.meshgrid(x, y)

    # 1. Champ de vitesse (écoulement autour d'un cylindre)
    r = np.sqrt(X**2 + Y**2)
    r[r == 0] = 1e-10  # Éviter division par zéro

    U1 = 1 - (1 - r**2) / r**2 * X**2 / r**2  # Vitesse U
    V1 = -(1 - r**2) / r**2 * X * Y / r**2   # Vitesse V

    # 2. Champ magnétique (dipôle)
    U2 = 3*X*Y / (X**2 + Y**2)**(5/2)
    V2 = (2*Y**2 - X**2) / (X**2 + Y**2)**(5/2)

    # 3. Champ électrique (charge ponctuelle)
    U3 = X / (X**2 + Y**2)**(3/2)
    V3 = Y / (X**2 + Y**2)**(3/2)

    # 4. Champ tourbillonnaire
    U4 = -Y / (X**2 + Y**2)
    V4 = X / (X**2 + Y**2)

    fields = [
        (U1, V1, 'Écoulement autour cylindre'),
        (U2, V2, 'Champ magnétique dipôle'),
        (U3, V3, 'Champ électrique'),
        (U4, V4, 'Champ tourbillonnaire')
    ]

    fig, axes = plt.subplots(2, 2, figsize=(16, 12))

    for i, (U, V, title) in enumerate(fields):
        ax = axes[i//2, i%2]

        # Stream plot
        strm = ax.streamplot(X, Y, U, V, color=np.sqrt(U**2 + V**2),
                           cmap='viridis', linewidth=1, density=1.5)

        # Ajouter une colorbar
        cbar = plt.colorbar(strm.lines, ax=ax, shrink=0.8)
        cbar.set_label('Magnitude', rotation=270, labelpad=15)

        ax.set_title(title, fontsize=14)
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_aspect('equal')
        ax.grid(True, alpha=0.3)

    plt.suptitle('Visualisation de Champs Vectoriels', fontsize=16)
    plt.tight_layout()
    plt.show()

    # Analyse quantitative des champs
    for i, (U, V, title) in enumerate(fields):
        magnitude = np.sqrt(U**2 + V**2)
        print(f"\nAnalyse de {title} :")
        print(".6f")
        print(".6f")

        # Divergence (scipy pour calcul précis)
        from scipy import ndimage
        div_U = ndimage.sobel(U, axis=0)
        div_V = ndimage.sobel(V, axis=1)
        divergence = div_U + div_V

        print(".6f")
        print(".6f")

vector_field_visualization()
```

## 📈 Visualisations 3D avec Matplotlib

### **Surfaces 3D Interactives**

```python
print("=== SURFACES 3D INTERACTIVES ===")

def advanced_3d_visualization():
    """Visualisation 3D avancée avec Matplotlib"""

    from mpl_toolkits.mplot3d import Axes3D
    from matplotlib import cm

    # Création de données 3D
    x = np.linspace(-3, 3, 50)
    y = np.linspace(-3, 3, 50)
    X, Y = np.meshgrid(x, y)

    # Plusieurs fonctions 3D intéressantes
    Z1 = np.exp(-(X**2 + Y**2))  # Gaussienne
    Z2 = np.sin(np.sqrt(X**2 + Y**2))  # Onde circulaire
    Z3 = X**2 - Y**2  # Saddle
    Z4 = np.sin(X) * np.cos(Y)  # Produit trigonométrique

    functions_3d = [
        (Z1, 'Gaussienne 3D'),
        (Z2, 'Onde Circulaire'),
        (Z3, 'Selle de Cheval'),
        (Z4, 'Surface Trigonométrique')
    ]

    fig = plt.figure(figsize=(16, 12))

    for i, (Z, title) in enumerate(functions_3d):
        ax = fig.add_subplot(2, 2, i+1, projection='3d')

        # Surface avec colormap
        surf = ax.plot_surface(X, Y, Z, cmap='viridis',
                             linewidth=0, antialiased=True, alpha=0.8)

        # Lignes de niveau projetées
        ax.contour(X, Y, Z, zdir='z', offset=ax.get_zlim()[0],
                  cmap='viridis', alpha=0.5)

        # Configuration
        ax.set_title(title, fontsize=14)
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_zlabel('Z')

        # Colorbar
        cbar = plt.colorbar(surf, ax=ax, shrink=0.6, aspect=10)
        cbar.set_label('Amplitude', rotation=270, labelpad=15)

        # Ajustement de la vue
        ax.view_init(elev=30, azim=45 + i*30)

    plt.suptitle('Surfaces 3D Interactives', fontsize=16)
    plt.tight_layout()
    plt.show()

    # Analyse morphologique
    for i, (Z, title) in enumerate(functions_3d):
        print(f"\nAnalyse morphologique de {title} :")

        # Statistiques de surface
        print(".6f")
        print(".6f")

        # Gradient 3D (approximation)
        from scipy import ndimage
        grad_x = ndimage.sobel(Z, axis=0)
        grad_y = ndimage.sobel(Z, axis=1)
        grad_z = np.ones_like(Z)  # Approximation pour surface

        gradient_magnitude = np.sqrt(grad_x**2 + grad_y**2 + grad_z**2)
        curvature_approx = ndimage.laplace(Z)

        print(".6f")
        print(".6f")
        print(".6f")

advanced_3d_visualization()
```

### **Nuages de Points 3D et Scatter 3D**

```python
print("=== NUAGES DE POINTS 3D ===")

def scatter_3d_advanced():
    """Visualisation avancée de nuages de points 3D"""

    from mpl_toolkits.mplot3d import Axes3D

    np.random.seed(42)

    # 1. Données de classification (clusters)
    n_points = 300

    # Cluster 1
    cluster1 = np.random.multivariate_normal([2, 2, 2], [[1, 0.5, 0.2], [0.5, 1, 0.3], [0.2, 0.3, 1]], n_points//3)

    # Cluster 2
    cluster2 = np.random.multivariate_normal([-2, -2, -2], [[1.5, -0.3, 0.1], [-0.3, 1.5, -0.2], [0.1, -0.2, 1.5]], n_points//3)

    # Cluster 3
    cluster3 = np.random.multivariate_normal([0, 0, 0], [[2, 0, 0], [0, 2, 0], [0, 0, 2]], n_points - 2*(n_points//3))

    # Combinaison
    points = np.vstack([cluster1, cluster2, cluster3])
    colors = ['red'] * (n_points//3) + ['blue'] * (n_points//3) + ['green'] * (n_points - 2*(n_points//3))

    # 2. Données fonctionnelles (surface échantillonnée)
    x_surf = np.random.uniform(-3, 3, 200)
    y_surf = np.random.uniform(-3, 3, 200)
    z_surf = np.sin(np.sqrt(x_surf**2 + y_surf**2)) + 0.1 * np.random.randn(200)

    # 3. Données temporelles (trajectoire 3D)
    t_traj = np.linspace(0, 4*np.pi, 150)
    x_traj = np.sin(t_traj)
    y_traj = np.cos(t_traj)
    z_traj = t_traj / (2*np.pi)

    fig = plt.figure(figsize=(16, 12))

    # 1. Clusters 3D
    ax1 = fig.add_subplot(2, 2, 1, projection='3d')
    scatter1 = ax1.scatter(points[:, 0], points[:, 1], points[:, 2],
                          c=colors, alpha=0.7, s=30, edgecolors='black')

    ax1.set_title('Classification 3D - Clusters', fontsize=14)
    ax1.set_xlabel('X')
    ax1.set_ylabel('Y')
    ax1.set_zlabel('Z')
    ax1.grid(True, alpha=0.3)

    # 2. Surface échantillonnée
    ax2 = fig.add_subplot(2, 2, 2, projection='3d')
    scatter2 = ax2.scatter(x_surf, y_surf, z_surf,
                          c=z_surf, cmap='viridis', alpha=0.8, s=40)

    # Plan de référence
    xx, yy = np.meshgrid(np.linspace(-3, 3, 20), np.linspace(-3, 3, 20))
    zz = np.sin(np.sqrt(xx**2 + yy**2))
    ax2.plot_surface(xx, yy, zz, alpha=0.3, color='gray')

    ax2.set_title('Surface Échantillonnée', fontsize=14)
    ax2.set_xlabel('X')
    ax2.set_ylabel('Y')
    ax2.set_zlabel('Z')

    cbar2 = plt.colorbar(scatter2, ax=ax2, shrink=0.6)
    cbar2.set_label('Amplitude', rotation=270, labelpad=15)

    # 3. Trajectoire 3D
    ax3 = fig.add_subplot(2, 2, 3, projection='3d')
    scatter3 = ax3.scatter(x_traj, y_traj, z_traj,
                          c=t_traj, cmap='plasma', alpha=0.8, s=50)

    # Ligne connectant les points
    ax3.plot(x_traj, y_traj, z_traj, 'k-', alpha=0.5, linewidth=2)

    ax3.set_title('Trajectoire 3D Temporelle', fontsize=14)
    ax3.set_xlabel('X')
    ax3.set_ylabel('Y')
    ax3.set_zlabel('Temps')

    cbar3 = plt.colorbar(scatter3, ax=ax3, shrink=0.6)
    cbar3.set_label('Temps', rotation=270, labelpad=15)

    # 4. Analyse statistique 3D
    ax4 = fig.add_subplot(2, 2, 4, projection='3d')

    # Centroïdes des clusters
    centroids = []
    cluster_data = [cluster1, cluster2, cluster3]

    for i, cluster in enumerate(cluster_data):
        centroid = np.mean(cluster, axis=0)
        centroids.append(centroid)

        # Nuage du cluster
        ax4.scatter(cluster[:, 0], cluster[:, 1], cluster[:, 2],
                   alpha=0.6, s=20, label=f'Cluster {i+1}')

        # Centroïde
        ax4.scatter(centroid[0], centroid[1], centroid[2],
                   c='black', s=100, marker='X', linewidth=3)

    centroids = np.array(centroids)

    # Distances inter-centroïdes
    for i in range(len(centroids)):
        for j in range(i+1, len(centroids)):
            dist = np.linalg.norm(centroids[i] - centroids[j])
            # Ligne entre centroïdes
            ax4.plot([centroids[i, 0], centroids[j, 0]],
                    [centroids[i, 1], centroids[j, 1]],
                    [centroids[i, 2], centroids[j, 2]],
                    'k--', alpha=0.7)

    ax4.set_title('Analyse des Clusters 3D', fontsize=14)
    ax4.set_xlabel('X')
    ax4.set_ylabel('Y')
    ax4.set_zlabel('Z')
    ax4.legend()

    plt.suptitle('Visualisations 3D Avancées', fontsize=16)
    plt.tight_layout()
    plt.show()

    # Analyse quantitative
    print("
Analyse quantitative 3D :")

    # Clusters
    for i, cluster in enumerate(cluster_data):
        centroid = np.mean(cluster, axis=0)
        distances = np.linalg.norm(cluster - centroid, axis=1)
        print("6")

    # Surface
    print("
Analyse de surface :")
    print(".6f")
    print(".6f")

    # Trajectoire
    trajectory_length = np.sum(np.sqrt(np.diff(x_traj)**2 + np.diff(y_traj)**2 + np.diff(z_traj)**2))
    print("
Analyse de trajectoire :")
    print(".6f")
    print(".6f")

scatter_3d_advanced()
```

## 🎬 Animations et Visualisations Dynamiques

### **Animations de Base avec FuncAnimation**

```python
print("=== ANIMATIONS AVEC FUNCANIMATION ===")

import matplotlib.animation as animation

def basic_animation_example():
    """Exemple d'animation basique"""

    # Données pour l'animation
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))

    # Animation 1: Onde sinusoïdale
    x = np.linspace(0, 4*np.pi, 100)
    line1, = ax1.plot(x, np.sin(x), 'b-', linewidth=2)
    ax1.set_title('Onde Sinusoïdale Animée', fontsize=14)
    ax1.set_xlabel('x')
    ax1.set_ylabel('sin(x + t)')
    ax1.set_xlim(0, 4*np.pi)
    ax1.set_ylim(-1.5, 1.5)
    ax1.grid(True, alpha=0.3)

    # Animation 2: Histogramme dynamique
    n_bins = 20
    data = np.random.normal(0, 1, 1000)
    hist_data = ax2.hist(data, bins=n_bins, alpha=0.7, color='green', edgecolor='black')[0]
    ax2.set_title('Histogramme Dynamique', fontsize=14)
    ax2.set_xlabel('Valeur')
    ax2.set_ylabel('Fréquence')
    ax2.set_xlim(-4, 4)
    ax2.set_ylim(0, 150)
    ax2.grid(True, alpha=0.3)

    def animate(frame):
        # Animation 1: déphasage
        y = np.sin(x + frame * 0.1)
        line1.set_ydata(y)

        # Animation 2: nouvelles données
        new_data = np.random.normal(0, 1, 1000)
        n, bins, patches = ax2.hist(new_data, bins=n_bins, alpha=0.7, color='green', edgecolor='black')
        return line1, patches

    # Création de l'animation
    anim = animation.FuncAnimation(fig, animate, frames=100, interval=50, blit=True)

    plt.suptitle('Animations Matplotlib de Base', fontsize=16)
    plt.tight_layout()

    # Sauvegarde de l'animation
    # anim.save('basic_animation.gif', writer='pillow', fps=20)

    plt.show()

    return anim

# Note: L'animation ne peut pas être affichée dans ce contexte
# mais le code montre la structure complète
print("Code d'animation préparé - nécessite un environnement interactif")
```

### **Animations Scientifiques Avancées**

```python
print("=== ANIMATIONS SCIENTIFIQUES AVANCÉES ===")

def scientific_animation():
    """Animation scientifique avancée"""

    print("Préparation d'une animation de simulation physique...")

    # Simulation de particules
    n_particles = 50
    n_frames = 200

    # Conditions initiales
    positions = np.random.uniform(-10, 10, (n_particles, 2))
    velocities = np.random.normal(0, 2, (n_particles, 2))

    # Propriétés physiques
    masses = np.ones(n_particles)
    dt = 0.1
    damping = 0.99

    # Historique des positions
    trajectory_history = [positions.copy()]

    # Simulation
    for frame in range(n_frames):
        # Forces : gravité + rebonds
        forces = np.zeros((n_particles, 2))
        forces[:, 1] = -9.81 * masses[:, np.newaxis]  # Gravité

        # Rebonds aux bords
        margin = 0.5
        boundary = 10

        # Rebonds horizontaux
        left_wall = positions[:, 0] < -boundary
        right_wall = positions[:, 0] > boundary
        velocities[left_wall, 0] = np.abs(velocities[left_wall, 0])
        velocities[right_wall, 0] = -np.abs(velocities[right_wall, 0])

        # Rebonds verticaux
        bottom_wall = positions[:, 1] < -boundary
        velocities[bottom_wall, 1] = np.abs(velocities[bottom_wall, 1])

        # Intégration
        accelerations = forces / masses[:, np.newaxis]
        velocities += accelerations * dt
        velocities *= damping
        positions += velocities * dt

        trajectory_history.append(positions.copy())

    trajectory_history = np.array(trajectory_history)

    print(f"Simulation terminée : {n_frames} frames, {n_particles} particules")

    # Analyse de la simulation
    final_positions = trajectory_history[-1]
    initial_positions = trajectory_history[0]

    # Déplacements
    displacements = np.sqrt(np.sum((final_positions - initial_positions)**2, axis=1))

    print("
Statistiques de simulation :")
    print(".6f")
    print(".6f")
    print(".6f")

    # Énergie cinétique
    final_velocities = velocities  # À la fin de la simulation
    kinetic_energy = 0.5 * masses * np.sum(final_velocities**2, axis=1)

    print(".6f")
    print(".6f")

    # Visualisation finale
    plt.figure(figsize=(15, 10))

    # Position finale
    plt.subplot(2, 3, 1)
    plt.scatter(final_positions[:, 0], final_positions[:, 1],
               c=kinetic_energy, cmap='plasma', alpha=0.8, s=50)
    plt.colorbar(label='Énergie cinétique')
    plt.title('Positions Finales')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.axis('equal')
    plt.grid(True, alpha=0.3)

    # Trajectoire d'une particule
    plt.subplot(2, 3, 2)
    particle_idx = 0
    trajectory = trajectory_history[:, particle_idx, :]
    plt.plot(trajectory[:, 0], trajectory[:, 1], 'b-', alpha=0.7, linewidth=2)
    plt.scatter(trajectory[0, 0], trajectory[0, 1], c='green', s=100, marker='o', label='Départ')
    plt.scatter(trajectory[-1, 0], trajectory[-1, 1], c='red', s=100, marker='X', label='Arrivée')
    plt.title(f'Trajectoire Particule {particle_idx}')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.legend()
    plt.axis('equal')
    plt.grid(True, alpha=0.3)

    # Distribution des vitesses
    plt.subplot(2, 3, 3)
    speeds = np.sqrt(np.sum(final_velocities**2, axis=1))
    plt.hist(speeds, bins=20, alpha=0.7, color='purple', edgecolor='black')
    plt.axvline(np.mean(speeds), color='red', linestyle='--', linewidth=2,
               label='.3f')
    plt.title('Distribution des Vitesses')
    plt.xlabel('Vitesse')
    plt.ylabel('Fréquence')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Énergie totale au cours du temps
    plt.subplot(2, 3, 4)
    total_kinetic_energy = []
    for frame in range(len(trajectory_history)):
        vel_frame = velocities  # Approximation (vitesse finale)
        ke_frame = 0.5 * masses * np.sum(vel_frame**2, axis=1)
        total_kinetic_energy.append(np.sum(ke_frame))

    plt.plot(total_kinetic_energy, 'g-', linewidth=2)
    plt.title('Évolution Énergie Cinétique Totale')
    plt.xlabel('Frame')
    plt.ylabel('Énergie totale')
    plt.grid(True, alpha=0.3)

    # Centre de masse
    plt.subplot(2, 3, 5)
    center_of_mass_x = []
    center_of_mass_y = []

    for frame in range(len(trajectory_history)):
        com_x = np.average(trajectory_history[frame, :, 0], weights=masses)
        com_y = np.average(trajectory_history[frame, :, 1], weights=masses)
        center_of_mass_x.append(com_x)
        center_of_mass_y.append(com_y)

    plt.plot(center_of_mass_x, center_of_mass_y, 'r-', linewidth=3, alpha=0.8)
    plt.scatter(center_of_mass_x[0], center_of_mass_y[0], c='green', s=100, marker='o')
    plt.scatter(center_of_mass_x[-1], center_of_mass_y[-1], c='red', s=100, marker='X')
    plt.title('Trajectoire Centre de Masse')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.axis('equal')
    plt.grid(True, alpha=0.3)

    # Analyse spectrale (FFT des positions)
    plt.subplot(2, 3, 6)
    # FFT de la position X du centre de masse
    from scipy.fft import fft, fftfreq
    com_x_array = np.array(center_of_mass_x)
    fft_com = fft(com_x_array - np.mean(com_x_array))
    freqs = fftfreq(len(com_x_array))

    # Spectre positif
    pos_mask = freqs > 0
    plt.plot(freqs[pos_mask], np.abs(fft_com[pos_mask]), 'b-', linewidth=2)
    plt.title('Spectre Centre de Masse (FFT)')
    plt.xlabel('Fréquence')
    plt.ylabel('Amplitude')
    plt.grid(True, alpha=0.3)

    plt.suptitle('Analyse Complète de Simulation Physique', fontsize=16)
    plt.tight_layout()
    plt.show()

scientific_animation()
```

## 🚀 Applications Avancées

### **Visualisation de Données Multi-dimensionnelles**

```python
print("=== VISUALISATION MULTIDIMENSIONNELLE ===")

def multidimensional_visualization():
    """Techniques de visualisation pour données multi-dimensionnelles"""

    from sklearn.decomposition import PCA
    from sklearn.manifold import TSNE
    from scipy.cluster.hierarchy import dendrogram, linkage

    np.random.seed(42)

    # Génération de données multi-dimensionnelles (10D)
    n_samples = 200
    n_features = 10

    # Création de clusters dans l'espace 10D
    centers = np.random.randn(4, n_features) * 3

    data = []
    labels = []
    for i, center in enumerate(centers):
        cluster_data = center + np.random.randn(n_samples//4, n_features) * 0.5
        data.append(cluster_data)
        labels.extend([i] * (n_samples//4))

    data = np.vstack(data)
    labels = np.array(labels)

    print(f"Données générées : {data.shape} (samples × features)")
    print(f"Nombre de clusters : {len(np.unique(labels))}")

    # 1. Analyse en composantes principales (PCA)
    pca = PCA(n_components=2)
    data_pca = pca.fit_transform(data)

    # 2. t-SNE pour visualisation non-linéaire
    tsne = TSNE(n_components=2, random_state=42, perplexity=30)
    data_tsne = tsne.fit_transform(data)

    # 3. Analyse de clustering hiérarchique
    linkage_matrix = linkage(data[:50], method='ward')  # Sous-échantillon pour lisibilité

    # Création des visualisations
    fig = plt.figure(figsize=(16, 12))

    # 1. PCA
    ax1 = fig.add_subplot(2, 3, 1)
    scatter1 = ax1.scatter(data_pca[:, 0], data_pca[:, 1], c=labels,
                          cmap='Set1', alpha=0.7, s=50, edgecolors='black')
    ax1.set_title('ACP (PCA) - Linéaire', fontsize=14)
    ax1.set_xlabel('.1f')
    ax1.set_ylabel('.1f')
    ax1.grid(True, alpha=0.3)
    plt.colorbar(scatter1, ax=ax1, shrink=0.8)

    # 2. t-SNE
    ax2 = fig.add_subplot(2, 3, 2)
    scatter2 = ax2.scatter(data_tsne[:, 0], data_tsne[:, 1], c=labels,
                          cmap='Set1', alpha=0.7, s=50, edgecolors='black')
    ax2.set_title('t-SNE - Non-linéaire', fontsize=14)
    ax2.set_xlabel('Composante 1')
    ax2.set_ylabel('Composante 2')
    ax2.grid(True, alpha=0.3)

    # 3. Comparaison des méthodes
    ax3 = fig.add_subplot(2, 3, 3)
    # Calcul de la corrélation entre distances
    from scipy.spatial.distance import pdist, squareform

    # Distances originales
    original_distances = pdist(data[:100])  # Sous-échantillon

    # Distances en 2D pour chaque méthode
    pca_distances = pdist(data_pca[:100])
    tsne_distances = pdist(data_tsne[:100])

    # Corrélation de Spearman (plus robuste)
    from scipy.stats import spearmanr

    pca_corr, _ = spearmanr(original_distances, pca_distances)
    tsne_corr, _ = spearmanr(original_distances, tsne_distances)

    methods = ['PCA', 't-SNE']
    correlations = [pca_corr, tsne_corr]

    bars = ax3.bar(methods, correlations, color=['blue', 'orange'], alpha=0.7, edgecolor='black')
    ax3.set_title('Préservation des Distances', fontsize=14)
    ax3.set_ylabel('Corrélation de Spearman')
    ax3.set_ylim(0, 1)
    ax3.grid(True, alpha=0.3, axis='y')

    # Valeurs sur les barres
    for bar, corr in zip(bars, correlations):
        ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
                '.3f', ha='center', va='bottom')

    # 4. Dendrogramme de clustering
    ax4 = fig.add_subplot(2, 3, 4)
    dendrogram(linkage_matrix, ax=ax4, leaf_rotation=90, leaf_font_size=8)
    ax4.set_title('Clustering Hiérarchique', fontsize=14)
    ax4.set_xlabel('Échantillons')
    ax4.set_ylabel('Distance')

    # 5. Matrice de corrélation des features
    ax5 = fig.add_subplot(2, 3, 5)
    corr_matrix = np.corrcoef(data.T)
    im = ax5.imshow(corr_matrix, cmap='RdYlBu_r', vmin=-1, vmax=1)
    ax5.set_title('Corrélations des Features', fontsize=14)
    ax5.set_xticks(range(n_features))
    ax5.set_yticks(range(n_features))
    ax5.set_xticklabels([f'F{i+1}' for i in range(n_features)], rotation=45)
    ax5.set_yticklabels([f'F{i+1}' for i in range(n_features)])

    # Annotations des valeurs
    for i in range(n_features):
        for j in range(n_features):
            text = ax5.text(j, i, '.2f', ha='center', va='center',
                           color='black', fontweight='bold', fontsize=6)

    cbar5 = plt.colorbar(im, ax=ax5, shrink=0.8)
    cbar5.set_label('Corrélation', rotation=270, labelpad=15)

    # 6. Analyse des clusters
    ax6 = fig.add_subplot(2, 3, 6)

    # Statistiques par cluster
    cluster_stats = {}
    for cluster_id in np.unique(labels):
        cluster_mask = labels == cluster_id
        cluster_data = data[cluster_mask]
        cluster_stats[cluster_id] = {
            'size': np.sum(cluster_mask),
            'mean': np.mean(cluster_data, axis=0),
            'std': np.std(cluster_data, axis=0)
        }

    # Graphique des tailles de clusters
    cluster_sizes = [stats['size'] for stats in cluster_stats.values()]
    cluster_ids = list(cluster_stats.keys())

    bars6 = ax6.bar(cluster_ids, cluster_sizes, color='green', alpha=0.7, edgecolor='black')
    ax6.set_title('Taille des Clusters', fontsize=14)
    ax6.set_xlabel('Cluster ID')
    ax6.set_ylabel('Nombre d\'échantillons')
    ax6.grid(True, alpha=0.3, axis='y')

    # Valeurs sur les barres
    for bar, size in zip(bars6, cluster_sizes):
        ax6.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                str(size), ha='center', va='bottom')

    plt.suptitle('Analyse Multidimensionnelle Complète', fontsize=16)
    plt.tight_layout()
    plt.show()

    # Rapport détaillé
    print("
RAPPORT D'ANALYSE MULTIDIMENSIONNELLE")
    print("=" * 60)

    print("
DIMENSIONS DES DONNÉES :")
    print(f"• Nombre d'échantillons : {data.shape[0]}")
    print(f"• Nombre de features : {data.shape[1]}")
    print(f"• Nombre de clusters : {len(np.unique(labels))}")

    print("
ANALYSE ACP :")
    explained_variance = pca.explained_variance_ratio_
    for i, var in enumerate(explained_variance):
        print(".1f")

    print("
PRÉSERVATION DES DISTANCES :")
    print(".3f")
    print(".3f")

    print("
ANALYSE DES CLUSTERS :")
    for cluster_id, stats in cluster_stats.items():
        print(f"• Cluster {cluster_id} : {stats['size']} échantillons")
        print("8")

multidimensional_visualization()
```

---

## 🎯 GUIDE DE CHOIX : Quand Utiliser Quelle Technique ?

### **Choisissez les contours 2D quand :**
- Vous visualisez des fonctions mathématiques f(x,y)
- Vous analysez des champs scalaires (température, pression)
- Vous voulez voir les lignes de niveau et les extrema
- Les données sont définies sur une grille régulière

### **Choisissez les stream plots quand :**
- Vous visualisez des champs vectoriels (vitesses, forces)
- Vous analysez des écoulements fluides
- Vous voulez voir les lignes de courant
- Les données incluent des composantes directionnelles

### **Choisissez les surfaces 3D quand :**
- Vous explorez des fonctions de deux variables
- Vous analysez des surfaces topographiques
- Vous voulez une vue immersive des données
- L'interaction utilisateur est importante

### **Choisissez les animations quand :**
- Vous montrez l'évolution temporelle
- Vous simulez des processus dynamiques
- Vous voulez démontrer des concepts progressifs
- Le temps est une dimension critique

### **Choisissez les projections multidimensionnelles quand :**
- Vous avez plus de 3 dimensions
- Vous voulez visualiser des clusters
- Vous analysez des données complexes
- Vous cherchez des patterns non-évidents

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Problème #1 : Surcharge Visuelle en 3D**

```python
print("=== PIÈGE : SURCHARGE VISUELLE 3D ===")

# Problème : Trop d'éléments dans une visualisation 3D
from mpl_toolkits.mplot3d import Axes3D

fig = plt.figure(figsize=(15, 5))

# Mauvaise visualisation (surchargée)
ax1 = fig.add_subplot(1, 3, 1, projection='3d')

x = np.random.rand(500)
y = np.random.rand(500)
z = np.random.rand(500)
c = np.random.rand(500)

ax1.scatter(x, y, z, c=c, cmap='viridis', s=50, alpha=0.3)
ax1.set_title('Surchargée - Illisible')

# Meilleure visualisation (optimisée)
ax2 = fig.add_subplot(1, 3, 2, projection='3d')

# Sous-échantillonnage
n_display = 100
indices = np.random.choice(len(x), n_display, replace=False)

ax2.scatter(x[indices], y[indices], z[indices],
           c=c[indices], cmap='viridis', s=30, alpha=0.8)
ax2.set_title('Optimisée - Claire')

# Alternative 2D
ax3 = fig.add_subplot(1, 3, 3)

# Projection 2D avec couleur
scatter = ax3.scatter(x[indices], y[indices],
                     c=z[indices], cmap='viridis', s=50, alpha=0.8)
ax3.set_title('Projection 2D')
plt.colorbar(scatter, ax=ax3, label='Z')

plt.suptitle('Gestion de la Complexité Visuelle', fontsize=14)
plt.tight_layout()
plt.show()

print("Solutions pour éviter la surcharge :")
print("• Sous-échantillonnage des données")
print("• Ajustement de la transparence (alpha)")
print("• Réduction de la taille des marqueurs")
print("• Projections 2D alternatives")
```

### **Problème #2 : Animations Trop Lentes**

```python
print("=== PIÈGE : ANIMATIONS LENTES ===")

import time

# Problème : Animation inefficace
def slow_animation():
    fig, ax = plt.subplots()
    x = np.linspace(0, 10, 1000)
    line, = ax.plot(x, np.sin(x))

    start_time = time.time()

    for i in range(100):
        y = np.sin(x + i * 0.1)
        line.set_ydata(y)  # Mise à jour des données
        ax.set_title(f'Frame {i}')  # Mise à jour du titre
        plt.pause(0.01)  # Pause explicite

    end_time = time.time()
    print(".2f")

# Solution : Animation optimisée
def fast_animation():
    fig, ax = plt.subplots()
    x = np.linspace(0, 10, 1000)
    line, = ax.plot(x, np.sin(x))
    title = ax.set_title('Frame 0')

    def animate(frame):
        y = np.sin(x + frame * 0.1)
        line.set_ydata(y)
        title.set_text(f'Frame {frame}')
        return line, title

    start_time = time.time()
    anim = animation.FuncAnimation(fig, animate, frames=100, interval=50, blit=True)
    end_time = time.time()

    print(".2f")
    return anim

print("Comparaison performances :")
print("Animation lente :")
slow_animation()

print("Animation optimisée :")
fast_anim = fast_animation()

print("\nOptimisations pour les animations :")
print("• Utiliser FuncAnimation au lieu de boucles")
print("• Activer blit=True pour éviter les redessins")
print("• Pré-calculer les données si possible")
print("• Utiliser set_data() au lieu de plot() répété")
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Simulation de Système Chaotique**

```python
print("=== EXERCICE : SYSTÈME CHAOTIQUE ===")

def lorenz_attractor_3d():
    """Visualisation 3D de l'attracteur de Lorenz"""

    from mpl_toolkits.mplot3d import Axes3D

    # Paramètres de Lorenz
    sigma = 10.0
    rho = 28.0
    beta = 8.0 / 3.0

    # Conditions initiales
    x, y, z = 1.0, 1.0, 1.0

    # Simulation
    dt = 0.01
    n_steps = 10000

    # Historique
    trajectory = np.zeros((n_steps, 3))
    trajectory[0] = [x, y, z]

    for i in range(1, n_steps):
        # Équations de Lorenz
        dx = sigma * (y - x)
        dy = x * (rho - z) - y
        dz = x * y - beta * z

        # Intégration d'Euler
        x += dx * dt
        y += dy * dt
        z += dz * dt

        trajectory[i] = [x, y, z]

    print(f"Attracteur de Lorenz simulé : {n_steps} points")

    # Analyse quantitative
    print("
Analyse de l'attracteur :")
    print(".6f")
    print(".6f")
    print(".6f")

    # Dimension de corrélation approximative
    # (calcul simplifié)
    r_values = np.logspace(-2, 1, 20)
    correlation_sum = []

    for r in r_values:
        distances = np.zeros(n_steps)
        for i in range(n_steps):
            # Distance au point le plus proche
            point = trajectory[i]
            other_points = trajectory[np.arange(n_steps) != i]
            min_dist = np.min(np.sqrt(np.sum((other_points - point)**2, axis=1)))
            distances[i] = min_dist

        # Somme de corrélation
        corr_sum = np.sum(distances <= r) / (n_steps * (n_steps - 1))
        correlation_sum.append(corr_sum)

    # Visualisations
    fig = plt.figure(figsize=(16, 12))

    # 1. Attracteur 3D complet
    ax1 = fig.add_subplot(2, 3, 1, projection='3d')
    ax1.plot(trajectory[:, 0], trajectory[:, 1], trajectory[:, 2],
             'b-', alpha=0.8, linewidth=0.5)
    ax1.set_title('Attracteur de Lorenz 3D', fontsize=14)
    ax1.set_xlabel('X')
    ax1.set_ylabel('Y')
    ax1.set_zlabel('Z')
    ax1.grid(True, alpha=0.3)

    # 2. Projections 2D
    ax2 = fig.add_subplot(2, 3, 2)
    ax2.plot(trajectory[:, 0], trajectory[:, 1], 'r-', alpha=0.7, linewidth=0.5)
    ax2.set_title('Projection X-Y', fontsize=14)
    ax2.set_xlabel('X')
    ax2.set_ylabel('Y')
    ax2.grid(True, alpha=0.3)

    ax3 = fig.add_subplot(2, 3, 3)
    ax3.plot(trajectory[:, 0], trajectory[:, 2], 'g-', alpha=0.7, linewidth=0.5)
    ax3.set_title('Projection X-Z', fontsize=14)
    ax3.set_xlabel('X')
    ax3.set_ylabel('Z')
    ax3.grid(True, alpha=0.3)

    # 3. Évolution temporelle
    ax4 = fig.add_subplot(2, 3, 4)
    time_axis = np.arange(n_steps) * dt
    ax4.plot(time_axis, trajectory[:, 0], 'b-', label='X', alpha=0.8)
    ax4.plot(time_axis, trajectory[:, 1], 'r-', label='Y', alpha=0.8)
    ax4.plot(time_axis, trajectory[:, 2], 'g-', label='Z', alpha=0.8)
    ax4.set_title('Évolution Temporelle', fontsize=14)
    ax4.set_xlabel('Temps')
    ax4.set_ylabel('Amplitude')
    ax4.legend()
    ax4.grid(True, alpha=0.3)

    # 4. Spectre de puissance
    ax5 = fig.add_subplot(2, 3, 5)
    from scipy.signal import welch

    for i, (var, color, label) in enumerate([(trajectory[:, 0], 'b', 'X'),
                                            (trajectory[:, 1], 'r', 'Y'),
                                            (trajectory[:, 2], 'g', 'Z')]):
        freqs, psd = welch(var, fs=1/dt, nperseg=1024)
        ax5.loglog(freqs, psd, color=color, label=label, alpha=0.8)

    ax5.set_title('Spectre de Puissance', fontsize=14)
    ax5.set_xlabel('Fréquence (Hz)')
    ax5.set_ylabel('Densité spectrale')
    ax5.legend()
    ax5.grid(True, alpha=0.3)

    # 5. Analyse de dimension
    ax6 = fig.add_subplot(2, 3, 6)
    ax6.loglog(r_values, correlation_sum, 'bo-', alpha=0.8)
    ax6.set_title('Somme de Corrélation', fontsize=14)
    ax6.set_xlabel('Distance r')
    ax6.set_ylabel('C(r)')
    ax6.grid(True, alpha=0.3)

    # Estimation de dimension (simplifiée)
    log_r = np.log(r_values)
    log_corr = np.log(correlation_sum)

    # Linéarité dans une plage
    mask = (log_r > -1) & (log_r < 0)  # Plage intermédiaire
    if np.sum(mask) > 5:
        slope, intercept = np.polyfit(log_r[mask], log_corr[mask], 1)
        estimated_dimension = -slope

        ax6.plot(r_values, np.exp(intercept) * r_values**(-estimated_dimension),
                'r--', linewidth=2, label='.2f')
        ax6.legend()

    plt.suptitle('Analyse Complète de l\'Attracteur de Lorenz', fontsize=16)
    plt.tight_layout()
    plt.show()

    # Rapport final
    print("
RAPPORT ATTRACTEUR DE LORENZ")
    print("=" * 50)
    print(f"Paramètres : σ={sigma}, ρ={rho}, β={beta:.3f}")
    print(f"Pas de temps : {dt}")
    print(f"Points simulés : {n_steps}")
    print("
Propriétés observées :")
    print("• Comportement chaotique (dépendant des conditions initiales)")
    print("• Attracteur étrange avec structure fractale")
    print("• Trois équilibres instables")
    print("• Sensibilité aux paramètres")

    if 'estimated_dimension' in locals():
        print("
Estimation dimension fractale :")
        print(".2f")

lorenz_attractor_3d()
```

---

## 🎉 CONCLUSION

**La visualisation avancée 2D/3D et les animations permettent d'explorer des données complexes dans leur pleine dimensionnalité.** NumPy et Matplotlib offrent des outils sophistiqués pour créer des visualisations immersives et dynamiques.

**Règle d'or :**
- **Choisir la bonne dimensionnalité** pour vos données
- **Préférer la clarté** à la complexité visuelle
- **Utiliser les animations** pour montrer l'évolution temporelle
- **Optimiser les performances** pour les gros datasets

---

## 📋 POINTS CLÉS À RETENIR

### **Visualisations 2D Avancées :**
✅ **contour() / contourf()** : Lignes et surfaces de niveau
✅ **streamplot()** : Champs vectoriels et écoulements
✅ **imshow()** : Images et matrices de données
✅ **pcolormesh()** : Pseudo-couleurs pour données 2D

### **Visualisations 3D :**
✅ **plot_surface()** : Surfaces paramétriques
✅ **scatter3D()** : Nuages de points 3D
✅ **plot_trisurf()** : Surfaces triangulées
✅ **contour3D()** : Contours 3D

### **Animations :**
✅ **FuncAnimation** : Animations frame par frame
✅ **ArtistAnimation** : Animations d'artistes
✅ **blit=True** : Optimisation des performances
✅ **interval** : Contrôle de la vitesse

### **Techniques Multidimensionnelles :**
✅ **PCA** : Réduction linéaire de dimension
✅ **t-SNE** : Projections non-linéaires
✅ **MDS** : Positionnement multidimensionnel
✅ **Clustering** : Groupement automatique

### **Optimisations :**
✅ **Sous-échantillonnage** pour gros datasets
✅ **Pré-calcul** des données d'animation
✅ **set_data()** au lieu de plot() répété
✅ **Views 3D** optimisées avec elev/azim

### **Bonnes Pratiques :**
✅ **Vérifier les dimensions** des données
✅ **Normaliser** les échelles de couleurs
✅ **Ajouter des légendes** informatives
✅ **Utiliser des colormaps** appropriés
✅ **Tester les animations** avant déploiement
