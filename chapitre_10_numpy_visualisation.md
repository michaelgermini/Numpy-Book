# Chapitre 10 : NumPy et visualisation

## 10.1 Introduction à Matplotlib

### Installation et import
```python
# Installation (si nécessaire)
# pip install matplotlib

import numpy as np
import matplotlib.pyplot as plt

# Configuration pour les notebooks (optionnel)
# %matplotlib inline

print("Matplotlib importé avec succès")
```

### Premier graphique simple
```python
# Données simples
x = np.array([1, 2, 3, 4, 5])
y = np.array([2, 4, 6, 8, 10])

# Création du graphique
plt.figure(figsize=(8, 6))
plt.plot(x, y, 'bo-', label='y = 2x')
plt.title('Premier graphique avec NumPy et Matplotlib')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid(True)
plt.show()
```

### Styles et couleurs
```python
# Génération de données
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)
y3 = np.sin(x) * np.cos(x)

plt.figure(figsize=(10, 6))

# Différents styles de ligne
plt.plot(x, y1, 'r-', linewidth=2, label='sin(x)')
plt.plot(x, y2, 'b--', linewidth=2, label='cos(x)')
plt.plot(x, y3, 'g:', linewidth=2, label='sin(x)*cos(x)')

plt.title('Fonctions trigonométriques')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()
```

## 10.2 Tracer des courbes

### Courbes paramétriques
```python
# Cercle paramétrique
t = np.linspace(0, 2*np.pi, 100)
x = np.cos(t)
y = np.sin(t)

plt.figure(figsize=(6, 6))
plt.plot(x, y, 'b-', linewidth=2)
plt.title('Cercle paramétrique')
plt.xlabel('x')
plt.ylabel('y')
plt.axis('equal')  # Axes égaux
plt.grid(True)
plt.show()
```

### Nuages de points et scatter plots
```python
# Génération de données aléatoires
np.random.seed(42)
n_points = 200
x = np.random.randn(n_points)
y = 2 * x + np.random.randn(n_points) * 0.5

plt.figure(figsize=(8, 6))
plt.scatter(x, y, alpha=0.6, c='red', s=50, edgecolors='black')
plt.title('Nuage de points avec corrélation')
plt.xlabel('x')
plt.ylabel('y')
plt.grid(True, alpha=0.3)

# Ajout d'une ligne de tendance
z = np.polyfit(x, y, 1)
p = np.poly1d(z)
plt.plot(x, p(x), 'b-', linewidth=2, label='Tendance')
plt.legend()
plt.show()
```

### Histogrammes
```python
# Données normales
np.random.seed(42)
data_normal = np.random.normal(0, 1, 1000)
data_exponential = np.random.exponential(2, 1000)

plt.figure(figsize=(12, 5))

# Histogramme normal
plt.subplot(1, 2, 1)
plt.hist(data_normal, bins=30, alpha=0.7, color='blue', edgecolor='black')
plt.title('Distribution normale')
plt.xlabel('Valeur')
plt.ylabel('Fréquence')
plt.grid(True, alpha=0.3)

# Histogramme exponentiel
plt.subplot(1, 2, 2)
plt.hist(data_exponential, bins=30, alpha=0.7, color='green', edgecolor='black')
plt.title('Distribution exponentielle')
plt.xlabel('Valeur')
plt.ylabel('Fréquence')
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()
```

### Box plots
```python
# Données multiples
np.random.seed(42)
data1 = np.random.normal(0, 1, 100)
data2 = np.random.normal(1, 1.5, 100)
data3 = np.random.normal(-1, 2, 100)

plt.figure(figsize=(8, 6))
plt.boxplot([data1, data2, data3], labels=['Groupe 1', 'Groupe 2', 'Groupe 3'])
plt.title('Box plots de différents groupes')
plt.ylabel('Valeur')
plt.grid(True, alpha=0.3)
plt.show()
```

## 10.3 Visualisation 2D et 3D simple

### Images et matrices
```python
# Création d'une matrice représentant une image
size = 100
x, y = np.meshgrid(np.linspace(-2, 2, size), np.linspace(-2, 2, size))
z = np.sin(x) * np.cos(y)

plt.figure(figsize=(8, 6))
plt.imshow(z, extent=[-2, 2, -2, 2], origin='lower', cmap='viridis')
plt.colorbar(label='Amplitude')
plt.title('Visualisation 2D d\'une fonction')
plt.xlabel('x')
plt.ylabel('y')
plt.show()
```

### Contour plots
```python
# Fonction 2D
x = np.linspace(-3, 3, 100)
y = np.linspace(-3, 3, 100)
X, Y = np.meshgrid(x, y)
Z = np.exp(-(X**2 + Y**2)) + 0.5 * np.exp(-((X-1)**2 + (Y-1)**2))

plt.figure(figsize=(10, 8))

# Contour plot
plt.subplot(1, 2, 1)
contours = plt.contour(X, Y, Z, levels=15, cmap='viridis')
plt.clabel(contours, inline=True, fontsize=8)
plt.title('Contour plot')
plt.xlabel('x')
plt.ylabel('y')
plt.axis('equal')

# Contour filled
plt.subplot(1, 2, 2)
plt.contourf(X, Y, Z, levels=15, cmap='viridis')
plt.colorbar(label='Amplitude')
plt.title('Contour filled')
plt.xlabel('x')
plt.ylabel('y')
plt.axis('equal')

plt.tight_layout()
plt.show()
```

### Visualisation 3D avec matplotlib
```python
from mpl_toolkits.mplot3d import Axes3D

# Données 3D
x = np.linspace(-2, 2, 50)
y = np.linspace(-2, 2, 50)
X, Y = np.meshgrid(x, y)
Z = np.sin(np.sqrt(X**2 + Y**2))

fig = plt.figure(figsize=(10, 8))

# Surface 3D
ax = fig.add_subplot(1, 2, 1, projection='3d')
surf = ax.plot_surface(X, Y, Z, cmap='viridis', alpha=0.8)
ax.set_title('Surface 3D')
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')

# Scatter 3D
ax2 = fig.add_subplot(1, 2, 2, projection='3d')
# Points aléatoires sur la surface
n_points = 500
x_rand = np.random.uniform(-2, 2, n_points)
y_rand = np.random.uniform(-2, 2, n_points)
z_rand = np.sin(np.sqrt(x_rand**2 + y_rand**2))

ax2.scatter(x_rand, y_rand, z_rand, c=z_rand, cmap='viridis', alpha=0.6)
ax2.set_title('Nuage de points 3D')
ax2.set_xlabel('X')
ax2.set_ylabel('Y')
ax2.set_zlabel('Z')

plt.tight_layout()
plt.show()
```

### Applications pratiques : analyse de données
```python
# Simulation de données d'analyse
np.random.seed(42)
n_samples = 1000

# Caractéristiques
feature1 = np.random.normal(50, 10, n_samples)
feature2 = feature1 * 0.8 + np.random.normal(0, 5, n_samples)
categories = np.random.choice(['A', 'B', 'C'], n_samples)

plt.figure(figsize=(15, 5))

# Scatter plot avec catégories
plt.subplot(1, 3, 1)
colors = {'A': 'red', 'B': 'blue', 'C': 'green'}
for cat in ['A', 'B', 'C']:
    mask = categories == cat
    plt.scatter(feature1[mask], feature2[mask],
               c=colors[cat], alpha=0.6, label=cat, s=30)
plt.xlabel('Feature 1')
plt.ylabel('Feature 2')
plt.title('Classification visuelle')
plt.legend()
plt.grid(True, alpha=0.3)

# Histogrammes des features
plt.subplot(1, 3, 2)
plt.hist(feature1, bins=30, alpha=0.7, color='blue', label='Feature 1')
plt.hist(feature2, bins=30, alpha=0.7, color='orange', label='Feature 2')
plt.xlabel('Valeur')
plt.ylabel('Fréquence')
plt.title('Distributions des features')
plt.legend()
plt.grid(True, alpha=0.3)

# Matrice de corrélation
plt.subplot(1, 3, 3)
correlation_matrix = np.corrcoef(feature1, feature2)
plt.imshow(correlation_matrix, cmap='coolwarm', vmin=-1, vmax=1)
plt.colorbar(label='Corrélation')
plt.xticks([0, 1], ['Feature 1', 'Feature 2'])
plt.yticks([0, 1], ['Feature 1', 'Feature 2'])
plt.title('Matrice de corrélation')

plt.tight_layout()
plt.show()

print(f"Corrélation entre features : {correlation_matrix[0,1]:.3f}")
```

## Exercices pratiques

### Exercice 10.1 : Graphiques de base
- Créez un graphique simple avec plot()
- Ajoutez des labels, titre et légende
- Expérimentez avec différents styles de ligne et couleurs
- Sauvegardez le graphique dans un fichier

### Exercice 10.2 : Nuages de points
- Générez des données avec corrélation
- Créez un scatter plot coloré
- Ajoutez une ligne de tendance
- Comparez différents niveaux de bruit

### Exercice 10.3 : Distributions
- Créez des histogrammes pour différentes distributions
- Comparez normal, uniforme et exponentielle
- Utilisez des box plots pour comparer des groupes
- Calculez et affichez des statistiques descriptives

### Exercice 10.4 : Visualisation 2D
- Créez une fonction 2D intéressante (ex: sin(x)*cos(y))
- Utilisez imshow() pour la visualiser
- Créez des contour plots et contour filled
- Expérimentez avec différentes palettes de couleurs

### Exercice 10.5 : Analyse de données visuelle
- Générez un dataset multivarié
- Créez une matrice de scatter plots
- Visualisez les corrélations
- Identifiez des patterns visuels dans les données

## Points clés à retenir

✅ Matplotlib s'intègre parfaitement avec NumPy
✅ plt.plot() pour courbes, plt.scatter() pour points
✅ plt.hist() et plt.boxplot() pour distributions
✅ plt.imshow() et contours pour données 2D
✅ Axes 3D disponibles avec mpl_toolkits
✅ Personnalisation via couleurs, styles et labels
✅ Sauvegarde possible avec plt.savefig()
