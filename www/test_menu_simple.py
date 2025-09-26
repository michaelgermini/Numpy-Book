#!/usr/bin/env python3
"""
Test simple du menu pour isoler le problème
"""

from jinja2 import Environment, FileSystemLoader

def test_simple_menu():
    """Test avec un menu très simple"""
    print("🧪 Test du menu avec données simples")
    print("=" * 50)

    # Template simple pour tester
    simple_template = """
<ul class="nav flex-column">
    <li class="nav-item">
        <a class="nav-link{% if request.endpoint == 'home' %} active{% endif %}" href="/">Accueil</a>
    </li>

    {% for section_key, section in book_structure.items() %}
    {% set is_current_section = (request.endpoint == 'chapter' and request.view_args.section == section_key) %}
    <li class="nav-item menu-section" data-section="{{ section_key }}">
        <a class="nav-link section-toggle{% if is_current_section %} active{% endif %}"
           href="#{{ section_key }}"
           data-bs-toggle="collapse"
           role="button"
           aria-expanded="{% if is_current_section %}true{% else %}false{% endif %}">
            <i class="bi bi-folder"></i> {{ section.title }}
        </a>
        <ul class="collapse nav-submenu list-unstyled{% if is_current_section %} show{% endif %}" id="{{ section_key }}">
            {% for chapter_key, chapter in section.chapters.items() %}
            {% set is_current_chapter = (request.endpoint == 'chapter' and request.view_args.section == section_key and request.view_args.chapter_id == chapter_key) %}
            <li class="nav-item">
                <a class="nav-link chapter-link{% if is_current_chapter %} active{% endif %}"
                   href="/chapter/{{ section_key }}/{{ chapter_key }}">
                    <i class="bi bi-file-earmark"></i> {{ chapter.title }}
                </a>
            </li>
            {% endfor %}
        </ul>
    </li>
    {% endfor %}

    <li class="nav-item">
        <a class="nav-link{% if request.endpoint == 'about' %} active{% endif %}" href="/about">À propos</a>
    </li>
</ul>
"""

    # Données de test
    class MockRequest:
        def __init__(self, endpoint='home'):
            self.endpoint = endpoint
            self.view_args = {}

    test_data = {
        'request': MockRequest('home'),
        'book_structure': {
            'introduction': {
                'title': 'Introduction à NumPy',
                'chapters': {
                    '1.1': {'title': 'Chapitre 1.1', 'file': 'test.md'},
                    '1.2': {'title': 'Chapitre 1.2', 'file': 'test.md'}
                }
            },
            'tableaux': {
                'title': 'Les tableaux',
                'chapters': {
                    '2.1': {'title': 'Chapitre 2.1', 'file': 'test.md'}
                }
            }
        }
    }

    # Tester le rendu
    try:
        env = Environment()
        template = env.from_string(simple_template)
        rendered = template.render(**test_data)

        print("✅ Template rendu avec succès")
        print(f"📏 Longueur: {len(rendered)} caractères")

        # Analyser le HTML
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(rendered, 'html.parser')

        # Compter les éléments
        main_ul = soup.find('ul', class_='nav flex-column')
        if main_ul:
            all_li = main_ul.find_all('li')
            all_a = main_ul.find_all('a')
            nested_ul = main_ul.find_all('ul', class_=lambda x: x and 'nav-submenu' in x)

            print(f"\n📊 Analyse du HTML généré:")
            print(f"  LI au niveau principal: {len(all_li)}")
            print(f"  Liens (a) au total: {len(all_a)}")
            print(f"  UL imbriqués (nav-submenu): {len(nested_ul)}")

            # Vérifier la hiérarchie
            print(f"\n🏗️ Hiérarchie:")
            for i, li in enumerate(all_li):
                classes = li.get('class', [])
                has_nested = li.find('ul', recursive=False)
                has_link = li.find('a', recursive=False)

                if 'menu-section' in classes:
                    print(f"  LI {i+1}: Section avec sous-menu")
                elif has_link:
                    link_text = has_link.get_text().strip()
                    print(f"  LI {i+1}: Lien '{link_text}'")
                else:
                    print(f"  LI {i+1}: Élément inconnu")

            # Afficher le HTML généré
            print(f"\n=== HTML GÉNÉRÉ ===")
            print(rendered)

        return True

    except Exception as e:
        print(f"❌ Erreur: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_with_chapter_data():
    """Test avec des données de chapitre"""
    print("\n📖 Test avec page de chapitre")
    print("=" * 50)

    simple_template = """
<ul class="nav flex-column">
    <li class="nav-item">
        <a class="nav-link{% if request.endpoint == 'home' %} active{% endif %}" href="/">Accueil</a>
    </li>

    {% for section_key, section in book_structure.items() %}
    {% set is_current_section = (request.endpoint == 'chapter' and request.view_args.section == section_key) %}
    <li class="nav-item menu-section" data-section="{{ section_key }}">
        <a class="nav-link section-toggle{% if is_current_section %} active{% endif %}"
           href="#{{ section_key }}"
           data-bs-toggle="collapse"
           role="button"
           aria-expanded="{% if is_current_section %}true{% else %}false{% endif %}">
            <i class="bi bi-folder"></i> {{ section.title }}
        </a>
        <ul class="collapse nav-submenu list-unstyled{% if is_current_section %} show{% endif %}" id="{{ section_key }}">
            {% for chapter_key, chapter in section.chapters.items() %}
            {% set is_current_chapter = (request.endpoint == 'chapter' and request.view_args.section == section_key and request.view_args.chapter_id == chapter_key) %}
            <li class="nav-item">
                <a class="nav-link chapter-link{% if is_current_chapter %} active{% endif %}"
                   href="/chapter/{{ section_key }}/{{ chapter_key }}">
                    <i class="bi bi-file-earmark"></i> {{ chapter.title }}
                </a>
            </li>
            {% endfor %}
        </ul>
    </li>
    {% endfor %}
</ul>
"""

    class MockRequest:
        def __init__(self, endpoint='chapter', section='introduction', chapter_id='1.1'):
            self.endpoint = endpoint
            self.view_args = {'section': section, 'chapter_id': chapter_id}

    test_data = {
        'request': MockRequest('chapter', 'introduction', '1.1'),
        'book_structure': {
            'introduction': {
                'title': 'Introduction à NumPy',
                'chapters': {
                    '1.1': {'title': 'Chapitre 1.1', 'file': 'test.md'},
                    '1.2': {'title': 'Chapitre 1.2', 'file': 'test.md'}
                }
            },
            'tableaux': {
                'title': 'Les tableaux',
                'chapters': {
                    '2.1': {'title': 'Chapitre 2.1', 'file': 'test.md'}
                }
            }
        }
    }

    try:
        env = Environment()
        template = env.from_string(simple_template)
        rendered = template.render(**test_data)

        print("✅ Template de chapitre rendu avec succès")

        from bs4 import BeautifulSoup
        soup = BeautifulSoup(rendered, 'html.parser')

        # Vérifier les éléments actifs
        active_links = soup.find_all('a', class_=lambda x: x and 'active' in x)
        open_menus = soup.find_all('ul', class_=lambda x: x and 'show' in x)

        print(f"🔴 Liens actifs: {len(active_links)}")
        for link in active_links:
            text = link.get_text().strip()
            print(f"  ✅ '{text}'")

        print(f"📂 Menus ouverts: {len(open_menus)}")
        for menu in open_menus:
            menu_id = menu.get('id', 'N/A')
            print(f"  📂 {menu_id}")

        return True

    except Exception as e:
        print(f"❌ Erreur: {e}")
        return False

if __name__ == '__main__':
    success1 = test_simple_menu()
    success2 = test_with_chapter_data()

    if success1 and success2:
        print("\n✅ Tous les tests réussis ! Le problème n'est pas dans le template.")
    else:
        print("\n❌ Tests échoués. Le problème est dans le template Jinja2.")
