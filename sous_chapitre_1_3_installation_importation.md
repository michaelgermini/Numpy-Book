# 1.3 Installation et importation

## 🚀 **Installation de NumPy : Votre premier pas vers la puissance !**

### 🎯 **Objectif de ce chapitre**
Apprendre à **installer NumPy** correctement et à l'**importer** dans vos programmes Python. C'est comme installer un **super moteur** dans votre voiture de course !

---

## 📦 **MÉTHODE #1 : Installation via pip (RECOMMANDÉE)**

### 🔧 **Qu'est-ce que pip ?**
**pip** est le **gestionnaire de paquets officiel** de Python. C'est comme un **App Store** pour les bibliothèques Python.

### 💻 **Installation de base (la plus simple)**
```bash
# ✨ UNE SEULE COMMANDE magique !
pip install numpy
```

**Que fait cette commande ?**
- 📥 Télécharge NumPy depuis PyPI (Python Package Index)
- 🔧 Installe automatiquement toutes les dépendances
- ✅ Vérifie la compatibilité avec votre version de Python
- 🎯 Installe la dernière version stable

### 🎨 **Installation avec options avancées**

#### **Version spécifique (pour la reproductibilité)**
```bash
# Version exacte pour vos projets
pip install numpy==1.24.3

# Version minimale
pip install "numpy>=1.21.0"
```

#### **Installation sans cache (si problèmes)**
```bash
# Forcer le téléchargement frais
pip install --no-cache-dir numpy
```

#### **Installation en mode utilisateur (sans admin)**
```bash
# Si vous n'avez pas les droits admin
pip install --user numpy
```

---

## 🐍 **MÉTHODE #2 : Installation via Anaconda/Miniconda**

### 🐍 **Qu'est-ce qu'Anaconda ?**
**Anaconda** est une **distribution Python complète** optimisée pour la data science, incluant NumPy et 250+ autres packages.

### 📥 **Installation avec conda**
```bash
# Installation simple
conda install numpy

# Installation dans un environnement spécifique
conda install -c anaconda numpy
```

### ⚡ **Avantages d'Anaconda**
- 🚀 **Plus rapide** : Packages pré-compilés optimisés
- 🔄 **Gestion d'environnements** : Isolations des projets
- 📚 **Écosystème complet** : NumPy + Pandas + Matplotlib + Jupyter
- 🎯 **Versions cohérentes** : Pas de conflits de dépendances

---

## 🪟 **MÉTHODE #3 : Installation sur Windows**

### 💿 **Via l'installateur officiel Python**
1. **Téléchargez Python** depuis [python.org](https://python.org)
2. **Cochez "Add Python to PATH"** lors de l'installation
3. **Ouvrez l'invite de commandes** : Win + R → `cmd`
4. **Installez NumPy** :
```cmd
pip install numpy
```

### 🏪 **Via Microsoft Store**
```powershell
# Depuis PowerShell ou Terminal Windows
winget install Python.Python.3.11
pip install numpy
```

---

## 🍎 **MÉTHODE #4 : Installation sur macOS**

### 📱 **Via Homebrew (recommandé)**
```bash
# Installer Homebrew d'abord
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Installer Python et NumPy
brew install python
pip install numpy
```

### 🐍 **Via l'installateur officiel**
1. **Téléchargez** depuis [python.org](https://python.org)
2. **Installez** le package .pkg
3. **Utilisez pip** :
```bash
pip install numpy
```

---

## 🐧 **MÉTHODE #5 : Installation sur Linux**

### 📦 **Ubuntu/Debian**
```bash
# Via apt (version système - peut être ancienne)
sudo apt update
sudo apt install python3-numpy

# Via pip (version récente recommandée)
pip install numpy
```

### 📦 **Fedora/CentOS/RHEL**
```bash
# Via dnf/yum
sudo dnf install python3-numpy  # Fedora
sudo yum install python3-numpy  # CentOS/RHEL

# Via pip (recommandé)
pip install numpy
```

### 📦 **Arch Linux**
```bash
# Via pacman
sudo pacman -S python-numpy

# Via pip
pip install numpy
```

---

## 🔍 **VÉRIFICATION DE L'INSTALLATION**

### 🧪 **Test basique**
```python
# test_installation.py
import numpy as np

print("🎉 NumPy installé avec succès !")
print(f"Version : {np.__version__}")
print(f"Chemin : {np.__file__}")

# Test simple
arr = np.array([1, 2, 3, 4, 5])
print(f"Test array : {arr}")
print(f"Somme : {np.sum(arr)}")
```

**Résultat attendu :**
```
🎉 NumPy installé avec succès !
Version : 1.24.3
Chemin : /usr/local/lib/python3.11/site-packages/numpy/__init__.py
Test array : [1 2 3 4 5]
Somme : 15
```

### 🔬 **Test avancé**
```python
import numpy as np

# Test des fonctionnalités principales
print("=== TESTS AVANCÉS ===")

# Création de tableaux
arr1 = np.array([1, 2, 3])
arr2 = np.zeros((3, 3))
arr3 = np.random.rand(5)

print(f"Array simple : {arr1}")
print(f"Matrice de zéros :\\n{arr2}")
print(f"Array aléatoire : {arr3}")

# Opérations mathématiques
result = np.dot(arr1, arr1)  # Produit scalaire
print(f"Produit scalaire : {result}")

# Test des types de données
complex_arr = np.array([1+2j, 3+4j])
print(f"Array complexe : {complex_arr}")

print("\\n✅ Tous les tests réussis ! NumPy est prêt !")
```

---

## 📥 **IMPORTATION DANS VOS PROGRAMMES**

### 🎯 **Importation standard**
```python
# Méthode recommandée (convention communautaire)
import numpy as np

# Utilisation
arr = np.array([1, 2, 3, 4, 5])
print(arr)
```

### 🔄 **Importation alternative**
```python
# Importation complète (non recommandée - pollue l'espace de noms)
from numpy import *

# Importation sélective (pour économiser de la mémoire)
from numpy import array, zeros, ones, random

# Utilisation
arr = array([1, 2, 3])
zeros_arr = zeros(5)
```

### 📊 **Comparaison des méthodes d'importation**

| Méthode | Avantages | Inconvénients | Usage |
|---------|-----------|---------------|-------|
| `import numpy as np` | Convention claire, complet | Préfixe `np.` nécessaire | **Recommandé** |
| `from numpy import *` | Syntaxe courte | Risque de conflits | Déconseillé |
| `from numpy import array` | Mémoire optimisée | Fonctions limitées | Cas spécifiques |

---

## 🛠️ **DÉPANNAGE DES PROBLÈMES COURANTS**

### ❌ **Erreur : "ModuleNotFoundError: No module named 'numpy'"**

#### **Cause :** NumPy n'est pas installé
#### **Solution :**
```bash
# Réinstaller NumPy
pip uninstall numpy
pip install numpy

# Ou installer dans l'environnement virtuel actif
python -m pip install numpy
```

### ❌ **Erreur : "ImportError: DLL load failed" (Windows)**

#### **Cause :** Problème avec les dépendances système
#### **Solutions :**
```bash
# 1. Installer les dépendances manquantes
pip install numpy --only-binary=all --no-cache

# 2. Utiliser Anaconda
conda install numpy

# 3. Mettre à jour pip et setuptools
pip install --upgrade pip setuptools wheel
```

### ❌ **Erreur : "numpy is not compatible with this Python version"**

#### **Cause :** Version de Python incompatible
#### **Solutions :**
```bash
# Vérifier votre version Python
python --version

# Installer une version compatible de NumPy
pip install "numpy>=1.21.0,<1.25.0"  # Pour Python 3.8-3.11
```

### ❌ **Erreur : "Permission denied"**

#### **Cause :** Droits d'administration insuffisants
#### **Solutions :**
```bash
# Installation en mode utilisateur
pip install --user numpy

# Ou utiliser sudo (Linux/Mac)
sudo pip install numpy

# Ou utiliser un environnement virtuel
python -m venv myenv
myenv\\Scripts\\activate  # Windows
source myenv/bin/activate  # Linux/Mac
pip install numpy
```

---

## 🌐 **INSTALLATION DANS DIFFÉRENTS ENVIRONNEMENTS**

### 🐳 **Docker**
```dockerfile
# Dockerfile
FROM python:3.11-slim

# Installer NumPy
RUN pip install numpy

# Votre application
COPY . /app
WORKDIR /app
CMD ["python", "main.py"]
```

### ☁️ **Google Colab**
```python
# Dans une cellule Colab
!pip install numpy

# Importation
import numpy as np

# Prêt à utiliser !
```

### 📚 **Jupyter Notebook**
```python
# Dans une cellule notebook
!pip install numpy

# Puis dans une autre cellule
import numpy as np
print("NumPy version:", np.__version__)
```

---

## 📊 **VÉRIFICATION DE LA PERFORMANCE**

### ⚡ **Benchmark simple**
```python
import numpy as np
import time

# Test de performance
size = 1000000
python_list = list(range(size))
numpy_array = np.arange(size)

# Test avec liste Python
start = time.time()
sum_python = sum(python_list)
time_python = time.time() - start

# Test avec NumPy
start = time.time()
sum_numpy = np.sum(numpy_array)
time_numpy = time.time() - start

print("=== COMPARAISON DE PERFORMANCE ===")
print(f"Liste Python : {time_python:.4f} secondes")
print(f"NumPy array  : {time_numpy:.4f} secondes")
print(f"Accélération : {time_python/time_numpy:.1f}x plus rapide")
print(f"Résultats identiques : {sum_python == sum_numpy}")
```

**Résultat typique :**
```
=== COMPARAISON DE PERFORMANCE ===
Liste Python : 0.0234 secondes
NumPy array  : 0.0012 secondes
Accélération : 19.5x plus rapide
Résultats identiques : True
```

---

## 🎯 **RÉSUMÉ DES ÉTAPES D'INSTALLATION**

### ✅ **Checklist complet :**
1. **Vérifier Python** : `python --version` (3.8+ recommandé)
2. **Installer pip** : Inclus avec Python 3.4+
3. **Choisir la méthode** :
   - `pip install numpy` (recommandé)
   - `conda install numpy` (Anaconda)
4. **Vérifier l'installation** : `import numpy as np`
5. **Tester les fonctionnalités** : Créer un array et faire des opérations

### 🚀 **Commandes essentielles :**
```bash
# Installation
pip install numpy

# Vérification
python -c "import numpy as np; print('Version:', np.__version__)"

# Test rapide
python -c "import numpy as np; print(np.array([1,2,3]) * 2)"
```

---

## 🎉 **FÉLICITATIONS !**

**Vous venez d'installer NumPy avec succès !** 🎊

### 🏆 **Ce que vous avez accompli :**
- ✅ **Installation** de NumPy sur votre système
- ✅ **Importation** dans vos programmes Python
- ✅ **Vérification** que tout fonctionne
- ✅ **Test** des fonctionnalités de base

### 🚀 **Prochaines étapes :**
1. **Chapitre 1.1** : Qu'est-ce que NumPy ?
2. **Chapitre 2.1** : Création de tableaux
3. **Chapitre 2.2** : Différences avec les listes Python

### 💡 **Astuce pro :**
Créez un environnement virtuel pour chaque projet :
```bash
python -m venv mon_projet_numpy
source mon_projet_numpy/bin/activate  # Linux/Mac
# ou mon_projet_numpy\Scripts\activate  # Windows
pip install numpy
```

**NumPy est maintenant installé et prêt à booster vos programmes Python !** 🦸‍♂️✨

---

**Navigation :** ← [1.2 Pourquoi NumPy ?](sous_chapitre_1_2_pourquoi_numpy.md) | [2.1 Création de tableaux](sous_chapitre_2_1_creation_tableaux.md) →

**Installation réussie !** 🚀📦✨