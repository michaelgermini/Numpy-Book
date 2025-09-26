# 🤝 Guide de Contribution - NumPy Book

Bienvenue ! Nous sommes ravis que vous souhaitiez contribuer à **NumPy Book**. Ce guide vous explique comment participer au projet de manière efficace.

## 📋 Table des matières

- [Code de conduite](#code-de-conduite)
- [Comment contribuer](#comment-contribuer)
- [Types de contributions](#types-de-contributions)
- [Processus de contribution](#processus-de-contribution)
- [Configuration de l'environnement](#configuration-de-lenvironnement)
- [Guidelines de développement](#guidelines-de-développement)
- [Tests](#tests)
- [Documentation](#documentation)

## 🤗 Code de conduite

Ce projet suit un code de conduite pour assurer un environnement accueillant pour tous. En participant, vous acceptez de :

- Respecter tous les contributeurs
- Utiliser un langage inclusif et bienveillant
- Accepter les critiques constructives
- Se concentrer sur ce qui est meilleur pour la communauté
- Montrer de l'empathie envers les autres contributeurs

## 🚀 Comment contribuer

### 1. **Choisir une tâche**
- Consultez les [issues ouvertes](https://github.com/michaelgermini/numpy-book/issues)
- Vérifiez le tableau de bord des projets
- Proposez vos propres idées d'amélioration

### 2. **Signaler un problème**
- Utilisez les [templates d'issues](https://github.com/michaelgermini/numpy-book/issues/new/choose)
- Fournissez autant de détails que possible
- Incluez des exemples et des captures d'écran si pertinent

### 3. **Proposer une fonctionnalité**
- Ouvrez une discussion dans [GitHub Discussions](https://github.com/michaelgermini/numpy-book/discussions)
- Décrivez le problème que vous souhaitez résoudre
- Expliquez pourquoi cette fonctionnalité serait utile

## 📝 Types de contributions

### **Contenu pédagogique**
- ✏️ **Corrections** : Améliorer les explications, corriger les erreurs
- 📚 **Extensions** : Ajouter de nouveaux chapitres ou sous-chapitres
- 🎯 **Exemples** : Créer de meilleurs exemples de code
- 🔧 **Exercices** : Développer des exercices pratiques

### **Code et développement**
- 🐛 **Corrections de bugs** : Résoudre les problèmes identifiés
- ✨ **Nouvelles fonctionnalités** : Ajouter des capacités à l'application
- 🔧 **Améliorations techniques** : Optimiser les performances
- 🎨 **Interface utilisateur** : Améliorer l'expérience utilisateur

### **Documentation**
- 📖 **README** : Améliorer la documentation principale
- 📋 **Guides** : Créer des guides pour les utilisateurs
- 💻 **Code** : Documenter le code avec des docstrings
- 🌐 **Traduction** : Traduire le contenu dans d'autres langues

### **Tests et qualité**
- 🧪 **Tests unitaires** : Ajouter des tests pour le code
- 🔍 **Tests d'intégration** : Tester les fonctionnalités complètes
- 📊 **Performance** : Améliorer et mesurer les performances
- 🔒 **Sécurité** : Auditer et améliorer la sécurité

## 🔄 Processus de contribution

### **Pour les contributions de code**

1. **Fork le projet**
   ```bash
   git clone https://github.com/michaelgermini/numpy-book.git
   cd numpy-book
   ```

2. **Créer une branche**
   ```bash
   git checkout -b feature/amazing-feature
   # ou
   git checkout -b fix/bug-description
   ```

3. **Faire vos changements**
   - Suivez les [guidelines de développement](#guidelines-de-développement)
   - Testez vos changements
   - Mettez à jour la documentation si nécessaire

4. **Commiter vos changements**
   ```bash
   git add .
   git commit -m "feat: add amazing feature"
   ```

5. **Pousser et créer une Pull Request**
   ```bash
   git push origin feature/amazing-feature
   ```

### **Pour les contributions de contenu**

1. **Identifier le fichier** à modifier (chapitre_*.md ou sous_chapitre_*.md)
2. **Faire vos modifications** en respectant le format Markdown
3. **Tester l'affichage** en lançant l'application localement
4. **Créer une Pull Request** avec une description détaillée

## 🛠️ Configuration de l'environnement

### **Prérequis**
- Python 3.8+
- pip
- Git

### **Installation**
```bash
# Cloner le dépôt
git clone https://github.com/michaelgermini/numpy-book.git
cd numpy-book

# Créer un environnement virtuel
python -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate

# Installer les dépendances
pip install -r www/requirements.txt

# Lancer l'application
cd www
python app.py
```

### **Vérification**
- L'application démarre sur http://localhost:5000
- Tous les chapitres sont accessibles
- Le thème sombre fonctionne
- La recherche fonctionne

## 💻 Guidelines de développement

### **Style de code**
- Respectez [PEP 8](https://pep8.org/) pour Python
- Utilisez des noms de variables explicites
- Commentez le code complexe
- Écrivez des docstrings pour les fonctions

### **Structure du projet**
```
numpy-book/
├── 📁 www/                    # Application Flask
│   ├── app.py                # Application principale
│   ├── config.py             # Configuration
│   └── 📁 templates/         # Templates HTML
├── 📁 docs/                  # Contenu pédagogique
│   ├── chapitre_*.md         # Chapitres
│   └── sous_chapitre_*.md    # Sous-chapitres
├── README.md                 # Documentation
├── CONTRIBUTING.md           # Ce guide
└── requirements.txt          # Dépendances
```

### **Commits**
- Utilisez des messages de commit clairs et descriptifs
- Suivez la convention [Conventional Commits](https://conventionalcommits.org/)
  ```
  feat: add new chapter on advanced indexing
  fix: correct typo in chapter 5
  docs: update installation guide
  ```

### **Branches**
- `main` : Code de production stable
- `develop` : Développement en cours
- `feature/*` : Nouvelles fonctionnalités
- `fix/*` : Corrections de bugs
- `docs/*` : Améliorations de documentation

## 🧪 Tests

### **Tests manuels**
- Vérifiez que l'application démarre correctement
- Testez la navigation entre chapitres
- Vérifiez l'affichage sur mobile et desktop
- Testez la fonctionnalité de recherche

### **Tests automatisés** (à implémenter)
```bash
# Lancer les tests
python -m pytest

# Avec couverture
python -m pytest --cov=www

# Tests spécifiques
python -m pytest tests/test_app.py
```

## 📚 Documentation

### **Contenu pédagogique**
- Utilisez un langage clair et accessible
- Incluez des exemples de code exécutables
- Ajoutez des visualisations quand c'est utile
- Structurez le contenu avec des titres et sous-titres

### **Format Markdown**
```markdown
# Titre du chapitre

## Sous-titre

Contenu explicatif...

```python
# Exemple de code
import numpy as np
arr = np.array([1, 2, 3])
```

### Exercices pratiques
- [ ] Question 1
- [ ] Question 2
```

### **Images et médias**
- Stockez les images dans le dossier approprié
- Utilisez des formats optimisés (WebP, AVIF)
- Ajoutez des descriptions alt aux images

## 🎯 Points importants

### **Qualité avant quantité**
- Privilégiez la qualité du contenu à la quantité
- Vérifiez l'exactitude technique des informations
- Testez tous les exemples de code

### **Accessibilité**
- Utilisez un langage inclusif
- Vérifiez le contraste des couleurs
- Assurez-vous que le contenu est navigable au clavier

### **Maintenance**
- Mettez à jour les dépendances régulièrement
- Gardez la documentation à jour
- Surveillez les issues et discussions

## 📞 Support

Besoin d'aide ? N'hésitez pas à :
- Ouvrir une [issue](https://github.com/michaelgermini/numpy-book/issues)
- Participer aux [discussions](https://github.com/michaelgermini/numpy-book/discussions)
- Contacter l'équipe via email

## 🙏 Remerciements

Merci d'avance pour votre contribution à NumPy Book ! Votre travail aide des milliers d'apprentis développeurs à maîtriser NumPy.

**⭐ N'oubliez pas de star le projet si vous l'aimez !**
