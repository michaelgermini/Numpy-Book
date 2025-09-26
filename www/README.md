# 🌐 Site Web du Livre NumPy

Un site web interactif pour explorer le livre **"Apprendre NumPy - Du débutant à l'expert"** avec un magnifique thème sombre et un menu latéral intelligent.

## ✨ Fonctionnalités

### 🎨 Interface utilisateur
- 🎨 **Thème sombre élégant** avec menu latéral
- 🎯 **État actif intelligent** des éléments du menu
- 📂 **Accordéons persistants** qui restent ouverts
- 🔍 **Recherche intégrée** dans le menu
- 📱 **Design responsive** pour tous les appareils

### 📚 Contenu interactif
- 📚 **Navigation intuitive** entre chapitres
- 💻 **Code coloré** avec Prism.js
- 🎨 **Animations fluides** et transitions
- 💾 **État sauvegardé** des accordéons (localStorage)
- 🚀 **Performance optimisée**

### 🎯 Fonctionnalités avancées
- ⌨️ **Raccourcis clavier** (Échap pour effacer la recherche)
- 📍 **Indicateurs visuels** (flèches, couleurs, bordures)
- 🔄 **Fermeture automatique** des autres accordéons
- 📱 **Menu hamburger** sur mobile
- 🎭 **Animations CSS** sophistiquées

## 🚀 Installation et lancement

### 1. Prérequis

Assurez-vous d'avoir Python 3.7+ installé sur votre système.

### 2. Installation des dépendances

```bash
cd www
pip install -r requirements.txt
```

### 3. Lancement du serveur

```bash
python app.py
```

Le site sera accessible à l'adresse : `http://localhost:5000`

### 4. Accès au site

Ouvrez votre navigateur et allez à : `http://localhost:5000`

## 🎯 Fonctionnalités du menu latéral

### État actif intelligent
- **🔴 Highlight rouge** : L'élément actif est mis en évidence
- **📍 Indicateur visuel** : Point coloré à gauche des éléments actifs
- **🎯 Bordure lumineuse** : Bordure gauche pour les sous-éléments actifs
- **✨ Animation d'entrée** : Effet de glissement pour les éléments actifs

### Accordéons persistants
- **📂 Section ouverte** : L'accordéon de la section actuelle reste ouvert
- **💾 État sauvegardé** : L'état des accordéons est mémorisé (localStorage)
- **🔄 Fermeture automatique** : Les autres accordéons se ferment automatiquement
- **↩️ Chevron orienté** : Flèche vers le haut quand ouvert

### Recherche intégrée
- **🔍 Champ de recherche** : En haut du menu latéral
- **⚡ Filtrage instantané** : Résultats affichés en temps réel
- **📂 Accordéons intelligents** : S'ouvrent automatiquement pour montrer les résultats
- **⌨️ Échap pour effacer** : Raccourci clavier pour vider la recherche
- **❌ Bouton clear** : Bouton X pour effacer rapidement

### Indicateurs visuels
- **🎨 Gradient rouge** : Couleur distinctive pour les éléments actifs
- **💫 Box-shadow** : Ombre lumineuse autour des éléments actifs
- **🔺 Flèche droite** : Indicateur triangulaire pour les éléments actifs
- **📊 Animation pulse** : Effet subtil sur les éléments actifs

### Navigation améliorée
- **📱 Responsive** : Menu hamburger sur mobile
- **🎭 Animations fluides** : Transitions CSS sophistiquées
- **🎯 Focus visible** : Indicateurs d'accessibilité
- **⚡ Performance** : Optimisé pour les gros menus

## 📁 Structure du projet

```
www/
├── app.py              # Application Flask principale
├── requirements.txt    # Dépendances Python
├── README.md          # Ce fichier
├── templates/         # Templates HTML
│   ├── base.html      # Template de base
│   ├── index.html     # Page d'accueil
│   ├── chapter.html   # Template des chapitres
│   ├── about.html     # Page "À propos"
│   └── contact.html   # Page de contact
└── static/            # Ressources statiques
    ├── css/           # Feuilles de style
    ├── js/            # Scripts JavaScript
    └── img/           # Images
```

## 🎨 Personnalisation

### Modifier le thème

Le thème sombre peut être personnalisé dans `templates/base.html` :

```css
:root {
    --primary-dark: #1a1a2e;      /* Couleur de fond principale */
    --secondary-dark: #16213e;    /* Couleur du menu latéral */
    --accent-color: #0f3460;      /* Couleur d'accent */
    --text-light: #e94560;        /* Couleur des liens et titres */
    --text-white: #ffffff;        /* Couleur du texte principal */
}
```

### Ajouter du contenu

Pour ajouter de nouveaux chapitres :

1. Créez le fichier Markdown dans le répertoire parent `../chapitre_X.md`
2. Ajoutez l'entrée dans le dictionnaire `BOOK_STRUCTURE` dans `app.py`
3. Le contenu sera automatiquement chargé et converti en HTML

## 🛠 Technologies utilisées

- **Backend** : Python Flask
- **Frontend** : Bootstrap 5, HTML5, CSS3
- **Coloration syntaxique** : Prism.js
- **Icônes** : Bootstrap Icons
- **Conversion Markdown** : Python Markdown

## 🌟 Fonctionnalités avancées

### Recherche dans le contenu
- Utilisez Ctrl+F (Cmd+F sur Mac) pour rechercher dans les pages

### Copie de code
- Cliquez sur le bouton "Copier" dans les blocs de code
- Le code est automatiquement copié dans le presse-papiers

### Navigation fluide
- Menu latéral pliable avec animations
- Navigation entre chapitres avec boutons Précédent/Suivant
- Liens directs vers les sections

## 🔧 Dépannage

### Erreur "Module not found"
```bash
# Réinstaller les dépendances
pip install --upgrade -r requirements.txt
```

### Port déjà utilisé
```bash
# Changer le port dans app.py
app.run(debug=True, host='0.0.0.0', port=8000)
```

### Contenu ne s'affiche pas
- Vérifiez que les fichiers Markdown existent dans le répertoire parent
- Vérifiez les permissions de lecture des fichiers

## 📞 Support

Si vous rencontrez des problèmes :

1. Vérifiez la console pour les erreurs Python
2. Ouvrez les outils de développement du navigateur (F12)
3. Consultez les logs du serveur Flask

## 🎯 Prochaines améliorations

- [ ] Recherche full-text dans le contenu
- [ ] Mode sombre/clair toggle
- [ ] Téléchargement PDF des chapitres
- [ ] Quiz interactifs
- [ ] Commentaires utilisateurs
- [ ] Traductions multilingues

## 📄 Licence

Ce projet est sous licence MIT. Vous êtes libre de l'utiliser, le modifier et le distribuer.

---

*Créé avec ❤️ pour la communauté NumPy*
