# Chapitre 12 : NumPy et machine learning

## 12.1 Régression linéaire simple

### Implémentation à la main
```python
import numpy as np
import matplotlib.pyplot as plt

# Génération de données d'exemple
np.random.seed(42)
X = np.random.rand(100, 1) * 10
y = 2.5 * X.ravel() + 1.0 + np.random.normal(0, 1, 100)

print("Données générées - X shape:", X.shape, "y shape:", y.shape)

# Méthode des moindres carrés
def linear_regression_fit(X, y):
    """
    Ajustement d'une régression linéaire avec NumPy

    Parameters:
    X : array-like, variables explicatives
    y : array-like, variable cible

    Returns:
    weights : coefficients du modèle
    """
    # Ajout du biais (intercept)
    X_b = np.c_[np.ones((X.shape[0], 1)), X]  # Ajoute colonne de 1s

    # Solution analytique : (X^T X)^(-1) X^T y
    weights = np.linalg.inv(X_b.T.dot(X_b)).dot(X_b.T).dot(y)

    return weights

# Entraînement du modèle
weights = linear_regression_fit(X, y)
intercept, slope = weights

print(f"Coefficients estimés:")
print(f"Intercept (biais): {intercept:.3f}")
print(f"Pente (slope): {slope:.3f}")
print(f"Valeurs réelles: intercept=1.0, slope=2.5")

# Prédictions
def predict(X, weights):
    X_b = np.c_[np.ones((X.shape[0], 1)), X]
    return X_b.dot(weights)

y_pred = predict(X, weights)

# Calcul du R²
def r_squared(y_true, y_pred):
    ss_res = np.sum((y_true - y_pred) ** 2)
    ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
    return 1 - (ss_res / ss_tot)

r2 = r_squared(y, y_pred)
print(f"Coefficient de détermination R²: {r2:.4f}")

# Visualisation
plt.figure(figsize=(10, 6))
plt.scatter(X, y, alpha=0.6, label='Données réelles')
plt.plot(X, y_pred, 'r-', linewidth=2, label='Prédictions')
plt.xlabel('X')
plt.ylabel('y')
plt.title('Régression linéaire simple')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()
```

### Régression linéaire multiple
```python
# Données multi-dimensionnelles
np.random.seed(42)
n_samples, n_features = 200, 3
X_multi = np.random.rand(n_samples, n_features) * 10

# Coefficients réels
true_weights = np.array([2.0, -1.5, 3.0])
true_intercept = 1.0

# Génération de y avec bruit
y_multi = X_multi.dot(true_weights) + true_intercept + np.random.normal(0, 0.5, n_samples)

print("Données multi - X shape:", X_multi.shape, "y shape:", y_multi.shape)
print("Coefficients réels:", true_weights)
print("Intercept réel:", true_intercept)

# Entraînement
weights_multi = linear_regression_fit(X_multi, y_multi)
intercept_multi, *slopes_multi = weights_multi

print(f"Coefficients estimés:")
print(f"Intercept: {intercept_multi:.3f}")
print(f"Pentes: {slopes_multi}")

# Prédictions et évaluation
y_pred_multi = predict(X_multi, weights_multi)
r2_multi = r_squared(y_multi, y_pred_multi)
print(f"R² pour régression multiple: {r2_multi:.4f}")
```

## 12.2 Calcul du gradient

### Descente de gradient pour régression linéaire
```python
def gradient_descent(X, y, learning_rate=0.01, n_iterations=1000, tolerance=1e-6):
    """
    Descente de gradient pour régression linéaire

    Parameters:
    X : array-like, variables explicatives
    y : array-like, variable cible
    learning_rate : float, taux d'apprentissage
    n_iterations : int, nombre maximum d'itérations
    tolerance : float, tolérance pour convergence

    Returns:
    weights : coefficients optimaux
    history : historique des coûts
    """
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

# Test de la descente de gradient
np.random.seed(42)
X_gd = np.random.rand(100, 1) * 10
y_gd = 2 * X_gd.ravel() + 1 + np.random.normal(0, 1, 100)

weights_gd, cost_history = gradient_descent(X_gd, y_gd, learning_rate=0.01, n_iterations=1000)

print(f"Poids trouvés par GD: {weights_gd}")
print(f"Coût final: {cost_history[-1]:.6f}")

# Comparaison avec solution analytique
weights_analytical = linear_regression_fit(X_gd, y_gd)
print(f"Poids analytiques: {weights_analytical}")

# Visualisation de la convergence
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot(cost_history)
plt.xlabel('Itération')
plt.ylabel('Coût (MSE)')
plt.title('Convergence de la descente de gradient')
plt.grid(True, alpha=0.3)

plt.subplot(1, 2, 2)
plt.scatter(X_gd, y_gd, alpha=0.6, label='Données')
X_plot = np.linspace(0, 10, 100).reshape(-1, 1)
plt.plot(X_plot, predict(X_plot, weights_gd), 'r-', label='GD', linewidth=2)
plt.plot(X_plot, predict(X_plot, weights_analytical), 'g--', label='Analytique', linewidth=2)
plt.xlabel('X')
plt.ylabel('y')
plt.title('Comparaison des méthodes')
plt.legend()
plt.grid(True, alpha=0.3)

plt.show()
```

### Mini-batch gradient descent
```python
def mini_batch_gradient_descent(X, y, batch_size=32, learning_rate=0.01, n_epochs=100):
    """
    Mini-batch gradient descent
    """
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

## 12.3 Mini-projet : perceptron

### Implémentation du perceptron simple
```python
class Perceptron:
    """
    Implémentation simple d'un perceptron binaire avec NumPy
    """

    def __init__(self, learning_rate=0.01, n_iterations=1000):
        self.learning_rate = learning_rate
        self.n_iterations = n_iterations
        self.weights = None
        self.bias = None

    def fit(self, X, y):
        """
        Entraînement du perceptron
        """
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
        """
        Prédiction
        """
        linear_output = np.dot(X, self.weights) + self.bias
        return np.where(linear_output >= 0, 1, -1)

# Test du perceptron sur données linéairement séparables
np.random.seed(42)

# Génération de données séparables
n_samples = 200
X_perceptron = np.random.randn(n_samples, 2)

# Création de labels basés sur une ligne de séparation
line_params = np.array([2, -1])  # Coefficients de la ligne
line_bias = 0.5

linear_scores = X_perceptron.dot(line_params) + line_bias
y_perceptron = np.where(linear_scores >= 0, 1, -1)

# Entraînement
perceptron = Perceptron(learning_rate=0.01, n_iterations=1000)
errors_history = perceptron.fit(X_perceptron, y_perceptron)

print(f"Poids appris: {perceptron.weights}")
print(f"Biais appris: {perceptron.bias}")
print(f"Paramètres réels: weights={line_params}, bias={line_bias}")

# Évaluation
y_pred_perceptron = perceptron.predict(X_perceptron)
accuracy = np.mean(y_pred_perceptron == y_perceptron)
print(f"Précision sur données d'entraînement: {accuracy:.3f}")

# Visualisation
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

## Exercices pratiques

### Exercice 12.1 : Régression linéaire
- Implémentez la régression linéaire simple avec NumPy
- Comparez avec scikit-learn
- Testez sur des données avec multicolinéarité
- Ajoutez de la régularisation (Ridge)

### Exercice 12.2 : Descente de gradient
- Implémentez différentes variantes de GD
- Comparez vitesses de convergence
- Gérez le problème du choix du learning rate
- Ajoutez momentum et autres optimisations

### Exercice 12.3 : Perceptron multiclasse
- Étendez le perceptron pour classification multiclasse
- Testez sur le dataset Iris
- Comparez avec One-vs-All et One-vs-One
- Analysez les performances

### Exercice 12.4 : Validation croisée
- Implémentez k-fold cross-validation avec NumPy
- Comparez différents modèles
- Analysez la variance des performances
- Gérez le surapprentissage

## Points clés à retenir

✅ NumPy permet d'implémenter des algorithmes de ML from scratch
✅ La régression linéaire a une solution analytique et itérative
✅ La descente de gradient nécessite un choix judicieux du learning rate
✅ Le perceptron est un classifieur linéaire simple mais efficace
✅ La visualisation aide à comprendre le comportement des modèles
✅ L'évaluation des performances est cruciale pour tout modèle

---

## 📋 RÉSUMÉ DÉTAILLÉ : Chapitre 12 - NumPy et Machine Learning

### 🎯 **Vue d'ensemble du chapitre**

Le **Chapitre 12** constitue l'**aboutissement pratique** de votre apprentissage de NumPy. Vous abordez maintenant le **machine learning from scratch**, transformant les concepts mathématiques en **algorithmes opérationnels**. Ce chapitre fait de vous un **chercheur algorithmique** capable d'implémenter et comprendre les méthodes d'IA modernes.

### 📚 **Contenu principal abordé**

#### **12.1 Régression linéaire simple**
- **Solution analytique** : Formule fermée avec pseudo-inverse
- **Solution itérative** : Descente de gradient pour optimisation
- **Métriques d'évaluation** : MSE, RMSE, R² pour mesurer la qualité
- **Visualisation** : Graphiques de convergence et prédictions

#### **12.2 Calcul du gradient**
- **Dérivée partielle** : Calcul du gradient pour optimisation
- **Descente de gradient** : Algorithme d'optimisation itératif
- **Choix du learning rate** : Impact sur convergence et stabilité
- **Momentum** : Accélération de la convergence

#### **12.3 Mini-projet perceptron**
- **Algorithme de classification** : Classifieur linéaire simple
- **Règle d'apprentissage** : Mise à jour des poids par erreur
- **Convergence** : Garantie pour données linéairement séparables
- **Évaluation** : Précision et visualisation des frontières

### 🔧 **Concepts techniques maîtrisés**

#### **Régression linéaire complète**
```python
# Implémentation from scratch
class LinearRegression:
    def __init__(self):
        self.weights = None
        self.bias = None

    def fit_analytical(self, X, y):
        """Solution analytique avec pseudo-inverse"""
        # Ajout du biais
        X_b = np.c_[np.ones((X.shape[0], 1)), X]

        # Solution normale : θ = (X^T X)^(-1) X^T y
        theta = np.linalg.inv(X_b.T @ X_b) @ X_b.T @ y

        self.bias = theta[0]
        self.weights = theta[1:]
        return self

    def fit_gradient_descent(self, X, y, learning_rate=0.01, n_iterations=1000):
        """Solution itérative par descente de gradient"""
        m, n = X.shape
        self.weights = np.zeros(n)
        self.bias = 0

        # Historique pour visualisation
        self.cost_history = []

        for iteration in range(n_iterations):
            # Prédictions
            y_pred = X @ self.weights + self.bias

            # Calcul du coût (MSE)
            cost = np.mean((y_pred - y) ** 2)
            self.cost_history.append(cost)

            # Gradients
            dw = (2/m) * X.T @ (y_pred - y)
            db = (2/m) * np.sum(y_pred - y)

            # Mise à jour des paramètres
            self.weights -= learning_rate * dw
            self.bias -= learning_rate * db

        return self

    def predict(self, X):
        return X @ self.weights + self.bias

    def score(self, X, y):
        """Coefficient de détermination R²"""
        y_pred = self.predict(X)
        ss_res = np.sum((y - y_pred) ** 2)
        ss_tot = np.sum((y - np.mean(y)) ** 2)
        return 1 - (ss_res / ss_tot)
```

#### **Perceptron complet**
```python
class Perceptron:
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

            for idx, x_i in enumerate(X):
                # Prédiction
                linear_output = np.dot(x_i, self.weights) + self.bias
                y_predicted = np.where(linear_output >= 0, 1, -1)

                # Mise à jour si erreur
                if y_predicted != y[idx]:
                    # Règle d'apprentissage du perceptron
                    self.weights += self.learning_rate * y[idx] * x_i
                    self.bias += self.learning_rate * y[idx]
                    errors += 1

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

#### **Descente de gradient optimisée**
```python
def gradient_descent(X, y, learning_rate=0.01, n_iterations=1000,
                    momentum=0.9, early_stopping=True):
    """Descente de gradient avec momentum et early stopping"""

    m, n = X.shape
    weights = np.zeros(n)
    bias = 0

    # Variables pour momentum
    velocity_w = np.zeros(n)
    velocity_b = 0

    # Historique
    cost_history = []
    best_cost = float('inf')
    patience = 100
    patience_counter = 0

    for iteration in range(n_iterations):
        # Prédictions
        y_pred = X @ weights + bias

        # Coût et gradients
        cost = np.mean((y_pred - y) ** 2)
        dw = (2/m) * X.T @ (y_pred - y)
        db = (2/m) * np.sum(y_pred - y)

        # Mise à jour avec momentum
        velocity_w = momentum * velocity_w - learning_rate * dw
        velocity_b = momentum * velocity_b - learning_rate * db

        weights += velocity_w
        bias += velocity_b

        cost_history.append(cost)

        # Early stopping
        if early_stopping:
            if cost < best_cost:
                best_cost = cost
                patience_counter = 0
            else:
                patience_counter += 1

            if patience_counter >= patience:
                print(f"Early stopping à l'itération {iteration}")
                break

    return weights, bias, cost_history
```

### 💡 **Points clés à retenir**

#### **Principes algorithmiques**
1. **Solution analytique** : Efficace pour petits datasets, solution exacte
2. **Descente de gradient** : Flexible, adapté aux gros volumes
3. **Learning rate** : Critique pour convergence et stabilité
4. **Momentum** : Accélère convergence, réduit oscillations

#### **Applications stratégiques**
- **Prédiction continue** : Régression linéaire pour prévisions
- **Classification binaire** : Perceptron pour décisions simples
- **Optimisation** : Descente de gradient pour tout problème
- **Compréhension** : Implémentation from scratch pour maîtriser

### 🎯 **Objectifs pédagogiques atteints**

#### **Maîtrise algorithmique**
- ✅ **Implémentation from scratch** : Compréhension profonde des algorithmes
- ✅ **Optimisation numérique** : Gestion des hyperparamètres critiques
- ✅ **Évaluation rigoureuse** : Métriques appropriées et validation
- ✅ **Visualisation pédagogique** : Graphiques pour comprendre le comportement

#### **Compréhension théorique**
- ✅ **Mathématiques sous-jacentes** : Dérivées, gradients, convergence
- ✅ **Limites et biais** : Quand et pourquoi les méthodes échouent
- ✅ **Extensions possibles** : Vers réseaux de neurones et méthodes avancées

### 🚀 **Transition vers les chapitres suivants**

Ce chapitre constitue la **base algorithmique** pour explorer :

#### **Chapitre 13 : Optimisation NumPy**
- **Vectorisation avancée** : Optimisations pour calculs intensifs
- **Gestion mémoire** : Techniques pour gros volumes de données
- **Profiling** : Analyse des performances et goulots d'étranglement

#### **Chapitre 14 : Interopérabilité**
- **Pandas** : Intégration avec DataFrames pour données tabulaires
- **Scikit-learn** : Utilisation des implémentations optimisées
- **TensorFlow/PyTorch** : Passage aux réseaux de neurones profonds

#### **Chapitre 15 : Cas pratiques avancés**
- **Traitement d'images** : Filtres, convolutions, transformations
- **Simulations complexes** : Monte Carlo, systèmes dynamiques
- **Analyse exploratoire** : Détection d'anomalies, feature engineering

### 📊 **Évaluation des compétences**

#### **Niveau algorithmique intermédiaire** ✅
- Implémentation correcte d'algorithmes de base du ML
- Compréhension des principes d'optimisation numérique
- Évaluation appropriée des performances des modèles

#### **Niveau chercheur opérationnel** 🔄
- Développement d'algorithmes personnalisés selon les besoins
- Optimisation des hyperparamètres pour convergence optimale
- Extension créative des méthodes de base

### 🔍 **Erreurs communes à éviter**

#### **Pièges algorithmiques**
- ❌ **Learning rate trop élevé** : Divergence au lieu de convergence
- ❌ **Données non normalisées** : Convergence lente ou instable
- ❌ **Mauvaise initialisation** : Piège dans minimums locaux
- ❌ **Overfitting ignoré** : Modèle trop complexe pour les données

#### **Bonnes pratiques à adopter**
- ✅ **Normaliser les données** avant l'entraînement
- ✅ **Utiliser la validation croisée** pour évaluer les performances
- ✅ **Monitorer la convergence** avec des métriques appropriées
- ✅ **Comparer avec baselines** pour valider les implémentations

### 🎓 **Conseils pour la suite de l'apprentissage**

#### **Stratégie d'approfondissement**
1. **Fondamentaux solides** : Maîtriser parfaitement les algorithmes de base
2. **Extensions progressives** : Ajouter régularisation, features polynomiales
3. **Validation rigoureuse** : Tests sur datasets réels et benchmarks
4. **Optimisation continue** : Amélioration des performances et stabilité

#### **Bibliothèques complémentaires**
- **Scikit-learn** : Implémentations de référence pour comparaison
- **TensorFlow/Keras** : Passage aux réseaux de neurones
- **XGBoost/LightGBM** : Méthodes ensemblistes avancées
- **Optuna** : Optimisation automatique des hyperparamètres

### ✨ **Conclusion du chapitre**

Le **Chapitre 12** vous a élevé au rang d'**ingénieur algorithmique** capable de :

- **Implémenter from scratch** les algorithmes fondamentaux du ML
- **Comprendre profondément** les mécanismes d'optimisation numérique
- **Évaluer rigoureusement** les performances des modèles développés
- **Visualiser efficacement** le comportement des algorithmes d'apprentissage

**Vous êtes maintenant un data scientist** capable de créer, comprendre et optimiser des modèles d'intelligence artificielle avec NumPy comme fondation ! 🚀

---

**Navigation :** ← [Chapitre 11 : NumPy et data science](chapitre_11_numpy_data_science.md) | [Chapitre 13 : Optimisation NumPy](chapitre_13_optimisation_numpy.md) →
