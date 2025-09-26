# 14.4 Interopérabilité avec Autres Bibliothèques

## Introduction

**NumPy est le fondement de l'écosystème scientifique Python.** De nombreuses bibliothèques populaires s'appuient sur NumPy pour leurs structures de données et opérations de base.

## 🎯 Qu'est-ce que l'Interopérabilité avec Autres Bibliothèques ?

**L'interopérabilité comprend les techniques pour intégrer NumPy** avec matplotlib (visualisation), scikit-learn (ML), pandas (données), et autres bibliothèques essentielles du data science.

### 📝 Objectifs de l'Interopérabilité :
- **Visualisation efficace** avec matplotlib
- **Machine Learning intégré** avec scikit-learn
- **Workflows complets** de data science
- **Optimisation des échanges** entre bibliothèques
- **Écosystème cohérent** et performant

### 💡 Principales Bibliothèques :
- **matplotlib** : Visualisation scientifique
- **scikit-learn** : Machine Learning
- **pandas** : Manipulation de données
- **seaborn** : Visualisation statistique
- **plotly** : Graphiques interactifs
- **xarray** : Données multidimensionnelles

## 📊 Visualisation avec Matplotlib

### **Matplotlib et NumPy : Graphiques Scientifiques**

```python
print("=== MATPLOTLIB ET NUMPY : VISUALISATIONS ===")

import numpy as np
import matplotlib.pyplot as plt

def matplotlib_numpy_visualization():
    """Visualisations avancées avec matplotlib et NumPy"""

    print("VISUALISATIONS MATPLOTLIB/NUMPY")
    print("=" * 50)

    # 1. Graphiques de base avec NumPy
    print("GRAPHIQUES DE BASE:")

    # Données de test
    np.random.seed(42)
    x = np.linspace(0, 10, 1000)
    y1 = np.sin(x) + 0.1 * np.random.randn(len(x))
    y2 = np.cos(x) + 0.1 * np.random.randn(len(x))
    y3 = np.sin(2*x) * np.exp(-x/5)

    # Figure avec sous-graphiques
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))

    # Graphique 1: Lignes multiples
    axes[0, 0].plot(x, y1, 'b-', alpha=0.7, linewidth=2, label='sin(x) + bruit')
    axes[0, 0].plot(x, y2, 'r-', alpha=0.7, linewidth=2, label='cos(x) + bruit')
    axes[0, 0].plot(x, y3, 'g-', alpha=0.7, linewidth=2, label='sin(2x)*exp(-x/5)')
    axes[0, 0].set_xlabel('x')
    axes[0, 0].set_ylabel('y')
    axes[0, 0].set_title('Fonctions trigonométriques')
    axes[0, 0].legend()
    axes[0, 0].grid(True, alpha=0.3)

    # Graphique 2: Histogramme 2D
    x_hist = np.random.normal(0, 1, 5000)
    y_hist = np.random.normal(0, 1, 5000)

    axes[0, 1].hist2d(x_hist, y_hist, bins=30, cmap='Blues', alpha=0.8)
    axes[0, 1].set_xlabel('X')
    axes[0, 1].set_ylabel('Y')
    axes[0, 1].set_title('Histogramme 2D')
    axes[0, 1].colorbar(label='Densité')

    # Graphique 3: Contour plot
    X, Y = np.meshgrid(np.linspace(-3, 3, 100), np.linspace(-3, 3, 100))
    Z = np.sin(np.sqrt(X**2 + Y**2))

    cs = axes[1, 0].contour(X, Y, Z, levels=15, cmap='RdYlBu')
    axes[1, 0].clabel(cs, inline=True, fontsize=8)
    axes[1, 0].set_xlabel('X')
    axes[1, 0].set_ylabel('Y')
    axes[1, 0].set_title('Lignes de niveau')
    axes[1, 0].grid(True, alpha=0.3)

    # Graphique 4: Scatter plot avec couleurs
    n_points = 500
    x_scatter = np.random.randn(n_points)
    y_scatter = np.random.randn(n_points)
    colors = np.random.rand(n_points)
    sizes = 100 * np.random.rand(n_points)

    scatter = axes[1, 1].scatter(x_scatter, y_scatter, c=colors, s=sizes,
                                alpha=0.6, cmap='viridis')
    axes[1, 1].set_xlabel('X')
    axes[1, 1].set_ylabel('Y')
    axes[1, 1].set_title('Scatter plot coloré')
    axes[1, 1].colorbar(scatter, label='Intensité')

    plt.tight_layout()
    plt.show()

    # 2. Graphiques statistiques
    print("\nGRAPHIQUES STATISTIQUES:")

    # Génération de données statistiques
    np.random.seed(42)
    data1 = np.random.normal(10, 2, 1000)
    data2 = np.random.normal(12, 3, 1000)
    data3 = np.random.exponential(2, 1000)

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))

    # Box plot
    axes[0].boxplot([data1, data2, data3], labels=['Groupe A', 'Groupe B', 'Groupe C'])
    axes[0].set_ylabel('Valeur')
    axes[0].set_title('Box Plot')
    axes[0].grid(True, alpha=0.3)

    # Violin plot (approximation)
    violin_data = [data1, data2, data3]
    parts = axes[1].violinplot(violin_data, showmeans=True, showextrema=True)
    axes[1].set_xticks([1, 2, 3])
    axes[1].set_xticklabels(['Groupe A', 'Groupe B', 'Groupe C'])
    axes[1].set_ylabel('Valeur')
    axes[1].set_title('Violin Plot (approximation)')
    axes[1].grid(True, alpha=0.3)

    # Histogrammes superposés
    axes[2].hist(data1, bins=30, alpha=0.5, label='Groupe A', density=True)
    axes[2].hist(data2, bins=30, alpha=0.5, label='Groupe B', density=True)
    axes[2].hist(data3, bins=30, alpha=0.5, label='Groupe C', density=True)
    axes[2].set_xlabel('Valeur')
    axes[2].set_ylabel('Densité')
    axes[2].set_title('Histogrammes superposés')
    axes[2].legend()
    axes[2].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()

    # 3. Graphiques 3D
    print("\nGRAPHIQUES 3D:")

    fig = plt.figure(figsize=(12, 4))

    # Surface 3D
    ax1 = fig.add_subplot(131, projection='3d')

    X_3d, Y_3d = np.meshgrid(np.linspace(-2, 2, 50), np.linspace(-2, 2, 50))
    Z_3d = np.sin(np.sqrt(X_3d**2 + Y_3d**2))

    surf = ax1.plot_surface(X_3d, Y_3d, Z_3d, cmap='viridis', alpha=0.8)
    ax1.set_xlabel('X')
    ax1.set_ylabel('Y')
    ax1.set_zlabel('Z')
    ax1.set_title('Surface 3D')
    fig.colorbar(surf, ax=ax1, shrink=0.5)

    # Scatter 3D
    ax2 = fig.add_subplot(132, projection='3d')

    x_3d = np.random.randn(500)
    y_3d = np.random.randn(500)
    z_3d = np.random.randn(500)
    colors_3d = np.random.rand(500)

    scatter_3d = ax2.scatter(x_3d, y_3d, z_3d, c=colors_3d, cmap='plasma', alpha=0.6)
    ax2.set_xlabel('X')
    ax2.set_ylabel('Y')
    ax2.set_zlabel('Z')
    ax2.set_title('Scatter 3D')
    fig.colorbar(scatter_3d, ax=ax2, shrink=0.5)

    # Wireframe
    ax3 = fig.add_subplot(133, projection='3d')

    wire = ax3.plot_wireframe(X_3d, Y_3d, Z_3d, color='blue', alpha=0.5)
    ax3.set_xlabel('X')
    ax3.set_ylabel('Y')
    ax3.set_zlabel('Z')
    ax3.set_title('Wireframe 3D')

    plt.tight_layout()
    plt.show()

    # 4. Animations et interactivité
    print("\nANIMATIONS ET INTERACTIVITÉ:")

    # Animation simple (simulation)
    fig, ax = plt.subplots(figsize=(10, 6))

    x_anim = np.linspace(0, 4*np.pi, 200)
    line, = ax.plot([], [], 'b-', linewidth=2)

    ax.set_xlim(0, 4*np.pi)
    ax.set_ylim(-2, 2)
    ax.set_xlabel('x')
    ax.set_ylabel('sin(x + t)')
    ax.set_title('Animation: onde sinusoïdale')
    ax.grid(True, alpha=0.3)

    # Simulation d'animation (en vrai utiliser FuncAnimation)
    print("Simulation d'animation (5 frames):")
    for i in range(5):
        y_anim = np.sin(x_anim + i * 0.5)
        line.set_data(x_anim, y_anim)
        plt.pause(0.1)  # Petite pause
        print(f"  Frame {i+1}: t = {i*0.5:.1f}")

    plt.show()

    print("Visualisations matplotlib terminées !")

matplotlib_numpy_visualization()
```

### **Intégration Matplotlib/Seaborn**

```python
print("=== INTÉGRATION MATPLOTLIB/SEABORN ===")

def matplotlib_seaborn_integration():
    """Intégration avancée matplotlib/seaborn avec NumPy"""

    print("INTÉGRATION MATPLOTLIB/SEABORN")
    print("=" * 50)

    try:
        import seaborn as sns
        seaborn_available = True
        print("Seaborn détecté - visualisations statistiques avancées")
    except ImportError:
        seaborn_available = False
        print("Seaborn non installé - visualisations matplotlib uniquement")
        print("Installation: pip install seaborn")

    if seaborn_available:
        # Configuration de seaborn
        sns.set_style("whitegrid")
        sns.set_palette("husl")

        # 1. Données de test réalistes
        print("DONNÉES DE TEST RÉALISTES:")

        np.random.seed(42)
        n_samples = 1000

        # Variables démographiques
        ages = np.random.normal(35, 10, n_samples).clip(18, 70)
        incomes = 2000 + ages * 100 + np.random.normal(0, 5000, n_samples)
        scores = np.random.beta(2, 2, n_samples) * 100

        # Variables catégorielles
        departments = np.random.choice(['IT', 'HR', 'Finance', 'Marketing', 'Sales'], n_samples)
        education_levels = np.random.choice(['Bac', 'Licence', 'Master', 'Doctorat'], n_samples)

        # Création DataFrame pour seaborn
        import pandas as pd
        df_viz = pd.DataFrame({
            'age': ages,
            'income': incomes,
            'score': scores,
            'department': departments,
            'education': education_levels
        })

        print(f"Dataset créé: {df_viz.shape}")
        print(".2f")

        # 2. Visualisations univariées
        print("\nVISUALISATIONS UNIVARIÉES:")

        fig, axes = plt.subplots(2, 2, figsize=(12, 10))

        # Histogramme avec KDE
        sns.histplot(data=df_viz, x='age', kde=True, ax=axes[0, 0])
        axes[0, 0].set_title('Distribution des âges')

        # Box plot
        sns.boxplot(data=df_viz, y='income', ax=axes[0, 1])
        axes[0, 1].set_title('Distribution des revenus')

        # Violin plot
        sns.violinplot(data=df_viz, y='score', ax=axes[1, 0])
        axes[1, 0].set_title('Distribution des scores')

        # Count plot pour catégorielles
        sns.countplot(data=df_viz, x='department', ax=axes[1, 1])
        axes[1, 1].set_title('Répartition par département')
        axes[1, 1].tick_params(axis='x', rotation=45)

        plt.tight_layout()
        plt.show()

        # 3. Visualisations bivariées
        print("\nVISUALISATIONS BIVARIÉES:")

        fig, axes = plt.subplots(2, 2, figsize=(12, 10))

        # Scatter plot avec régression
        sns.regplot(data=df_viz, x='age', y='income', ax=axes[0, 0],
                   scatter_kws={'alpha':0.5}, line_kws={'color':'red'})
        axes[0, 0].set_title('Âge vs Revenus')

        # Scatter plot coloré par catégorie
        sns.scatterplot(data=df_viz, x='age', y='score', hue='department',
                       ax=axes[0, 1], alpha=0.7)
        axes[0, 1].set_title('Âge vs Score par département')
        axes[0, 1].legend(bbox_to_anchor=(1.05, 1), loc='upper left')

        # Box plot par catégorie
        sns.boxplot(data=df_viz, x='department', y='income', ax=axes[1, 0])
        axes[1, 0].set_title('Revenus par département')
        axes[1, 0].tick_params(axis='x', rotation=45)

        # Heatmap de corrélation
        numeric_cols = ['age', 'income', 'score']
        corr_matrix = df_viz[numeric_cols].corr()
        sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', ax=axes[1, 1])
        axes[1, 1].set_title('Matrice de corrélation')

        plt.tight_layout()
        plt.show()

        # 4. Visualisations multivariées
        print("\nVISUALISATIONS MULTIVARIÉES:")

        fig, axes = plt.subplots(1, 3, figsize=(18, 6))

        # Pair plot (échantillon pour performance)
        sample_df = df_viz.sample(200, random_state=42)
        sns.pairplot(sample_df[['age', 'income', 'score']],
                    diag_kind='kde', plot_kws={'alpha':0.5})
        plt.suptitle('Pair Plot (échantillon)', y=1.02)

        plt.tight_layout()
        plt.show()

        # Joint plot
        plt.figure(figsize=(8, 6))
        sns.jointplot(data=sample_df, x='age', y='income', kind='reg',
                     marginal_kws={'bins': 30, 'fill': True})
        plt.suptitle('Joint Plot: Âge vs Revenus', y=1.02)
        plt.show()

        # 5. Visualisations temporelles (si applicable)
        print("\nVISUALISATIONS TEMPORELLES:")

        # Création de données temporelles simulées
        dates = pd.date_range('2023-01-01', periods=n_samples, freq='D')
        time_series_data = pd.DataFrame({
            'date': dates,
            'value': np.sin(np.arange(n_samples) * 0.1) + 0.5 * np.random.randn(n_samples),
            'category': np.random.choice(['A', 'B', 'C'], n_samples)
        })

        plt.figure(figsize=(12, 6))

        # Time series avec hue
        sns.lineplot(data=time_series_data, x='date', y='value', hue='category')
        plt.title('Évolution temporelle par catégorie')
        plt.xticks(rotation=45)
        plt.grid(True, alpha=0.3)

        plt.tight_layout()
        plt.show()

    else:
        # Fallback avec matplotlib uniquement
        print("Visualisations avec matplotlib uniquement:")

        np.random.seed(42)
        x = np.random.randn(1000)
        y = 2*x + np.random.randn(1000)

        plt.figure(figsize=(10, 6))
        plt.scatter(x, y, alpha=0.6, c='blue')
        plt.xlabel('X')
        plt.ylabel('Y')
        plt.title('Scatter plot (matplotlib)')
        plt.grid(True, alpha=0.3)
        plt.show()

    print("Intégration matplotlib/seaborn terminée !")

matplotlib_seaborn_integration()
```

## 🤖 Machine Learning avec Scikit-Learn

### **Scikit-Learn et NumPy : Pipelines ML**

```python
print("=== SCIKIT-LEARN ET NUMPY : PIPELINES ML ===")

def sklearn_numpy_pipelines():
    """Pipelines de machine learning avec scikit-learn et NumPy"""

    print("PIPELINES ML SCIKIT-LEARN/NUMPY")
    print("=" * 50)

    try:
        from sklearn.model_selection import train_test_split
        from sklearn.preprocessing import StandardScaler
        from sklearn.linear_model import LogisticRegression
        from sklearn.ensemble import RandomForestClassifier
        from sklearn.metrics import classification_report, confusion_matrix
        from sklearn.pipeline import Pipeline
        from sklearn.model_selection import cross_val_score
        sklearn_available = True
        print("Scikit-learn détecté - pipelines ML complets")
    except ImportError:
        sklearn_available = False
        print("Scikit-learn non installé - simulation des concepts")
        print("Installation: pip install scikit-learn")

    if sklearn_available:
        # 1. Génération de données de classification
        print("GÉNÉRATION DE DONNÉES:")

        np.random.seed(42)
        n_samples = 5000

        # Features
        X = np.random.randn(n_samples, 10)

        # Ajout de structure (clusters séparables)
        centers = np.array([[2, 2] + [0]*8, [-2, -2] + [0]*8, [2, -2] + [0]*8])
        for i in range(3):
            mask = np.arange(n_samples) % 3 == i
            X[mask, :2] += centers[i, :2]

        # Variable cible (classification 3 classes)
        y = np.random.choice([0, 1, 2], n_samples)

        # Ajout de relation avec target
        for i in range(3):
            mask = y == i
            X[mask, i+2] += 2  # Features corrélées avec la classe

        print(f"Dataset généré: {X.shape}, classes: {np.unique(y)}")
        print(f"Répartition classes: {np.bincount(y)}")

        # 2. Préparation des données
        print("\nPRÉPARATION DES DONNÉES:")

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )

        print(f"Train: {X_train.shape}, Test: {X_test.shape}")

        # Standardisation
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)

        print("Données standardisées")
        print(".3f")
        print(".3f")

        # 3. Modèles de classification
        print("\nMODÈLES DE CLASSIFICATION:")

        models = {
            'Logistic Regression': LogisticRegression(random_state=42, max_iter=1000),
            'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42)
        }

        results = {}

        for name, model in models.items():
            print(f"\n{name}:")

            # Entraînement
            model.fit(X_train_scaled, y_train)

            # Prédictions
            y_pred = model.predict(X_test_scaled)
            y_proba = model.predict_proba(X_test_scaled)

            # Métriques
            accuracy = np.mean(y_pred == y_test)
            results[name] = {
                'accuracy': accuracy,
                'predictions': y_pred,
                'probabilities': y_proba
            }

            print(".4f")

            # Rapport de classification
            print("Rapport détaillé:")
            report = classification_report(y_test, y_pred, output_dict=True)

            for class_id in ['0', '1', '2']:
                if class_id in report:
                    metrics = report[class_id]
                    print("5")

        # 4. Validation croisée
        print("\nVALIDATION CROISÉE:")

        for name, model in models.items():
            cv_scores = cross_val_score(model, X_train_scaled, y_train, cv=5, scoring='accuracy')

            print("6")

        # 5. Pipeline intégré
        print("\nPIPELINE INTÉGRÉ:")

        # Création d'un pipeline complet
        pipeline = Pipeline([
            ('scaler', StandardScaler()),
            ('classifier', RandomForestClassifier(n_estimators=100, random_state=42))
        ])

        # Entraînement du pipeline
        pipeline.fit(X_train, y_train)

        # Évaluation
        pipeline_score = pipeline.score(X_test, y_test)
        print(".4f")

        # Prédictions avec le pipeline
        pipeline_pred = pipeline.predict(X_test)
        pipeline_proba = pipeline.predict_proba(X_test)

        print("Pipeline opérationnel avec:")
        print("• Standardisation automatique")
        print("• Modèle de classification")
        print("• Prédictions et probabilités")

        # 6. Analyse des features importantes
        print("\nANALYSE DES FEATURES:")

        # Pour Random Forest
        rf_model = models['Random Forest']
        feature_importance = rf_model.feature_importance_

        # Tri par importance
        indices = np.argsort(feature_importance)[::-1]

        print("Importance des features (Random Forest):")
        for i in range(min(10, len(feature_importance))):
            idx = indices[i]
            print("10")

        # 7. Matrices de confusion
        print("\nMATRICES DE CONFUSION:")

        fig, axes = plt.subplots(1, 2, figsize=(12, 5))

        for i, (name, result) in enumerate(results.items()):
            cm = confusion_matrix(y_test, result['predictions'])

            # Affichage
            im = axes[i].imshow(cm, interpolation='nearest', cmap='Blues')
            axes[i].set_title(f'Matrice de confusion - {name}')
            axes[i].set_xlabel('Prédit')
            axes[i].set_ylabel('Réel')

            # Annotations
            for j in range(cm.shape[0]):
                for k in range(cm.shape[1]):
                    axes[i].text(k, j, cm[j, k], ha='center', va='center')

            plt.colorbar(im, ax=axes[i])

        plt.tight_layout()
        plt.show()

        # 8. Courbes ROC (pour classification binaire simulée)
        print("\nCOURBES ROC (SIMULATION):")

        from sklearn.metrics import roc_curve, auc

        # Simulation classification binaire
        y_binary = (y == 1).astype(int)
        y_train_binary = (y_train == 1).astype(int)
        y_test_binary = (y_test == 1).astype(int)

        # Entraînement modèle binaire
        binary_model = LogisticRegression(random_state=42)
        binary_model.fit(X_train_scaled, y_train_binary)

        # Prédictions
        y_proba_binary = binary_model.predict_proba(X_test_scaled)[:, 1]

        # Courbe ROC
        fpr, tpr, thresholds = roc_curve(y_test_binary, y_proba_binary)
        roc_auc = auc(fpr, tpr)

        plt.figure(figsize=(8, 6))
        plt.plot(fpr, tpr, color='darkorange', lw=2,
                label='.2f')
        plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--', label='Aléatoire')
        plt.xlim([0.0, 1.0])
        plt.ylim([0.0, 1.05])
        plt.xlabel('Taux de faux positifs')
        plt.ylabel('Taux de vrais positifs')
        plt.title('Courbe ROC - Classification binaire')
        plt.legend(loc="lower right")
        plt.grid(True, alpha=0.3)
        plt.show()

        print(".3f")

    else:
        # Simulation sans scikit-learn
        print("Simulation des concepts scikit-learn:")
        print("• train_test_split: division données")
        print("• StandardScaler: standardisation")
        print("• Pipeline: enchaînement transformations")
        print("• cross_val_score: validation croisée")
        print("• classification_report: métriques détaillées")

    print("Pipelines scikit-learn terminés !")

sklearn_numpy_pipelines()
```

### **Intégration Scikit-Learn/NumPy Avancée**

```python
print("=== INTÉGRATION AVANCÉE SCIKIT-LEARN/NUMPY ===")

def advanced_sklearn_integration():
    """Intégration avancée scikit-learn et NumPy"""

    print("INTÉGRATION AVANCÉE SCIKIT-LEARN/NUMPY")
    print("=" * 50)

    if not sklearn_available:
        print("Scikit-learn non disponible - concepts théoriques")
        return

    # 1. Preprocessing personnalisé avec NumPy
    print("PREPROCESSING PERSONNALISÉ:")

    from sklearn.base import BaseEstimator, TransformerMixin
    from sklearn.preprocessing import FunctionTransformer

    class NumpyTransformer(BaseEstimator, TransformerMixin):
        """Transformer personnalisé utilisant NumPy"""

        def __init__(self, func=None, inverse_func=None):
            self.func = func
            self.inverse_func = inverse_func

        def fit(self, X, y=None):
            return self

        def transform(self, X):
            if self.func is None:
                return X
            X_np = np.array(X) if not isinstance(X, np.ndarray) else X
            return self.func(X_np)

        def inverse_transform(self, X):
            if self.inverse_func is None:
                return X
            X_np = np.array(X) if not isinstance(X, np.ndarray) else X
            return self.inverse_func(X_np)

    # Fonctions de transformation NumPy
    def robust_scaler(X):
        """Scalage robuste avec médiane et IQR"""
        median = np.median(X, axis=0)
        q75, q25 = np.percentile(X, [75, 25], axis=0)
        iqr = q75 - q25
        return (X - median) / (iqr + 1e-8)

    def log_transform(X):
        """Transformation logarithmique avec offset"""
        return np.log(X - np.min(X, axis=0) + 1)

    def polynomial_features(X, degree=2):
        """Features polynomiales personnalisées"""
        n_samples, n_features = X.shape
        poly_features = [X]

        for d in range(2, degree + 1):
            for i in range(n_features):
                poly_features.append(X[:, i:i+1] ** d)

        return np.hstack(poly_features)

    # Test des transformers personnalisés
    np.random.seed(42)
    X_sample = np.random.rand(100, 3)

    # Robust scaler
    robust_transformer = NumpyTransformer(func=robust_scaler)
    X_robust = robust_transformer.fit_transform(X_sample)

    print("Robust scaler personnalisé:")
    print(".3f")
    print(".3f")

    # Log transform
    log_transformer = NumpyTransformer(func=log_transform)
    X_log = log_transformer.fit_transform(X_sample + 1)  # +1 pour éviter log(0)

    print("Log transform personnalisé:")
    print(".3f")
    print(".3f")

    # 2. Métriques personnalisées
    print("\nMÉTRIQUES PERSONNALISÉES:")

    from sklearn.metrics import make_scorer

    def custom_accuracy(y_true, y_pred):
        """Accuracy personnalisée avec pénalité"""
        base_accuracy = np.mean(y_true == y_pred)

        # Pénalité pour erreurs sur certaines classes
        penalty = 0
        for true_val, pred_val in zip(y_true, y_pred):
            if true_val != pred_val:
                if true_val == 2:  # Classe importante
                    penalty += 0.1

        return base_accuracy - penalty

    # Création du scorer
    custom_scorer = make_scorer(custom_accuracy)

    print("Métrique personnalisée créée:")
    print("• Accuracy de base avec pénalité")
    print("• Pénalité pour erreurs sur classe 2")

    # 3. Cross-validation personnalisée
    print("\nCROSS-VALIDATION PERSONNALISÉE:")

    from sklearn.model_selection import StratifiedKFold

    def custom_cross_validation(X, y, model, n_splits=5, custom_metric=None):
        """Cross-validation avec métrique personnalisée"""

        skf = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=42)
        scores = []

        for fold, (train_idx, val_idx) in enumerate(skf.split(X, y)):
            X_train_fold = X[train_idx]
            y_train_fold = y[train_idx]
            X_val_fold = X[val_idx]
            y_val_fold = y[val_idx]

            # Entraînement
            model.fit(X_train_fold, y_train_fold)

            # Prédiction
            y_pred_fold = model.predict(X_val_fold)

            # Métrique
            if custom_metric:
                score = custom_metric(y_val_fold, y_pred_fold)
            else:
                score = np.mean(y_val_fold == y_pred_fold)

            scores.append(score)
            print("5")

        return np.array(scores)

    # Test avec données simulées
    X_cv = np.random.rand(500, 5)
    y_cv = np.random.choice([0, 1, 2], 500)

    model_cv = LogisticRegression(random_state=42)
    cv_scores = custom_cross_validation(X_cv, y_cv, model_cv,
                                       custom_metric=custom_accuracy)

    print("
Résultats cross-validation:")
    print(".3f")
    print(".3f")

    # 4. Feature selection avec NumPy
    print("\nFEATURE SELECTION AVANCÉ:")

    def numpy_feature_selection(X, y, method='correlation', k=5):
        """Sélection de features avec NumPy"""

        if method == 'correlation':
            # Corrélation avec target (pour régression)
            correlations = []
            for i in range(X.shape[1]):
                corr = np.corrcoef(X[:, i], y)[0, 1]
                correlations.append(abs(corr))

            # Sélection des k plus corrélées
            top_indices = np.argsort(correlations)[-k:]

        elif method == 'variance':
            # Variance des features
            variances = np.var(X, axis=0)
            top_indices = np.argsort(variances)[-k:]

        elif method == 'mutual_info':
            # Information mutuelle (approximation)
            def mutual_info_approx(x, y, bins=10):
                # Discrétisation
                x_discrete = np.digitize(x, np.linspace(np.min(x), np.max(x), bins))
                y_discrete = np.digitize(y, np.linspace(np.min(y), np.max(y), bins))

                # Comptage conjoint
                joint_hist = np.zeros((bins, bins))
                for i in range(len(x)):
                    joint_hist[x_discrete[i]-1, y_discrete[i]-1] += 1

                # Normalisation
                joint_hist /= np.sum(joint_hist)

                # Entropies
                px = np.sum(joint_hist, axis=1)
                py = np.sum(joint_hist, axis=0)

                # Information mutuelle
                mi = 0
                for i in range(bins):
                    for j in range(bins):
                        if joint_hist[i, j] > 0:
                            mi += joint_hist[i, j] * np.log(joint_hist[i, j] / (px[i] * py[j]))

                return mi

            mutual_infos = []
            for i in range(X.shape[1]):
                mi = mutual_info_approx(X[:, i], y)
                mutual_infos.append(mi)

            top_indices = np.argsort(mutual_infos)[-k:]

        return top_indices

    # Test de sélection
    X_fs = np.random.rand(300, 10)
    y_fs = X_fs[:, 0] * 2 + X_fs[:, 1] * -1 + np.random.randn(300) * 0.1

    selected_features_corr = numpy_feature_selection(X_fs, y_fs, method='correlation', k=3)
    selected_features_var = numpy_feature_selection(X_fs, y_fs, method='variance', k=3)
    selected_features_mi = numpy_feature_selection(X_fs, y_fs, method='mutual_info', k=3)

    print("Features sélectionnées:")
    print(f"  Corrélation: {selected_features_corr}")
    print(f"  Variance: {selected_features_var}")
    print(f"  Info mutuelle: {selected_features_mi}")

    # 5. Pipeline complexe
    print("\nPIPELINE COMPLEXE:")

    from sklearn.pipeline import FeatureUnion

    # Pipeline de preprocessing
    preprocessing_pipeline = Pipeline([
        ('scaler', StandardScaler()),
        ('poly_features', FunctionTransformer(
            lambda X: polynomial_features(X, degree=2)
        )),
        ('custom_transform', NumpyTransformer(func=robust_scaler))
    ])

    # Test du pipeline
    X_test_pipeline = np.random.rand(50, 3)
    X_transformed = preprocessing_pipeline.fit_transform(X_test_pipeline)

    print("Pipeline de preprocessing:")
    print(f"  Input: {X_test_pipeline.shape}")
    print(f"  Output: {X_transformed.shape}")

    print("Pipeline complexe terminé !")

advanced_sklearn_integration()
```

---

## 🎯 GUIDE DE CHOIX : Quelle Bibliothèque pour Quel Usage ?

### **Choisissez matplotlib quand :**
- **Graphiques de base** : lignes, scatter, histogrammes
- **Personnalisation totale** : contrôle complet du rendu
- **Publication** : figures de haute qualité
- **Intégration** : dans applications desktop
- **Animations** : graphiques dynamiques

### **Choisissez seaborn quand :**
- **Visualisation statistique** : distributions, corrélations
- **DataFrames pandas** : intégration native
- **Thèmes cohérents** : styles professionnels
- **Exploration rapide** : pair plots, heatmaps
- **Statistiques intégrées** : régressions, distributions

### **Choisissez scikit-learn quand :**
- **ML classique** : classification, régression, clustering
- **Preprocessing** : standardisation, encodage
- **Pipelines** : workflows automatisés
- **Validation** : cross-validation, métriques
- **Production** : modèles déployables

### **Choisissez pandas quand :**
- **Données tabulaires** : CSV, bases de données
- **Manipulation** : filtres, groupby, joins
- **Séries temporelles** : index datetime
- **Données manquantes** : gestion élégante
- **Exploration** : profiling, statistiques

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : Conversions Inutiles NumPy/Pandas**

```python
print("=== PIÈGE : CONVERSIONS INUTILES ===")

# ❌ MAUVAIS : Conversions multiples
df = pd.DataFrame(np.random.rand(1000, 5), columns=['A', 'B', 'C', 'D', 'E'])

for i in range(10):
    # Conversion DataFrame -> NumPy
    data_np = df.values

    # Calcul NumPy
    result_np = np.sin(data_np) + np.cos(data_np)

    # Conversion NumPy -> DataFrame (inutile!)
    df = pd.DataFrame(result_np, columns=df.columns)

print("Multiples conversions coûteuses")

# ✅ BON : Travail dans le bon écosystème
df = pd.DataFrame(np.random.rand(1000, 5), columns=['A', 'B', 'C', 'D', 'E'])

# Utiliser pandas pour les opérations vectorielles
df_result = np.sin(df) + np.cos(df)

# Conversion uniquement si nécessaire pour autre bibliothèque
if need_sklearn:
    X_numpy = df_result.values

print("Conversions minimisées")
```

### **Erreur #2 : Mauvaise Gestion des Types**

```python
print("=== PIÈGE : TYPES INCOMPATIBLES ===")

# ❌ MAUVAIS : Types par défaut inefficaces
df_bad = pd.DataFrame({
    'id': list(range(10000)),              # Python list (lent)
    'score': [1.0] * 10000,               # Python list
    'category': ['A'] * 5000 + ['B'] * 5000  # Strings répétés
})

print("Types inefficaces créés")

# ✅ BON : Types optimisés dès le départ
df_good = pd.DataFrame({
    'id': np.arange(10000, dtype=np.int32),                    # NumPy array
    'score': np.ones(10000, dtype=np.float32),                # Float32
    'category': pd.Categorical(['A'] * 5000 + ['B'] * 5000)   # Catégoriel
})

print("Types optimisés pour performance")
```

### **Erreur #3 : Pipelines Non Reproductibles**

```python
print("=== PIÈGE : PIPELINES NON REPRODUCTIBLES ===")

# ❌ MAUVAIS : Pipeline sans random_state
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

X = np.random.rand(1000, 10)
y = np.random.randint(0, 2, 1000)

# Split sans random_state
X_train, X_test, y_train, y_test = train_test_split(X, y)

# Modèle sans random_state
model = RandomForestClassifier()
model.fit(X_train, y_train)

print("Pipeline non reproductible")

# ✅ BON : Tout contrôlé
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Même résultat à chaque exécution
score1 = model.score(X_test, y_test)
score2 = model.score(X_test, y_test)

print(f"Résultats reproductibles: {score1 == score2}")
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Dashboard d'Analyse Complet**

```python
print("=== EXERCICE : DASHBOARD D'ANALYSE COMPLET ===")

def complete_analysis_dashboard():
    """Dashboard complet d'analyse de données"""

    print("DASHBOARD D'ANALYSE COMPLET")
    print("=" * 50)
    print("NumPy + Pandas + Matplotlib + Scikit-learn")
    print("=" * 50)

    # 1. Génération de données complexes
    print("1. GÉNÉRATION DE DONNÉES COMPLEXES:")

    np.random.seed(42)
    n_samples = 5000

    # Variables socio-économiques
    ages = np.random.normal(35, 12, n_samples).clip(18, 70)
    incomes = 2500 + ages * 80 + np.random.normal(0, 3000, n_samples)
    education_years = np.random.normal(12, 3, n_samples).clip(5, 20)

    # Variables comportementales
    purchase_freq = np.random.poisson(3, n_samples)
    satisfaction = np.random.beta(2, 2, n_samples) * 10

    # Variables catégorielles
    regions = np.random.choice(['Nord', 'Sud', 'Est', 'Ouest'], n_samples)
    product_types = np.random.choice(['A', 'B', 'C', 'Premium'], n_samples)

    # Création DataFrame
    df = pd.DataFrame({
        'age': ages,
        'income': incomes,
        'education_years': education_years,
        'purchase_freq': purchase_freq,
        'satisfaction': satisfaction,
        'region': regions,
        'product_type': product_types
    })

    # Variable cible (churn simulé)
    churn_prob = 1 / (1 + np.exp(-(ages - 40) / 5 - incomes / 10000 + satisfaction / 2))
    df['churn'] = np.random.binomial(1, churn_prob)

    print(f"Dataset généré: {df.shape}")
    print(".2f")
    print(f"Taux de churn: {df['churn'].mean():.3f}")

    # 2. Analyse exploratoire (Pandas + NumPy)
    print("\n2. ANALYSE EXPLORATOIRE:")

    # Statistiques descriptives
    print("Statistiques descriptives:")
    numeric_cols = ['age', 'income', 'education_years', 'purchase_freq', 'satisfaction']
    desc_stats = df[numeric_cols].describe()
    print(desc_stats)

    # Analyse par région
    region_analysis = df.groupby('region').agg({
        'age': 'mean',
        'income': ['mean', 'std'],
        'churn': 'mean',
        'satisfaction': 'mean'
    })
    print("\nAnalyse par région:")
    print(region_analysis)

    # Corrélations
    correlation_matrix = df[numeric_cols + ['churn']].corr()
    print("\nCorrélations avec churn:")
    churn_corr = correlation_matrix['churn'].sort_values(ascending=False)
    print(churn_corr)

    # 3. Visualisations (Matplotlib + Seaborn)
    print("\n3. VISUALISATIONS:")

    if seaborn_available:
        # Configuration des graphiques
        plt.style.use('default')
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))

        # Distribution des âges
        sns.histplot(data=df, x='age', hue='churn', ax=axes[0, 0], alpha=0.7)
        axes[0, 0].set_title('Distribution des âges par churn')

        # Revenus vs Satisfaction
        sns.scatterplot(data=df, x='income', y='satisfaction', hue='churn',
                       ax=axes[0, 1], alpha=0.6)
        axes[0, 1].set_title('Revenus vs Satisfaction')

        # Churn par région
        sns.barplot(data=df, x='region', y='churn', ax=axes[0, 2])
        axes[0, 2].set_title('Taux de churn par région')

        # Box plot satisfaction par produit
        sns.boxplot(data=df, x='product_type', y='satisfaction', ax=axes[1, 0])
        axes[1, 0].set_title('Satisfaction par type de produit')

        # Heatmap corrélation
        corr_numeric = df[numeric_cols].corr()
        sns.heatmap(corr_numeric, annot=True, cmap='coolwarm', ax=axes[1, 1])
        axes[1, 1].set_title('Matrice de corrélation')

        # Pair plot (échantillon)
        sample_df = df.sample(500, random_state=42)
        sns.scatterplot(data=sample_df, x='age', y='income', size='satisfaction',
                       hue='churn', ax=axes[1, 2], alpha=0.7)
        axes[1, 2].set_title('Relations multivariées (échantillon)')

        plt.tight_layout()
        plt.show()
    else:
        # Fallback matplotlib
        fig, axes = plt.subplots(2, 2, figsize=(12, 10))

        # Histogramme âges
        axes[0, 0].hist(df['age'], bins=30, alpha=0.7)
        axes[0, 0].set_title('Distribution des âges')
        axes[0, 0].set_xlabel('Âge')
        axes[0, 0].set_ylabel('Fréquence')

        # Scatter revenus/satisfaction
        churn_mask = df['churn'] == 1
        axes[0, 1].scatter(df[~churn_mask]['income'], df[~churn_mask]['satisfaction'],
                          alpha=0.5, label='Rétention', color='blue')
        axes[0, 1].scatter(df[churn_mask]['income'], df[churn_mask]['satisfaction'],
                          alpha=0.5, label='Churn', color='red')
        axes[0, 1].set_title('Revenus vs Satisfaction')
        axes[0, 1].set_xlabel('Revenus')
        axes[0, 1].set_ylabel('Satisfaction')
        axes[0, 1].legend()

        # Churn par région
        region_churn = df.groupby('region')['churn'].mean()
        axes[1, 0].bar(region_churn.index, region_churn.values)
        axes[1, 0].set_title('Taux de churn par région')
        axes[1, 0].set_ylabel('Taux de churn')

        # Box plot satisfaction
        product_satisfaction = [df[df['product_type'] == pt]['satisfaction'].values
                               for pt in df['product_type'].unique()]
        axes[1, 1].boxplot(product_satisfaction, labels=df['product_type'].unique())
        axes[1, 1].set_title('Satisfaction par type de produit')
        axes[1, 1].set_ylabel('Satisfaction')

        plt.tight_layout()
        plt.show()

    # 4. Modélisation (Scikit-learn)
    print("\n4. MODÉLISATION PRÉDICTIVE:")

    if sklearn_available:
        # Préparation des données
        from sklearn.preprocessing import LabelEncoder

        # Encodage des catégorielles
        le_region = LabelEncoder()
        le_product = LabelEncoder()

        df_model = df.copy()
        df_model['region_encoded'] = le_region.fit_transform(df_model['region'])
        df_model['product_encoded'] = le_product.fit_transform(df_model['product_type'])

        # Features
        feature_cols = ['age', 'income', 'education_years', 'purchase_freq',
                       'satisfaction', 'region_encoded', 'product_encoded']
        X = df_model[feature_cols].values
        y = df_model['churn'].values

        # Split
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )

        # Modèles
        models = {
            'Logistic Regression': LogisticRegression(random_state=42, max_iter=1000),
            'Random Forest': RandomForestClassifier(n_estimators=100, random_state=42)
        }

        best_model = None
        best_score = 0

        for name, model in models.items():
            # Pipeline complet
            pipeline = Pipeline([
                ('scaler', StandardScaler()),
                ('classifier', model)
            ])

            # Cross-validation
            cv_scores = cross_val_score(pipeline, X_train, y_train, cv=5, scoring='accuracy')
            mean_score = np.mean(cv_scores)

            print("6")

            if mean_score > best_score:
                best_score = mean_score
                best_model = (name, pipeline)

        # Entraînement du meilleur modèle
        best_name, best_pipeline = best_model
        best_pipeline.fit(X_train, y_train)

        # Évaluation finale
        test_score = best_pipeline.score(X_test, y_test)
        y_pred = best_pipeline.predict(X_test)

        print("
Meilleur modèle - Évaluation finale:")
        print(".4f")

        # Rapport de classification
        print("\nRapport de classification:")
        report = classification_report(y_test, y_pred, output_dict=True)

        print("Classe 0 (Rétention):")
        print(".4f")

        print("Classe 1 (Churn):")
        print(".4f")

        # Features importantes
        if hasattr(best_pipeline.named_steps['classifier'], 'feature_importances_'):
            feature_importance = best_pipeline.named_steps['classifier'].feature_importances_
            feature_names = feature_cols

            # Tri par importance
            indices = np.argsort(feature_importance)[::-1]

            print("\nFeatures les plus importantes:")
            for i in range(min(5, len(feature_names))):
                idx = indices[i]
                print("10")

    else:
        print("Scikit-learn non disponible - modélisation simulée")
        print("• Pipeline: Standardisation + Classification")
        print("• Validation croisée: 5-fold")
        print("• Métriques: Accuracy, Precision, Recall")

    # 5. Conclusions et recommandations
    print("\n5. CONCLUSIONS ET RECOMMANDATIONS:")

    print("Analyse complète terminée !")
    print("
Résumé des insights:")
    print(f"• Dataset: {len(df)} clients")
    print(".3f")
    print(f"• Variables clés: {len(numeric_cols)} numériques + catégorielles")

    if sklearn_available:
        print(f"• Modèle: {best_name}")
        print(".4f")

    # Recommandations basées sur les analyses
    print("
Recommandations:")
    print("• Focus prévention churn: clients jeunes (<30 ans)")
    print("• Améliorer satisfaction: régions avec scores bas")
    print("• Personnalisation: adapter offres par profil")
    print("• Monitoring: suivre métriques prédictives")

    print("
Technologies utilisées:")
    print("• NumPy: Calculs vectorisés et génération données")
    print("• Pandas: Manipulation et analyse tabulaire")
    print("• Matplotlib/Seaborn: Visualisations complètes")
    print("• Scikit-learn: Modélisation et pipelines")

complete_analysis_dashboard()
```

---

## 🎉 CONCLUSION

**L'interopérabilité avec les autres bibliothèques transforme NumPy en hub central** de l'écosystème scientifique Python. Chaque bibliothèque apporte ses forces spécifiques tout en s'intégrant parfaitement avec NumPy.

**Règle d'or :**
- **Utilise NumPy** pour les calculs de base et la génération de données
- **Utilise Pandas** pour la manipulation et l'exploration tabulaire
- **Utilise Matplotlib/Seaborn** pour les visualisations
- **Utilise Scikit-learn** pour le machine learning
- **Combine intelligemment** selon les besoins de chaque tâche

---

## 📋 POINTS CLÉS À RETENIR

### **Matplotlib + NumPy :**
✅ **Subplots** : Organisation complexe des graphiques
✅ **Arrays 3D** : Visualisation de données volumétriques
✅ **Animations** : Graphiques dynamiques et interactifs
✅ **Personnalisation** : Contrôle total du rendu
✅ **Publication** : Figures de haute qualité

### **Seaborn + NumPy :**
✅ **Stat plots** : Box plots, violin plots, heatmaps
✅ **Facet grids** : Visualisations conditionnelles
✅ **Statistical annotations** : Tests et intervalles
✅ **Themes** : Styles professionnels cohérents
✅ **Pandas integration** : DataFrames natifs

### **Scikit-learn + NumPy :**
✅ **Pipelines** : Automatisation des workflows
✅ **Cross-validation** : Validation robuste
✅ **Preprocessing** : Encodage et standardisation
✅ **Métriques** : Évaluation complète des modèles
✅ **Feature selection** : Sélection automatique

### **Pandas + NumPy :**
✅ **Vectorized operations** : Opérations sur colonnes
✅ **Groupby** : Agrégations efficaces
✅ **Merge/Join** : Combinaisons de datasets
✅ **Time series** : Index datetime optimisés
✅ **Memory optimization** : Types adaptés

### **Bonnes Pratiques :**
✅ **Workflows mixtes** : Chaque outil pour sa spécialité
✅ **Conversions minimales** : Évite les allers-retours inutiles
✅ **Types optimisés** : Performance et mémoire
✅ **Reproductibilité** : Random states et seeds
✅ **Documentation** : Pipelines et transformations tracées
