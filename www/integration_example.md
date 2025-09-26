# 🔗 Intégration des Chapitres .md dans l'Application

## Architecture du Système

### Structure des Fichiers

```
📁 projet/
├── 📁 www/                    # Application Flask
│   ├── 📄 app.py             # Application principale
│   ├── 📁 templates/         # Templates HTML
│   └── 📁 static/           # Ressources statiques
└── 📁 contenu_livre/        # Contenu des chapitres
    ├── 📄 chapitre_1_1_numpy_intro.md
    ├── 📄 chapitre_1_2_listes_vs_numpy.md
    ├── 📄 chapitre_2_1_creation_tableaux.md
    └── 📄 chapitre_2_2_indexation.md
```

### Configuration dans app.py

```python
# Structure du livre avec chemins vers les fichiers .md
BOOK_STRUCTURE = {
    'introduction': {
        'title': 'Introduction à NumPy',
        'chapters': {
            '1.1': {
                'title': 'Qu\'est-ce que NumPy ?',
                'file': 'chapitre_1_1_numpy_intro.md'
            },
            '1.2': {
                'title': 'Listes vs NumPy',
                'file': 'chapitre_1_2_listes_vs_numpy.md'
            }
        }
    },
    'tableaux': {
        'title': 'Création et Manipulation',
        'chapters': {
            '2.1': {
                'title': 'Création de tableaux',
                'file': 'chapitre_2_1_creation_tableaux.md'
            },
            '2.2': {
                'title': 'Indexation et Slicing',
                'file': 'chapitre_2_2_indexation.md'
            }
        }
    }
}
```

## Fonction de Chargement des Contenus

### load_markdown_content()

```python
def load_markdown_content(filename):
    """
    Charge et convertit un fichier Markdown en HTML

    Args:
        filename (str): Nom du fichier .md (sans le répertoire)

    Returns:
        str: Contenu HTML généré depuis le Markdown
    """
    try:
        # Chemins configurables
        CONTENT_DIR = "../contenu_livre"  # Répertoire des fichiers .md
        filepath = os.path.join(os.path.dirname(__file__), CONTENT_DIR, filename)

        if not os.path.exists(filepath):
            # Essayer dans le répertoire courant si pas trouvé
            filepath = os.path.join(os.path.dirname(__file__), filename)

        if os.path.exists(filepath):
            # Lecture du fichier avec gestion de l'encodage
            with open(filepath, 'r', encoding='utf-8') as f:
                markdown_content = f.read()

            # Conversion Markdown → HTML avec extensions
            html_content = markdown.markdown(markdown_content, extensions=[
                'fenced_code',      # Blocs ```python
                'codehilite',       # Coloration syntaxique
                'tables',          # Support des tableaux
                'toc'             # Table des matières
            ])

            return html_content

        else:
            return f"""
            <div class="alert alert-warning">
                <h4>Fichier non trouvé</h4>
                <p>Le fichier <code>{filename}</code> n'existe pas.</p>
                <p>Chemin recherché : <code>{filepath}</code></p>
            </div>
            """

    except Exception as e:
        return f"""
        <div class="alert alert-danger">
            <h4>Erreur de chargement</h4>
            <p>Impossible de charger <code>{filename}</code></p>
            <p>Erreur : {str(e)}</p>
        </div>
        """
```

## Route Flask pour les Chapitres

### chapter() route

```python
@app.route('/chapter/<section>/<chapter_id>')
def chapter(section, chapter_id):
    """
    Affiche un chapitre spécifique

    Args:
        section (str): Nom de la section (ex: 'introduction')
        chapter_id (str): ID du chapitre (ex: '1.1')

    Returns:
        Template HTML rendu avec le contenu du chapitre
    """
    try:
        # Vérification de l'existence de la section et du chapitre
        if section not in BOOK_STRUCTURE:
            return render_template('error.html',
                                 message=f"Section '{section}' introuvable"), 404

        if chapter_id not in BOOK_STRUCTURE[section]['chapters']:
            return render_template('error.html',
                                 message=f"Chapitre '{chapter_id}' introuvable dans '{section}'"), 404

        # Récupération des informations du chapitre
        chapter_info = BOOK_STRUCTURE[section]['chapters'][chapter_id]

        # Chargement du contenu Markdown
        content = load_markdown_content(chapter_info['file'])

        # Rendu du template avec toutes les données nécessaires
        return render_template('chapter.html',
                             section=section,
                             chapter_id=chapter_id,
                             chapter_info=chapter_info,
                             content=content,
                             book_structure=BOOK_STRUCTURE)

    except Exception as e:
        return render_template('error.html',
                             message=f"Erreur lors du chargement du chapitre: {str(e)}"), 500
```

## Template HTML (chapter.html)

### Structure du Template

```html
{% extends "base.html" %}

{% block title %}{{ chapter_info.title }} - Livre NumPy{% endblock %}

{% block content %}
<div class="fade-in">
    <!-- Header du chapitre -->
    <div class="content-header">
        <nav aria-label="breadcrumb">
            <ol class="breadcrumb">
                <li class="breadcrumb-item">
                    <a href="{{ url_for('home') }}">Accueil</a>
                </li>
                <li class="breadcrumb-item">
                    <span>{{ book_structure[section].title }}</span>
                </li>
                <li class="breadcrumb-item active">
                    {{ chapter_id }} - {{ chapter_info.title }}
                </li>
            </ol>
        </nav>

        <h1><i class="bi bi-file-earmark-text"></i> {{ chapter_info.title }}</h1>
        <p class="mb-0">Chapitre {{ chapter_id }} - {{ book_structure[section].title }}</p>
    </div>

    <!-- Navigation entre chapitres -->
    <div class="content-card">
        <div class="d-flex justify-content-between">
            {% set chapters_list = book_structure[section].chapters.items() | list %}
            {% set current_index = 0 %}
            {% for chapter_item in chapters_list %}
                {% if chapter_item[0] == chapter_id %}
                    {% set current_index = loop.index0 %}
                {% endif %}
            {% endfor %}

            <!-- Bouton précédent -->
            <div>
                {% if current_index > 0 %}
                {% set prev_chapter = chapters_list[current_index - 1] %}
                <a href="{{ url_for('chapter', section=section, chapter_id=prev_chapter[0]) }}"
                   class="btn btn-outline-light btn-sm">
                    <i class="bi bi-chevron-left"></i>
                    {{ prev_chapter[0] }} - {{ prev_chapter[1].title }}
                </a>
                {% endif %}
            </div>

            <!-- Indicateur de position -->
            <div class="text-center">
                <small class="text-muted">
                    Chapitre {{ current_index + 1 }} sur {{ chapters_list | length }}
                </small>
            </div>

            <!-- Bouton suivant -->
            <div>
                {% if current_index < (chapters_list | length - 1) %}
                {% set next_chapter = chapters_list[current_index + 1] %}
                <a href="{{ url_for('chapter', section=section, chapter_id=next_chapter[0]) }}"
                   class="btn btn-outline-light btn-sm">
                    {{ next_chapter[0] }} - {{ next_chapter[1].title }}
                    <i class="bi bi-chevron-right"></i>
                </a>
                {% endif %}
            </div>
        </div>
    </div>

    <!-- Contenu du chapitre (Markdown converti) -->
    <div class="content-card">
        <div class="chapter-content">
            {{ content | safe }}
        </div>
    </div>

    <!-- Actions du chapitre -->
    <div class="content-card">
        <div class="row">
            <div class="col-md-6">
                <h5><i class="bi bi-lightbulb"></i> Vous avez aimé ce chapitre ?</h5>
                <p>Continuez votre apprentissage avec le chapitre suivant :</p>
                {% if next_chapter %}
                <a href="{{ url_for('chapter', section=section, chapter_id=next_chapter[0]) }}"
                   class="btn-custom">
                    <i class="bi bi-arrow-right"></i> Chapitre suivant
                </a>
                {% else %}
                <a href="{{ url_for('home') }}" class="btn-custom">
                    <i class="bi bi-house"></i> Retour à l'accueil
                </a>
                {% endif %}
            </div>
            <div class="col-md-6">
                <h5><i class="bi bi-share"></i> Partager ce chapitre</h5>
                <p>Copiez ce lien pour partager :</p>
                <input type="text" class="form-control"
                       value="{{ request.url }}" readonly
                       style="background-color: rgba(255,255,255,0.1); border: 1px solid rgba(255,255,255,0.2); color: white;">
            </div>
        </div>
    </div>
</div>
{% endblock %}
```

## Styles CSS pour le Contenu

### chapter-content styles

```css
/* Styles pour le contenu des chapitres */
.chapter-content {
    line-height: 1.6;
    font-size: 1rem;
}

/* Titres avec hiérarchie visuelle */
.chapter-content h1,
.chapter-content h2,
.chapter-content h3,
.chapter-content h4,
.chapter-content h5,
.chapter-content h6 {
    color: var(--text-light);
    margin-top: 2rem;
    margin-bottom: 1rem;
}

.chapter-content h1 {
    font-size: 2rem;
    border-bottom: 2px solid var(--text-light);
    padding-bottom: 0.5rem;
}

.chapter-content h2 {
    font-size: 1.6rem;
    border-bottom: 1px solid var(--accent-color);
    padding-bottom: 0.3rem;
}

.chapter-content h3 {
    font-size: 1.4rem;
    color: #5bc0de;
}

.chapter-content h4 {
    font-size: 1.2rem;
    color: #5cb85c;
}

/* Blocs de code avec boutons copier */
.chapter-content pre {
    position: relative;
    background-color: #2d3748;
    border: 1px solid #4a5568;
    border-radius: 8px;
    padding: 1rem;
    overflow-x: auto;
    margin: 1rem 0;
}

.chapter-content pre .copy-button {
    position: absolute;
    top: 5px;
    right: 5px;
    background: var(--accent-color);
    color: white;
    border: none;
    padding: 5px 10px;
    border-radius: 4px;
    cursor: pointer;
    font-size: 0.8rem;
    opacity: 0;
    transition: opacity 0.3s ease;
}

.chapter-content pre:hover .copy-button {
    opacity: 1;
}

/* Syntaxe colorée */
.chapter-content code {
    background-color: #2d3748;
    color: #e6f3ff;
    padding: 2px 6px;
    border-radius: 4px;
    font-family: 'Consolas', 'Monaco', 'Courier New', monospace;
    font-size: 0.9em;
}

/* Tableaux */
.chapter-content table {
    width: 100%;
    margin: 1rem 0;
    border-collapse: collapse;
}

.chapter-content th,
.chapter-content td {
    padding: 0.75rem;
    text-align: left;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.chapter-content th {
    background-color: var(--accent-color);
    color: white;
    font-weight: bold;
}

/* Animations */
.chapter-content .highlight {
    animation: highlight 2s ease-out;
}

@keyframes highlight {
    0% { background-color: var(--text-light); color: var(--secondary-dark); }
    100% { background-color: transparent; color: var(--text-white); }
}
```

## Fonctionnalités JavaScript Ajoutées

### Boutons "Copier" Automatiques

```javascript
document.addEventListener('DOMContentLoaded', function() {
    // Ajouter des boutons "Copier" à tous les blocs de code
    document.querySelectorAll('pre').forEach(function(pre) {
        const button = document.createElement('button');
        button.className = 'copy-button';
        button.innerHTML = '<i class="bi bi-clipboard"></i> Copier';

        // Configuration du bouton
        Object.assign(button.style, {
            position: 'absolute',
            top: '5px',
            right: '5px',
            background: 'var(--accent-color)',
            color: 'white',
            border: 'none',
            padding: '5px 10px',
            borderRadius: '4px',
            cursor: 'pointer',
            fontSize: '0.8rem'
        });

        // Wrapper pour le positionnement
        const wrapper = document.createElement('div');
        wrapper.style.position = 'relative';
        pre.parentNode.insertBefore(wrapper, pre);
        wrapper.appendChild(pre);
        wrapper.appendChild(button);

        // Gestionnaire de copie
        button.addEventListener('click', async function() {
            const code = pre.textContent || pre.innerText;

            try {
                await navigator.clipboard.writeText(code);
                button.innerHTML = '<i class="bi bi-check"></i> Copié !';
                button.style.background = 'var(--text-light)';

                setTimeout(() => {
                    button.innerHTML = '<i class="bi bi-clipboard"></i> Copier';
                    button.style.background = 'var(--accent-color)';
                }, 2000);
            } catch (err) {
                console.error('Erreur lors de la copie:', err);
                button.innerHTML = '<i class="bi bi-x"></i> Erreur';
                button.style.background = '#dc3545';
            }
        });
    });
});
```

## Processus Complet de Publication

### 1. Écriture du Chapitre (.md)

```markdown
# Titre du Chapitre

## Section 1

Contenu avec blocs de code...

## Section 2

Plus de contenu...
```

### 2. Configuration dans app.py

```python
'section_name': {
    'title': 'Titre de la Section',
    'chapters': {
        'X.Y': {
            'title': 'Titre du Chapitre',
            'file': 'nom_du_fichier.md'
        }
    }
}
```

### 3. Placement du Fichier

```
📁 contenu_livre/
└── 📄 nom_du_fichier.md
```

### 4. Publication Automatique

Une fois le fichier placé et configuré, il est automatiquement :
- ✅ Chargé lors de l'accès à l'URL
- ✅ Converti du Markdown vers HTML
- ✅ Affiché avec la coloration syntaxique
- ✅ Enrichi de boutons "Copier"
- ✅ Intégré dans la navigation

## Avantages du Système

### Pour les Auteurs
- ✅ **Écriture simple** : Markdown familier
- ✅ **Focus sur le contenu** : Pas de balises HTML
- ✅ **Versionnage facile** : Compatible Git
- ✅ **Réutilisable** : Même contenu pour différents formats

### Pour les Lecteurs
- ✅ **Navigation fluide** : Menu intelligent
- ✅ **Code exécutable** : Boutons copier intégrés
- ✅ **Thème sombre** : Confort visuel
- ✅ **Responsive** : Accessible partout

### Pour les Développeurs
- ✅ **Maintenance simple** : Séparation contenu/présentation
- ✅ **Performance** : Conversion à la demande
- ✅ **Extensible** : Nouvelles fonctionnalités faciles
- ✅ **Débogage** : Erreurs clairement localisées

Ce système transforme des fichiers Markdown éducatifs en une expérience de lecture interactive et moderne ! 📚✨
