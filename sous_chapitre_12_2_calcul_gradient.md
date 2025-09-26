# 12.2 Calcul du gradient

## Descente de gradient pour régression linéaire

### Implémentation de base
```python
import numpy as np

def gradient_descent(X, y, learning_rate=0.01, n_iterations=1000, tolerance=1e-6):
    """Descente de gradient pour régression linéaire"""
    # Initialisation
    X_b = np.c_[np.ones((X.shape[0], 1)), X]
    n_samples, n_features = X_b.shape
    
    # Initialisation aléatoire des poids
    np.random.seed(42)
    weights = np.random.randn(n_features)
    
    history = []
    
    for iteration in range(n_iterations):
        # Prédictions
        y_pred = X_b.dot(weights)
        
        # Calcul du gradient (dérivée de MSE)
        gradients = (2/n_samples) * X_b.T.dot(y_pred - y)
        
        # Mise à jour des poids
        weights_new = weights - learning_rate * gradients
        
        # Calcul du coût (MSE)
        cost = np.mean((y_pred - y) ** 2)
        history.append(cost)
        
        # Vérification de convergence
        if np.linalg.norm(weights_new - weights) < tolerance:
            print(f"Convergence atteinte à l'itération {iteration}")
            break
        
        weights = weights_new
    
    return weights, history

# Test
np.random.seed(42)
X_gd = np.random.rand(100, 1) * 10
y_gd = 2 * X_gd.ravel() + 1 + np.random.normal(0, 1, 100)

weights_gd, cost_history = gradient_descent(X_gd, y_gd, learning_rate=0.01, n_iterations=1000)

print(f"Poids trouvés par GD: {weights_gd}")
print(f"Coût final: {cost_history[-1]:.6f}")
```

### Comparaison avec solution analytique
```python
def analytical_solution(X, y):
    X_b = np.c_[np.ones((X.shape[0], 1)), X]
    return np.linalg.inv(X_b.T.dot(X_b)).dot(X_b.T).dot(y)

weights_analytical = analytical_solution(X_gd, y_gd)
print(f"Poids analytiques: {weights_analytical}")
print(f"Différence: {np.abs(weights_gd - weights_analytical)}")
```

### Visualisation de la convergence
```python
import matplotlib.pyplot as plt

plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot(cost_history)
plt.xlabel('Itération')
plt.ylabel('Coût (MSE)')
plt.title('Convergence de la descente de gradient')
plt.grid(True, alpha=0.3)

plt.subplot(1, 2, 2)
plt.scatter(X_gd, y_gd, alpha=0.6, label='Données')

# Prédictions GD
X_plot = np.linspace(0, 10, 100).reshape(-1, 1)
X_plot_b = np.c_[np.ones((X_plot.shape[0], 1)), X_plot]
y_pred_gd = X_plot_b.dot(weights_gd)
plt.plot(X_plot, y_pred_gd, 'r-', label='GD', linewidth=2)

# Prédictions analytiques
y_pred_analytical = X_plot_b.dot(weights_analytical)
plt.plot(X_plot, y_pred_analytical, 'g--', label='Analytique', linewidth=2)

plt.xlabel('X')
plt.ylabel('y')
plt.title('Comparaison des méthodes')
plt.legend()
plt.grid(True, alpha=0.3)

plt.show()
```

## Mini-batch gradient descent

### Implémentation
```python
def mini_batch_gradient_descent(X, y, batch_size=32, learning_rate=0.01, n_epochs=100):
    """Mini-batch gradient descent"""
    X_b = np.c_[np.ones((X.shape[0], 1)), X]
    n_samples, n_features = X_b.shape
    
    # Initialisation
    weights = np.random.randn(n_features)
    history = []
    
    for epoch in range(n_epochs):
        # Mélange des données
        indices = np.random.permutation(n_samples)
        X_shuffled = X_b[indices]
        y_shuffled = y[indices]
        
        # Traitement par mini-batches
        for i in range(0, n_samples, batch_size):
            X_batch = X_shuffled[i:i+batch_size]
            y_batch = y_shuffled[i:i+batch_size]
            
            # Prédictions du batch
            y_pred_batch = X_batch.dot(weights)
            
            # Gradient du batch
            gradients = (2/len(X_batch)) * X_batch.T.dot(y_pred_batch - y_batch)
            
            # Mise à jour
            weights -= learning_rate * gradients
        
        # Calcul du coût sur tout le dataset
        y_pred_full = X_b.dot(weights)
        cost = np.mean((y_pred_full - y) ** 2)
        history.append(cost)
    
    return weights, history

# Test mini-batch GD
weights_mb, cost_mb = mini_batch_gradient_descent(X_gd, y_gd, batch_size=16, n_epochs=50)
print(f"GD Mini-batch - Poids finaux: {weights_mb}")
print(f"GD Mini-batch - Coût final: {cost_mb[-1]:.6f}")
```

## Points clés à retenir

✅ **Gradient** : dérivée partielle de la fonction de coût
✅ **Descente de gradient** : optimisation itérative
✅ **Learning rate** : pas de mise à jour (critique)
✅ **Convergence** : arrêt quand amélioration < tolérance
✅ **Mini-batch** : compromis entre batch et stochastique
✅ Comparaison avec solution analytique pour validation
