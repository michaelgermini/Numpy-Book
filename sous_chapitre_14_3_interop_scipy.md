# 14.3 Interopérabilité Avancée avec SciPy

## Introduction

**SciPy complète NumPy avec des algorithmes scientifiques avancés.** L'interopérabilité entre NumPy et SciPy permet d'exploiter des fonctionnalités mathématiques sophistiquées tout en gardant la simplicité de NumPy.

## 🎯 Qu'est-ce que l'Interopérabilité SciPy ?

**SciPy offre des modules spécialisés** : optimisation, statistiques, algèbre linéaire avancée, traitement du signal, intégration, interpolation, etc. L'interopérabilité permet d'utiliser ces fonctionnalités de manière transparente avec NumPy.

### 📝 Objectifs de l'Interopérabilité SciPy :
- **Exploiter les algorithmes avancés** de SciPy
- **Maintenir la compatibilité** avec les arrays NumPy
- **Optimiser les performances** des calculs scientifiques
- **Créer des workflows intégrés** NumPy + SciPy
- **Accéder aux fonctionnalités spécialisées** sans duplication

### 💡 Modules SciPy Clés :
- **scipy.optimize** : Optimisation et résolution d'équations
- **scipy.stats** : Statistiques avancées et tests
- **scipy.linalg** : Algèbre linéaire avancée
- **scipy.signal** : Traitement du signal
- **scipy.integrate** : Intégration numérique
- **scipy.interpolate** : Interpolation

## 🔧 Optimisation avec SciPy

### **Résolution d'Équations Non-Linéaires**

```python
print("=== OPTIMISATION AVEC SCIPY ===")

import numpy as np
from scipy import optimize
import matplotlib.pyplot as plt

def scipy_optimization():
    """Optimisation avancée avec SciPy"""

    print("OPTIMISATION AVANCÉE SCIPY/NUMPY")
    print("=" * 50)

    # 1. Fonctions de test
    print("FONCTIONS DE TEST POUR L'OPTIMISATION:")

    def rosenbrock(x):
        """Fonction de Rosenbrock (classique en optimisation)"""
        return (1 - x[0])**2 + 100 * (x[1] - x[0]**2)**2

    def rastrigin(x):
        """Fonction de Rastrigin (multimodale)"""
        n = len(x)
        return 10*n + sum(x[i]**2 - 10*np.cos(2*np.pi*x[i]) for i in range(n))

    def ackley(x):
        """Fonction d'Ackley (complexe avec nombreux minima locaux)"""
        n = len(x)
        return (-20 * np.exp(-0.2 * np.sqrt(np.sum(x**2)/n)) -
                np.exp(np.sum(np.cos(2*np.pi*x))/n) + 20 + np.e)

    test_functions = {
        'Rosenbrock': rosenbrock,
        'Rastrigin': rastrigin,
        'Ackley': ackley
    }

    # 2. Comparaison d'algorithmes d'optimisation
    print("\nCOMPARAISON D'ALGORITHMES D'OPTIMISATION:")

    algorithms = ['Nelder-Mead', 'Powell', 'BFGS', 'L-BFGS-B', 'TNC', 'SLSQP']

    results = {}

    for func_name, func in test_functions.items():
        print(f"\n{func_name}:")
        results[func_name] = {}

        for method in algorithms:
            try:
                # Point de départ
                x0 = np.array([0.5, 0.5]) if func_name != 'Ackley' else np.array([1.0, 1.0])

                # Optimisation
                result = optimize.minimize(func, x0, method=method,
                                          options={'maxiter': 1000})

                results[func_name][method] = {
                    'success': result.success,
                    'fun': result.fun,
                    'nfev': result.nfev,
                    'nit': result.nit,
                    'x': result.x
                }

                status = "✅" if result.success else "❌"
                print("10")

            except Exception as e:
                print(f"  {method}: Erreur ({e})")
                results[func_name][method] = {'error': str(e)}

    # 3. Optimisation avec contraintes
    print("\nOPTIMISATION AVEC CONTRAINTES:")

    def constrained_optimization():
        """Optimisation avec contraintes linéaires et non-linéaires"""

        # Fonction objectif
        def objective(x):
            return x[0]**2 + x[1]**2

        # Contraintes d'inégalité
        def constraint1(x):
            return x[0] + x[1] - 1  # x0 + x1 >= 1

        def constraint2(x):
            return -x[0]  # x0 >= 0

        def constraint3(x):
            return -x[1]  # x1 >= 0

        # Bornes
        bounds = [(0, None), (0, None)]  # x0 >= 0, x1 >= 0

        # Optimisation
        result = optimize.minimize(
            objective,
            x0=[0.5, 0.5],
            method='SLSQP',
            bounds=bounds,
            constraints=[
                {'type': 'ineq', 'fun': constraint1},
                {'type': 'ineq', 'fun': constraint2},
                {'type': 'ineq', 'fun': constraint3}
            ]
        )

        print("Optimisation contrainte:")
        print(f"  Solution: x = {result.x}")
        print(".6f")
        print(f"  Succès: {result.success}")
        print(f"  Contraintes respectées: {constraint1(result.x):.3f}, {constraint2(result.x):.3f}")

        return result

    constrained_result = constrained_optimization()

    # 4. Optimisation globale
    print("\nOPTIMISATION GLOBALE:")

    def global_optimization():
        """Optimisation globale pour fonctions multimodales"""

        # Fonction avec plusieurs minima
        def multimodal_function(x):
            return (x[0]**2 + x[1]**2) * np.sin(5*x[0]) * np.cos(5*x[1])

        # Méthode de recuit simulé (simulated annealing)
        result_sa = optimize.dual_annealing(
            multimodal_function,
            bounds=[(-2, 2), (-2, 2)],
            maxiter=1000
        )

        print("Recuit simulé:")
        print(f"  Solution: {result_sa.x}")
        print(".6f")

        # Méthode différentielle évolutive
        result_de = optimize.differential_evolution(
            multimodal_function,
            bounds=[(-2, 2), (-2, 2)],
            maxiter=1000
        )

        print("Évolution différentielle:")
        print(f"  Solution: {result_de.x}")
        print(".6f")

        # Comparaison avec optimisation locale
        result_local = optimize.minimize(
            multimodal_function,
            x0=[1.0, 1.0],
            method='BFGS'
        )

        print("Optimisation locale:")
        print(f"  Solution: {result_local.x}")
        print(".6f")

        return result_sa, result_de, result_local

    global_results = global_optimization()

    # 5. Applications pratiques
    print("\nAPPLICATIONS PRATIQUES:")

    # Ajustement de courbe (curve fitting)
    def curve_fitting_example():
        """Ajustement de paramètres par les moindres carrés"""

        # Données expérimentales simulées
        np.random.seed(42)
        x_data = np.linspace(0, 10, 50)
        true_params = [2.5, 1.3, 0.5]
        y_data = (true_params[0] * np.exp(-true_params[1] * x_data) +
                 true_params[2] + np.random.normal(0, 0.1, len(x_data)))

        # Fonction modèle
        def model_function(x, a, b, c):
            return a * np.exp(-b * x) + c

        # Ajustement
        popt, pcov = optimize.curve_fit(
            model_function,
            x_data,
            y_data,
            p0=[1, 1, 1]  # Valeurs initiales
        )

        # Erreurs sur les paramètres
        perr = np.sqrt(np.diag(pcov))

        print("Ajustement de courbe:")
        print(f"  Paramètres réels: {true_params}")
        print(f"  Paramètres ajustés: {popt}")
        print(f"  Erreurs: {perr}")
        print(".6f")

        # Visualisation
        plt.figure(figsize=(10, 6))
        plt.scatter(x_data, y_data, alpha=0.6, label='Données')
        plt.plot(x_data, model_function(x_data, *popt), 'r-', linewidth=2, label='Ajustement')
        plt.xlabel('x')
        plt.ylabel('y')
        plt.title('Ajustement de courbe exponentielle')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.show()

        return popt, perr

    curve_fit_results = curve_fitting_example()

    # 6. Benchmarking des méthodes
    print("\nBENCHMARKING DES MÉTHODES:")

    def optimization_benchmark():
        """Benchmark des méthodes d'optimisation"""

        def quadratic_function(x):
            return np.sum(x**2)

        dimensions = [2, 5, 10, 20]
        methods = ['Nelder-Mead', 'BFGS', 'L-BFGS-B']

        print("Benchmark optimisation (fonction quadratique):")
        print("Dimension | Méthode      | Temps (ms) | Succès | Itérations")
        print("-" * 60)

        for dim in dimensions:
            x0 = np.ones(dim) * 0.5

            for method in methods:
                try:
                    import time
                    start = time.time()
                    result = optimize.minimize(
                        quadratic_function,
                        x0,
                        method=method,
                        options={'maxiter': 1000}
                    )
                    elapsed = (time.time() - start) * 1000  # ms

                    success = "✅" if result.success else "❌"
                    print("12")

                except Exception as e:
                    print("12")

    optimization_benchmark()

scipy_optimization()
```

### **Statistiques Avancées avec SciPy**

```python
print("=== STATISTIQUES AVANCÉES AVEC SCIPY ===")

from scipy import stats
import numpy as np

def scipy_statistics():
    """Statistiques avancées avec SciPy"""

    print("STATISTIQUES AVANCÉES SCIPY/NUMPY")
    print("=" * 50)

    # 1. Tests statistiques complets
    print("TESTS STATISTIQUES COMPLETS:")

    np.random.seed(42)

    # Génération de données
    sample1 = np.random.normal(10, 2, 100)
    sample2 = np.random.normal(12, 3, 100)
    sample3 = np.random.normal(10, 2, 100)  # Même distribution que sample1

    samples = {
        'Groupe A': sample1,
        'Groupe B': sample2,
        'Groupe C': sample3
    }

    print("Échantillons générés:")
    for name, sample in samples.items():
        print("8")

    # Tests de normalité
    print("\nTESTS DE NORMALITÉ:")

    normality_tests = {}

    for name, sample in samples.items():
        # Test de Shapiro-Wilk
        shapiro_stat, shapiro_p = stats.shapiro(sample)

        # Test de Kolmogorov-Smirnov
        ks_stat, ks_p = stats.kstest(sample, 'norm',
                                   args=(np.mean(sample), np.std(sample)))

        # Test d'Anderson-Darling
        ad_result = stats.anderson(sample, dist='norm')

        normality_tests[name] = {
            'shapiro': {'stat': shapiro_stat, 'p': shapiro_p},
            'kolmogorov': {'stat': ks_stat, 'p': ks_p},
            'anderson': {'stat': ad_result.statistic, 'critical': ad_result.critical_values[2]}
        }

        print(f"\n{name}:")
        print(".4f")
        print(".4f")
        print(".4f")

    # Tests de comparaison
    print("\nTESTS DE COMPARAISON:")

    # Test t de Student
    t_stat, t_p = stats.ttest_ind(sample1, sample2)
    print("Test t Student (A vs B):")
    print(".4f")

    # Test de Mann-Whitney (non-paramétrique)
    mw_stat, mw_p = stats.mannwhitneyu(sample1, sample2)
    print("Test Mann-Whitney (A vs B):")
    print(".4f")

    # Test de Kolmogorov-Smirnov pour distributions
    ks2_stat, ks2_p = stats.ks_2samp(sample1, sample2)
    print("Test KS 2 échantillons (A vs B):")
    print(".4f")

    # 2. Analyse de régression
    print("\nANALYSE DE RÉGRESSION:")

    # Génération de données de régression
    np.random.seed(42)
    n_samples = 200
    x = np.random.uniform(0, 10, n_samples)
    true_slope = 2.5
    true_intercept = 1.0
    noise = np.random.normal(0, 1, n_samples)

    y = true_slope * x + true_intercept + noise

    # Régression linéaire
    slope, intercept, r_value, p_value, std_err = stats.linregress(x, y)

    print("Régression linéaire:")
    print(".4f")
    print(".3f")
    print(".6f")

    # Régression robuste (résistante aux outliers)
    from scipy.stats import robust

    # Ajout d'outliers
    y_with_outliers = y.copy()
    outlier_indices = np.random.choice(n_samples, 10, replace=False)
    y_with_outliers[outlier_indices] += np.random.normal(0, 5, 10)

    # Régression robuste
    robust_result = stats.siegelslopes(y_with_outliers, x)

    print("Régression robuste (avec outliers):")
    print(".4f")
    print(".3f")

    # Comparaison
    y_pred_ols = slope * x + intercept
    y_pred_robust = robust_result[0] * x + robust_result[1]

    mse_ols = np.mean((y - y_pred_ols)**2)
    mse_robust = np.mean((y - y_pred_robust)**2)

    print(".6f")
    print(".6f")

    # 3. Tests de corrélation
    print("\nTESTS DE CORRÉLATION:")

    # Génération de variables corrélées
    np.random.seed(42)
    x1 = np.random.normal(0, 1, 100)
    x2 = 0.8 * x1 + 0.2 * np.random.normal(0, 1, 100)  # Corrélation ~0.8
    x3 = -0.5 * x1 + np.sqrt(1 - 0.5**2) * np.random.normal(0, 1, 100)  # Corrélation ~-0.5

    variables = np.column_stack([x1, x2, x3])

    # Matrice de corrélation
    corr_matrix = np.corrcoef(variables.T)

    print("Matrice de corrélation:")
    for i in range(len(corr_matrix)):
        print("10")

    # Tests de corrélation de Pearson
    pearson_corr_12, pearson_p_12 = stats.pearsonr(x1, x2)
    pearson_corr_13, pearson_p_13 = stats.pearsonr(x1, x3)

    print("\nCorrélations de Pearson:")
    print(".3f")
    print(".3f")

    # Tests de corrélation de Spearman (non-paramétrique)
    spearman_corr_12, spearman_p_12 = stats.spearmanr(x1, x2)
    spearman_corr_13, spearman_p_13 = stats.spearmanr(x1, x3)

    print("Corrélations de Spearman:")
    print(".3f")
    print(".3f")

    # 4. Analyse de variance (ANOVA)
    print("\nANALYSE DE VARIANCE (ANOVA):")

    # Génération de données avec groupes
    np.random.seed(42)

    # Trois groupes avec moyennes différentes
    group1 = np.random.normal(10, 2, 30)
    group2 = np.random.normal(12, 2, 30)
    group3 = np.random.normal(15, 2, 30)

    # ANOVA à un facteur
    f_stat, p_value = stats.f_oneway(group1, group2, group3)

    print("ANOVA à un facteur:")
    print(".4f")
    print(".6f")

    # Test post-hoc (Tukey)
    from scipy.stats import tukey_hsd

    tukey_result = tukey_hsd(group1, group2, group3)

    print("Test post-hoc Tukey:")
    print("  Groupe 1 vs 2:", "différents" if tukey_result.pvalue[0, 1] < 0.05 else "similaires")
    print("  Groupe 1 vs 3:", "différents" if tukey_result.pvalue[0, 2] < 0.05 else "similaires")
    print("  Groupe 2 vs 3:", "différents" if tukey_result.pvalue[1, 2] < 0.05 else "similaires")

    # 5. Tests non-paramétriques
    print("\nTESTS NON-PARAMÉTRIQUES:")

    # Test du chi-carré (pour variables catégorielles)
    observed = np.array([[10, 15, 5], [5, 20, 10]])  # Table de contingence

    chi2_stat, chi2_p, dof, expected = stats.chi2_contingency(observed)

    print("Test du chi-carré:")
    print(".4f")
    print(".6f")
    print(f"  Degrés de liberté: {dof}")

    # Test de Kruskal-Wallis (équivalent non-paramétrique d'ANOVA)
    kw_stat, kw_p = stats.kruskal(group1, group2, group3)

    print("Test de Kruskal-Wallis:")
    print(".4f")
    print(".6f")

scipy_statistics()
```

## 🎨 Traitement du Signal et Interpolation

### **Filtrage et Analyse de Signal**

```python
print("=== TRAITEMENT DU SIGNAL AVEC SCIPY ===")

from scipy import signal
import numpy as np
import matplotlib.pyplot as plt

def scipy_signal_processing():
    """Traitement du signal avancé avec SciPy"""

    print("TRAITEMENT DU SIGNAL SCIPY/NUMPY")
    print("=" * 50)

    # 1. Génération de signaux de test
    print("GÉNÉRATION DE SIGNAUX DE TEST:")

    np.random.seed(42)
    fs = 1000  # Fréquence d'échantillonnage (Hz)
    t = np.linspace(0, 2, 2*fs, endpoint=False)

    # Signal composite
    signal_clean = (np.sin(2*np.pi*50*t) +  # 50 Hz
                   0.5*np.sin(2*np.pi*120*t) +  # 120 Hz
                   0.3*np.sin(2*np.pi*200*t))   # 200 Hz

    # Ajout de bruit
    noise = 0.2 * np.random.randn(len(t))
    signal_noisy = signal_clean + noise

    print(f"Signal généré: {len(t)} points, durée: {t[-1]:.1f}s")
    print(".3f")
    print(".3f")

    # 2. Analyse fréquentielle
    print("\nANALYSE FRÉQUENTIELLE:")

    # Transformée de Fourier
    freqs = np.fft.fftfreq(len(t), 1/fs)
    fft_signal = np.fft.fft(signal_noisy)

    # Spectre de puissance
    power_spectrum = np.abs(fft_signal)**2

    # Fréquences positives uniquement
    pos_mask = freqs > 0
    freqs_pos = freqs[pos_mask]
    power_pos = power_spectrum[pos_mask]

    print(f"FFT calculée: {len(freqs)} fréquences")
    print(".1f")
    print(".1f")

    # Détection des pics fréquentiels
    peaks, properties = signal.find_peaks(power_pos, height=np.max(power_pos)*0.1)

    print("Pics détectés dans le spectre:")
    for i, peak_idx in enumerate(peaks[:5]):  # Top 5
        freq = freqs_pos[peak_idx]
        power = power_pos[peak_idx]
        print(".1f")

    # 3. Filtrage numérique
    print("\nFILTRAGE NUMÉRIQUE:")

    # Filtre passe-bas (Butterworth)
    cutoff_freq = 100  # Hz
    nyquist = fs / 2
    normalized_cutoff = cutoff_freq / nyquist

    # Conception du filtre
    b, a = signal.butter(4, normalized_cutoff, btype='low')

    # Application du filtre
    signal_filtered = signal.filtfilt(b, a, signal_noisy)

    print("Filtre passe-bas appliqué:")
    print(f"  Fréquence de coupure: {cutoff_freq} Hz")
    print(f"  Ordre du filtre: 4")
    print(".6f")
    print(".6f")

    # Filtre passe-bande
    low_cutoff = 40
    high_cutoff = 150

    b_band, a_band = signal.butter(4, [low_cutoff/nyquist, high_cutoff/nyquist], btype='band')
    signal_bandpass = signal.filtfilt(b_band, a_band, signal_noisy)

    print("Filtre passe-bande appliqué:")
    print(f"  Bande: {low_cutoff}-{high_cutoff} Hz")
    print(".6f")

    # 4. Analyse temporelle-fréquentielle
    print("\nANALYSE TEMPORELLE-FRÉQUENTIELLE:")

    # Spectrogramme
    f, t_spec, Sxx = signal.spectrogram(signal_noisy, fs=fs, nperseg=256, noverlap=128)

    print("Spectrogramme calculé:")
    print(f"  Fréquences: {len(f)} points (0 à {f[-1]:.0f} Hz)")
    print(f"  Temps: {len(t_spec)} points (0 à {t_spec[-1]:.2f}s)")
    print(f"  Puissance max: {np.max(Sxx):.2e}")

    # 5. Détection de caractéristiques
    print("\nDÉTECTION DE CARACTÉRISTIQUES:")

    # Détection de pics dans le signal
    peaks_signal, properties_signal = signal.find_peaks(
        signal_filtered,
        height=np.mean(signal_filtered),
        distance=fs//10  # Minimum 0.1s entre pics
    )

    print("Pics détectés dans le signal:")
    print(f"  Nombre de pics: {len(peaks_signal)}")
    print(".3f")

    # Analyse des intervalles entre pics
    if len(peaks_signal) > 1:
        intervals = np.diff(t[peaks_signal])
        print(".3f")
        print(".3f")

    # 6. Filtrage adaptatif
    print("\nFILTRAGE ADAPTATIF:")

    # Filtre de Wiener (adaptatif)
    signal_wiener = signal.wiener(signal_noisy, mysize=21)

    print("Filtre de Wiener appliqué:")
    print(".6f")

    # Comparaison des méthodes de filtrage
    original_snr = 10 * np.log10(np.var(signal_clean) / np.var(noise))

    filtered_signals = {
        'Original': signal_noisy,
        'Butterworth': signal_filtered,
        'Passe-bande': signal_bandpass,
        'Wiener': signal_wiener
    }

    print("Comparaison SNR après filtrage:")
    for name, sig in filtered_signals.items():
        error = sig - signal_clean
        snr = 10 * np.log10(np.var(signal_clean) / np.var(error))
        print("15")

    # 7. Applications avancées
    print("\nAPPLICATIONS AVANCÉES:")

    # Convolution avec noyau personnalisé
    kernel = signal.gaussian(51, std=7)
    kernel = kernel / np.sum(kernel)  # Normalisation

    signal_convolved = signal.convolve(signal_noisy, kernel, mode='same')

    print("Convolution avec noyau gaussien:")
    print(".6f")

    # Décomposition en ondelettes (si pywt disponible)
    try:
        import pywt

        # Décomposition en ondelettes
        coeffs = pywt.wavedec(signal_noisy, 'db4', level=4)

        print("Décomposition en ondelettes:")
        for i, coeff in enumerate(coeffs):
            print("8")

        # Reconstruction
        signal_reconstructed = pywt.waverec(coeffs, 'db4')

        print(".6f")

    except ImportError:
        print("PyWavelets non installé - décomposition en ondelettes ignorée")

    # 8. Visualisation
    print("\nVISUALISATION DES RÉSULTATS:")

    # Création d'une figure complète
    plt.figure(figsize=(15, 10))

    # Signal original vs filtré
    plt.subplot(2, 3, 1)
    plt.plot(t[:2000], signal_noisy[:2000], 'b-', alpha=0.7, label='Bruité')
    plt.plot(t[:2000], signal_clean[:2000], 'r-', linewidth=2, label='Original')
    plt.plot(t[:2000], signal_filtered[:2000], 'g-', linewidth=1.5, label='Filtré')
    plt.xlabel('Temps (s)')
    plt.ylabel('Amplitude')
    plt.title('Filtrage temporel')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Spectre de fréquence
    plt.subplot(2, 3, 2)
    plt.plot(freqs_pos[:len(freqs_pos)//2], power_pos[:len(freqs_pos)//2])
    plt.xlabel('Fréquence (Hz)')
    plt.ylabel('Puissance')
    plt.title('Spectre de fréquence')
    plt.grid(True, alpha=0.3)

    # Spectrogramme
    plt.subplot(2, 3, 3)
    plt.pcolormesh(t_spec, f, 10 * np.log10(Sxx), shading='gouraud')
    plt.ylabel('Fréquence (Hz)')
    plt.xlabel('Temps (s)')
    plt.title('Spectrogramme')
    plt.colorbar(label='Puissance (dB)')

    # Comparaison des filtres
    plt.subplot(2, 3, 4)
    methods = ['Butterworth', 'Passe-bande', 'Wiener']
    colors = ['green', 'orange', 'purple']

    for method, color in zip(methods, colors):
        sig = filtered_signals[method]
        error = np.mean((sig - signal_clean)**2)
        plt.bar(method, error, color=color, alpha=0.7)

    plt.ylabel('Erreur quadratique moyenne')
    plt.title('Performance des filtres')
    plt.xticks(rotation=45)

    # Distribution des amplitudes
    plt.subplot(2, 3, 5)
    plt.hist(signal_noisy, bins=50, alpha=0.5, label='Bruité', density=True)
    plt.hist(signal_filtered, bins=50, alpha=0.5, label='Filtré', density=True)
    plt.xlabel('Amplitude')
    plt.ylabel('Densité')
    plt.title('Distribution des amplitudes')
    plt.legend()

    # Analyse des pics
    plt.subplot(2, 3, 6)
    if len(peaks_signal) > 0:
        peak_times = t[peaks_signal]
        peak_values = signal_filtered[peaks_signal]

        plt.plot(t[:2000], signal_filtered[:2000], 'b-', alpha=0.7)
        plt.plot(peak_times[:10], peak_values[:10], 'ro', markersize=8, label='Pics détectés')
        plt.xlabel('Temps (s)')
        plt.ylabel('Amplitude')
        plt.title('Détection de pics')
        plt.legend()
        plt.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()

    print("Analyse de signal terminée avec succès !")

scipy_signal_processing()
```

### **Interpolation et Intégration Numérique**

```python
print("=== INTERPOLATION ET INTÉGRATION ===")

from scipy import interpolate, integrate
import numpy as np

def scipy_interpolation_integration():
    """Interpolation et intégration avec SciPy"""

    print("INTERPOLATION ET INTÉGRATION SCIPY/NUMPY")
    print("=" * 50)

    # 1. Interpolation 1D
    print("INTERPOLATION 1D:")

    # Données de base
    np.random.seed(42)
    x_data = np.sort(np.random.uniform(0, 10, 20))
    y_data = np.sin(x_data) + 0.1 * np.random.randn(len(x_data))

    # Points d'interpolation fine
    x_fine = np.linspace(0, 10, 200)

    # Interpolation linéaire
    linear_interp = interpolate.interp1d(x_data, y_data, kind='linear')
    y_linear = linear_interp(x_fine)

    # Interpolation cubique
    cubic_interp = interpolate.interp1d(x_data, y_data, kind='cubic')
    y_cubic = cubic_interp(x_fine)

    # Spline
    spline_interp = interpolate.UnivariateSpline(x_data, y_data, s=0.1)
    y_spline = spline_interp(x_fine)

    print("Méthodes d'interpolation comparées:")
    print(f"  Points de données: {len(x_data)}")
    print(f"  Points interpolés: {len(x_fine)}")

    # Erreur d'interpolation
    y_true = np.sin(x_fine)
    error_linear = np.mean((y_linear - y_true)**2)
    error_cubic = np.mean((y_cubic - y_true)**2)
    error_spline = np.mean((y_spline - y_true)**2)

    print(".6f")
    print(".6f")
    print(".6f")

    # 2. Interpolation 2D
    print("\nINTERPOLATION 2D:")

    # Grille de données 2D
    x_2d = np.linspace(0, 5, 10)
    y_2d = np.linspace(0, 5, 10)
    X_2d, Y_2d = np.meshgrid(x_2d, y_2d)
    Z_2d = np.sin(X_2d) * np.cos(Y_2d) + 0.1 * np.random.randn(*X_2d.shape)

    # Interpolation bilinéaire
    bilinear_interp = interpolate.interp2d(x_2d, y_2d, Z_2d, kind='linear')

    # Grille fine pour interpolation
    x_fine_2d = np.linspace(0, 5, 50)
    y_fine_2d = np.linspace(0, 5, 50)
    Z_bilinear = bilinear_interp(x_fine_2d, y_fine_2d)

    print("Interpolation 2D:")
    print(f"  Grille originale: {X_2d.shape}")
    print(f"  Grille interpolée: {Z_bilinear.shape}")

    # 3. Intégration numérique
    print("\nINTÉGRATION NUMÉRIQUE:")

    # Fonction à intégrer
    def integrand(x):
        return np.sin(x) * np.exp(-x/5)

    # Méthodes d'intégration
    result_trapz = integrate.trapz(integrand(x_fine), x_fine)
    result_simps = integrate.simps(integrand(x_fine), x_fine)

    # Intégration définie avec quad
    result_quad, error_quad = integrate.quad(integrand, 0, 10)

    print("Méthodes d'intégration:")
    print(".6f")
    print(".6f")
    print(".6f")

    # Intégration multiple
    def double_integrand(x, y):
        return np.sin(x) * np.cos(y)

    result_dblquad, error_dblquad = integrate.dblquad(
        double_integrand, 0, np.pi, lambda x: 0, lambda x: np.pi
    )

    print(".6f")

    # 4. Intégration d'équations différentielles
    print("\nINTÉGRATION D'ÉQUATIONS DIFFÉRENTIELLES:")

    # Système d'équations différentielles (oscillateur harmonique)
    def harmonic_oscillator(t, y):
        """
        Équation: d²y/dt² = -ω²y
        Système: dy/dt = v, dv/dt = -ω²y
        """
        omega = 2.0  # Fréquence angulaire
        return [y[1], -omega**2 * y[0]]

    # Conditions initiales
    y0 = [1.0, 0.0]  # Position = 1, vitesse = 0

    # Résolution
    t_span = (0, 10)
    t_eval = np.linspace(0, 10, 1000)

    sol = integrate.solve_ivp(harmonic_oscillator, t_span, y0,
                             t_eval=t_eval, method='RK45')

    print("Équation différentielle résolue:")
    print(f"  Temps final: {sol.t[-1]:.1f}s")
    print(f"  Position finale: {sol.y[0, -1]:.4f}")
    print(f"  Vitesse finale: {sol.y[1, -1]:.4f}")
    print(f"  Succès: {sol.success}")

    # Vérification de l'énergie (doit être conservée)
    energy = 0.5 * sol.y[1]**2 + 0.5 * (2.0**2) * sol.y[0]**2
    energy_conservation = np.std(energy) / np.mean(energy)

    print(".6f")

    # 5. Applications pratiques
    print("\nAPPLICATIONS PRATIQUES:")

    # Interpolation de données manquantes
    def interpolate_missing_data():
        """Interpolation de données avec valeurs manquantes"""

        # Données avec NaN
        np.random.seed(42)
        x_full = np.linspace(0, 10, 100)
        y_full = np.sin(x_full) + 0.1 * np.random.randn(len(x_full))

        # Simuler des données manquantes
        missing_mask = np.random.rand(len(x_full)) < 0.3
        y_missing = y_full.copy()
        y_missing[missing_mask] = np.nan

        # Indices des valeurs valides
        valid_indices = ~np.isnan(y_missing)
        x_valid = x_full[valid_indices]
        y_valid = y_missing[valid_indices]

        # Interpolation
        interp_func = interpolate.interp1d(x_valid, y_valid,
                                         kind='cubic',
                                         bounds_error=False,
                                         fill_value='extrapolate')

        y_interpolated = interp_func(x_full)

        # Évaluation
        error_original = np.nanmean((y_missing - y_full)**2)
        error_interpolated = np.mean((y_interpolated - y_full)**2)

        print("Interpolation de données manquantes:")
        print(".1f")
        print(".6f")
        print(".6f")

        return x_full, y_full, y_missing, y_interpolated

    interp_results = interpolate_missing_data()

    # 6. Intégration de Monte Carlo
    print("\nINTÉGRATION DE MONTE CARLO:")

    def monte_carlo_integration():
        """Intégration par méthode de Monte Carlo"""

        # Fonction à intégrer: ∫∫ sin(x)cos(y) dx dy sur [0,π]×[0,π]
        def f(x, y):
            return np.sin(x) * np.cos(y)

        # Limites
        x_min, x_max = 0, np.pi
        y_min, y_max = 0, np.pi

        # Aire du domaine
        area = (x_max - x_min) * (y_max - y_min)

        # Points aléatoires
        n_points = 100000
        x_random = np.random.uniform(x_min, x_max, n_points)
        y_random = np.random.uniform(y_min, y_max, n_points)

        # Évaluation de la fonction
        f_values = f(x_random, y_random)

        # Estimation de l'intégrale
        integral_mc = area * np.mean(f_values)

        # Erreur statistique
        std_mc = area * np.std(f_values) / np.sqrt(n_points)

        print("Intégration Monte Carlo:")
        print(".6f")
        print(".6f")
        print(".6f")

        # Comparaison avec dblquad
        result_exact, _ = integrate.dblquad(f, x_min, x_max,
                                           lambda x: y_min, lambda x: y_max)
        error_mc = abs(integral_mc - result_exact)

        print(".6f")
        print(".6f")

        return integral_mc, std_mc, result_exact

    mc_results = monte_carlo_integration()

    # 7. Visualisation complète
    print("\nVISUALISATION DES RÉSULTATS:")

    # Création d'une figure complète
    plt.figure(figsize=(15, 10))

    # Interpolation 1D
    plt.subplot(2, 3, 1)
    plt.scatter(x_data, y_data, c='red', s=50, label='Données')
    plt.plot(x_fine, y_linear, 'b-', alpha=0.7, label='Linéaire')
    plt.plot(x_fine, y_cubic, 'g-', alpha=0.7, label='Cubique')
    plt.plot(x_fine, y_spline, 'orange', linewidth=2, label='Spline')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title('Interpolation 1D')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Équation différentielle
    plt.subplot(2, 3, 2)
    plt.plot(sol.t, sol.y[0], 'b-', linewidth=2, label='Position')
    plt.plot(sol.t, sol.y[1], 'r--', linewidth=2, label='Vitesse')
    plt.xlabel('Temps')
    plt.ylabel('Amplitude')
    plt.title('Oscillateur harmonique')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Énergie du système
    plt.subplot(2, 3, 3)
    plt.plot(sol.t, energy, 'g-', linewidth=2)
    plt.xlabel('Temps')
    plt.ylabel('Énergie')
    plt.title('Conservation de l\'énergie')
    plt.grid(True, alpha=0.3)

    # Interpolation de données manquantes
    x_full, y_full, y_missing, y_interpolated = interp_results

    plt.subplot(2, 3, 4)
    plt.plot(x_full, y_full, 'b-', alpha=0.3, label='Original')
    plt.scatter(x_full[~np.isnan(y_missing)], y_missing[~np.isnan(y_missing)],
               c='red', s=30, label='Données valides')
    plt.plot(x_full, y_interpolated, 'orange', linewidth=2, label='Interpolé')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title('Interpolation de données manquantes')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Convergence Monte Carlo
    integral_mc, std_mc, result_exact = mc_results

    # Simulation de convergence
    n_points_list = [100, 500, 1000, 5000, 10000, 50000, 100000]
    convergence_estimates = []

    for n in n_points_list:
        x_mc = np.random.uniform(0, np.pi, n)
        y_mc = np.random.uniform(0, np.pi, n)
        f_mc = np.sin(x_mc) * np.cos(y_mc)
        estimate = np.pi**2 * np.mean(f_mc)
        convergence_estimates.append(estimate)

    plt.subplot(2, 3, 5)
    plt.semilogx(n_points_list, convergence_estimates, 'bo-', alpha=0.7)
    plt.axhline(y=result_exact, color='r', linestyle='--', linewidth=2, label='Valeur exacte')
    plt.xlabel('Nombre de points')
    plt.ylabel('Estimation intégrale')
    plt.title('Convergence Monte Carlo')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Comparaison des méthodes d'interpolation
    plt.subplot(2, 3, 6)
    methods = ['Linéaire', 'Cubique', 'Spline']
    errors = [error_linear, error_cubic, error_spline]

    bars = plt.bar(methods, errors, color=['blue', 'green', 'orange'], alpha=0.7)
    plt.ylabel('Erreur quadratique moyenne')
    plt.title('Performance des interpolations')
    plt.yscale('log')

    # Ajout des valeurs sur les barres
    for bar, error in zip(bars, errors):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
                '.2e', ha='center', va='bottom', fontsize=8)

    plt.tight_layout()
    plt.show()

    print("Analyse interpolation/intégration terminée avec succès !")

scipy_interpolation_integration()
```

---

## 🎯 GUIDE DE CHOIX : Quand Utiliser Quelle Fonction SciPy ?

### **Choisissez scipy.optimize quand :**
- **Minimisation de fonctions** : `minimize`, `minimize_scalar`
- **Ajustement de courbes** : `curve_fit`
- **Optimisation globale** : `dual_annealing`, `differential_evolution`
- **Problèmes avec contraintes** : `minimize` avec `constraints`
- **Racines d'équations** : `root`, `brentq`

### **Choisissez scipy.stats quand :**
- **Tests statistiques** : `ttest_ind`, `mannwhitneyu`, `chi2_contingency`
- **Tests de normalité** : `shapiro`, `kstest`, `anderson`
- **Corrélations** : `pearsonr`, `spearmanr`
- **Distributions** : `norm`, `beta`, `gamma`, etc.
- **Régression robuste** : `siegelslopes`

### **Choisissez scipy.signal quand :**
- **Filtrage numérique** : `butter`, `filtfilt`
- **Analyse fréquentielle** : `spectrogram`, `find_peaks`
- **Transformées** : FFT avec `fft`
- **Convolution** : `convolve`
- **Détection de caractéristiques** : `find_peaks`, `peak_widths`

### **Choisissez scipy.integrate quand :**
- **Intégration numérique** : `quad`, `dblquad`
- **Équations différentielles** : `solve_ivp`, `odeint`
- **Méthode de Monte Carlo** : implémentation manuelle
- **Intégrales multiples** : `nquad`
- **Intégrales impropres** : gestion automatique

### **Choisissez scipy.interpolate quand :**
- **Interpolation 1D** : `interp1d`, `UnivariateSpline`
- **Interpolation 2D** : `interp2d`, `griddata`
- **Splines** : `BSpline`, `make_interp_spline`
- **Données irrégulières** : `griddata`
- **Extrapolation** : `fill_value='extrapolate'`

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : Conditions d'optimisation non respectées**

```python
print("=== PIÈGE : CONDITIONS D'OPTIMISATION ===")

# ❌ MAUVAIS : Fonction non dérivable avec méthode qui nécessite dérivées
def bad_optimization():
    def discontinuous_function(x):
        # Fonction discontinue
        return np.where(x > 0, x**2, -x**2)

    # Méthode BFGS nécessite des dérivées continues
    try:
        result = optimize.minimize(discontinuous_function, [1.0], method='BFGS')
        print(f"BFGS sur fonction discontinue: {result.success}")
    except:
        print("BFGS échoue sur fonction discontinue")

# ✅ BON : Méthode adaptée au problème
def good_optimization():
    def discontinuous_function(x):
        return np.where(x > 0, x**2, -x**2)

    # Méthode robuste aux discontinuités
    result = optimize.minimize(discontinuous_function, [1.0], method='Nelder-Mead')
    print(f"Nelder-Mead sur fonction discontinue: {result.success}")

    # Ou utiliser des méthodes globales
    result_global = optimize.dual_annealing(discontinuous_function, bounds=[(-2, 2)])
    print(f"Recuit simulé: {result_global.success}")

bad_optimization()
good_optimization()

print("Règle: Choisir la méthode d'optimisation adaptée au problème")
```

### **Erreur #2 : Tests statistiques mal interprétés**

```python
print("=== PIÈGE : TESTS STATISTIQUES ===")

# ❌ MAUVAIS : Interprétation binaire des p-values
def bad_statistical_test():
    np.random.seed(42)
    sample1 = np.random.normal(10, 1, 50)
    sample2 = np.random.normal(10.1, 1, 50)  # Différence très petite

    t_stat, p_value = stats.ttest_ind(sample1, sample2)

    # Interprétation binaire dangereuse
    if p_value < 0.05:
        print("❌ DIFFÉRENCE SIGNIFICATIVE (interprétation binaire)")
    else:
        print("❌ AUCUNE DIFFÉRENCE (interprétation binaire)")

    print(f"   p-value: {p_value:.4f}")

# ✅ BON : Interprétation nuancée
def good_statistical_test():
    np.random.seed(42)
    sample1 = np.random.normal(10, 1, 50)
    sample2 = np.random.normal(10.1, 1, 50)

    t_stat, p_value = stats.ttest_ind(sample1, sample2)

    print("✅ Interprétation nuancée:")
    print(f"   p-value: {p_value:.4f}")

    if p_value < 0.001:
        print("   • Différence hautement significative")
    elif p_value < 0.01:
        print("   • Différence très significative")
    elif p_value < 0.05:
        print("   • Différence significative")
    elif p_value < 0.1:
        print("   • Différence marginalement significative")
    else:
        print("   • Aucune différence détectée")

    # Calcul de la taille d'effet
    mean_diff = np.mean(sample1) - np.mean(sample2)
    pooled_std = np.sqrt((np.var(sample1) + np.var(sample2)) / 2)
    cohen_d = abs(mean_diff) / pooled_std

    print(f"   • Taille d'effet (Cohen's d): {cohen_d:.3f}")

    if cohen_d < 0.2:
        print("   • Taille d'effet négligeable")
    elif cohen_d < 0.5:
        print("   • Taille d'effet petite")
    elif cohen_d < 0.8:
        print("   • Taille d'effet moyenne")
    else:
        print("   • Taille d'effet grande")

bad_statistical_test()
good_statistical_test()

print("Règle: Interpréter les p-values avec nuance et calculer la taille d'effet")
```

### **Erreur #3 : Interpolation hors des données**

```python
print("=== PIÈGE : INTERPOLATION HORS DONNÉES ===")

# ❌ MAUVAIS : Extrapolation dangereuse
def bad_interpolation():
    x_data = np.array([1, 2, 3, 4, 5])
    y_data = np.array([1, 4, 9, 16, 25])  # x²

    # Interpolation polynomiale (risque d'oscillations)
    poly_interp = interpolate.interp1d(x_data, y_data, kind='cubic')

    # Extrapolation hors des données
    x_extrap = np.array([0, 6, 7])
    y_extrap = poly_interp(x_extrap)

    print("❌ Extrapolation polynomiale dangereuse:")
    print(f"   x = 0: y = {y_extrap[0]:.2f} (vrai: 0)")
    print(f"   x = 6: y = {y_extrap[1]:.2f} (vrai: 36)")
    print(f"   x = 7: y = {y_extrap[2]:.2f} (vrai: 49)")

# ✅ BON : Extrapolation contrôlée
def good_interpolation():
    x_data = np.array([1, 2, 3, 4, 5])
    y_data = np.array([1, 4, 9, 16, 25])

    # Interpolation avec extrapolation contrôlée
    safe_interp = interpolate.interp1d(x_data, y_data, kind='linear',
                                     bounds_error=False,
                                     fill_value='extrapolate')

    x_test = np.array([0, 6, 7])
    y_safe = safe_interp(x_test)

    print("✅ Extrapolation linéaire sûre:")
    print(f"   x = 0: y = {y_safe[0]:.2f} (extrapolation linéaire)")
    print(f"   x = 6: y = {y_safe[1]:.2f} (extrapolation linéaire)")
    print(f"   x = 7: y = {y_safe[2]:.2f} (extrapolation linéaire)")

    # Alternative: splines avec régularisation
    spline_interp = interpolate.UnivariateSpline(x_data, y_data, s=1.0)
    y_spline = spline_interp(x_test)

    print("✅ Spline avec régularisation:")
    print(f"   x = 0: y = {y_spline[0]:.2f}")
    print(f"   x = 6: y = {y_spline[1]:.2f}")
    print(f"   x = 7: y = {y_spline[2]:.2f}")

bad_interpolation()
good_interpolation()

print("Règle: Éviter l'extrapolation hors des données ou utiliser des méthodes sûres")
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Optimisation Multi-Objectif**

```python
print("=== EXERCICE : OPTIMISATION MULTI-OBJECTIF ===")

def multi_objective_optimization():
    """Optimisation avec plusieurs objectifs conflictuels"""

    print("OPTIMISATION MULTI-OBJECTIF")
    print("=" * 50)

    # Problème: Optimiser la forme d'une antenne
    # Objectifs: Gain maximal + largeur de bande minimale + coût minimal

    def antenna_objectives(params):
        """
        Fonctions objectif pour conception d'antenne

        params = [length, width, height]
        """
        length, width, height = params

        # Objectif 1: Maximiser le gain (simulation simplifiée)
        gain = 10 * np.log10(length * width / (height + 0.1))

        # Objectif 2: Minimiser la largeur de bande (plus petite = meilleure)
        bandwidth = 0.5 * height / (length + width + 0.1)

        # Objectif 3: Minimiser le coût (fonction de volume)
        cost = length * width * height

        return np.array([gain, bandwidth, cost])

    # Normalisation des objectifs
    def normalize_objectives(objectives):
        """Normalisation pour comparaison"""
        # Idéal: max gain, min bandwidth, min cost
        return np.array([
            objectives[0] / 20.0,      # Gain normalisé (0-1)
            1.0 / (objectives[1] + 0.1), # Bandwidth inversé et normalisé
            1.0 / (objectives[0] + 0.1)  # Cost inversé et normalisé
        ])

    # Fonction d'optimisation multi-objectif
    def multi_objective_function(params):
        """Fonction à minimiser (somme pondérée)"""
        objectives = antenna_objectives(params)

        # Poids des objectifs
        weights = np.array([0.5, 0.3, 0.2])  # Gain, Bandwidth, Cost

        # Score composite (plus petit = meilleur)
        score = np.sum(weights * normalize_objectives(objectives))

        return score

    # Contraintes
    def constraints_function(params):
        """Contraintes physiques"""
        length, width, height = params

        # Volume minimal
        volume_min = length * width * height - 1.0

        # Rapport d'aspect
        aspect_ratio = min(length/width, width/length) - 0.5

        return [volume_min, aspect_ratio]

    # Optimisation
    bounds = [(0.1, 5.0), (0.1, 5.0), (0.1, 5.0)]  # Limites des paramètres

    result = optimize.minimize(
        multi_objective_function,
        x0=[1.0, 1.0, 1.0],
        method='SLSQP',
        bounds=bounds,
        constraints={
            'type': 'ineq',
            'fun': constraints_function
        },
        options={'maxiter': 200}
    )

    # Résultats optimaux
    optimal_params = result.x
    optimal_objectives = antenna_objectives(optimal_params)

    print("Paramètres optimaux trouvés:")
    print(".3f")
    print(".3f")
    print(".3f")

    print("Objectifs aux optima:")
    print(".3f")
    print(".3f")
    print(".6f")

    # Analyse de Pareto (frontière)
    print("\nANALYSE DE PARETO:")

    # Génération de solutions candidates
    n_candidates = 50
    candidate_solutions = []

    for i in range(n_candidates):
        # Paramètres aléatoires dans les limites
        params = np.random.uniform([0.1, 0.1, 0.1], [5.0, 5.0, 5.0])

        # Vérifier contraintes
        if all(constraints_function(params) >= 0):
            objectives = antenna_objectives(params)
            score = multi_objective_function(params)
            candidate_solutions.append({
                'params': params,
                'objectives': objectives,
                'score': score
            })

    # Trier par score (meilleures solutions)
    candidate_solutions.sort(key=lambda x: x['score'])

    print("Meilleures solutions candidates:")
    for i, sol in enumerate(candidate_solutions[:5]):
        print(".3f")

    # Visualisation des compromis
    objectives_array = np.array([sol['objectives'] for sol in candidate_solutions[:20]])

    plt.figure(figsize=(12, 4))

    plt.subplot(1, 3, 1)
    plt.scatter(objectives_array[:, 1], objectives_array[:, 0], alpha=0.6)
    plt.xlabel('Largeur de bande')
    plt.ylabel('Gain')
    plt.title('Compromis Gain vs Bande')
    plt.grid(True, alpha=0.3)

    plt.subplot(1, 3, 2)
    plt.scatter(objectives_array[:, 2], objectives_array[:, 0], alpha=0.6)
    plt.xlabel('Coût')
    plt.ylabel('Gain')
    plt.title('Compromis Gain vs Coût')
    plt.grid(True, alpha=0.3)

    plt.subplot(1, 3, 3)
    plt.scatter(objectives_array[:, 1], objectives_array[:, 2], alpha=0.6)
    plt.xlabel('Largeur de bande')
    plt.ylabel('Coût')
    plt.title('Compromis Bande vs Coût')
    plt.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()

    print("Optimisation multi-objectif terminée !")
    print("• Solutions de compromis trouvées")
    print("• Visualisation des trade-offs")
    print("• Paramètres optimaux identifiés")

multi_objective_optimization()
```

---

## 🎉 CONCLUSION

**SciPy complète parfaitement NumPy en offrant des algorithmes scientifiques avancés.** L'interopérabilité transparente permet d'exploiter toute la puissance de l'écosystème scientifique Python.

**Règle d'or :**
- **Utilise NumPy** pour les calculs vectorisés de base
- **Utilise SciPy** pour les algorithmes spécialisés
- **Comprends les hypothèses** des méthodes statistiques
- **Valide toujours** les résultats de l'optimisation
- **Choisis la méthode** adaptée au problème

---

## 📋 POINTS CLÉS À RETENIR

### **scipy.optimize :**
✅ **minimize** : Optimisation générale avec contraintes
✅ **curve_fit** : Ajustement de modèles paramétriques
✅ **dual_annealing** : Optimisation globale robuste
✅ **minimize_scalar** : Optimisation 1D rapide
✅ **root** : Résolution d'équations non-linéaires

### **scipy.stats :**
✅ **Tests paramétriques** : t-test, ANOVA, régression
✅ **Tests non-paramétriques** : Mann-Whitney, Kruskal-Wallis
✅ **Tests de normalité** : Shapiro, Kolmogorov, Anderson
✅ **Corrélations robustes** : Pearson, Spearman
✅ **Distributions** : norm, beta, gamma, etc.

### **scipy.signal :**
✅ **Filtrage** : Butterworth, passe-bande, Wiener
✅ **Analyse fréquentielle** : FFT, spectrogramme
✅ **Détection de pics** : find_peaks avec propriétés
✅ **Convolution** : signaux et noyaux personnalisés
✅ **Transformées** : Hilbert, wavelet (avec pywt)

### **scipy.integrate :**
✅ **quad/dblquad** : Intégration numérique précise
✅ **solve_ivp** : Équations différentielles
✅ **trapz/simps** : Méthodes simples rapides
✅ **Monte Carlo** : Intégration stochastique
✅ **ODE solvers** : RK45, LSODA, etc.

### **scipy.interpolate :**
✅ **interp1d/interp2d** : Interpolation nD
✅ **UnivariateSpline** : Splines avec régularisation
✅ **griddata** : Données irrégulières
✅ **BSpline** : Splines de base
✅ **Extrapolation** : fill_value='extrapolate'

### **Bonnes Pratiques :**
✅ **Validation** : Vérifier convergence et contraintes
✅ **Tests multiples** : Shapiro + Kolmogorov + Anderson
✅ **Taille d'effet** : Cohen's d, eta², etc.
✅ **Robustesse** : Méthodes résistantes aux outliers
✅ **Performance** : Benchmark avant optimisation
✅ **Interprétation** : p-values avec nuance
✅ **Visualisation** : Graphiques de diagnostic
