/**
 * Gestion simplifiée du menu latéral NumPy Book
 * Version simplifiée pour éviter les conflits JavaScript
 */

document.addEventListener('DOMContentLoaded', function() {
    console.log('🚀 Menu JavaScript chargé - Version simplifiée');

    // === GESTION DES ACCORDÉONS ===
    const collapseElements = document.querySelectorAll('.sidebar .collapse');

    collapseElements.forEach(collapse => {
        // Fermer les autres accordéons quand un s'ouvre
        collapse.addEventListener('show.bs.collapse', function() {
            console.log('📂 Accordéon ouvert:', this.id);

            collapseElements.forEach(otherCollapse => {
                if (otherCollapse !== this && otherCollapse.classList.contains('show')) {
                    const bsOtherCollapse = bootstrap.Collapse.getInstance(otherCollapse);
                    if (bsOtherCollapse) {
                        bsOtherCollapse.hide();
                    }
                }
            });
        });

        // Gérer les chevrons
        collapse.addEventListener('show.bs.collapse', function() {
            const toggle = document.querySelector(`[href="#${this.id}"]`);
            if (toggle) {
                const chevron = toggle.querySelector('.chevron-icon');
                if (chevron) {
                    chevron.classList.remove('bi-chevron-down');
                    chevron.classList.add('bi-chevron-up');
                }
            }
        });

        collapse.addEventListener('hide.bs.collapse', function() {
            const toggle = document.querySelector(`[href="#${this.id}"]`);
            if (toggle) {
                const chevron = toggle.querySelector('.chevron-icon');
                if (chevron) {
                    chevron.classList.remove('bi-chevron-up');
                    chevron.classList.add('bi-chevron-down');
                }
            }
        });
    });

    // === GESTION DES LIENS ACTIFS ===
    const navLinks = document.querySelectorAll('.sidebar .nav-link');

    // Fonction simple pour gérer les clics
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            console.log('🖱️ Clic sur:', this.textContent.trim());

            // Ne pas traiter les liens qui ouvrent des accordéons
            if (this.hasAttribute('data-bs-toggle')) {
                return;
            }

            // Supprimer tous les états actifs
            navLinks.forEach(l => l.classList.remove('active'));

            // Activer ce lien
            this.classList.add('active');
        });
    });

    // === INITIALISATION DE L'ÉTAT ACTIF ===
    function setActiveLink() {
        const currentPath = window.location.pathname;
        console.log('📍 URL actuelle:', currentPath);

        navLinks.forEach(link => {
            const href = link.getAttribute('href');
            if (href && (href === currentPath || currentPath.startsWith(href))) {
                link.classList.add('active');
                console.log('✅ Lien actif trouvé:', link.textContent.trim());

                // Ouvrir l'accordéon parent si c'est un chapitre
                if (link.classList.contains('chapter-link')) {
                    const section = link.closest('.menu-section');
                    if (section) {
                        const collapse = section.querySelector('.collapse');
                        if (collapse && !collapse.classList.contains('show')) {
                            const bsCollapse = new bootstrap.Collapse(collapse, {
                                show: true
                            });
                        }
                    }
                }
            }
        });
    }

    // Initialiser au chargement
    setActiveLink();

    // === GESTION DU SMOOTH SCROLL ===
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    console.log('✅ Menu initialisé avec succès');
});
