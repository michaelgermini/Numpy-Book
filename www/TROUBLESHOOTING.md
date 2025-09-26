# 🔧 Guide de dépannage - Site NumPy Book

## Erreurs courantes et solutions

### 1. TemplateRuntimeError: No filter named 'index'

**Erreur complète :**
```
jinja2.exceptions.TemplateRuntimeError: No filter named 'index' found.
```

**Cause :**
Le filtre `index` n'existe pas dans Jinja2. Cette erreur apparaît dans les templates qui utilisent :
```jinja
{% set current_index = chapters_list | selectattr(0, 'equalto', chapter_id) | list | first | index %}
```

**Solution :**
Utilisez `loop.index0` dans les boucles Jinja2 :
```jinja
{% set current_index = 0 %}
{% for chapter_item in chapters_list %}
    {% if chapter_item[0] == chapter_id %}
        {% set current_index = loop.index0 %}
    {% endif %}
{% endfor %}
```

**Fichier corrigé :** `templates/chapter.html`

### 2. Erreur "Module not found"

**Cause :**
Dépendances manquantes.

**Solution :**
```bash
cd www
pip install -r requirements.txt
```

### 3. Erreur de port déjà utilisé

**Solution :**
```bash
# Changer le port dans app.py
app.run(host='0.0.0.0', port=8000, debug=True)
```

### 4. Contenu qui ne s'affiche pas

**Cause possible :**
- Fichiers Markdown non trouvés
- Permissions insuffisantes
- Erreur de chemin

**Vérifications :**
```python
# Dans app.py, vérifier le chemin
filepath = os.path.join(os.path.dirname(os.path.dirname(__file__)), filename)
print("Chemin recherché :", filepath)
print("Fichier existe :", os.path.exists(filepath))
```

### 5. Erreur de template syntax

**Cause :**
Syntaxe Jinja2 incorrecte.

**Vérifications :**
- Variables correctement passées au template
- Syntaxe `{% %}` et `{{ }}` correcte
- Filtres Jinja2 valides

### 6. Problème de configuration

**Solution :**
Vérifiez que `config.py` est correctement importé :
```python
from config import get_config
config = get_config()
```

## Tests de diagnostic

### Script de test
```bash
cd www
python test_server.py
```

### Vérification manuelle
```python
# Test des imports
import flask
import markdown
import numpy as np

# Test du serveur
from app import app
print("Application créée avec succès")

# Test d'un template
with app.test_request_context():
    from flask import render_template
    html = render_template('index.html', book_structure={})
    print("Template rendu avec succès")
```

## Commandes de debug

### Mode debug Flask
```python
# Dans app.py
app.run(debug=True, use_reloader=True)
```

### Logs détaillés
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### Test des routes
```python
with app.test_client() as client:
    response = client.get('/')
    print("Status code :", response.status_code)
    print("Content type :", response.content_type)
```

## Problèmes spécifiques aux templates

### Variables non définies
```jinja
<!-- Erreur -->
{{ undefined_variable }}

<!-- Solution -->
{% if undefined_variable is defined %}
    {{ undefined_variable }}
{% else %}
    Valeur par défaut
{% endif %}
```

### Filtres incorrects
```jinja
<!-- Erreur -->
{{ list_var | index(0) }}

<!-- Solution -->
{{ list_var[0] }}
```

### Boucles incorrectes
```jinja
<!-- Erreur -->
{% for i in range(10) %}

<!-- Solution -->
{% set range_list = range(10) %}
{% for i in range_list %}
```

## Optimisation des performances

### Cache des templates
```python
app.config['TEMPLATES_AUTO_RELOAD'] = False  # En production
```

### Compression des réponses
```python
from flask_compress import Compress
Compress(app)
```

### Gestion des erreurs personnalisée
```python
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(e):
    return render_template('500.html'), 500
```

## Mise à jour du site

### Après modification des templates
```bash
# Redémarrer le serveur
# Les modifications sont automatiquement rechargées en mode debug
```

### Mise à jour du contenu
1. Modifier les fichiers `.md` dans le répertoire parent
2. Mettre à jour `BOOK_STRUCTURE` dans `app.py`
3. Redémarrer le serveur

---

*Ce guide couvre les problèmes les plus courants. Si vous rencontrez une erreur non listée ici, consultez les logs détaillés du serveur.*
