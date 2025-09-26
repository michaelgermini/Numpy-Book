# 🚀 Installation et utilisation du site NumPy Book

## Prérequis

- **Python 3.7+** installé
- Navigateur web moderne (Chrome, Firefox, Edge, Safari)

## Installation rapide

### Méthode 1 : Lancement automatique (Windows)
```bash
# Double-cliquez sur run_server.bat
# ou exécutez dans l'invite de commande :
run_server.bat
```

### Méthode 2 : Installation manuelle

#### 1. Installer les dépendances
```bash
cd www
pip install -r requirements.txt
```

#### 2. Lancer le serveur
```bash
python app.py
```

#### 3. Ouvrir dans le navigateur
```
http://localhost:5000
```

### Méthode 3 : Utilisation du script Python
```bash
cd www
python run_server.py
```

## Vérification de l'installation

Le site est correctement installé si :
- ✅ La page d'accueil se charge sans erreur
- ✅ Le menu latéral s'affiche correctement
- ✅ Les chapitres se chargent depuis les fichiers Markdown
- ✅ Le code est coloré dans les blocs de code

## Dépannage

### Erreur "Module not found"
```bash
# Réinstaller les dépendances
pip install --upgrade -r requirements.txt

# Ou installer manuellement
pip install flask numpy markdown matplotlib
```

### Port déjà utilisé
```python
# Modifier le port dans app.py
app.run(host='0.0.0.0', port=8000, debug=True)
```

### Contenu ne s'affiche pas
- Vérifiez que les fichiers `.md` existent dans le répertoire parent
- Vérifiez les permissions de lecture
- Consultez les logs du serveur Flask

### Erreur 404 sur les chapitres
- Vérifiez que l'URL correspond à la structure définie dans `BOOK_STRUCTURE`
- Assurez-vous que les fichiers Markdown sont accessibles

## Personnalisation

### Modifier le thème
Éditez `templates/base.html` pour changer :
- Les couleurs dans `:root`
- La police de caractères
- Les espacements et tailles

### Ajouter du contenu
1. Créez un fichier `.md` dans le répertoire parent
2. Ajoutez l'entrée dans `BOOK_STRUCTURE` dans `app.py`
3. Redémarrez le serveur

### Modifier la structure
Éditez le dictionnaire `BOOK_STRUCTURE` dans `app.py` pour :
- Ajouter de nouvelles sections
- Réorganiser les chapitres
- Changer les titres

## Fonctionnalités avancées

### Recherche dans le contenu
- Utilisez `Ctrl+F` pour rechercher dans les pages
- La recherche fonctionne sur tout le contenu HTML

### Copie de code
- Cliquez sur "Copier" dans les blocs de code
- Le code est copié dans le presse-papiers

### Navigation
- Menu latéral avec sections pliables
- Boutons Précédent/Suivant entre chapitres
- Fil d'Ariane pour la navigation

### Responsive
- Design adaptatif pour mobile et tablette
- Menu hamburger sur petits écrans

## Structure des fichiers

```
www/
├── app.py              # Application Flask principale
├── config.py           # Configuration
├── run_server.py      # Lanceur Python
├── run_server.bat     # Lanceur Windows
├── demo.py            # Démonstration
├── requirements.txt    # Dépendances
├── example_chapter.md  # Exemple de chapitre
├── README.md          # Documentation
├── INSTALL.md         # Ce fichier
├── templates/         # Templates HTML
│   ├── base.html      # Template principal
│   ├── index.html     # Page d'accueil
│   ├── chapter.html   # Template chapitres
│   ├── about.html     # À propos
│   └── contact.html   # Contact
└── static/            # Ressources
    ├── css/
    │   └── custom.css # Styles personnalisés
    ├── js/            # JavaScript (optionnel)
    └── img/           # Images
```

## Technologies utilisées

- **Backend** : Python Flask
- **Frontend** : Bootstrap 5, HTML5, CSS3
- **Coloration syntaxique** : Prism.js
- **Conversion Markdown** : Python Markdown
- **Icônes** : Bootstrap Icons

## Support

En cas de problème :
1. Vérifiez les logs de la console Python
2. Ouvrez les outils de développement du navigateur (F12)
3. Consultez les messages d'erreur détaillés

## Licence

Ce projet est fourni tel quel pour l'apprentissage de NumPy et Flask.
