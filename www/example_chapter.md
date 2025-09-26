# Exemple de chapitre pour le site NumPy Book

Ceci est un exemple de chapitre au format Markdown qui peut être ajouté au site web.

## Fonctionnalités du site

### Code coloré
```python
import numpy as np

# Création d'un tableau
arr = np.array([1, 2, 3, 4, 5])
print("Tableau :", arr)
```

### Mathématiques
Vous pouvez utiliser des formules mathématiques : $E = mc^2$

### Listes
- Point 1
- Point 2
  - Sous-point 2.1
  - Sous-point 2.2

### Liens et images
[Visitez NumPy.org](https://numpy.org)

### Tableaux

| Fonction | Description |
|----------|-------------|
| `np.array()` | Création de tableau |
| `np.zeros()` | Tableau de zéros |
| `np.ones()` | Tableau d'uns |

## Comment ajouter ce chapitre

1. Sauvegardez ce fichier dans le répertoire parent (`../`)
2. Ajoutez l'entrée dans `BOOK_STRUCTURE` dans `app.py`
3. Le contenu sera automatiquement chargé et converti en HTML

## Notes importantes

- Utilisez la syntaxe Markdown standard
- Les blocs de code sont automatiquement colorés
- Les images doivent être dans `static/img/`
- Les liens sont automatiquement ouverts dans de nouveaux onglets
