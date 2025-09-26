/**
 * ANIMATIONS JAVASCRIPT POUR L'APPLICATION LIVRE NUMPY
 * Gestion des animations et transitions fluides
 */

/**
 * Classe pour gérer les animations d'entrée
 */
class EntranceAnimations {
    constructor() {
        this.observer = null;
        this.init();
    }

    /**
     * Initialisation des animations d'entrée
     */
    init() {
        this.setupIntersectionObserver();
        this.animateElementsOnLoad();
    }

    /**
     * Configuration de l'observateur d'intersection
     */
    setupIntersectionObserver() {
        const options = {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        };

        this.observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    this.animateElement(entry.target);
                }
            });
        }, options);

        // Observation des éléments animables
        document.querySelectorAll('.animate-on-scroll').forEach(el => {
            this.observer.observe(el);
        });
    }

    /**
     * Animation d'un élément spécifique
     */
    animateElement(element) {
        const animationType = element.dataset.animation || 'fadeInUp';

        // Ajout de la classe d'animation
        element.classList.add('animate__animated', `animate__${animationType}`);

        // Supprime l'observation après animation
        this.observer.unobserve(element);

        // Nettoyage après l'animation
        element.addEventListener('animationend', () => {
            element.classList.remove('animate__animated', `animate__${animationType}`);
        }, { once: true });
    }

    /**
     * Animation des éléments au chargement de la page
     */
    animateElementsOnLoad() {
        // Animation du titre principal
        const mainTitle = document.querySelector('h1');
        if (mainTitle) {
            setTimeout(() => {
                mainTitle.classList.add('animate__animated', 'animate__fadeInDown');
            }, 200);
        }

        // Animation des cartes de contenu
        const contentCards = document.querySelectorAll('.content-card');
        contentCards.forEach((card, index) => {
            setTimeout(() => {
                card.classList.add('animate__animated', 'animate__fadeInUp');
            }, 300 + (index * 100));
        });

        // Animation de la sidebar
        const sidebar = document.querySelector('.sidebar');
        if (sidebar) {
            setTimeout(() => {
                sidebar.classList.add('animate__animated', 'animate__slideInLeft');
            }, 100);
        }
    }
}

/**
 * Classe pour gérer les animations de chargement
 */
class LoadingAnimations {
    constructor() {
        this.loadingElements = document.querySelectorAll('.loading');
        this.init();
    }

    /**
     * Initialisation des animations de chargement
     */
    init() {
        this.loadingElements.forEach(el => {
            this.createLoadingAnimation(el);
        });
    }

    /**
     * Création d'une animation de chargement
     */
    createLoadingAnimation(element) {
        const loader = document.createElement('div');
        loader.className = 'loading-spinner';
        loader.innerHTML = `
            <div class="spinner-border text-primary" role="status">
                <span class="visually-hidden">Chargement...</span>
            </div>
        `;

        element.appendChild(loader);

        // Simulation de chargement (à remplacer par la vraie logique)
        setTimeout(() => {
            loader.remove();
            element.classList.remove('loading');
            element.classList.add('loaded');
        }, 2000);
    }

    /**
     * Animation de chargement pour les requêtes AJAX
     */
    showLoading(element, message = 'Chargement...') {
        element.innerHTML = `
            <div class="d-flex justify-content-center align-items-center p-4">
                <div class="spinner-border text-primary me-3" role="status">
                    <span class="visually-hidden">${message}</span>
                </div>
                <span>${message}</span>
            </div>
        `;
    }

    /**
     * Masquage de l'animation de chargement
     */
    hideLoading(element) {
        const spinner = element.querySelector('.spinner-border');
        if (spinner) {
            spinner.remove();
        }
    }
}

/**
 * Classe pour gérer les animations de feedback utilisateur
 */
class FeedbackAnimations {
    constructor() {
        this.init();
    }

    /**
     * Initialisation des animations de feedback
     */
    init() {
        this.setupButtonAnimations();
        this.setupFormAnimations();
    }

    /**
     * Configuration des animations de boutons
     */
    setupButtonAnimations() {
        document.addEventListener('click', (e) => {
            const button = e.target.closest('button, .btn');
            if (button && !button.classList.contains('no-animation')) {
                this.animateButtonClick(button);
            }
        });
    }

    /**
     * Animation de clic sur bouton
     */
    animateButtonClick(button) {
        button.style.transform = 'scale(0.95)';
        button.style.transition = 'transform 0.1s ease';

        setTimeout(() => {
            button.style.transform = 'scale(1)';
        }, 100);
    }

    /**
     * Configuration des animations de formulaires
     */
    setupFormAnimations() {
        const inputs = document.querySelectorAll('input, textarea, select');

        inputs.forEach(input => {
            input.addEventListener('focus', () => this.animateInputFocus(input));
            input.addEventListener('blur', () => this.animateInputBlur(input));
        });
    }

    /**
     * Animation de focus sur input
     */
    animateInputFocus(input) {
        const label = input.previousElementSibling;
        if (label && label.tagName === 'LABEL') {
            label.style.color = 'var(--accent-color)';
            label.style.transform = 'translateY(-2px)';
            label.style.transition = 'all 0.3s ease';
        }

        input.style.borderColor = 'var(--accent-color)';
        input.style.boxShadow = '0 0 0 2px rgba(233, 69, 96, 0.2)';
    }

    /**
     * Animation de blur sur input
     */
    animateInputBlur(input) {
        const label = input.previousElementSibling;
        if (label && label.tagName === 'LABEL') {
            label.style.color = '';
            label.style.transform = '';
        }

        input.style.borderColor = '';
        input.style.boxShadow = '';
    }

    /**
     * Animation de succès
     */
    showSuccess(element, message = 'Succès !') {
        this.showToast(element, message, 'success');
    }

    /**
     * Animation d'erreur
     */
    showError(element, message = 'Erreur !') {
        this.showToast(element, message, 'error');
    }

    /**
     * Animation d'information
     */
    showInfo(element, message = 'Information') {
        this.showToast(element, message, 'info');
    }

    /**
     * Affichage d'un toast
     */
    showToast(element, message, type) {
        const toast = document.createElement('div');
        toast.className = `toast toast-${type} animate__animated animate__fadeInRight`;
        toast.innerHTML = `
            <div class="toast-body">
                <i class="bi ${this.getToastIcon(type)} me-2"></i>
                ${message}
            </div>
        `;

        // Positionnement
        toast.style.position = 'fixed';
        toast.style.top = '20px';
        toast.style.right = '20px';
        toast.style.zIndex = '9999';
        toast.style.minWidth = '300px';

        document.body.appendChild(toast);

        // Auto-suppression après 3 secondes
        setTimeout(() => {
            toast.classList.remove('animate__fadeInRight');
            toast.classList.add('animate__fadeOutRight');

            setTimeout(() => {
                toast.remove();
            }, 300);
        }, 3000);
    }

    /**
     * Récupération de l'icône selon le type de toast
     */
    getToastIcon(type) {
        const icons = {
            success: 'bi-check-circle-fill text-success',
            error: 'bi-x-circle-fill text-danger',
            info: 'bi-info-circle-fill text-info',
            warning: 'bi-exclamation-triangle-fill text-warning'
        };
        return icons[type] || icons.info;
    }
}

/**
 * Classe pour gérer les animations de progression
 */
class ProgressAnimations {
    constructor() {
        this.progressBars = document.querySelectorAll('.progress-bar');
        this.init();
    }

    /**
     * Initialisation des animations de progression
     */
    init() {
        this.progressBars.forEach(bar => {
            this.animateProgressBar(bar);
        });
    }

    /**
     * Animation d'une barre de progression
     */
    animateProgressBar(progressBar) {
        const targetWidth = progressBar.dataset.width || progressBar.style.width || '0%';
        const duration = parseInt(progressBar.dataset.duration) || 1000;

        // Animation fluide
        progressBar.style.width = '0%';
        progressBar.style.transition = `width ${duration}ms ease-out`;

        setTimeout(() => {
            progressBar.style.width = targetWidth;
        }, 100);
    }

    /**
     * Animation de compteur numérique
     */
    animateCounter(element, targetValue, duration = 2000) {
        const startValue = 0;
        const startTime = performance.now();

        const animate = (currentTime) => {
            const elapsed = currentTime - startTime;
            const progress = Math.min(elapsed / duration, 1);

            // Fonction d'easing (ease-out)
            const easedProgress = 1 - Math.pow(1 - progress, 3);

            const currentValue = Math.floor(startValue + (targetValue - startValue) * easedProgress);
            element.textContent = this.formatNumber(currentValue);

            if (progress < 1) {
                requestAnimationFrame(animate);
            }
        };

        requestAnimationFrame(animate);
    }

    /**
     * Formatage d'un nombre avec séparateurs de milliers
     */
    formatNumber(num) {
        return num.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ' ');
    }

    /**
     * Animation de lecture de chapitre
     */
    animateChapterProgress(chapterElement, progress = 0) {
        const progressBar = chapterElement.querySelector('.chapter-progress');
        if (!progressBar) return;

        progressBar.style.width = '0%';

        setTimeout(() => {
            progressBar.style.transition = 'width 1s ease-out';
            progressBar.style.width = `${progress}%`;
        }, 200);
    }
}

/**
 * Classe pour gérer les animations de particules
 */
class ParticleAnimations {
    constructor() {
        this.canvas = null;
        this.ctx = null;
        this.particles = [];
        this.animationId = null;
    }

    /**
     * Initialisation des particules
     */
    init() {
        this.createCanvas();
        this.createParticles();
        this.animate();
    }

    /**
     * Création du canvas pour les particules
     */
    createCanvas() {
        this.canvas = document.createElement('canvas');
        this.canvas.style.position = 'fixed';
        this.canvas.style.top = '0';
        this.canvas.style.left = '0';
        this.canvas.style.width = '100%';
        this.canvas.style.height = '100%';
        this.canvas.style.pointerEvents = 'none';
        this.canvas.style.zIndex = '1';

        document.body.appendChild(this.canvas);

        this.ctx = this.canvas.getContext('2d');
        this.resizeCanvas();
    }

    /**
     * Redimensionnement du canvas
     */
    resizeCanvas() {
        this.canvas.width = window.innerWidth;
        this.canvas.height = window.innerHeight;
    }

    /**
     * Création des particules
     */
    createParticles() {
        const particleCount = 50;

        for (let i = 0; i < particleCount; i++) {
            this.particles.push({
                x: Math.random() * this.canvas.width,
                y: Math.random() * this.canvas.height,
                vx: (Math.random() - 0.5) * 2,
                vy: (Math.random() - 0.5) * 2,
                size: Math.random() * 3 + 1,
                opacity: Math.random() * 0.5 + 0.2,
                color: this.getRandomColor()
            });
        }
    }

    /**
     * Génération d'une couleur aléatoire
     */
    getRandomColor() {
        const colors = [
            'rgba(233, 69, 96, 0.6)',   // Accent color
            'rgba(23, 162, 184, 0.6)',  // Info color
            'rgba(40, 167, 69, 0.6)',   // Success color
            'rgba(255, 193, 7, 0.6)'    // Warning color
        ];
        return colors[Math.floor(Math.random() * colors.length)];
    }

    /**
     * Animation des particules
     */
    animate() {
        this.ctx.clearRect(0, 0, this.canvas.width, this.canvas.height);

        this.particles.forEach(particle => {
            // Mise à jour de la position
            particle.x += particle.vx;
            particle.y += particle.vy;

            // Rebond sur les bords
            if (particle.x < 0 || particle.x > this.canvas.width) {
                particle.vx *= -1;
            }
            if (particle.y < 0 || particle.y > this.canvas.height) {
                particle.vy *= -1;
            }

            // Dessin de la particule
            this.ctx.beginPath();
            this.ctx.arc(particle.x, particle.y, particle.size, 0, Math.PI * 2);
            this.ctx.fillStyle = particle.color;
            this.ctx.globalAlpha = particle.opacity;
            this.ctx.fill();
        });

        this.animationId = requestAnimationFrame(() => this.animate());
    }

    /**
     * Arrêt de l'animation
     */
    stop() {
        if (this.animationId) {
            cancelAnimationFrame(this.animationId);
        }
        if (this.canvas) {
            this.canvas.remove();
        }
    }
}

/**
 * Classe principale pour gérer toutes les animations
 */
class AnimationManager {
    constructor() {
        this.entrance = new EntranceAnimations();
        this.loading = new LoadingAnimations();
        this.feedback = new FeedbackAnimations();
        this.progress = new ProgressAnimations();
        this.particles = new ParticleAnimations();

        this.init();
    }

    /**
     * Initialisation du gestionnaire d'animations
     */
    init() {
        // Démarrage des animations selon les préférences utilisateur
        if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
            // this.particles.init(); // Désactivé par défaut pour les performances
        }

        console.log('🎬 Gestionnaire d\'animations initialisé');
    }

    /**
     * Animation personnalisée
     */
    animate(element, animation, duration = 1000) {
        return new Promise(resolve => {
            element.style.animation = `${animation} ${duration}ms ease-out`;

            element.addEventListener('animationend', () => {
                element.style.animation = '';
                resolve();
            }, { once: true });
        });
    }
}

// ===================================================
// ANIMATIONS CSS ADDITIONNELLES
// ===================================================

// Injection de styles CSS pour les animations
const animationStyles = `
<style>
/* Animations Animate.css-like */
@keyframes fadeInUp {
    from {
        opacity: 0;
        transform: translateY(30px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes fadeInDown {
    from {
        opacity: 0;
        transform: translateY(-30px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes slideInLeft {
    from {
        opacity: 0;
        transform: translateX(-30px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}

@keyframes fadeInRight {
    from {
        opacity: 0;
        transform: translateX(30px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}

@keyframes fadeOutRight {
    from {
        opacity: 1;
        transform: translateX(0);
    }
    to {
        opacity: 0;
        transform: translateX(30px);
    }
}

@keyframes pulse {
    0%, 100% {
        transform: scale(1);
    }
    50% {
        transform: scale(1.05);
    }
}

@keyframes bounce {
    0%, 20%, 53%, 80%, 100% {
        transform: translateY(0);
    }
    40%, 43% {
        transform: translateY(-30px);
    }
    70% {
        transform: translateY(-15px);
    }
    90% {
        transform: translateY(-4px);
    }
}

/* Classes d'animation */
.animate__animated {
    animation-fill-mode: both;
}

.animate__fadeInUp {
    animation-name: fadeInUp;
}

.animate__fadeInDown {
    animation-name: fadeInDown;
}

.animate__slideInLeft {
    animation-name: slideInLeft;
}

.animate__fadeInRight {
    animation-name: fadeInRight;
}

.animate__fadeOutRight {
    animation-name: fadeOutRight;
}

.animate__pulse {
    animation-name: pulse;
}

.animate__bounce {
    animation-name: bounce;
}

/* Durées d'animation */
.animate__fast {
    animation-duration: 0.3s;
}

.animate__slow {
    animation-duration: 2s;
}

/* Délais d'animation */
.animate__delay-1s {
    animation-delay: 1s;
}

.animate__delay-2s {
    animation-delay: 2s;
}

/* Animations infinies */
.animate__infinite {
    animation-iteration-count: infinite;
}

/* Toasts */
.toast {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: var(--border-radius);
    box-shadow: var(--box-shadow);
    margin-bottom: var(--spacing-sm);
}

.toast-success {
    border-left-color: var(--text-light);
}

.toast-error {
    border-left-color: #dc3545;
}

.toast-info {
    border-left-color: #17a2b8;
}

.toast-warning {
    border-left-color: #ffc107;
}

/* Spinner de chargement */
.loading-spinner {
    display: flex;
    justify-content: center;
    align-items: center;
    padding: var(--spacing-xl);
}

.spinner-border {
    width: 2rem;
    height: 2rem;
}

/* État loaded */
.loaded {
    animation: fadeInUp 0.5s ease-out;
}
</style>
`;

// Injection des styles dans le head
document.addEventListener('DOMContentLoaded', () => {
    document.head.insertAdjacentHTML('beforeend', animationStyles);
});

// ===================================================
// EXPOSITION GLOBALE
// ===================================================

// Exposition pour utilisation globale
window.AnimationManager = AnimationManager;
window.EntranceAnimations = EntranceAnimations;
window.LoadingAnimations = LoadingAnimations;
window.FeedbackAnimations = FeedbackAnimations;
window.ProgressAnimations = ProgressAnimations;
window.ParticleAnimations = ParticleAnimations;

// Initialisation automatique
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => {
        window.animations = new AnimationManager();
    });
} else {
    window.animations = new AnimationManager();
}
