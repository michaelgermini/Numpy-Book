from flask import Flask, render_template, request
import os
import markdown
from config import get_config

# Configuration
config = get_config()
app = Flask(__name__,
           template_folder=config.TEMPLATES_DIR,
           static_folder=config.STATIC_DIR)

app.config.from_object(config)

# Structure complète du livre avec liens corrects vers les chapitres
BOOK_STRUCTURE = {
    'introduction': {
        'title': 'Introduction à NumPy',
        'file': 'chapitre_01_introduction.md',
        'chapters': {
            '1.1': {'title': 'Qu\'est-ce que NumPy ?', 'file': 'sous_chapitre_1_1_quest_ce_numpy.md'},
            '1.2': {'title': 'Pourquoi NumPy plutôt que les listes ?', 'file': 'sous_chapitre_1_2_pourquoi_numpy.md'},
            '1.3': {'title': 'Installation et importation', 'file': 'sous_chapitre_1_3_installation_importation.md'}
        }
    },
    'tableaux': {
        'title': 'Les tableaux NumPy',
        'file': 'chapitre_02_tableaux_numpy.md',
        'chapters': {
            '2.1': {'title': 'Création de tableaux', 'file': 'sous_chapitre_2_1_creation_tableaux.md'},
            '2.2': {'title': 'Différences listes/tableaux', 'file': 'sous_chapitre_2_2_differences_listes_tableaux.md'},
            '2.3': {'title': 'Types de données (dtype)', 'file': 'sous_chapitre_2_3_types_donnees_dtype.md'}
        }
    },
    'indexation': {
        'title': 'Indexation et slicing',
        'file': 'chapitre_03_indexation_slicing.md',
        'chapters': {
            '3.1': {'title': 'Accès aux éléments', 'file': 'sous_chapitre_3_1_acces_elements.md'},
            '3.2': {'title': 'Découpage (:)', 'file': 'sous_chapitre_3_2_decoupage.md'},
            '3.3': {'title': 'Indexation avancée', 'file': 'sous_chapitre_3_3_indexation_avancee.md'}
        }
    },
    'operations': {
        'title': 'Opérations de base',
        'file': 'chapitre_04_operations_base.md',
        'chapters': {
            '4.1': {'title': 'Addition, soustraction...', 'file': 'sous_chapitre_4_1_addition_soustraction.md'},
            '4.2': {'title': 'Opérations élément/matricielles', 'file': 'sous_chapitre_4_2_differences_operations.md'},
            '4.3': {'title': 'Broadcasting', 'file': 'sous_chapitre_4_3_broadcasting.md'}
        }
    },
    'fonctions': {
        'title': 'Fonctions mathématiques',
        'file': 'chapitre_05_fonctions_mathematiques.md',
        'chapters': {
            '5.1': {'title': 'Fonctions trigonométriques et exponentielles', 'file': 'sous_chapitre_5_1_fonctions_trigo_expo.md'},
            '5.2': {'title': 'Arrondis et valeur absolue', 'file': 'sous_chapitre_5_2_arrondis_valeur_absolue.md'},
            '5.3': {'title': 'Opérations vectorielles', 'file': 'sous_chapitre_5_3_operations_vectorielles.md'}
        }
    },
    'statistiques': {
        'title': 'Statistiques et agrégations',
        'file': 'chapitre_06_statistiques_agregations.md',
        'chapters': {
            '6.1': {'title': 'Mesures de tendance centrale', 'file': 'sous_chapitre_6_1_mesures_tendance_centrale.md'},
            '6.2': {'title': 'Mesures de dispersion', 'file': 'sous_chapitre_6_2_mesures_dispersion.md'},
            '6.3': {'title': 'Application par axes', 'file': 'sous_chapitre_6_3_application_axes.md'}
        }
    },
    'manipulation': {
        'title': 'Manipulation de tableaux',
        'file': 'chapitre_07_manipulation_tableaux.md',
        'chapters': {
            '7.1': {'title': 'Reshape et flatten', 'file': 'sous_chapitre_7_1_reshape_flatten.md'},
            '7.2': {'title': 'Concaténation', 'file': 'sous_chapitre_7_2_concatenation.md'},
            '7.3': {'title': 'Split et tiling', 'file': 'sous_chapitre_7_3_split_tiling.md'}
        }
    },
    'algebre': {
        'title': 'Algèbre linéaire',
        'file': 'chapitre_08_algebre_lineaire.md',
        'chapters': {
            '8.1': {'title': 'Produit matriciel', 'file': 'sous_chapitre_8_1_produit_matriciel.md'},
            '8.2': {'title': 'Déterminant et inverse', 'file': 'sous_chapitre_8_2_determinant_inverse.md'},
            '8.3': {'title': 'Valeurs propres', 'file': 'sous_chapitre_8_3_valeurs_propres.md'}
        }
    },
    'fichiers': {
        'title': 'NumPy et fichiers',
        'file': 'chapitre_09_numpy_fichiers.md',
        'chapters': {
            '9.1': {'title': 'Sauvegarde de données', 'file': 'sous_chapitre_9_1_sauvegarde_donnees.md'},
            '9.2': {'title': 'Chargement de données', 'file': 'sous_chapitre_9_2_chargement_donnees.md'},
            '9.3': {'title': 'Lecture CSV', 'file': 'sous_chapitre_9_3_lecture_csv.md'}
        }
    },
    'visualisation': {
        'title': 'NumPy et visualisation',
        'file': 'chapitre_10_numpy_visualisation.md',
        'chapters': {
            '10.1': {'title': 'Introduction à la visualisation', 'file': 'sous_chapitre_10_1_introduction_visualisation.md'},
            '10.2': {'title': 'Graphiques statistiques', 'file': 'sous_chapitre_10_2_graphiques_statistiques.md'},
            '10.3': {'title': 'Visualisation avancée', 'file': 'sous_chapitre_10_3_visualisation_avancee.md'}
        }
    },
    'data_science': {
        'title': 'NumPy et data science',
        'file': 'chapitre_11_numpy_data_science.md',
        'chapters': {
            '11.1': {'title': 'Prétraitement avancé', 'file': 'sous_chapitre_11_1_pretraitement_avance.md'},
            '11.2': {'title': 'Feature engineering', 'file': 'sous_chapitre_11_2_feature_engineering.md'},
            '11.3': {'title': 'Analyse exploratoire', 'file': 'sous_chapitre_11_3_analyse_exploratoire.md'}
        }
    },
    'machine_learning': {
        'title': 'NumPy et Machine Learning',
        'file': 'chapitre_12_numpy_machine_learning.md',
        'chapters': {
            '12.1': {'title': 'Régression linéaire simple', 'file': 'sous_chapitre_12_1_regression_lineaire_simple.md'},
            '12.2': {'title': 'Calcul du gradient', 'file': 'sous_chapitre_12_2_calcul_gradient.md'},
            '12.3': {'title': 'Mini-projet : Perceptron', 'file': 'sous_chapitre_12_3_mini_projet_perceptron.md'}
        }
    },
    'optimisation': {
        'title': 'Optimisation NumPy',
        'file': 'chapitre_13_optimisation_numpy.md',
        'chapters': {
            '13.1': {'title': 'Optimisations et vectorisation', 'file': 'sous_chapitre_13_1_optimisations_vectorisation.md'},
            '13.2': {'title': 'Gestion de la mémoire', 'file': 'sous_chapitre_13_2_gestion_memoire.md'},
            '13.3': {'title': 'Profiling et parallélisation', 'file': 'sous_chapitre_13_3_profiling_parallisation.md'}
        }
    },
    'interop': {
        'title': 'Interopérabilité',
        'file': 'chapitre_14_interoperabilite.md',
        'chapters': {
            '14.1': {'title': 'NumPy + Pandas', 'file': 'sous_chapitre_14_1_interop_pandas.md'},
            '14.2': {'title': 'NumPy + ML frameworks', 'file': 'sous_chapitre_14_2_interop_ml.md'},
            '14.3': {'title': 'NumPy + SciPy', 'file': 'sous_chapitre_14_3_interop_scipy.md'},
            '14.4': {'title': 'NumPy + autres bibliothèques', 'file': 'sous_chapitre_14_4_interop_autres.md'}
        }
    },
    'cas_pratiques': {
        'title': 'Cas pratiques avancés',
        'file': 'chapitre_15_cas_pratiques_avances.md',
        'chapters': {
            '15.1': {'title': 'Traitement d\'images avancé', 'file': 'sous_chapitre_15_1_traitement_images_avance.md'},
            '15.2': {'title': 'Simulations complexes', 'file': 'sous_chapitre_15_2_simulations_complexes.md'},
            '15.3': {'title': 'Analyse exploratoire avancée', 'file': 'sous_chapitre_15_3_analyse_exploratoire_avancee.md'}
        }
    }
}

def load_markdown_content(filename):
    """Charge et convertit le contenu Markdown"""
    try:
        filepath = os.path.join(os.path.dirname(os.path.dirname(__file__)), filename)
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            # Convertir Markdown en HTML
            html_content = markdown.markdown(content, extensions=['fenced_code', 'codehilite'])
            return html_content
        else:
            return f"<p class='text-muted'>Fichier {filename} non trouvé.</p>"
    except Exception as e:
        return f"<p class='text-danger'>Erreur lors du chargement : {str(e)}</p>"

@app.route('/')
def home():
    return render_template('index.html', book_structure=BOOK_STRUCTURE)

@app.route('/chapter/<section>/<chapter_id>')
def chapter(section, chapter_id):
    if section in BOOK_STRUCTURE and chapter_id in BOOK_STRUCTURE[section]['chapters']:
        chapter_info = BOOK_STRUCTURE[section]['chapters'][chapter_id]
        content = load_markdown_content(chapter_info['file'])
        return render_template('chapter.html',
                             section=section,
                             chapter_id=chapter_id,
                             chapter_info=chapter_info,
                             content=content,
                             book_structure=BOOK_STRUCTURE)
    return "Chapitre non trouvé", 404

@app.route('/about')
def about():
    return render_template('about.html', book_structure=BOOK_STRUCTURE)

@app.route('/contact')
def contact():
    return render_template('contact.html', book_structure=BOOK_STRUCTURE)

@app.route('/favicon.ico')
def favicon():
    """Route pour servir le favicon"""
    return app.send_static_file('favicon.ico')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
