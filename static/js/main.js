/**
 * JAVASCRIPT PRINCIPAL POUR L'APPLICATION LIVRE NUMPY
 * Gestion du menu, boutons copier, recherche, et interactions utilisateur
 */

// ===================================================
// CONFIGURATION ET VARIABLES GLOBALES
// ===================================================

const CONFIG = {
    // Délais et animations
    ANIMATION_DELAY: 300,
    SEARCH_DELAY: 300,
    MENU_CLOSE_DELAY: 200,

    // Sélecteurs CSS
    SELECTORS: {
        sidebar: '.sidebar',
        navLinks: '.sidebar .nav-link',
        searchInput: '.search-input',
        copyButtons: '.copy-button',
        accordions: '.sidebar .collapse',
        contentCards: '.content-card',
        chapterContent: '.chapter-content'
    },

    // Classes CSS
    CLASSES: {
        active: 'active',
        show: 'show',
        collapsed: 'collapsed',
        fadeIn: 'fade-in',
        slideUp: 'slide-up'
    }
};

// État global de l'application
let appState = {
    menuOpen: false,
    currentSearchTerm: '',
    searchTimeout: null,
    activeSection: null,
    activeChapter: null
};

// ===================================================
// FONCTIONS UTILITAIRES
// ===================================================

/**
 * Fonction utilitaire pour attendre un délai
 * @param {number} ms - Millisecondes à attendre
 * @returns {Promise}
 */
const delay = ms => new Promise(resolve => setTimeout(resolve, ms));

/**
 * Fonction utilitaire pour vérifier si un élément est visible dans le viewport
 * @param {Element} element - Élément à vérifier
 * @returns {boolean}
 */
const isElementInViewport = (element) => {
    const rect = element.getBoundingClientRect();
    return (
        rect.top >= 0 &&
        rect.left >= 0 &&
        rect.bottom <= (window.innerHeight || document.documentElement.clientHeight) &&
        rect.right <= (window.innerWidth || document.documentElement.clientWidth)
    );
};

/**
 * Fonction utilitaire pour obtenir les paramètres URL
 * @param {string} name - Nom du paramètre
 * @returns {string|null}
 */
const getURLParameter = (name) => {
    const urlParams = new URLSearchParams(window.location.search);
    return urlParams.get(name);
};

/**
 * Fonction utilitaire pour mettre à jour l'URL sans recharger la page
 * @param {string} url - Nouvelle URL
 */
const updateURL = (url) => {
    if (history.pushState) {
        history.pushState(null, null, url);
    }
};

// ===================================================
// GESTION DU MENU LATÉRAL
// ===================================================

/**
 * Classe pour gérer le menu latéral
 */
class SidebarManager {
    constructor() {
        this.sidebar = document.querySelector(CONFIG.SELECTORS.sidebar);
        this.navLinks = document.querySelectorAll(CONFIG.SELECTORS.navLinks);
        this.accordions = document.querySelectorAll(CONFIG.SELECTORS.accordions);
        this.searchInput = document.querySelector(CONFIG.SELECTORS.searchInput);

        this.init();
    }

    /**
     * Initialisation du gestionnaire de menu
     */
    init() {
        this.setupEventListeners();
        this.initializeActiveStates();
        this.setupKeyboardNavigation();
    }

    /**
     * Configuration des écouteurs d'événements
     */
    setupEventListeners() {
        // Gestion des clics sur les liens de navigation
        this.navLinks.forEach(link => {
            link.addEventListener('click', (e) => this.handleNavLinkClick(e, link));
        });

        // Gestion de la recherche
        if (this.searchInput) {
            this.searchInput.addEventListener('input', (e) => this.handleSearch(e));
            this.searchInput.addEventListener('keydown', (e) => this.handleSearchKeydown(e));
        }

        // Fermeture du menu sur mobile
        document.addEventListener('click', (e) => this.handleOutsideClick(e));

        // Gestion du redimensionnement
        window.addEventListener('resize', () => this.handleResize());
    }

    /**
     * Gestion des clics sur les liens de navigation
     */
    async handleNavLinkClick(event, link) {
        // Animation de feedback
        link.style.transform = 'scale(0.95)';
        await delay(150);
        link.style.transform = '';

        // Gestion des sections accordéon
        if (link.classList.contains('section-toggle')) {
            event.preventDefault();
            this.toggleAccordion(link);
            return;
        }

        // Gestion des liens de chapitre
        if (link.classList.contains('chapter-link')) {
            this.clearAllActiveStates();
            link.classList.add(CONFIG.CLASSES.active);

            // Fermeture automatique des autres sections
            this.closeOtherAccordions(link);
        }

        // Fermeture du menu mobile après clic
        if (window.innerWidth <= 768) {
            this.closeMobileMenu();
        }
    }

    /**
     * Basculement d'un accordéon
     */
    toggleAccordion(link) {
        const targetId = link.getAttribute('href')?.substring(1);
        if (!targetId) return;

        const target = document.getElementById(targetId);
        if (!target) return;

        const bsCollapse = bootstrap.Collapse.getInstance(target) || new bootstrap.Collapse(target, {
            toggle: false
        });

        if (target.classList.contains(CONFIG.CLASSES.show)) {
            bsCollapse.hide();
        } else {
            bsCollapse.show();
        }
    }

    /**
     * Fermeture des autres accordéons
     */
    closeOtherAccordions(activeLink) {
        const activeSection = activeLink.closest('.menu-section');
        if (!activeSection) return;

        const otherSections = document.querySelectorAll('.menu-section:not(.active)');
        otherSections.forEach(section => {
            const collapse = section.querySelector('.collapse');
            if (collapse && collapse.classList.contains(CONFIG.CLASSES.show)) {
                const bsCollapse = bootstrap.Collapse.getInstance(collapse);
                if (bsCollapse) bsCollapse.hide();
            }
        });
    }

    /**
     * Suppression de tous les états actifs
     */
    clearAllActiveStates() {
        this.navLinks.forEach(link => {
            link.classList.remove(CONFIG.CLASSES.active, 'clicked');
        });

        // Fermeture de tous les accordéons
        this.accordions.forEach(accordion => {
            const bsCollapse = bootstrap.Collapse.getInstance(accordion);
            if (bsCollapse) bsCollapse.hide();
        });

        // Réinitialisation des chevrons
        document.querySelectorAll('.chevron-icon').forEach(chevron => {
            chevron.classList.remove('bi-chevron-up');
            chevron.classList.add('bi-chevron-down');
        });
    }

    /**
     * Initialisation des états actifs basés sur l'URL actuelle
     */
    initializeActiveStates() {
        const currentPath = window.location.pathname;

        this.navLinks.forEach(link => {
            const href = link.getAttribute('href');
            if (href && currentPath.startsWith(href)) {
                link.classList.add(CONFIG.CLASSES.active);

                // Activation de la section parente pour les chapitres
                if (link.classList.contains('chapter-link')) {
                    const section = link.closest('.menu-section');
                    if (section) {
                        const collapse = section.querySelector('.collapse');
                        if (collapse) {
                            new bootstrap.Collapse(collapse, { show: true });
                        }
                    }
                }
            }
        });
    }

    /**
     * Gestion de la recherche dans le menu
     */
    handleSearch(event) {
        const searchTerm = event.target.value.toLowerCase();

        clearTimeout(appState.searchTimeout);
        appState.searchTimeout = setTimeout(() => {
            this.performSearch(searchTerm);
        }, CONFIG.SEARCH_DELAY);
    }

    /**
     * Exécution de la recherche
     */
    performSearch(searchTerm) {
        appState.currentSearchTerm = searchTerm;

        if (!searchTerm) {
            // Réaffichage de tous les éléments
            this.showAllMenuItems();
            return;
        }

        // Recherche dans les éléments du menu
        this.navLinks.forEach(link => {
            const text = link.textContent.toLowerCase();
            const isMatch = text.includes(searchTerm);

            if (isMatch) {
                link.style.display = 'block';
                link.classList.add('highlight');
            } else {
                link.style.display = 'none';
                link.classList.remove('highlight');
            }
        });

        // Gestion des sections accordéon
        document.querySelectorAll('.menu-section').forEach(section => {
            const sectionLinks = section.querySelectorAll('.nav-link');
            const hasVisibleLinks = Array.from(sectionLinks).some(link =>
                link.style.display !== 'none'
            );

            const toggle = section.querySelector('.section-toggle');
            const submenu = section.querySelector('.nav-submenu');

            if (hasVisibleLinks) {
                if (toggle) toggle.style.display = 'block';
                if (submenu) submenu.classList.add(CONFIG.CLASSES.show);
            } else {
                if (toggle) toggle.style.display = 'none';
                if (submenu) submenu.classList.remove(CONFIG.CLASSES.show);
            }
        });
    }

    /**
     * Affichage de tous les éléments du menu
     */
    showAllMenuItems() {
        this.navLinks.forEach(link => {
            link.style.display = 'block';
            link.classList.remove('highlight');
        });

        document.querySelectorAll('.section-toggle').forEach(toggle => {
            toggle.style.display = 'block';
        });
    }

    /**
     * Gestion des touches dans la recherche
     */
    handleSearchKeydown(event) {
        if (event.key === 'Escape') {
            this.searchInput.value = '';
            this.showAllMenuItems();
            this.searchInput.blur();
        }
    }

    /**
     * Gestion des clics en dehors du menu (mobile)
     */
    handleOutsideClick(event) {
        if (window.innerWidth <= 768 &&
            !this.sidebar.contains(event.target) &&
            !event.target.closest('.navbar-toggler')) {
            this.closeMobileMenu();
        }
    }

    /**
     * Gestion du redimensionnement de fenêtre
     */
    handleResize() {
        if (window.innerWidth > 768) {
            this.sidebar.style.transform = '';
            appState.menuOpen = false;
        }
    }

    /**
     * Fermeture du menu mobile
     */
    closeMobileMenu() {
        if (window.innerWidth <= 768) {
            this.sidebar.style.transform = 'translateX(-100%)';
            appState.menuOpen = false;
        }
    }

    /**
     * Configuration de la navigation au clavier
     */
    setupKeyboardNavigation() {
        document.addEventListener('keydown', (e) => {
            // Alt + M pour ouvrir/fermer le menu
            if (e.altKey && e.key === 'm') {
                e.preventDefault();
                this.toggleMobileMenu();
            }
        });
    }

    /**
     * Basculement du menu mobile
     */
    toggleMobileMenu() {
        if (window.innerWidth <= 768) {
            if (appState.menuOpen) {
                this.closeMobileMenu();
            } else {
                this.sidebar.style.transform = 'translateX(0)';
                appState.menuOpen = true;
            }
        }
    }
}

// ===================================================
// GESTION DES BOUTONS COPIER
// ===================================================

/**
 * Classe pour gérer les boutons copier
 */
class CopyManager {
    constructor() {
        this.copyButtons = document.querySelectorAll(CONFIG.SELECTORS.copyButtons);
        this.init();
    }

    /**
     * Initialisation du gestionnaire de copie
     */
    init() {
        this.createCopyButtons();
        this.setupEventListeners();
    }

    /**
     * Création des boutons copier pour tous les blocs de code
     */
    createCopyButtons() {
        const codeBlocks = document.querySelectorAll('pre');

        codeBlocks.forEach((pre, index) => {
            // Vérification si un bouton existe déjà
            if (pre.querySelector('.copy-button')) return;

            // Création du bouton
            const button = document.createElement('button');
            button.className = 'copy-button';
            button.innerHTML = '<i class="bi bi-clipboard"></i> Copier';
            button.setAttribute('data-index', index);

            // Ajout du bouton au bloc de code
            pre.style.position = 'relative';
            pre.appendChild(button);
        });

        // Mise à jour de la liste des boutons
        this.copyButtons = document.querySelectorAll(CONFIG.SELECTORS.copyButtons);
    }

    /**
     * Configuration des écouteurs d'événements
     */
    setupEventListeners() {
        this.copyButtons.forEach(button => {
            button.addEventListener('click', (e) => this.handleCopy(e, button));
        });
    }

    /**
     * Gestion de la copie
     */
    async handleCopy(event, button) {
        event.preventDefault();
        event.stopPropagation();

        const pre = button.closest('pre');
        if (!pre) return;

        const code = pre.textContent || pre.innerText;

        try {
            // Copie dans le presse-papiers
            await navigator.clipboard.writeText(code);

            // Feedback visuel
            this.showCopySuccess(button);

        } catch (error) {
            console.error('Erreur lors de la copie:', error);
            this.showCopyError(button);
        }
    }

    /**
     * Affichage du succès de copie
     */
    showCopySuccess(button) {
        const originalHTML = button.innerHTML;
        button.innerHTML = '<i class="bi bi-check"></i> Copié !';
        button.style.background = '#28a745';

        setTimeout(() => {
            button.innerHTML = originalHTML;
            button.style.background = '';
        }, 2000);
    }

    /**
     * Affichage de l'erreur de copie
     */
    showCopyError(button) {
        const originalHTML = button.innerHTML;
        button.innerHTML = '<i class="bi bi-x"></i> Erreur';
        button.style.background = '#dc3545';

        setTimeout(() => {
            button.innerHTML = originalHTML;
            button.style.background = '';
        }, 2000);
    }
}

// ===================================================
// GESTION DES ANIMATIONS ET EFFETS VISUELS
// ===================================================

/**
 * Classe pour gérer les animations et effets visuels
 */
class AnimationManager {
    constructor() {
        this.contentCards = document.querySelectorAll(CONFIG.SELECTORS.contentCards);
        this.init();
    }

    /**
     * Initialisation du gestionnaire d'animations
     */
    init() {
        this.setupScrollAnimations();
        this.setupHoverEffects();
    }

    /**
     * Configuration des animations au scroll
     */
    setupScrollAnimations() {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add(CONFIG.CLASSES.fadeIn);
                }
            });
        }, {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        });

        this.contentCards.forEach(card => {
            observer.observe(card);
        });
    }

    /**
     * Configuration des effets de survol
     */
    setupHoverEffects() {
        this.contentCards.forEach(card => {
            card.addEventListener('mouseenter', () => {
                card.style.transform = 'translateY(-5px)';
            });

            card.addEventListener('mouseleave', () => {
                card.style.transform = 'translateY(0)';
            });
        });
    }

    /**
     * Animation d'un élément spécifique
     */
    animateElement(element, animationClass) {
        element.classList.add(animationClass);
        element.addEventListener('animationend', () => {
            element.classList.remove(animationClass);
        }, { once: true });
    }
}

// ===================================================
// GESTION DU CONTENU ET DE LA NAVIGATION
// ===================================================

/**
 * Classe pour gérer le contenu et la navigation
 */
class ContentManager {
    constructor() {
        this.chapterContent = document.querySelector(CONFIG.SELECTORS.chapterContent);
        this.init();
    }

    /**
     * Initialisation du gestionnaire de contenu
     */
    init() {
        this.setupSmoothScrolling();
        this.setupCodeHighlighting();
        this.setupTableOfContents();
    }

    /**
     * Configuration du défilement fluide
     */
    setupSmoothScrolling() {
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', (e) => {
                e.preventDefault();
                const target = document.querySelector(anchor.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                }
            });
        });
    }

    /**
     * Configuration de la coloration syntaxique
     */
    setupCodeHighlighting() {
        // Prism.js est chargé via le template, on peut ajouter des configurations supplémentaires ici
        if (typeof Prism !== 'undefined') {
            Prism.highlightAll();
        }
    }

    /**
     * Création automatique de la table des matières
     */
    setupTableOfContents() {
        if (!this.chapterContent) return;

        const headings = this.chapterContent.querySelectorAll('h1, h2, h3, h4, h5, h6');
        if (headings.length < 3) return; // Pas besoin de TOC pour peu de titres

        this.createTableOfContents(headings);
    }

    /**
     * Création de la table des matières
     */
    createTableOfContents(headings) {
        const toc = document.createElement('nav');
        toc.className = 'table-of-contents';
        toc.innerHTML = '<h4>Sommaire</h4><ul></ul>';

        const tocList = toc.querySelector('ul');

        headings.forEach((heading, index) => {
            const level = parseInt(heading.tagName.charAt(1));
            const text = heading.textContent;
            const id = `heading-${index}`;

            // Ajout d'un ID au titre
            heading.id = id;

            // Création de l'élément de la TOC
            const li = document.createElement('li');
            li.style.marginLeft = `${(level - 1) * 20}px`;
            li.innerHTML = `<a href="#${id}">${text}</a>`;

            tocList.appendChild(li);
        });

        // Insertion de la TOC au début du contenu
        if (this.chapterContent.firstChild) {
            this.chapterContent.insertBefore(toc, this.chapterContent.firstChild);
        }
    }
}

// ===================================================
// GESTION DES PERFORMANCES
// ===================================================

/**
 * Classe pour optimiser les performances
 */
class PerformanceManager {
    constructor() {
        this.init();
    }

    /**
     * Initialisation du gestionnaire de performance
     */
    init() {
        this.setupLazyLoading();
        this.setupDebouncedResize();
        this.monitorPerformance();
    }

    /**
     * Configuration du chargement paresseux
     */
    setupLazyLoading() {
        const images = document.querySelectorAll('img[data-src]');
        const imageObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    img.src = img.dataset.src;
                    img.classList.remove('lazy');
                    imageObserver.unobserve(img);
                }
            });
        });

        images.forEach(img => imageObserver.observe(img));
    }

    /**
     * Configuration du redimensionnement avec debounce
     */
    setupDebouncedResize() {
        let resizeTimeout;
        window.addEventListener('resize', () => {
            clearTimeout(resizeTimeout);
            resizeTimeout = setTimeout(() => {
                // Actions à effectuer après redimensionnement
                console.log('Fenêtre redimensionnée');
            }, 250);
        });
    }

    /**
     * Surveillance des performances
     */
    monitorPerformance() {
        if ('performance' in window && 'getEntriesByType' in performance) {
            window.addEventListener('load', () => {
                const perfData = performance.getEntriesByType('navigation')[0];
                console.log('Temps de chargement:', perfData.loadEventEnd - perfData.fetchStart, 'ms');
            });
        }
    }
}

// ===================================================
// INITIALISATION DE L'APPLICATION
// ===================================================

/**
 * Fonction d'initialisation principale
 */
function initApp() {
    console.log('🚀 Initialisation de l\'application Livre NumPy...');

    // Vérification du support des APIs modernes
    if (!document.querySelector || !window.addEventListener) {
        console.error('❌ Navigateur non supporté');
        return;
    }

    try {
        // Initialisation des gestionnaires
        const sidebarManager = new SidebarManager();
        const copyManager = new CopyManager();
        const animationManager = new AnimationManager();
        const contentManager = new ContentManager();
        const performanceManager = new PerformanceManager();

        console.log('✅ Application initialisée avec succès');

        // Exposition des gestionnaires pour le débogage (en développement)
        if (window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1') {
            window.appManagers = {
                sidebar: sidebarManager,
                copy: copyManager,
                animation: animationManager,
                content: contentManager,
                performance: performanceManager
            };
        }

    } catch (error) {
        console.error('❌ Erreur lors de l\'initialisation:', error);
    }
}

// ===================================================
// GESTION DES ERREURS
// ===================================================

/**
 * Gestionnaire d'erreurs global
 */
window.addEventListener('error', (event) => {
    console.error('Erreur JavaScript:', event.error);
    // Ici, on pourrait envoyer les erreurs à un service de monitoring
});

/**
 * Gestionnaire d'erreurs de promesse non gérée
 */
window.addEventListener('unhandledrejection', (event) => {
    console.error('Promesse rejetée non gérée:', event.reason);
});

// ===================================================
// POINT D'ENTRÉE
// ===================================================

// Initialisation quand le DOM est prêt
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initApp);
} else {
    initApp();
}

// Export pour les modules (si nécessaire)
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        SidebarManager,
        CopyManager,
        AnimationManager,
        ContentManager,
        PerformanceManager
    };
}
