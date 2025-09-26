# 12.3 Mini-projet : perceptron basique

## Implémentation du perceptron simple

### Classe Perceptron
```python
import numpy as np

class Perceptron:
    """Implémentation simple d'un perceptron binaire avec NumPy"""
    
    def __init__(self, learning_rate=0.01, n_iterations=1000):
        self.learning_rate = learning_rate
        self.n_iterations = n_iterations
        self.weights = None
        self.bias = None
    
    def fit(self, X, y):
        """Entraînement du perceptron"""
        n_samples, n_features = X.shape
        
        # Initialisation des poids
        self.weights = np.zeros(n_features)
        self.bias = 0
        
        # Historique des erreurs
        errors_history = []
        
        for _ in range(self.n_iterations):
            errors = 0
            
            for xi, target in zip(X, y):
                # Prédiction
                linear_output = np.dot(xi, self.weights) + self.bias
                prediction = np.where(linear_output >= 0, 1, -1)
                
                # Mise à jour si erreur
                update = self.learning_rate * (target - prediction)
                self.weights += update * xi
                self.bias += update
                
                errors += int(update != 0)
            
            errors_history.append(errors)
            
            # Arrêt précoce si convergence
            if errors == 0:
                break
        
        return errors_history
    
    def predict(self, X):
        """Prédiction"""
        linear_output = np.dot(X, self.weights) + self.bias
        return np.where(linear_output >= 0, 1, -1)
```

## Test avec données linéairement séparables

### Génération de données
```python
np.random.seed(42)

# Génération de données séparables
n_samples = 200
X_perceptron = np.random.randn(n_samples, 2)

# Création de labels basés sur une ligne de séparation
line_params = np.array([2, -1])  # Coefficients de la ligne
line_bias = 0.5

linear_scores = X_perceptron.dot(line_params) + line_bias
y_perceptron = np.where(linear_scores >= 0, 1, -1)

print("Données générées - X shape:", X_perceptron.shape)
print("Labels:", np.unique(y_perceptron))
```

### Entraînement et évaluation
```python
# Entraînement
perceptron = Perceptron(learning_rate=0.01, n_iterations=1000)
errors_history = perceptron.fit(X_perceptron, y_perceptron)

print("Poids appris:", perceptron.weights)
print("Biais appris:", perceptron.bias)
print("Paramètres réels: weights =", line_params, ", bias =", line_bias)

# Évaluation
y_pred_perceptron = perceptron.predict(X_perceptron)
accuracy = np.mean(y_pred_perceptron == y_perceptron)
print(f"Précision sur données d'entraînement: {accuracy:.3f}")
```

### Visualisation
```python
import matplotlib.pyplot as plt

plt.figure(figsize=(12, 5))

# Données et frontière de décision
plt.subplot(1, 2, 1)
plt.scatter(X_perceptron[y_perceptron == 1, 0], X_perceptron[y_perceptron == 1, 1],
           c='blue', label='Classe +1', alpha=0.7)
plt.scatter(X_perceptron[y_perceptron == -1, 0], X_perceptron[y_perceptron == -1, 1],
           c='red', label='Classe -1', alpha=0.7)

# Frontière apprise
x1_range = np.linspace(X_perceptron[:, 0].min(), X_perceptron[:, 0].max(), 100)
x2_boundary = -(perceptron.weights[0] * x1_range + perceptron.bias) / perceptron.weights[1]
plt.plot(x1_range, x2_boundary, 'g-', linewidth=2, label='Frontière apprise')

plt.xlabel('Feature 1')
plt.ylabel('Feature 2')
plt.title('Données et frontière de décision')
plt.legend()
plt.grid(True, alpha=0.3)

# Historique des erreurs
plt.subplot(1, 2, 2)
plt.plot(errors_history)
plt.xlabel('Époque')
plt.ylabel('Nombre d\'erreurs')
plt.title('Convergence du perceptron')
plt.grid(True, alpha=0.3)

plt.show()
```

## Extension à des données non linéairement séparables

### Test avec données XOR
```python
# Données XOR (non linéairement séparables)
X_xor = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
y_xor = np.array([1, -1, -1, 1])  # XOR

print("Données XOR:")
for i, (x, y) in enumerate(zip(X_xor, y_xor)):
    print(f"Point {i}: {x} -> {y}")

# Entraînement
perceptron_xor = Perceptron(learning_rate=0.1, n_iterations=100)
errors_xor = perceptron_xor.fit(X_xor, y_xor)

print("Poids après entraînement XOR:", perceptron_xor.weights)
print("Biais après entraînement XOR:", perceptron_xor.bias)

# Test
y_pred_xor = perceptron_xor.predict(X_xor)
accuracy_xor = np.mean(y_pred_xor == y_xor)
print(f"Précision sur XOR: {accuracy_xor:.3f}")
print("Prédictions XOR:", y_pred_xor)
print("Labels réels XOR:", y_xor)
```

## Points clés à retenir

✅ **Perceptron** : classifieur linéaire simple
✅ **Apprentissage** : mise à jour par erreur
✅ **Convergence** : garantie pour données linéairement séparables
✅ **Limites** : ne gère pas les problèmes non linéaires (comme XOR)
✅ **Visualisation** : frontière de décision linéaire
✅ Extension nécessaire pour problèmes complexes
