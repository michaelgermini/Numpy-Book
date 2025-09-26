/**
 * UTILITAIRES JAVASCRIPT POUR L'APPLICATION LIVRE NUMPY
 * Fonctions helper et utilitaires généraux
 */

/**
 * Fonctions mathématiques utilitaires
 */
const MathUtils = {
    /**
     * Arrondit un nombre à un nombre donné de décimales
     * @param {number} num - Nombre à arrondir
     * @param {number} decimals - Nombre de décimales
     * @returns {number}
     */
    roundToDecimals(num, decimals = 2) {
        return Number(Math.round(num + 'e' + decimals) + 'e-' + decimals);
    },

    /**
     * Génère un nombre aléatoire entre min et max
     * @param {number} min - Valeur minimale
     * @param {number} max - Valeur maximale
     * @returns {number}
     */
    randomBetween(min, max) {
        return Math.random() * (max - min) + min;
    },

    /**
     * Calcule le pourcentage d'un nombre
     * @param {number} value - Valeur
     * @param {number} total - Total
     * @returns {number} Pourcentage
     */
    percentage(value, total) {
        return total === 0 ? 0 : (value / total) * 100;
    },

    /**
     * Formate un nombre en notation scientifique
     * @param {number} num - Nombre à formater
     * @returns {string}
     */
    toScientific(num) {
        return num.toExponential(2);
    }
};

/**
 * Fonctions de manipulation de chaînes
 */
const StringUtils = {
    /**
     * Tronque une chaîne à une longueur donnée
     * @param {string} str - Chaîne à tronquer
     * @param {number} maxLength - Longueur maximale
     * @returns {string}
     */
    truncate(str, maxLength = 50) {
        return str.length > maxLength ? str.substring(0, maxLength) + '...' : str;
    },

    /**
     * Convertit une chaîne en slug URL
     * @param {string} str - Chaîne à convertir
     * @returns {string}
     */
    slugify(str) {
        return str
            .toLowerCase()
            .replace(/[^\w\s-]/g, '')
            .replace(/[\s_-]+/g, '-')
            .replace(/^-+|-+$/g, '');
    },

    /**
     * Met en forme un titre (Première Lettre De Chaque Mot En Majuscule)
     * @param {string} str - Chaîne à formater
     * @returns {string}
     */
    titleCase(str) {
        return str.replace(/\w\S*/g, (txt) =>
            txt.charAt(0).toUpperCase() + txt.substr(1).toLowerCase()
        );
    },

    /**
     * Compte les mots dans une chaîne
     * @param {string} str - Chaîne à analyser
     * @returns {number}
     */
    wordCount(str) {
        return str.trim().split(/\s+/).length;
    }
};

/**
 * Fonctions de manipulation de tableaux
 */
const ArrayUtils = {
    /**
     * Mélange un tableau (algorithme Fisher-Yates)
     * @param {Array} array - Tableau à mélanger
     * @returns {Array}
     */
    shuffle(array) {
        const shuffled = [...array];
        for (let i = shuffled.length - 1; i > 0; i--) {
            const j = Math.floor(Math.random() * (i + 1));
            [shuffled[i], shuffled[j]] = [shuffled[j], shuffled[i]];
        }
        return shuffled;
    },

    /**
     * Supprime les doublons d'un tableau
     * @param {Array} array - Tableau à nettoyer
     * @returns {Array}
     */
    unique(array) {
        return [...new Set(array)];
    },

    /**
     * Divise un tableau en chunks de taille donnée
     * @param {Array} array - Tableau à diviser
     * @param {number} size - Taille des chunks
     * @returns {Array}
     */
    chunk(array, size) {
        const chunks = [];
        for (let i = 0; i < array.length; i += size) {
            chunks.push(array.slice(i, i + size));
        }
        return chunks;
    },

    /**
     * Trouve l'élément le plus fréquent dans un tableau
     * @param {Array} array - Tableau à analyser
     * @returns {*} Élément le plus fréquent
     */
    mostFrequent(array) {
        const frequency = {};
        let maxFreq = 0;
        let mostFrequentItem = null;

        array.forEach(item => {
            frequency[item] = (frequency[item] || 0) + 1;
            if (frequency[item] > maxFreq) {
                maxFreq = frequency[item];
                mostFrequentItem = item;
            }
        });

        return mostFrequentItem;
    }
};

/**
 * Fonctions de manipulation du DOM
 */
const DOMUtils = {
    /**
     * Crée un élément HTML avec des attributs
     * @param {string} tag - Tag HTML
     * @param {Object} attributes - Attributs à définir
     * @param {string} textContent - Contenu texte
     * @returns {Element}
     */
    createElement(tag, attributes = {}, textContent = '') {
        const element = document.createElement(tag);

        Object.keys(attributes).forEach(key => {
            element.setAttribute(key, attributes[key]);
        });

        if (textContent) {
            element.textContent = textContent;
        }

        return element;
    },

    /**
     * Ajoute plusieurs classes à un élément
     * @param {Element} element - Élément cible
     * @param {string[]} classes - Classes à ajouter
     */
    addClasses(element, classes) {
        classes.forEach(className => element.classList.add(className));
    },

    /**
     * Supprime plusieurs classes d'un élément
     * @param {Element} element - Élément cible
     * @param {string[]} classes - Classes à supprimer
     */
    removeClasses(element, classes) {
        classes.forEach(className => element.classList.remove(className));
    },

    /**
     * Bascule une classe sur un élément
     * @param {Element} element - Élément cible
     * @param {string} className - Classe à basculer
     * @param {boolean} force - Force l'état (optionnel)
     */
    toggleClass(element, className, force) {
        element.classList.toggle(className, force);
    },

    /**
     * Vérifie si un élément a une classe
     * @param {Element} element - Élément à vérifier
     * @param {string} className - Classe à vérifier
     * @returns {boolean}
     */
    hasClass(element, className) {
        return element.classList.contains(className);
    },

    /**
     * Trouve le parent le plus proche avec une classe donnée
     * @param {Element} element - Élément de départ
     * @param {string} className - Classe recherchée
     * @returns {Element|null}
     */
    findParentWithClass(element, className) {
        let current = element.parentElement;
        while (current && !current.classList.contains(className)) {
            current = current.parentElement;
        }
        return current;
    }
};

/**
 * Fonctions de gestion du temps et des dates
 */
const TimeUtils = {
    /**
     * Formate une durée en millisecondes
     * @param {number} ms - Durée en millisecondes
     * @returns {string}
     */
    formatDuration(ms) {
        if (ms < 1000) return `${ms}ms`;
        if (ms < 60000) return `${(ms / 1000).toFixed(1)}s`;
        if (ms < 3600000) return `${(ms / 60000).toFixed(1)}min`;
        return `${(ms / 3600000).toFixed(1)}h`;
    },

    /**
     * Calcule le temps écoulé depuis une date
     * @param {Date} date - Date de référence
     * @returns {string}
     */
    timeAgo(date) {
        const now = new Date();
        const diffMs = now - date;
        const diffDays = Math.floor(diffMs / (1000 * 60 * 60 * 24));

        if (diffDays === 0) return "Aujourd'hui";
        if (diffDays === 1) return "Hier";
        if (diffDays < 7) return `Il y a ${diffDays} jours`;
        if (diffDays < 30) return `Il y a ${Math.floor(diffDays / 7)} semaines`;
        if (diffDays < 365) return `Il y a ${Math.floor(diffDays / 30)} mois`;

        return `Il y a ${Math.floor(diffDays / 365)} ans`;
    },

    /**
     * Formate une date en français
     * @param {Date} date - Date à formater
     * @returns {string}
     */
    formatDateFR(date) {
        return date.toLocaleDateString('fr-FR', {
            year: 'numeric',
            month: 'long',
            day: 'numeric'
        });
    }
};

/**
 * Fonctions de validation
 */
const ValidationUtils = {
    /**
     * Valide une adresse email
     * @param {string} email - Email à valider
     * @returns {boolean}
     */
    isValidEmail(email) {
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return emailRegex.test(email);
    },

    /**
     * Valide un numéro de téléphone français
     * @param {string} phone - Numéro à valider
     * @returns {boolean}
     */
    isValidPhoneFR(phone) {
        const phoneRegex = /^(?:(?:\+|00)33|0)\s*[1-9](?:[\s.-]*\d{2}){4}$/;
        return phoneRegex.test(phone);
    },

    /**
     * Valide un code postal français
     * @param {string} code - Code postal à valider
     * @returns {boolean}
     */
    isValidPostalCodeFR(code) {
        const postalRegex = /^\d{5}$/;
        return postalRegex.test(code);
    },

    /**
     * Valide qu'une chaîne n'est pas vide
     * @param {string} str - Chaîne à valider
     * @returns {boolean}
     */
    isNotEmpty(str) {
        return str && str.trim().length > 0;
    }
};

/**
 * Fonctions de stockage local
 */
const StorageUtils = {
    /**
     * Stocke une valeur dans le localStorage
     * @param {string} key - Clé
     * @param {*} value - Valeur à stocker
     */
    setItem(key, value) {
        try {
            const serializedValue = JSON.stringify(value);
            localStorage.setItem(key, serializedValue);
        } catch (error) {
            console.error('Erreur lors du stockage:', error);
        }
    },

    /**
     * Récupère une valeur du localStorage
     * @param {string} key - Clé
     * @param {*} defaultValue - Valeur par défaut
     * @returns {*}
     */
    getItem(key, defaultValue = null) {
        try {
            const item = localStorage.getItem(key);
            return item ? JSON.parse(item) : defaultValue;
        } catch (error) {
            console.error('Erreur lors de la récupération:', error);
            return defaultValue;
        }
    },

    /**
     * Supprime une valeur du localStorage
     * @param {string} key - Clé à supprimer
     */
    removeItem(key) {
        try {
            localStorage.removeItem(key);
        } catch (error) {
            console.error('Erreur lors de la suppression:', error);
        }
    },

    /**
     * Vide complètement le localStorage
     */
    clear() {
        try {
            localStorage.clear();
        } catch (error) {
            console.error('Erreur lors du vidage:', error);
        }
    }
};

/**
 * Fonctions AJAX/Fetch
 */
const HttpUtils = {
    /**
     * Effectue une requête GET
     * @param {string} url - URL de destination
     * @param {Object} options - Options de la requête
     * @returns {Promise}
     */
    async get(url, options = {}) {
        const config = {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            },
            ...options
        };

        try {
            const response = await fetch(url, config);
            return await response.json();
        } catch (error) {
            console.error('Erreur GET:', error);
            throw error;
        }
    },

    /**
     * Effectue une requête POST
     * @param {string} url - URL de destination
     * @param {Object} data - Données à envoyer
     * @param {Object} options - Options de la requête
     * @returns {Promise}
     */
    async post(url, data, options = {}) {
        const config = {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            },
            body: JSON.stringify(data),
            ...options
        };

        try {
            const response = await fetch(url, config);
            return await response.json();
        } catch (error) {
            console.error('Erreur POST:', error);
            throw error;
        }
    }
};

/**
 * Fonctions de débogage et développement
 */
const DebugUtils = {
    /**
     * Log formaté pour le développement
     * @param {string} message - Message à logger
     * @param {*} data - Données supplémentaires
     */
    log(message, data = null) {
        const timestamp = new Date().toLocaleTimeString();
        console.log(`[${timestamp}] ${message}`, data || '');
    },

    /**
     * Log d'erreur formaté
     * @param {string} message - Message d'erreur
     * @param {*} error - Objet d'erreur
     */
    error(message, error = null) {
        const timestamp = new Date().toLocaleTimeString();
        console.error(`[${timestamp}] ❌ ${message}`, error || '');
    },

    /**
     * Log de succès formaté
     * @param {string} message - Message de succès
     */
    success(message) {
        const timestamp = new Date().toLocaleTimeString();
        console.log(`[${timestamp}] ✅ ${message}`);
    },

    /**
     * Mesure les performances d'une fonction
     * @param {Function} fn - Fonction à mesurer
     * @param {string} label - Label pour les logs
     * @returns {*} Résultat de la fonction
     */
    timeFunction(fn, label = 'Function') {
        const start = performance.now();
        const result = fn();
        const end = performance.now();
        this.log(`${label} exécutée en ${(end - start).toFixed(2)}ms`);
        return result;
    }
};

// ===================================================
// EXPOSITION DES UTILITAIRES
// ===================================================

// Exposition globale pour utilisation dans la console de développement
if (typeof window !== 'undefined') {
    window.MathUtils = MathUtils;
    window.StringUtils = StringUtils;
    window.ArrayUtils = ArrayUtils;
    window.DOMUtils = DOMUtils;
    window.TimeUtils = TimeUtils;
    window.ValidationUtils = ValidationUtils;
    window.StorageUtils = StorageUtils;
    window.HttpUtils = HttpUtils;
    window.DebugUtils = DebugUtils;
}

// Export pour les modules ES6
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        MathUtils,
        StringUtils,
        ArrayUtils,
        DOMUtils,
        TimeUtils,
        ValidationUtils,
        StorageUtils,
        HttpUtils,
        DebugUtils
    };
}
