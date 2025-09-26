# 14.2 Interopérabilité avec Frameworks ML

## Introduction

**L'interopérabilité avec TensorFlow et PyTorch permet d'intégrer NumPy** dans les workflows de machine learning modernes. NumPy sert de pont entre les données brutes et les frameworks de deep learning.

## 🎯 Qu'est-ce que l'Interopérabilité ML ?

**L'interopérabilité ML comprend les techniques pour échanger efficacement des données** entre NumPy et les frameworks de deep learning : conversions optimisées, gestion mémoire GPU, et pipelines intégrés.

### 📝 Objectifs de l'Interopérabilité ML :
- **Convertir efficacement** entre arrays NumPy et tenseurs
- **Exploiter le GPU** depuis NumPy
- **Créer des pipelines** data-to-model intégrés
- **Optimiser les transferts** CPU/GPU
- **Maintenir la compatibilité** entre écosystèmes

### 💡 Avantages de l'Intégration :
- **Écosystème complet** : NumPy pour preprocessing, frameworks pour ML
- **GPU acceleration** : Calculs intensifs accélérés
- **Flexibilité maximale** : Choix du meilleur outil
- **Performance optimale** : Optimisations spécifiques à chaque tâche
- **Déploiement facilité** : Modèles entraînés déployables

## 🔄 Conversions avec TensorFlow

### **TensorFlow et NumPy : Conversions Optimisées**

```python
print("=== TENSORFLOW ET NUMPY : CONVERSIONS ===")

import numpy as np
import time

# Simulation de TensorFlow (si non installé)
try:
    import tensorflow as tf
    tf_available = True
    print("TensorFlow détecté - conversions réelles")
except ImportError:
    tf_available = False
    print("TensorFlow non installé - simulation des opérations")
    print("Installation: pip install tensorflow")

def tensorflow_numpy_conversions():
    """Conversions optimisées entre TensorFlow et NumPy"""

    print("CONVERSIONS TENSORFLOW ↔ NUMPY")
    print("=" * 50)

    if tf_available:
        # 1. Conversions de base
        print("CONVERSIONS DE BASE:")

        # NumPy vers TensorFlow
        np_array = np.random.rand(1000, 1000).astype(np.float32)
        tf_tensor = tf.convert_to_tensor(np_array)

        print(f"NumPy array: {np_array.shape}, {np_array.dtype}")
        print(f"TensorFlow tensor: {tf_tensor.shape}, {tf_tensor.dtype}")
        print(f"Même données: {np.array_equal(np_array, tf_tensor.numpy())}")

        # TensorFlow vers NumPy
        back_to_numpy = tf_tensor.numpy()
        print(f"Retour NumPy: {back_to_numpy.shape}, {back_to_numpy.dtype}")
        print(f"Conversion circulaire réussie: {np.array_equal(np_array, back_to_numpy)}")

        # 2. Conversions avec types spécifiques
        print("\nCONVERSIONS AVEC TYPES SPÉCIFIQUES:")

        # Types courants en ML
        dtypes_tf = {
            'float32': tf.float32,
            'float64': tf.float64,
            'int32': tf.int32,
            'int64': tf.int64,
            'bool': tf.bool
        }

        for name, tf_dtype in dtypes_tf.items():
            np_array_typed = np.random.rand(100, 100).astype(name if name != 'bool' else np.bool_)
            tf_tensor_typed = tf.convert_to_tensor(np_array_typed, dtype=tf_dtype)

            print("10")

        # 3. Conversions avec GPU
        print("\nCONVERSIONS AVEC GPU:")

        if tf.config.list_physical_devices('GPU'):
            print("GPU détecté - test des transferts CPU/GPU")

            # Création sur CPU
            np_data = np.random.rand(1000, 1000).astype(np.float32)
            tf_cpu_tensor = tf.convert_to_tensor(np_data)

            # Transfert vers GPU
            with tf.device('/GPU:0'):
                tf_gpu_tensor = tf.convert_to_tensor(np_data)
                gpu_result = tf_gpu_tensor + 1  # Opération simple sur GPU

            # Transfert vers CPU pour récupération
            cpu_result = gpu_result.numpy()

            print(f"Calcul GPU réussi: {cpu_result.shape}")
            print(f"Résultat correct: {np.allclose(cpu_result, np_data + 1)}")

            # Mesure des performances
            n_runs = 100

            # CPU
            start = time.time()
            for _ in range(n_runs):
                cpu_tensor = tf.convert_to_tensor(np_data)
                cpu_computation = cpu_tensor ** 2 + cpu_tensor * 2
                _ = cpu_computation.numpy()
            time_cpu = time.time() - start

            # GPU
            start = time.time()
            with tf.device('/GPU:0'):
                for _ in range(n_runs):
                    gpu_tensor = tf.convert_to_tensor(np_data)
                    gpu_computation = gpu_tensor ** 2 + gpu_tensor * 2
                    _ = gpu_computation.numpy()
            time_gpu = time.time() - start

            print(".4f")
            print(".4f")
            print(".2f")

        else:
            print("Pas de GPU détecté - calculs CPU uniquement")

        # 4. Conversions optimisées pour gros volumes
        print("\nCONVERSIONS OPTIMISÉES:")

        large_np_array = np.random.rand(5000, 5000).astype(np.float32)

        # Conversion standard
        start = time.time()
        tf_standard = tf.convert_to_tensor(large_np_array)
        time_standard = time.time() - start

        # Conversion avec pré-allocation (si applicable)
        start = time.time()
        tf_optimized = tf.convert_to_tensor(large_np_array, dtype=tf.float32)
        time_optimized = time.time() - start

        print(".6f")
        print(".6f")
        print(".2f")

        # 5. Gestion des constantes et variables
        print("\nGESTION CONSTANTES/VARIABLES:")

        # Constantes
        np_const = np.random.rand(10, 10)
        tf_const = tf.constant(np_const)

        # Variables (modifiables)
        tf_var = tf.Variable(np_const)

        print(f"Constante: {tf_const.shape}, modifiable: {tf_const.trainable}")
        print(f"Variable: {tf_var.shape}, modifiable: {tf_var.trainable}")

        # Modification de variable
        tf_var.assign(tf_var + 1)
        print(f"Variable modifiée: {tf_var[0, 0].numpy()}")

    else:
        # Simulation sans TensorFlow
        print("Simulation des conversions TensorFlow:")

        # Simule les principales conversions
        np_array = np.random.rand(1000, 1000).astype(np.float32)

        print("Conversion simulée NumPy -> TensorFlow:")
        print(f"  Input: {np_array.shape}, {np_array.dtype}")
        print("  Output simulé: même shape, dtype conservé")
        print("  GPU: simulation (pas de GPU réel)")

        # Simule les performances relatives
        print("\nPerformances simulées:")
        print("  CPU: 1.0x (référence)")
        print("  GPU: 5.0x (estimation typique)")

tensorflow_numpy_conversions()
```

### **Pipelines ML Intégrés avec TensorFlow**

```python
print("=== PIPELINES ML AVEC TENSORFLOW ===")

def tensorflow_ml_pipeline():
    """Pipeline de machine learning intégré TensorFlow/NumPy"""

    print("PIPELINES ML TENSORFLOW/NUMPY")
    print("=" * 50)

    if not tf_available:
        print("TensorFlow non disponible - simulation du pipeline")
        return

    # 1. Préparation des données (NumPy)
    print("1. PRÉPARATION DES DONNÉES (NUMPY):")

    np.random.seed(42)
    n_samples = 10000
    n_features = 20

    # Génération de données synthétiques
    X_np = np.random.randn(n_samples, n_features).astype(np.float32)

    # Ajout de structure (clusters)
    centers = np.random.rand(3, n_features) * 3
    for i in range(3):
        mask = np.arange(n_samples) % 3 == i
        X_np[mask] += centers[i]

    # Variable cible (classification)
    true_weights = np.random.rand(n_features, 3).astype(np.float32)
    logits = X_np @ true_weights
    y_np = np.argmax(logits + np.random.randn(n_samples, 3) * 0.1, axis=1)
    y_np = y_np.astype(np.int32)

    print(f"Données générées: {X_np.shape}, {y_np.shape}")
    print(f"Classes: {np.unique(y_np)}")

    # Split train/test
    train_size = int(0.8 * n_samples)
    X_train_np, X_test_np = X_np[:train_size], X_np[train_size:]
    y_train_np, y_test_np = y_np[:train_size], y_np[train_size:]

    # 2. Conversion vers TensorFlow
    print("\n2. CONVERSION VERS TENSORFLOW:")

    # Conversion des données
    X_train_tf = tf.convert_to_tensor(X_train_np)
    y_train_tf = tf.convert_to_tensor(y_train_np)
    X_test_tf = tf.convert_to_tensor(X_test_np)
    y_test_tf = tf.convert_to_tensor(y_test_np)

    print(f"Données TensorFlow: {X_train_tf.shape}, {y_train_tf.shape}")
    print(f"Types: {X_train_tf.dtype}, {y_train_tf.dtype}")

    # 3. Création du modèle
    print("\n3. CRÉATION DU MODÈLE:")

    class SimpleClassifier(tf.keras.Model):
        def __init__(self, n_features, n_classes):
            super().__init__()
            self.dense1 = tf.keras.layers.Dense(64, activation='relu')
            self.dense2 = tf.keras.layers.Dense(32, activation='relu')
            self.output_layer = tf.keras.layers.Dense(n_classes)

        def call(self, inputs):
            x = self.dense1(inputs)
            x = self.dense2(x)
            return self.output_layer(x)

    model = SimpleClassifier(n_features, 3)
    print(f"Modèle créé: {n_features} → 64 → 32 → 3 classes")

    # 4. Entraînement
    print("\n4. ENTRAÎNEMENT:")

    # Fonction de perte et optimiseur
    loss_fn = tf.keras.losses.SparseCategoricalCrossentropy(from_logits=True)
    optimizer = tf.keras.optimizers.Adam(learning_rate=0.001)

    # Métriques
    train_accuracy = tf.keras.metrics.SparseCategoricalAccuracy()

    @tf.function  # Compilation pour performance
    def train_step(x, y):
        with tf.GradientTape() as tape:
            logits = model(x)
            loss = loss_fn(y, logits)

        gradients = tape.gradient(loss, model.trainable_variables)
        optimizer.apply_gradients(zip(gradients, model.trainable_variables))

        return loss

    # Entraînement
    n_epochs = 10
    batch_size = 128

    for epoch in range(n_epochs):
        # Mélange des données
        indices = np.random.permutation(len(X_train_tf))
        X_shuffled = tf.gather(X_train_tf, indices)
        y_shuffled = tf.gather(y_train_tf, indices)

        epoch_loss = 0
        n_batches = 0

        # Traitement par batchs
        for i in range(0, len(X_shuffled), batch_size):
            X_batch = X_shuffled[i:i+batch_size]
            y_batch = y_shuffled[i:i+batch_size]

            loss = train_step(X_batch, y_batch)
            epoch_loss += loss.numpy()
            n_batches += 1

        avg_loss = epoch_loss / n_batches

        # Évaluation sur test
        test_logits = model(X_test_tf)
        test_predictions = tf.argmax(test_logits, axis=1)
        test_accuracy = tf.reduce_mean(tf.cast(test_predictions == y_test_tf, tf.float32))

        print(".4f")

    # 5. Évaluation finale
    print("\n5. ÉVALUATION FINALE:")

    # Prédictions finales
    final_logits = model(X_test_tf)
    final_predictions = tf.argmax(final_logits, axis=1).numpy()
    final_probabilities = tf.nn.softmax(final_logits).numpy()

    # Métriques (calcul avec NumPy)
    accuracy = np.mean(final_predictions == y_test_np)
    precision = []
    recall = []

    for class_id in range(3):
        true_pos = np.sum((final_predictions == class_id) & (y_test_np == class_id))
        false_pos = np.sum((final_predictions == class_id) & (y_test_np != class_id))
        false_neg = np.sum((final_predictions != class_id) & (y_test_np == class_id))

        prec = true_pos / (true_pos + false_pos) if (true_pos + false_pos) > 0 else 0
        rec = true_pos / (true_pos + false_neg) if (true_pos + false_neg) > 0 else 0

        precision.append(prec)
        recall.append(rec)

    print(".4f")
    print("Précision par classe:")
    for i, (p, r) in enumerate(zip(precision, recall)):
        print(".3f")

    # 6. Extraction des features (pour analyse NumPy)
    print("\n6. EXTRACTION DE FEATURES:")

    # Création d'un modèle pour extraire les features intermédiaires
    feature_extractor = tf.keras.Model(
        inputs=model.input,
        outputs=model.dense2.output  # Features avant la couche finale
    )

    # Extraction des features
    train_features = feature_extractor(X_train_tf).numpy()
    test_features = feature_extractor(X_test_tf).numpy()

    print(f"Features extraites: {train_features.shape}")
    print(f"Features de test: {test_features.shape}")

    # Analyse des features avec NumPy
    print("Analyse des features (NumPy):")
    print(".3f")
    print(".3f")

    # 7. Sauvegarde et chargement
    print("\n7. SAUVEGARDE/CHARGEMENT:")

    # Sauvegarde du modèle
    model.save('tf_numpy_model')
    print("Modèle sauvegardé")

    # Chargement du modèle
    loaded_model = tf.keras.models.load_model('tf_numpy_model')
    print("Modèle rechargé")

    # Vérification
    loaded_predictions = tf.argmax(loaded_model(X_test_tf), axis=1).numpy()
    consistency = np.array_equal(final_predictions, loaded_predictions)
    print(f"Modèle cohérent: {consistency}")

    # Nettoyage
    import shutil
    shutil.rmtree('tf_numpy_model')

    print("\nPIPELINE TENSORFLOW/NUMPY TERMINÉ")
    print("=" * 40)
    print("• Données préparées avec NumPy")
    print("• Modèle entraîné avec TensorFlow")
    print("• Évaluation réalisée avec NumPy")
    print("• Features extraites pour analyse")
    print("• Modèle sauvegardé/chargé")

tensorflow_ml_pipeline()
```

## 🔄 Conversions avec PyTorch

### **PyTorch et NumPy : Conversions Transparents**

```python
print("=== PYTORCH ET NUMPY : CONVERSIONS ===")

# Simulation de PyTorch (si non installé)
try:
    import torch
    torch_available = True
    print("PyTorch détecté - conversions réelles")
except ImportError:
    torch_available = False
    print("PyTorch non installé - simulation des opérations")
    print("Installation: pip install torch")

def pytorch_numpy_conversions():
    """Conversions optimisées entre PyTorch et NumPy"""

    print("CONVERSIONS PYTORCH ↔ NUMPY")
    print("=" * 50)

    if torch_available:
        # 1. Conversions de base
        print("CONVERSIONS DE BASE:")

        # NumPy vers PyTorch
        np_array = np.random.rand(1000, 1000).astype(np.float32)

        # Méthode 1: torch.from_numpy (mémoire partagée)
        torch_tensor_shared = torch.from_numpy(np_array)
        print(f"torch.from_numpy: {torch_tensor_shared.shape}, {torch_tensor_shared.dtype}")
        print(f"Mémoire partagée: {torch_tensor_shared.data_ptr() == np_array.__array_interface__['data'][0]}")

        # Méthode 2: torch.tensor (copie)
        torch_tensor_copy = torch.tensor(np_array)
        print(f"torch.tensor: {torch_tensor_copy.shape}, {torch_tensor_copy.dtype}")
        print(f"Mémoire partagée: {torch_tensor_copy.data_ptr() == np_array.__array_interface__['data'][0]}")

        # PyTorch vers NumPy
        back_to_numpy = torch_tensor_shared.numpy()
        print(f"Retour NumPy: {back_to_numpy.shape}, {back_to_numpy.dtype}")
        print(f"Conversion réussie: {np.array_equal(np_array, back_to_numpy)}")

        # 2. Conversions avec GPU
        print("\nCONVERSIONS AVEC GPU:")

        if torch.cuda.is_available():
            print("GPU disponible - test des transferts CPU/GPU")

            # Transfert vers GPU
            torch_gpu = torch_tensor_copy.cuda()
            print(f"Tensor GPU: {torch_gpu.device}")

            # Calcul sur GPU
            gpu_result = torch_gpu ** 2 + torch_gpu * 2

            # Transfert vers CPU
            cpu_result = gpu_result.cpu().numpy()

            print(f"Calcul GPU réussi: {cpu_result.shape}")
            print(f"Résultat correct: {np.allclose(cpu_result, np_array**2 + np_array*2)}")

            # Performances
            n_runs = 100

            # CPU
            start = time.time()
            for _ in range(n_runs):
                cpu_tensor = torch.tensor(np_array)
                cpu_result = cpu_tensor ** 2
                _ = cpu_result.numpy()
            time_cpu = time.time() - start

            # GPU
            start = time.time()
            for _ in range(n_runs):
                gpu_tensor = torch.tensor(np_array).cuda()
                gpu_result = gpu_tensor ** 2
                _ = gpu_result.cpu().numpy()
            time_gpu = time.time() - start

            print(".4f")
            print(".4f")
            print(".2f")

        else:
            print("GPU non disponible - calculs CPU uniquement")

        # 3. Conversions avec autograd
        print("\nCONVERSIONS AVEC AUTOGRAD:")

        # Tensor avec autograd
        x_np = np.random.rand(10).astype(np.float32)
        x_torch = torch.tensor(x_np, requires_grad=True)

        # Calcul avec gradient
        y = torch.sum(x_torch ** 3)
        y.backward()

        print(f"Tensor autograd: {x_torch.requires_grad}")
        print(f"Gradient calculé: {x_torch.grad[:3].numpy()}...")

        # Conversion du gradient vers NumPy
        grad_numpy = x_torch.grad.numpy()
        print(f"Gradient NumPy: {grad_numpy.shape}")

        # 4. Types de données
        print("\nTYPES DE DONNÉES:")

        dtypes_pytorch = {
            'float32': torch.float32,
            'float64': torch.float64,
            'int32': torch.int32,
            'int64': torch.int64,
            'bool': torch.bool
        }

        for name, torch_dtype in dtypes_pytorch.items():
            np_typed = np.random.rand(100, 100).astype(name if name != 'bool' else np.bool_)
            torch_typed = torch.tensor(np_typed, dtype=torch_dtype)

            print("10")

    else:
        # Simulation sans PyTorch
        print("Simulation des conversions PyTorch:")
        print("• torch.from_numpy: mémoire partagée")
        print("• torch.tensor: copie des données")
        print("• .cuda(): transfert GPU")
        print("• .numpy(): retour NumPy")
        print("• requires_grad: autograd activé")

pytorch_numpy_conversions()
```

### **Pipelines ML Intégrés avec PyTorch**

```python
print("=== PIPELINES ML AVEC PYTORCH ===")

def pytorch_ml_pipeline():
    """Pipeline de machine learning intégré PyTorch/NumPy"""

    print("PIPELINES ML PYTORCH/NUMPY")
    print("=" * 50)

    if not torch_available:
        print("PyTorch non disponible - simulation du pipeline")
        return

    # 1. Préparation des données (NumPy)
    print("1. PRÉPARATION DES DONNÉES (NUMPY):")

    np.random.seed(42)
    n_samples = 5000
    n_features = 15

    # Génération de données de régression
    X_np = np.random.randn(n_samples, n_features).astype(np.float32)

    # Coefficients réels
    true_weights = np.random.rand(n_features).astype(np.float32) * 2 - 1
    true_bias = np.random.rand() * 5

    # Variable cible avec bruit
    y_np = X_np @ true_weights + true_bias + np.random.randn(n_samples).astype(np.float32) * 0.1

    print(f"Données générées: {X_np.shape}, {y_np.shape}")
    print(".3f")
    print(".3f")

    # Split train/test
    train_size = int(0.8 * n_samples)
    X_train_np, X_test_np = X_np[:train_size], X_np[train_size:]
    y_train_np, y_test_np = y_np[:train_size], y_np[train_size:]

    # 2. Conversion vers PyTorch
    print("\n2. CONVERSION VERS PYTORCH:")

    # Création des tenseurs
    X_train = torch.tensor(X_train_np)
    y_train = torch.tensor(y_train_np).unsqueeze(1)  # Shape (n, 1)
    X_test = torch.tensor(X_test_np)
    y_test = torch.tensor(y_test_np).unsqueeze(1)

    print(f"Tenseurs PyTorch: {X_train.shape}, {y_train.shape}")
    print(f"Types: {X_train.dtype}, {y_train.dtype}")

    # GPU si disponible
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
    X_train = X_train.to(device)
    y_train = y_train.to(device)
    X_test = X_test.to(device)
    y_test = y_test.to(device)

    print(f"Device: {device}")

    # 3. Création du modèle
    print("\n3. CRÉATION DU MODÈLE:")

    class LinearRegressor(torch.nn.Module):
        def __init__(self, n_features):
            super().__init__()
            self.linear = torch.nn.Linear(n_features, 1)

        def forward(self, x):
            return self.linear(x)

    model = LinearRegressor(n_features).to(device)
    print(f"Modèle créé: {n_features} → 1 (régression linéaire)")

    # 4. Entraînement
    print("\n4. ENTRAÎNEMENT:")

    # Fonction de perte et optimiseur
    criterion = torch.nn.MSELoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

    n_epochs = 100
    batch_size = 128

    for epoch in range(n_epochs):
        # Mélange des données
        indices = torch.randperm(len(X_train))
        X_shuffled = X_train[indices]
        y_shuffled = y_train[indices]

        epoch_loss = 0
        n_batches = 0

        # Traitement par batchs
        for i in range(0, len(X_shuffled), batch_size):
            X_batch = X_shuffled[i:i+batch_size]
            y_batch = y_shuffled[i:i+batch_size]

            # Forward pass
            outputs = model(X_batch)
            loss = criterion(outputs, y_batch)

            # Backward pass
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()

            epoch_loss += loss.item()
            n_batches += 1

        avg_loss = epoch_loss / n_batches

        if epoch % 10 == 0:
            print(".6f")

    # 5. Évaluation
    print("\n5. ÉVALUATION:")

    # Mode évaluation
    model.eval()

    with torch.no_grad():
        # Prédictions
        y_pred = model(X_test)

        # Conversion vers NumPy pour analyse
        y_pred_np = y_pred.cpu().numpy().flatten()
        y_test_np_flat = y_test.cpu().numpy().flatten()

        # Métriques (calcul avec NumPy)
        mse = np.mean((y_pred_np - y_test_np_flat) ** 2)
        rmse = np.sqrt(mse)
        mae = np.mean(np.abs(y_pred_np - y_test_np_flat))
        r2 = 1 - np.var(y_test_np_flat - y_pred_np) / np.var(y_test_np_flat)

        print(".6f")
        print(".6f")
        print(".6f")
        print(".3f")

    # 6. Analyse des poids appris
    print("\n6. ANALYSE DES POIDS APPRIS:")

    # Extraction des poids
    learned_weights = model.linear.weight.data.cpu().numpy().flatten()
    learned_bias = model.linear.bias.data.cpu().numpy()[0]

    print("Poids appris vs poids réels:")
    print("Feature | Réel     | Appris    | Différence")
    print("-" * 40)

    for i in range(min(10, len(true_weights))):  # Top 10
        real = true_weights[i]
        learned = learned_weights[i]
        diff = abs(real - learned)
        print("8")

    print(".6f")
    print(".6f")

    # 7. Prédictions sur nouvelles données
    print("\n7. PRÉDICTIONS SUR NOUVELLES DONNÉES:")

    # Génération de nouvelles données (NumPy)
    np.random.seed(999)
    X_new_np = np.random.randn(100, n_features).astype(np.float32)
    y_new_real = X_new_np @ true_weights + true_bias + np.random.randn(100).astype(np.float32) * 0.1

    # Conversion vers PyTorch
    X_new = torch.tensor(X_new_np).to(device)

    # Prédictions
    model.eval()
    with torch.no_grad():
        y_new_pred = model(X_new)

    # Conversion vers NumPy pour analyse
    y_new_pred_np = y_new_pred.cpu().numpy().flatten()

    # Évaluation des nouvelles prédictions
    mse_new = np.mean((y_new_pred_np - y_new_real) ** 2)
    rmse_new = np.sqrt(mse_new)

    print(".6f")
    print(".6f")

    # 8. Export des résultats
    print("\n8. EXPORT DES RÉSULTATS:")

    # Sauvegarde du modèle
    torch.save(model.state_dict(), 'pytorch_numpy_model.pth')
    print("Modèle sauvegardé")

    # Export des résultats (NumPy)
    results = {
        'predictions_test': y_pred_np,
        'true_values_test': y_test_np_flat,
        'weights_learned': learned_weights,
        'weights_true': true_weights,
        'bias_learned': learned_bias,
        'bias_true': true_bias,
        'metrics': {
            'mse': mse,
            'rmse': rmse,
            'mae': mae,
            'r2': r2
        }
    }

    np.savez('pytorch_results.npz', **results)
    print("Résultats exportés au format NumPy")

    # Nettoyage
    import os
    os.remove('pytorch_numpy_model.pth')
    os.remove('pytorch_results.npz')

    print("\nPIPELINE PYTORCH/NUMPY TERMINÉ")
    print("=" * 40)
    print("• Données préparées avec NumPy")
    print("• Modèle entraîné avec PyTorch")
    print("• Évaluation réalisée avec NumPy")
    print("• Poids analysés et comparés")
    print("• Résultats exportés")

pytorch_ml_pipeline()
```

---

## 🎯 GUIDE DE CHOIX : Framework ML

### **Choisissez TensorFlow quand :**
- **Production et déploiement** : TFX, TensorFlow Serving
- **Mobile/ML edge** : TensorFlow Lite
- **Écosystème Google** : TPU, Vertex AI
- **Modèles complexes** : tf.keras, feature columns
- **Industrie** : Adoption massive

### **Choisissez PyTorch quand :**
- **Recherche et prototypage** : Flexibilité maximale
- **Computer vision** : torchvision, détecteurs d'objets
- **NLP avancé** : torchtext, transformers
- **Debugging** : Mode eager naturel
- **Pythonic** : Style plus naturel

### **Choisissez NumPy + Framework quand :**
- **Prétraitement complexe** : Nettoyage, feature engineering
- **Prototypage rapide** : Validation d'idées
- **Analyse post-modèle** : Interprétabilité, diagnostics
- **Intégration legacy** : Code existant NumPy
- **Performance hybride** : Optimisations spécifiques

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : Transferts CPU/GPU Coûteux**

```python
print("=== PIÈGE : TRANSFERTS CPU/GPU ===")

if torch_available:
    # ❌ MAUVAIS : Transferts répétés
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

    data = np.random.rand(1000, 1000).astype(np.float32)

    print("Transferts répétés (COÛTEUX):")
    start = time.time()

    for i in range(100):
        # Transfert à chaque itération
        tensor = torch.tensor(data).to(device)
        result = tensor ** 2
        back_to_cpu = result.cpu().numpy()

    time_bad = time.time() - start
    print(".4f")

    # ✅ BON : Transfert unique
    print("Transfert unique (OPTIMISÉ):")
    start = time.time()

    # Transfert unique
    tensor_gpu = torch.tensor(data).to(device)

    for i in range(100):
        # Calculs sur GPU uniquement
        result = tensor_gpu ** 2

    # Transfert final
    back_to_cpu = result.cpu().numpy()

    time_good = time.time() - start
    print(".4f")
    print(".2f")

print("Règle: Transférer une fois, calculer beaucoup, transférer à la fin")
```

### **Erreur #2 : Types de Données Incompatibles**

```python
print("=== PIÈGE : TYPES INCOMPATIBLES ===")

# ❌ MAUVAIS : Types par défaut
if tf_available:
    # NumPy float64 par défaut
    np_data_64 = np.random.rand(1000, 1000)  # float64

    # TensorFlow convertit (peut causer des warnings)
    tf_tensor = tf.convert_to_tensor(np_data_64)
    print(f"Conversion float64->float32 implicite: {tf_tensor.dtype}")

    # PyTorch aussi
    if torch_available:
        torch_tensor = torch.tensor(np_data_64)
        print(f"Conversion float64->float32 implicite: {torch_tensor.dtype}")

# ✅ BON : Types explicites
print("Types explicites (RECOMMANDÉ):")

# NumPy avec types appropriés
np_data_32 = np.random.rand(1000, 1000).astype(np.float32)
np_data_int32 = np.random.randint(0, 100, (1000, 1000)).astype(np.int32)

if tf_available:
    tf_float = tf.convert_to_tensor(np_data_32, dtype=tf.float32)
    tf_int = tf.convert_to_tensor(np_data_int32, dtype=tf.int32)
    print(f"TensorFlow: {tf_float.dtype}, {tf_int.dtype}")

if torch_available:
    torch_float = torch.tensor(np_data_32, dtype=torch.float32)
    torch_int = torch.tensor(np_data_int32, dtype=torch.int32)
    print(f"PyTorch: {torch_float.dtype}, {torch_int.dtype}")

print("Conseil: Spécifie toujours les dtypes explicitement")
```

### **Erreur #3 : Gestion Mémoire GPU**

```python
print("=== PIÈGE : GESTION MÉMOIRE GPU ===")

if torch_available and torch.cuda.is_available():
    print("Gestion mémoire GPU:")

    # Vérification mémoire disponible
    total_memory = torch.cuda.get_device_properties(0).total_memory / 1024**3
    print(".2f")

    # ❌ MAUVAIS : Accumulation sans nettoyage
    tensors = []
    for i in range(10):
        large_tensor = torch.rand(1000, 1000).cuda()
        tensors.append(large_tensor)

    memory_after_bad = torch.cuda.memory_allocated() / 1024**2
    print(".1f")

    # Nettoyage
    del tensors
    torch.cuda.empty_cache()

    # ✅ BON : Gestion explicite
    tensors_managed = []
    for i in range(10):
        large_tensor = torch.rand(1000, 1000).cuda()
        tensors_managed.append(large_tensor)

        # Libération explicite si nécessaire
        if i % 3 == 0:  # Toutes les 3 itérations
            del tensors_managed[:-1]  # Garde le dernier
            torch.cuda.empty_cache()

    memory_after_good = torch.cuda.memory_allocated() / 1024**2
    print(".1f")
    print(".1f")

    # Nettoyage final
    del tensors_managed
    torch.cuda.empty_cache()

print("Règles GPU:")
print("• Surveille la mémoire avec torch.cuda.memory_allocated()")
print("• Libère avec del et torch.cuda.empty_cache()")
print("• Utilise des batchs plus petits si nécessaire")
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Pipeline ML Complet NumPy/TensorFlow**

```python
print("=== EXERCICE : PIPELINE ML COMPLET ===")

def complete_ml_pipeline():
    """Pipeline ML complet NumPy + Framework ML"""

    print("PIPELINE MACHINE LEARNING COMPLET")
    print("=" * 50)
    print("NumPy (preprocessing) + TensorFlow/PyTorch (modèle)")
    print("=" * 50)

    # 1. Génération de données complexes (NumPy)
    print("1. GÉNÉRATION DE DONNÉES COMPLEXES:")

    np.random.seed(42)
    n_samples = 10000
    n_features = 20

    # Features avec différentes distributions
    features = {}

    # Numériques continus
    features['age'] = np.random.normal(35, 10, n_samples).clip(18, 70)
    features['income'] = np.random.exponential(50000, n_samples)
    features['score'] = np.random.beta(2, 2, n_samples) * 100

    # Catégorielles
    features['department'] = np.random.choice(['IT', 'HR', 'Finance', 'Marketing'], n_samples)
    features['education'] = np.random.choice(['Bac', 'Licence', 'Master', 'Doctorat'], n_samples)

    # Binaires
    features['remote_work'] = np.random.choice([0, 1], n_samples)
    features['has_bonus'] = np.random.choice([0, 1], n_samples)

    # Création de la matrice de features
    X_numerical = np.column_stack([
        features['age'],
        features['income'],
        features['score'],
        features['remote_work'],
        features['has_bonus']
    ])

    # Variable cible (salaire prédit avec complexité)
    true_weights = np.array([800, 0.5, 300, 2000, 5000])
    base_salary = X_numerical @ true_weights

    # Ajout d'effets catégoriels
    dept_effect = {'IT': 5000, 'HR': 2000, 'Finance': 4000, 'Marketing': 3000}
    edu_effect = {'Bac': 0, 'Licence': 2000, 'Master': 4000, 'Doctorat': 6000}

    salary = base_salary.copy()
    for i in range(n_samples):
        dept_bonus = dept_effect[features['department'][i]]
        edu_bonus = edu_effect[features['education'][i]]
        salary[i] += dept_bonus + edu_bonus

    # Ajout de bruit
    salary += np.random.normal(0, 3000, n_samples)
    y_numerical = salary

    print(f"Dataset généré: {n_samples} échantillons")
    print(f"Features numériques: {X_numerical.shape}")
    print(".3f")
    print(".3f")

    # 2. Prétraitement avancé (NumPy)
    print("\n2. PRÉTRAITEMENT AVANCÉ (NUMPY):")

    # Normalisation des features numériques
    feature_means = np.mean(X_numerical, axis=0)
    feature_stds = np.std(X_numerical, axis=0)

    X_normalized = (X_numerical - feature_means) / (feature_stds + 1e-8)

    # Encodage des catégorielles
    from sklearn.preprocessing import LabelEncoder

    dept_encoder = LabelEncoder()
    edu_encoder = LabelEncoder()

    dept_encoded = dept_encoder.fit_transform(features['department'])
    edu_encoded = edu_encoder.fit_transform(features['education'])

    # Création de la matrice finale
    X_encoded = np.column_stack([
        X_normalized,
        dept_encoded.reshape(-1, 1),
        edu_encoded.reshape(-1, 1)
    ])

    # Normalisation de la cible
    y_mean = np.mean(y_numerical)
    y_std = np.std(y_numerical)
    y_normalized = (y_numerical - y_mean) / (y_std + 1e-8)

    print(f"Matrice features finale: {X_encoded.shape}")
    print("Features: age, income, score, remote_work, has_bonus, department, education"
    print(f"Cible normalisée: mean={np.mean(y_normalized):.3f}, std={np.std(y_normalized):.3f}")

    # Split train/test
    train_size = int(0.8 * n_samples)
    indices = np.random.permutation(n_samples)

    X_train = X_encoded[indices[:train_size]]
    y_train = y_normalized[indices[:train_size]]
    X_test = X_encoded[indices[train_size:]]
    y_test = y_normalized[indices[train_size:]]

    print(f"Split: {len(X_train)} train, {len(X_test)} test")

    # 3. Choix du framework et entraînement
    if tf_available:
        print("\n3. ENTRAÎNEMENT AVEC TENSORFLOW:")
        framework = "TensorFlow"
        model, history = train_tensorflow_model(X_train, y_train, X_test, y_test)
    elif torch_available:
        print("\n3. ENTRAÎNEMENT AVEC PYTORCH:")
        framework = "PyTorch"
        model, history = train_pytorch_model(X_train, y_train, X_test, y_test)
    else:
        print("\n3. SIMULATION ENTRAÎNEMENT:")
        framework = "NumPy (simulation)"
        model, history = simulate_training(X_train, y_train, X_test, y_test)

    # 4. Évaluation détaillée (NumPy)
    print("\n4. ÉVALUATION DÉTAILLÉE (NUMPY):")

    # Prédictions
    if tf_available:
        y_pred_normalized = model.predict(X_test).flatten()
    elif torch_available:
        model.eval()
        with torch.no_grad():
            X_test_tensor = torch.tensor(X_test, dtype=torch.float32)
            y_pred_normalized = model(X_test_tensor).numpy().flatten()
    else:
        y_pred_normalized = simulate_predictions(X_test)

    # Dénormalisation
    y_pred = y_pred_normalized * y_std + y_mean
    y_true = y_test * y_std + y_mean

    # Métriques détaillées
    mse = np.mean((y_pred - y_true) ** 2)
    rmse = np.sqrt(mse)
    mae = np.mean(np.abs(y_pred - y_true))
    r2 = 1 - np.var(y_true - y_pred) / np.var(y_true)

    print("Métriques de performance:")
    print(".2f")
    print(".2f")
    print(".2f")
    print(".3f")

    # Analyse des erreurs
    errors = y_pred - y_true
    print("Analyse des erreurs:")
    print(".2f")
    print(".2f")
    print(".2f")

    # 5. Analyse d'importance des features
    print("\n5. ANALYSE D'IMPORTANCE DES FEATURES:")

    if hasattr(model, 'feature_importance'):
        # Si le modèle fournit l'importance
        importance = model.feature_importance
    else:
        # Approximation avec coefficients
        if tf_available and hasattr(model, 'get_weights'):
            weights = model.get_weights()[0].flatten()
            importance = np.abs(weights)
        elif torch_available and hasattr(model, 'linear'):
            weights = model.linear.weight.data.numpy().flatten()
            importance = np.abs(weights)
        else:
            # Simulation
            importance = np.random.rand(X_encoded.shape[1])

    feature_names = ['age', 'income', 'score', 'remote_work', 'has_bonus', 'department', 'education']

    print("Importance des features:")
    for name, imp in zip(feature_names, importance):
        print("15")

    # 6. Visualisation et diagnostics
    print("\n6. VISUALISATION ET DIAGNOSTICS:")

    # Scatter plot prédictions vs réel
    plt.figure(figsize=(12, 4))

    plt.subplot(1, 3, 1)
    plt.scatter(y_true, y_pred, alpha=0.5)
    plt.plot([y_true.min(), y_true.max()], [y_true.min(), y_true.max()], 'r--')
    plt.xlabel('Valeurs réelles')
    plt.ylabel('Prédictions')
    plt.title('Prédictions vs Réel')

    # Distribution des erreurs
    plt.subplot(1, 3, 2)
    plt.hist(errors, bins=50, alpha=0.7)
    plt.xlabel('Erreur')
    plt.ylabel('Fréquence')
    plt.title('Distribution des erreurs')

    # Erreurs vs prédictions
    plt.subplot(1, 3, 3)
    plt.scatter(y_pred, errors, alpha=0.5)
    plt.xlabel('Prédictions')
    plt.ylabel('Erreurs')
    plt.title('Erreurs vs Prédictions')

    plt.tight_layout()
    plt.show()

    # 7. Export et déploiement
    print("\n7. EXPORT ET DÉPLOIEMENT:")

    # Sauvegarde des paramètres de preprocessing
    preprocessing_params = {
        'feature_means': feature_means,
        'feature_stds': feature_stds,
        'target_mean': y_mean,
        'target_std': y_std,
        'dept_encoder': dept_encoder,
        'edu_encoder': edu_encoder,
        'feature_names': feature_names
    }

    np.savez('preprocessing_params.npz', **preprocessing_params)
    print("Paramètres de preprocessing sauvegardés")

    # Export du modèle
    if tf_available:
        model.save('tf_model')
        print("Modèle TensorFlow sauvegardé")
    elif torch_available:
        torch.save(model.state_dict(), 'torch_model.pth')
        print("Modèle PyTorch sauvegardé")
    else:
        print("Modèle simulé (pas de sauvegarde réelle)")

    # Création d'une fonction de prédiction complète
    def predict_new_data(new_data_dict, model, preprocessing_params):
        """Prédiction sur nouvelles données"""

        # Extraction des paramètres
        feature_means = preprocessing_params['feature_means']
        feature_stds = preprocessing_params['feature_stds']
        target_mean = preprocessing_params['target_mean']
        target_std = preprocessing_params['target_std']
        dept_encoder = preprocessing_params['dept_encoder']
        edu_encoder = preprocessing_params['edu_encoder']

        # Conversion en array NumPy
        n_samples = len(new_data_dict['age'])
        X_new = np.column_stack([
            new_data_dict['age'],
            new_data_dict['income'],
            new_data_dict['score'],
            new_data_dict['remote_work'],
            new_data_dict['has_bonus']
        ])

        # Normalisation
        X_new_normalized = (X_new - feature_means) / (feature_stds + 1e-8)

        # Encodage catégoriel
        dept_encoded = dept_encoder.transform(new_data_dict['department'])
        edu_encoded = edu_encoder.transform(new_data_dict['education'])

        X_new_encoded = np.column_stack([
            X_new_normalized,
            dept_encoded.reshape(-1, 1),
            edu_encoded.reshape(-1, 1)
        ])

        # Prédiction
        if tf_available:
            pred_normalized = model.predict(X_new_encoded).flatten()
        elif torch_available:
            model.eval()
            with torch.no_grad():
                X_tensor = torch.tensor(X_new_encoded, dtype=torch.float32)
                pred_normalized = model(X_tensor).numpy().flatten()
        else:
            pred_normalized = np.random.randn(n_samples) * 0.1

        # Dénormalisation
        predictions = pred_normalized * target_std + target_mean

        return predictions

    # Test de la fonction de prédiction
    new_test_data = {
        'age': np.array([30, 45, 25]),
        'income': np.array([40000, 60000, 35000]),
        'score': np.array([75, 85, 65]),
        'remote_work': np.array([1, 0, 1]),
        'has_bonus': np.array([0, 1, 0]),
        'department': np.array(['IT', 'Finance', 'HR']),
        'education': np.array(['Master', 'Doctorat', 'Licence'])
    }

    new_predictions = predict_new_data(new_test_data, model, preprocessing_params)

    print("Prédictions sur nouvelles données:")
    for i, pred in enumerate(new_predictions):
        print(".0f")

    # Nettoyage
    import os
    if os.path.exists('preprocessing_params.npz'):
        os.remove('preprocessing_params.npz')
    if tf_available and os.path.exists('tf_model'):
        import shutil
        shutil.rmtree('tf_model')
    elif torch_available and os.path.exists('torch_model.pth'):
        os.remove('torch_model.pth')

    print("\nPIPELINE COMPLET TERMINÉ AVEC SUCCÈS !")
    print("=" * 50)
    print("✅ Données générées et prétraitées (NumPy)")
    print(f"✅ Modèle entraîné ({framework})")
    print("✅ Évaluation réalisée (NumPy)")
    print("✅ Visualisations créées")
    print("✅ Fonction de prédiction déployée")
    print("✅ Paramètres sauvegardés")

    return model, preprocessing_params

# Fonctions auxiliaires pour l'entraînement
def train_tensorflow_model(X_train, y_train, X_test, y_test):
    """Entraînement avec TensorFlow"""
    if not tf_available:
        return None, None

    model = tf.keras.Sequential([
        tf.keras.layers.Dense(64, activation='relu', input_shape=(X_train.shape[1],)),
        tf.keras.layers.Dense(32, activation='relu'),
        tf.keras.layers.Dense(1)
    ])

    model.compile(optimizer='adam', loss='mse', metrics=['mae'])

    history = model.fit(X_train, y_train, epochs=50, batch_size=128,
                       validation_data=(X_test, y_test), verbose=0)

    return model, history

def train_pytorch_model(X_train, y_train, X_test, y_test):
    """Entraînement avec PyTorch"""
    if not torch_available:
        return None, None

    class Regressor(torch.nn.Module):
        def __init__(self, n_features):
            super().__init__()
            self.linear1 = torch.nn.Linear(n_features, 64)
            self.linear2 = torch.nn.Linear(64, 32)
            self.linear3 = torch.nn.Linear(32, 1)

        def forward(self, x):
            x = torch.relu(self.linear1(x))
            x = torch.relu(self.linear2(x))
            return self.linear3(x)

    model = Regressor(X_train.shape[1])
    criterion = torch.nn.MSELoss()
    optimizer = torch.optim.Adam(model.parameters())

    # Conversion en tenseurs
    X_train_tensor = torch.tensor(X_train, dtype=torch.float32)
    y_train_tensor = torch.tensor(y_train, dtype=torch.float32).unsqueeze(1)
    X_test_tensor = torch.tensor(X_test, dtype=torch.float32)
    y_test_tensor = torch.tensor(y_test, dtype=torch.float32).unsqueeze(1)

    history = {'train_loss': [], 'val_loss': []}

    for epoch in range(50):
        model.train()
        optimizer.zero_grad()
        outputs = model(X_train_tensor)
        loss = criterion(outputs, y_train_tensor)
        loss.backward()
        optimizer.step()

        # Validation
        model.eval()
        with torch.no_grad():
            val_outputs = model(X_test_tensor)
            val_loss = criterion(val_outputs, y_test_tensor)

        history['train_loss'].append(loss.item())
        history['val_loss'].append(val_loss.item())

    return model, history

def simulate_training(X_train, y_train, X_test, y_test):
    """Simulation d'entraînement"""
    print("  Simulation: 50 epochs, batch_size=128")
    print("  Simulation: loss decreasing from 1.0 to 0.01")

    # Simulation d'historique
    history = {
        'train_loss': np.logspace(0, -2, 50),
        'val_loss': np.logspace(-0.5, -1.5, 50)
    }

    # Modèle simulé
    class SimulatedModel:
        def __init__(self, n_features):
            self.n_features = n_features
            self.weights = np.random.randn(n_features)
            self.bias = np.random.randn()

        def predict(self, X):
            return X @ self.weights + self.bias

    model = SimulatedModel(X_train.shape[1])

    return model, history

def simulate_predictions(X):
    """Simulation de prédictions"""
    return np.random.randn(len(X)) * 0.1

# Exécution du pipeline complet
complete_ml_pipeline()
```

---

## 🎉 CONCLUSION

**L'interopérabilité avec TensorFlow et PyTorch permet de créer des workflows ML complets** combinant la puissance de NumPy pour le preprocessing avec les capacités des frameworks de deep learning.

**Règle d'or :**
- **Utilise NumPy** pour le preprocessing et l'analyse de données
- **Utilise TensorFlow** pour la production et le déploiement
- **Utilise PyTorch** pour la recherche et le prototypage
- **Minimise les conversions** entre écosystèmes
- **Optimise les transferts** CPU/GPU pour les performances

---

## 📋 POINTS CLÉS À RETENIR

### **TensorFlow + NumPy :**
✅ **tf.convert_to_tensor()** : Conversion optimisée NumPy→TF
✅ **.numpy()** : Retour rapide TF→NumPy
✅ **GPU automatique** : Transferts transparents
✅ **tf.function** : Compilation pour performance
✅ **Keras integration** : API haut niveau

### **PyTorch + NumPy :**
✅ **torch.from_numpy()** : Mémoire partagée
✅ **torch.tensor()** : Copie des données
✅ **.cuda()/.cpu()** : Transferts GPU explicites
✅ **autograd** : Différentiation automatique
✅ **dynamic graphs** : Flexibilité maximale

### **Pipelines ML :**
✅ **Preprocessing NumPy** : Nettoyage, feature engineering
✅ **Modèle Framework** : Entraînement optimisé
✅ **Évaluation NumPy** : Métriques et analyse
✅ **Déploiement** : Modèles sauvegardés
✅ **Monitoring** : Performance et diagnostics

### **Optimisations :**
✅ **Types appropriés** : float32, int64 pour ML
✅ **GPU transfers** : Minimiser les allers-retours
✅ **Batch processing** : Traitement par lots
✅ **Memory pinning** : Transferts GPU optimisés
✅ **Async execution** : Calculs non-bloquants

### **Bonnes Pratiques :**
✅ **Workflows hybrides** : Chaque outil pour sa spécialité
✅ **Validation croisée** : Tests sur tous les frameworks
✅ **Reproductibilité** : Seeds et configurations fixes
✅ **Performance monitoring** : Benchmarks systématiques
✅ **Documentation** : Conversions et dépendances tracées
