# Chapitre 9 : NumPy et fichiers

## 9.1 Sauvegarde de données

### Sauvegarde binaire avec np.save()
```python
import numpy as np
import os

# Création de données de test
data = np.random.rand(100, 50)
large_array = np.arange(1000)

print("Données shape :", data.shape)
print("Large array shape :", large_array.shape)

# Sauvegarde binaire (.npy)
np.save('data.npy', data)
np.save('large_array.npy', large_array)

print("Fichiers créés :")
print("data.npy existe :", os.path.exists('data.npy'))
print("large_array.npy existe :", os.path.exists('large_array.npy'))

# Informations sur les fichiers
print("Taille data.npy :", os.path.getsize('data.npy'), "bytes")
print("Taille large_array.npy :", os.path.getsize('large_array.npy'), "bytes")
```

### Sauvegarde multiple avec np.savez()
```python
# Plusieurs tableaux dans un fichier .npz
array1 = np.array([1, 2, 3, 4, 5])
array2 = np.random.rand(10, 10)
array3 = np.linspace(0, 1, 50)

# Sauvegarde dans un fichier .npz
np.savez('multiple_arrays.npz',
         arr1=array1,
         arr2=array2,
         matrice=array3)

print("Fichier multiple_arrays.npz créé")
print("Taille :", os.path.getsize('multiple_arrays.npz'), "bytes")
```

### Sauvegarde compressée avec np.savez_compressed()
```python
# Données répétitives (bonnes pour compression)
repeated_data = np.zeros((1000, 1000))
repeated_data[100:900, 100:900] = 1

print("Données répétitives shape :", repeated_data.shape)

# Sauvegarde normale
np.savez('normal.npz', data=repeated_data)

# Sauvegarde compressée
np.savez_compressed('compressed.npz', data=repeated_data)

print("Taille normale :", os.path.getsize('normal.npz'), "bytes")
print("Taille compressée :", os.path.getsize('compressed.npz'), "bytes")
print("Ratio de compression :", os.path.getsize('normal.npz') / os.path.getsize('compressed.npz'))
```

### Sauvegarde texte avec np.savetxt()
```python
# Données à sauvegarder
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
vector = np.array([10, 20, 30, 40])

print("Matrice à sauvegarder :")
print(matrix)

# Sauvegarde en format texte
np.savetxt('matrix.txt', matrix, fmt='%d', delimiter=',')
np.savetxt('vector.txt', vector, fmt='%.2f', delimiter=' ')

print("Fichiers texte créés")

# Avec en-tête
np.savetxt('matrix_with_header.txt', matrix,
           fmt='%d',
           delimiter=',',
           header='Matrice 3x3',
           comments='# ')

print("Fichier avec en-tête créé")
```

## 9.2 Chargement de données

### Chargement binaire avec np.load()
```python
# Chargement d'un fichier .npy
loaded_data = np.load('data.npy')
print("Données chargées shape :", loaded_data.shape)
print("Données identiques :", np.array_equal(data, loaded_data))

# Chargement d'un fichier .npz
loaded_multiple = np.load('multiple_arrays.npz')
print("Clés disponibles :", list(loaded_multiple.keys()))

# Accès aux tableaux
arr1_loaded = loaded_multiple['arr1']
arr2_loaded = loaded_multiple['arr2']
matrice_loaded = loaded_multiple['matrice']

print("arr1 chargé :", arr1_loaded)
print("arr2 shape :", arr2_loaded.shape)
print("matrice shape :", matrice_loaded.shape)
```

### Chargement de texte avec np.loadtxt()
```python
# Chargement simple
loaded_matrix = np.loadtxt('matrix.txt', delimiter=',', dtype=int)
print("Matrice chargée :")
print(loaded_matrix)
print("Types identiques :", loaded_matrix.dtype == matrix.dtype)
print("Valeurs identiques :", np.array_equal(matrix, loaded_matrix))

# Chargement avec dtype spécifique
loaded_vector = np.loadtxt('vector.txt', dtype=float)
print("Vecteur chargé :", loaded_vector)

# Chargement avec skiprows pour ignorer l'en-tête
loaded_with_header = np.loadtxt('matrix_with_header.txt',
                               delimiter=',',
                               dtype=int,
                               skiprows=1)
print("Matrice avec en-tête chargée :")
print(loaded_with_header)
```

### np.genfromtxt() : chargement avancé
```python
# Création d'un fichier CSV avec données manquantes
csv_content = """# Données expérimentales
x,y,z
1.0,2.0,3.0
2.0,,5.0
3.0,4.0,6.0
,5.0,7.0
5.0,6.0,
"""

with open('data_with_missing.csv', 'w') as f:
    f.write(csv_content)

print("Fichier CSV avec données manquantes créé")

# Chargement avec gestion des valeurs manquantes
data_missing = np.genfromtxt('data_with_missing.csv',
                            delimiter=',',
                            skip_header=1,
                            filling_values=-999)

print("Données avec valeurs manquantes :")
print(data_missing)

# Avec noms de colonnes
data_named = np.genfromtxt('data_with_missing.csv',
                          delimiter=',',
                          skip_header=1,
                          filling_values=-999,
                          dtype=[('x', float), ('y', float), ('z', float)])

print("Données structurées :")
print(data_named)
```

## 9.3 Lecture CSV

### Lecture CSV simple
```python
# Création d'un fichier CSV d'exemple
csv_data = """nom,age,ville,salaire
Alice,25,Paris,45000
Bob,30,Lyon,52000
Charlie,35,Marseille,48000
Diana,28,Toulouse,55000
Eve,32,Nice,47000
"""

with open('employes.csv', 'w') as f:
    f.write(csv_data)

print("Fichier CSV employé créé")

# Lecture avec np.genfromtxt
employes = np.genfromtxt('employes.csv',
                        delimiter=',',
                        skip_header=1,
                        dtype=[('nom', 'U10'), ('age', int), ('ville', 'U15'), ('salaire', float)])

print("Données employés :")
print(employes)
print("Noms :", employes['nom'])
print("Moyenne âge :", np.mean(employes['age']))
print("Salaire max :", np.max(employes['salaire']))
```

### Lecture CSV avec pandas (alternative)
```python
import pandas as pd

# Lecture avec pandas (plus flexible)
df = pd.read_csv('employes.csv')
print("DataFrame pandas :")
print(df)

# Conversion en NumPy
numpy_data = df.values
print("Conversion NumPy shape :", numpy_data.shape)
print("Types des colonnes :", numpy_data.dtype)
```

### Gestion des gros fichiers
```python
# Simulation d'un gros fichier
large_data = np.random.rand(10000, 100)

# Sauvegarde
np.save('large_dataset.npy', large_data)
print("Gros fichier sauvegardé :", os.path.getsize('large_dataset.npy'), "bytes")

# Chargement progressif (mémoire efficace)
def load_large_file(filename, chunk_size=1000):
    """Charge un fichier par chunks"""
    with open(filename, 'rb') as f:
        # Lecture de l'en-tête pour connaître la forme
        version = np.lib.format.read_magic(f)
        shape, fortran_order, dtype = np.lib.format.read_array_header_1_0(f)

        print(f"Fichier shape: {shape}, dtype: {dtype}")

        # Calcul du nombre de chunks
        total_elements = np.prod(shape)
        elements_per_chunk = chunk_size * shape[1] if len(shape) > 1 else chunk_size

        chunks = []
        remaining = total_elements

        while remaining > 0:
            to_read = min(elements_per_chunk, remaining)
            chunk = np.frombuffer(f.read(to_read * dtype.itemsize), dtype=dtype)
            chunk = chunk.reshape(-1, shape[1]) if len(shape) > 1 else chunk
            chunks.append(chunk)
            remaining -= to_read

        return chunks

# Chargement par chunks
chunks = load_large_file('large_dataset.npy', chunk_size=2000)
print(f"Nombre de chunks: {len(chunks)}")
print(f"Shape du premier chunk: {chunks[0].shape}")
```

### Applications pratiques : gestion de datasets
```python
# Simulation de données scientifiques
def create_scientific_dataset():
    """Crée un dataset scientifique fictif"""
    time = np.linspace(0, 100, 1000)
    temperature = 20 + 10 * np.sin(2 * np.pi * time / 24) + np.random.normal(0, 2, 1000)
    pressure = 1013 + 50 * np.cos(2 * np.pi * time / 24) + np.random.normal(0, 10, 1000)
    humidity = 60 + 20 * np.sin(2 * np.pi * time / 12) + np.random.normal(0, 5, 1000)

    return np.column_stack([time, temperature, pressure, humidity])

# Création et sauvegarde
scientific_data = create_scientific_dataset()
np.save('scientific_data.npy', scientific_data)

print("Dataset scientifique créé et sauvegardé")
print("Shape :", scientific_data.shape)

# Sauvegarde avec métadonnées
metadata = {
    'columns': ['time', 'temperature', 'pressure', 'humidity'],
    'units': ['hours', 'celsius', 'hPa', 'percent'],
    'description': 'Données météorologiques simulées'
}

np.savez('scientific_dataset.npz',
         data=scientific_data,
         metadata=str(metadata))

print("Dataset avec métadonnées sauvegardé")
```

## Exercices pratiques

### Exercice 9.1 : Sauvegarde et chargement
- Créez différents types de tableaux NumPy
- Sauvegardez-les avec save() et savez()
- Comparez les tailles de fichiers avec et sans compression
- Chargez les données et vérifiez l'intégrité

### Exercice 9.2 : Format texte
- Sauvegardez des matrices avec différents formats
- Utilisez des délimiteurs personnalisés
- Ajoutez des en-têtes et commentaires
- Chargez des fichiers texte existants

### Exercice 9.3 : Gestion CSV
- Créez un fichier CSV avec des données structurées
- Utilisez genfromtxt() avec différents paramètres
- Gérez les valeurs manquantes
- Comparez avec pandas pour la lecture CSV

### Exercice 9.4 : Gros fichiers
- Créez un grand dataset
- Implémentez un chargement par chunks
- Mesurez les performances de chargement
- Optimisez l'utilisation mémoire

### Exercice 9.5 : Pipeline de données
- Créez un pipeline de traitement de données
- Sauvegardez des états intermédiaires
- Implémentez un système de cache
- Gérez les versions de datasets

## Points clés à retenir

✅ np.save()/.npy pour sauvegarde binaire simple
✅ np.savez()/.npz pour plusieurs tableaux
✅ np.savez_compressed() pour compression automatique
✅ np.savetxt() pour format texte lisible
✅ np.load() pour chargement binaire
✅ np.loadtxt() et np.genfromtxt() pour texte
✅ np.genfromtxt() gère les valeurs manquantes
✅ La compression réduit la taille pour données répétitives
✅ Le chargement par chunks économise la mémoire

---

## 📋 RÉSUMÉ DÉTAILLÉ : Chapitre 9 - NumPy et Fichiers

### 🎯 **Vue d'ensemble du chapitre**

Le **Chapitre 9** constitue le **pont entre les données temporaires et persistantes** dans votre apprentissage de NumPy. Vous apprenez maintenant à **sauvegarder et charger** vos tableaux, transformant vos analyses en **workflows reproductibles**. Ce chapitre fait de vous un **gestionnaire de données efficace** capable de travailler avec des datasets volumineux.

### 📚 **Contenu principal abordé**

#### **9.1 Sauvegarde de données**
- **Format binaire natif** : `np.save()` pour sauvegarde rapide
- **Archives multiples** : `np.savez()` pour plusieurs tableaux
- **Compression automatique** : `np.savez_compressed()` pour économiser l'espace
- **Format texte lisible** : `np.savetxt()` pour compatibilité

#### **9.2 Chargement de données**
- **Chargement binaire** : `np.load()` ultra-rapide
- **Lecture de texte** : `np.loadtxt()` pour fichiers simples
- **Lecture avancée** : `np.genfromtxt()` pour données complexes
- **Gestion des erreurs** : Traitement robuste des fichiers corrompus

#### **9.3 Lecture CSV avancée**
- **Parsing intelligent** : Gestion automatique des types
- **Valeurs manquantes** : Support des données incomplètes
- **En-têtes personnalisés** : Noms de colonnes et métadonnées
- **Filtres et sélections** : Chargement sélectif des données

### 🔧 **Concepts techniques maîtrisés**

#### **Sauvegarde et chargement binaire**
```python
# Données de test
data = np.random.rand(1000, 100)

# Sauvegarde binaire (rapide, compact)
np.save('data.npy', data)

# Sauvegarde compressée (plus lente, très compact)
np.savez_compressed('data_compressed.npz', data=data, metadata='test')

# Chargement
loaded_data = np.load('data.npy')
compressed_data = np.load('data_compressed.npz')['data']

print(f"Données identiques: {np.array_equal(data, loaded_data)}")
print(f"Taille originale: {data.nbytes} bytes")
```

#### **Format texte et CSV**
```python
# Tableau à sauvegarder
matrix = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

# Sauvegarde en texte
np.savetxt('matrix.txt', matrix, delimiter=',', header='Col1,Col2,Col3')

# Lecture avec gestion avancée
data = np.genfromtxt('matrix.txt', delimiter=',', skip_header=1,
                    missing_values='nan', filling_values=np.nan)

print("Données chargées:")
print(data)
```

#### **Chargement par chunks pour gros fichiers**
```python
def load_large_file(filename, chunk_size=1000):
    """Chargement par blocs pour économiser la mémoire"""

    # Première passe: déterminer la taille
    with open(filename, 'r') as f:
        first_line = f.readline()
        n_cols = len(first_line.split(','))

    # Chargement par chunks
    chunks = []
    for chunk in np.genfromtxt(filename, delimiter=',', skip_header=1,
                              max_rows=chunk_size):
        if chunk.size > 0:  # Gérer les chunks vides
            chunks.append(chunk)

    # Assemblage final
    if chunks:
        return np.vstack(chunks)
    else:
        return np.array([])
```

### 💡 **Points clés à retenir**

#### **Stratégies de sauvegarde**
1. **Binaire (.npy)** : Rapide, compact, préserve les types
2. **Archive (.npz)** : Plusieurs tableaux dans un fichier
3. **Compressé (.npz)** : Économique pour données répétitives
4. **Texte (.txt/.csv)** : Lisible, compatible avec autres outils

#### **Applications stratégiques**
- **Cache de calculs** : Sauvegarde d'états intermédiaires coûteux
- **Partage de données** : Format texte pour collaboration
- **Archivage** : Compression pour stockage à long terme
- **Reproductibilité** : Chargement exact des datasets

### 🎯 **Objectifs pédagogiques atteints**

#### **Maîtrise des E/S**
- ✅ **Sauvegarde intelligente** : Choix du format selon les besoins
- ✅ **Chargement robuste** : Gestion des erreurs et formats variés
- ✅ **Optimisation mémoire** : Chargement par chunks pour gros fichiers
- ✅ **Formats spécialisés** : Images, audio, données scientifiques

#### **Compréhension opérationnelle**
- ✅ **Performance des formats** : Comparaison temps et espace
- ✅ **Robustesse** : Gestion des fichiers corrompus ou incomplets
- ✅ **Interopérabilité** : Échange avec autres outils et langages

### 🚀 **Transition vers les chapitres suivants**

Ce chapitre constitue la **base persistante** pour explorer :

#### **Chapitre 10 : NumPy et visualisation**
- **Graphiques 2D** : Courbes, scatter plots avec données chargées
- **Histogrammes** : Analyse de distribution des datasets
- **Corrélations** : Matrices de visualisation pour variables multiples
- **Animation** : Évolution temporelle des données séquentielles

#### **Chapitre 11 : NumPy et data science**
- **Préprocessing** : Nettoyage et préparation des données chargées
- **Feature engineering** : Création de variables à partir des données brutes
- **Analyse exploratoire** : Statistiques descriptives complètes
- **Validation** : Tests sur des datasets réels

### 📊 **Évaluation des compétences**

#### **Niveau intermédiaire E/S** ✅
- Maîtrise des formats de sauvegarde NumPy
- Utilisation correcte des fonctions de chargement
- Compréhension des compromis performance/espace

#### **Niveau data engineer opérationnel** 🔄
- Gestion efficace de gros volumes de données
- Optimisation des pipelines de traitement
- Architecture de systèmes de cache intelligents

### 🔍 **Erreurs communes à éviter**

#### **Pièges classiques**
- ❌ **Format inadapté** : Binaire pour données devant être lisibles
- ❌ **Mémoire saturée** : Chargement complet de fichiers volumineux
- ❌ **Types perdus** : Conversion automatique indésirable
- ❌ **Chemins relatifs** : Problèmes de portabilité

#### **Bonnes pratiques à adopter**
- ✅ **Analyser les besoins** avant de choisir le format
- ✅ **Utiliser la compression** pour les gros fichiers texte
- ✅ **Implémenter le chargement par chunks** pour datasets volumineux
- ✅ **Préserver les types** avec les formats binaires

### 🎓 **Conseils pour la suite de l'apprentissage**

#### **Stratégie d'organisation**
1. **Structure de projet** : Organisation logique des fichiers de données
2. **Versionning** : Gestion des versions de datasets
3. **Documentation** : Métadonnées et descriptions des fichiers
4. **Sécurité** : Sauvegarde et récupération de données

#### **Outils avancés**
- **HDF5/Parquet** : Formats pour big data
- **Dask** : Traitement parallèle de gros fichiers
- **Pandas** : Manipulation de données tabulaires
- **SQL** : Intégration avec bases de données

### ✨ **Conclusion du chapitre**

Le **Chapitre 9** vous a transformé en un **gestionnaire de données professionnel** capable de :

- **Sauvegarder intelligemment** vos analyses et résultats
- **Charger efficacement** des données de toutes tailles
- **Gérer la mémoire** avec des techniques de chargement optimisé
- **Créer des workflows** reproductibles et maintenables

**Vous êtes maintenant un data engineer** capable de construire des pipelines de traitement de données robustes et efficaces avec NumPy ! 🚀

---

**Navigation :** ← [Chapitre 8 : Algèbre linéaire](chapitre_08_algebre_lineaire.md) | [Chapitre 10 : NumPy et visualisation](chapitre_10_numpy_visualisation.md) →
