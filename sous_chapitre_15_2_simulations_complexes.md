# 15.2 Simulations Complexes et Monte Carlo

## Introduction

**Les simulations complexes permettent de modéliser des phénomènes stochastiques et déterministes** en utilisant les capacités vectorielles de NumPy. Les méthodes Monte Carlo offrent des solutions approximatives pour des problèmes complexes.

## 🎯 Qu'est-ce que les Simulations Complexes ?

**Les simulations complexes combinent des modèles mathématiques avec des méthodes numériques** : équations différentielles, processus stochastiques, optimisation stochastique, et méthodes Monte Carlo pour l'estimation.

### 📝 Objectifs des Simulations :
- **Modéliser des phénomènes complexes** trop difficiles à résoudre analytiquement
- **Évaluer des incertitudes** et des risques
- **Optimiser des systèmes** avec de nombreux paramètres
- **Prévoir des comportements** dans des environnements incertains
- **Valider des hypothèses** par simulation

### 💡 Applications Industrielles :
- **Finance** : pricing d'options, gestion de portefeuille
- **Ingénierie** : simulation de structures, optimisation de design
- **Physique** : dynamique moléculaire, mécanique statistique
- **Biologie** : modèles épidémiques, évolution des populations
- **Logistique** : optimisation de chaînes d'approvisionnement

## 🎲 Méthodes Monte Carlo Avancées

### **Simulation de Processus Financiers**

```python
print("=== SIMULATION FINANCIÈRE MONTE CARLO ===")

import numpy as np
import matplotlib.pyplot as plt

def financial_monte_carlo():
    """Simulation Monte Carlo pour la finance"""

    print("SIMULATION MONTE CARLO FINANCIÈRE")
    print("=" * 50)

    # Paramètres du modèle de Black-Scholes
    S0 = 100      # Prix initial de l'actif
    K = 105       # Prix d'exercice
    T = 1.0       # Temps jusqu'à l'échéance (années)
    r = 0.05      # Taux sans risque
    sigma = 0.2   # Volatilité
    n_simulations = 100000  # Nombre de simulations
    n_steps = 252  # Nombre de jours de trading

    print(f"Modèle Black-Scholes: S0={S0}, K={K}, T={T}, r={r}, σ={sigma}")
    print(f"Simulations: {n_simulations:,} chemins, {n_steps} pas temporels")

    # Simulation des chemins de prix
    def simulate_asset_paths(S0, T, r, sigma, n_simulations, n_steps):
        """Simulation des chemins de prix d'actif"""

        dt = T / n_steps  # Pas de temps

        # Mouvement brownien géométrique
        # ln(S_t) = ln(S_0) + (r - σ²/2)t + σ√t * Z
        # où Z ~ N(0,1)

        # Génération des incréments browniens
        dW = np.random.normal(0, np.sqrt(dt), (n_simulations, n_steps))

        # Calcul des chemins de prix
        paths = np.zeros((n_simulations, n_steps + 1))
        paths[:, 0] = S0

        # Simulation vectorisée
        for t in range(1, n_steps + 1):
            drift = (r - 0.5 * sigma**2) * dt
            diffusion = sigma * dW[:, t-1]

            # Prix à l'instant t
            paths[:, t] = paths[:, t-1] * np.exp(drift + diffusion)

        return paths

    # Simulation
    asset_paths = simulate_asset_paths(S0, T, r, sigma, n_simulations, n_steps)

    print("Chemins de prix simulés:")
    print(f"  Shape: {asset_paths.shape}")
    print(".2f")
    print(".2f")

    # Analyse des chemins
    final_prices = asset_paths[:, -1]

    print("
Analyse des prix finaux:")
    print(".2f")
    print(".2f")
    print(".2f")

    # Calcul des payoffs pour une option call
    call_payoffs = np.maximum(final_prices - K, 0)

    # Prix de l'option (espérance actualisée)
    option_price = np.exp(-r * T) * np.mean(call_payoffs)

    # Intervalle de confiance
    std_payoff = np.std(call_payoffs)
    confidence_interval = 1.96 * std_payoff / np.sqrt(n_simulations)  # 95% CI

    print("
PRICING D'OPTION CALL:")
    print(".4f")
    print(".4f")

    # Analyse de la distribution des payoffs
    print("
Analyse des payoffs:")
    print(".2f")
    print(".4f")

    # Simulation avec antithetic variables (réduction de variance)
    print("\nTECHNIQUE DE RÉDUCTION DE VARIANCE:")

    def simulate_with_antithetic(S0, T, r, sigma, n_simulations, n_steps):
        """Simulation avec variables antithétiques"""

        dt = T / n_steps

        # Générer seulement la moitié des simulations normales
        n_half = n_simulations // 2

        # Incréments browniens
        dW = np.random.normal(0, np.sqrt(dt), (n_half, n_steps))

        # Chemins normaux
        paths_normal = np.zeros((n_half, n_steps + 1))
        paths_normal[:, 0] = S0

        # Chemins antithétiques
        paths_antithetic = np.zeros((n_half, n_steps + 1))
        paths_antithetic[:, 0] = S0

        for t in range(1, n_steps + 1):
            drift = (r - 0.5 * sigma**2) * dt

            # Normal
            diffusion_normal = sigma * dW[:, t-1]
            paths_normal[:, t] = paths_normal[:, t-1] * np.exp(drift + diffusion_normal)

            # Antithétique
            diffusion_antithetic = sigma * (-dW[:, t-1])  # Signe opposé
            paths_antithetic[:, t] = paths_antithetic[:, t-1] * np.exp(drift + diffusion_antithetic)

        # Combiner les chemins
        all_paths = np.vstack([paths_normal, paths_antithetic])

        return all_paths

    # Comparaison avec et sans antithetic variables
    paths_antithetic = simulate_with_antithetic(S0, T, r, sigma, n_simulations, n_steps)
    final_prices_antithetic = paths_antithetic[:, -1]
    call_payoffs_antithetic = np.maximum(final_prices_antithetic - K, 0)
    option_price_antithetic = np.exp(-r * T) * np.mean(call_payoffs_antithetic)

    print("Comparaison des méthodes:")
    print(".4f")
    print(".4f")
    print(".2f")

    # Variance reduction ratio
    var_original = np.var(call_payoffs)
    var_antithetic = np.var(call_payoffs_antithetic)
    variance_reduction = var_original / var_antithetic

    print(".2f")

    # Visualisation
    plt.figure(figsize=(16, 10))

    # Chemins de prix (échantillon)
    plt.subplot(2, 3, 1)
    sample_paths = asset_paths[:50]  # 50 chemins
    time_points = np.linspace(0, T, n_steps + 1)

    for i in range(len(sample_paths)):
        plt.plot(time_points, sample_paths[i], alpha=0.3, color='blue', linewidth=1)

    plt.xlabel('Temps (années)')
    plt.ylabel('Prix de l\'actif')
    plt.title('Chemins de prix simulés\n(échantillon)')
    plt.grid(True, alpha=0.3)

    # Distribution des prix finaux
    plt.subplot(2, 3, 2)
    plt.hist(final_prices, bins=50, alpha=0.7, density=True, color='blue', edgecolor='black')
    plt.axvline(np.mean(final_prices), color='red', linestyle='--', linewidth=2,
               label='.2f')
    plt.xlabel('Prix final')
    plt.ylabel('Densité')
    plt.title('Distribution des prix finaux')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Payoffs de l'option
    plt.subplot(2, 3, 3)
    plt.hist(call_payoffs, bins=50, alpha=0.7, density=True, color='green', edgecolor='black')
    plt.axvline(np.mean(call_payoffs), color='red', linestyle='--', linewidth=2,
               label='.2f')
    plt.xlabel('Payoff')
    plt.ylabel('Densité')
    plt.title('Distribution des payoffs\n(option call)')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Comparaison antithetic
    plt.subplot(2, 3, 4)
    plt.hist(call_payoffs, bins=30, alpha=0.5, label='Standard', density=True)
    plt.hist(call_payoffs_antithetic, bins=30, alpha=0.5, label='Antithétique', density=True)
    plt.xlabel('Payoff')
    plt.ylabel('Densité')
    plt.title('Comparaison des méthodes\n(réduction de variance)')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Convergence du prix de l'option
    plt.subplot(2, 3, 5)
    convergence_prices = []
    for n in np.logspace(2, 5, 20, dtype=int):
        subset_payoffs = call_payoffs[:n]
        price = np.exp(-r * T) * np.mean(subset_payoffs)
        convergence_prices.append(price)

    plt.semilogx(np.logspace(2, 5, 20), convergence_prices, 'bo-', alpha=0.7)
    plt.axhline(option_price, color='red', linestyle='--', linewidth=2,
               label='.4f')
    plt.xlabel('Nombre de simulations')
    plt.ylabel('Prix de l\'option estimé')
    plt.title('Convergence du pricing')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Analyse de risque (VaR)
    plt.subplot(2, 3, 6)
    losses = -call_payoffs  # Pertes (négatif du payoff pour l'acheteur)
    sorted_losses = np.sort(losses)

    # Value at Risk (VaR) à 95%
    var_95 = np.percentile(sorted_losses, 95)
    var_99 = np.percentile(sorted_losses, 99)

    plt.hist(losses, bins=50, alpha=0.7, density=True, color='red', edgecolor='black')
    plt.axvline(var_95, color='orange', linestyle='--', linewidth=2,
               label='.2f')
    plt.axvline(var_99, color='darkred', linestyle='--', linewidth=2,
               label='.2f')
    plt.xlabel('Pertes')
    plt.ylabel('Densité')
    plt.title('Analyse de risque (VaR)')
    plt.legend()
    plt.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()

    # Résumé final
    print("\nRÉSUMÉ DE LA SIMULATION FINANCIÈRE:")
    print("=" * 50)
    print("• Modèle: Black-Scholes avec mouvement brownien géométrique")
    print(".4f")
    print(".4f")
    print("• Réduction de variance: variables antithétiques")
    print(".2f")
    print("• Applications: pricing d'options, gestion de risque")

financial_monte_carlo()
```

### **Simulation de Systèmes Dynamiques**

```python
print("=== SIMULATION DE SYSTÈMES DYNAMIQUES ===")

def dynamic_systems_simulation():
    """Simulation de systèmes dynamiques avec NumPy"""

    print("SIMULATION DE SYSTÈMES DYNAMIQUES")
    print("=" * 50)

    # 1. Système masse-ressort-amortisseur
    print("SYSTÈME MASSE-RESSORT-AMORTISSEUR:")

    def mass_spring_damper(m=1.0, k=10.0, c=0.5, x0=1.0, v0=0.0, t_max=10.0, dt=0.01):
        """Simulation d'un système masse-ressort-amortisseur"""

        # Équation: m*x'' + c*x' + k*x = 0
        # Solution analytique pour sous-amorti

        # Simulation numérique
        n_steps = int(t_max / dt)
        t = np.linspace(0, t_max, n_steps + 1)

        # Arrays pour stocker les résultats
        x = np.zeros(n_steps + 1)
        v = np.zeros(n_steps + 1)
        a = np.zeros(n_steps + 1)

        # Conditions initiales
        x[0] = x0
        v[0] = v0

        # Méthode d'Euler
        for i in range(n_steps):
            # Accélération: a = -k*x/m - c*v/m
            a[i] = -k * x[i] / m - c * v[i] / m

            # Intégration
            v[i+1] = v[i] + a[i] * dt
            x[i+1] = x[i] + v[i+1] * dt

        return t, x, v, a

    # Simulation
    t, x, v, a = mass_spring_damper()

    print(f"Simulation: {len(t)} pas temporels")
    print(".3f")
    print(".3f")

    # Analyse du système
    # Calcul de l'énergie mécanique
    kinetic_energy = 0.5 * 1.0 * v**2  # 1/2 m v²
    potential_energy = 0.5 * 10.0 * x**2  # 1/2 k x²
    total_energy = kinetic_energy + potential_energy

    print("Analyse énergétique:")
    print(".6f")
    print(".6f")
    print(".6f")

    # 2. Simulation de populations (modèle Lotka-Volterra)
    print("\nMODÈLE LOTKA-VOLTERRA (PRÉDATEUR-PROIE):")

    def lotka_volterra(alpha=1.0, beta=0.1, gamma=1.5, delta=0.075,
                      x0=10.0, y0=5.0, t_max=50.0, dt=0.1):
        """Simulation du modèle Lotka-Volterra"""

        # Équations:
        # dx/dt = αx - βxy  (proies)
        # dy/dt = -γy + δxy (prédateurs)

        n_steps = int(t_max / dt)
        t = np.linspace(0, t_max, n_steps + 1)

        # Populations
        x = np.zeros(n_steps + 1)  # Proies
        y = np.zeros(n_steps + 1)  # Prédateurs

        # Conditions initiales
        x[0] = x0
        y[0] = y0

        # Méthode d'Euler
        for i in range(n_steps):
            # Dérivées
            dx_dt = alpha * x[i] - beta * x[i] * y[i]
            dy_dt = -gamma * y[i] + delta * x[i] * y[i]

            # Intégration
            x[i+1] = x[i] + dx_dt * dt
            y[i+1] = y[i] + dy_dt * dt

        return t, x, y

    # Simulation
    t_lv, x_lv, y_lv = lotka_volterra()

    print("Écosystème simulé:")
    print(".1f")
    print(".1f")
    print(".1f")

    # Points d'équilibre
    alpha, beta, gamma, delta = 1.0, 0.1, 1.5, 0.075
    equilibrium_x = gamma / delta  # Proies à l'équilibre
    equilibrium_y = alpha / beta   # Prédateurs à l'équilibre

    print("Points d'équilibre:")
    print(".1f")
    print(".1f")

    # 3. Simulation de files d'attente
    print("\nSIMULATION DE FILES D'ATTENTE:")

    def queue_simulation(lambda_rate=2.0, mu_rate=2.5, max_time=100.0, dt=0.1):
        """Simulation d'une file d'attente M/M/1"""

        # Paramètres
        n_steps = int(max_time / dt)
        t = np.linspace(0, max_time, n_steps + 1)

        # État du système
        queue_length = np.zeros(n_steps + 1)
        waiting_times = []
        service_times = []

        current_time = 0
        customers_in_system = 0
        next_arrival = np.random.exponential(1/lambda_rate)
        next_departure = float('inf')

        # Événements
        for i in range(n_steps):
            current_time = t[i]

            # Arrivée d'un client
            if current_time >= next_arrival:
                customers_in_system += 1
                next_arrival = current_time + np.random.exponential(1/lambda_rate)

                # Si le serveur était libre
                if customers_in_system == 1:
                    service_time = np.random.exponential(1/mu_rate)
                    next_departure = current_time + service_time
                    service_times.append(service_time)

            # Départ d'un client
            if current_time >= next_departure and customers_in_system > 0:
                customers_in_system -= 1

                # Si il y a encore des clients
                if customers_in_system > 0:
                    service_time = np.random.exponential(1/mu_rate)
                    next_departure = current_time + service_time
                    service_times.append(service_time)
                else:
                    next_departure = float('inf')

            # Enregistrer la longueur de la file
            queue_length[i] = customers_in_system

        return t, queue_length, waiting_times, service_times

    # Simulation de file d'attente
    t_queue, queue_length, waiting_times, service_times = queue_simulation()

    print("File d'attente M/M/1:")
    print(".1f")
    print(".1f")
    print(".3f")

    # Métriques théoriques
    lambda_rate, mu_rate = 2.0, 2.5
    utilization = lambda_rate / mu_rate
    avg_queue_length_theory = utilization**2 / (1 - utilization)

    print("Métriques théoriques:")
    print(".3f")
    print(".3f")

    # 4. Visualisation complète
    plt.figure(figsize=(16, 12))

    # Système masse-ressort
    plt.subplot(3, 3, 1)
    plt.plot(t, x, 'b-', linewidth=2, label='Position')
    plt.plot(t, v, 'r-', linewidth=2, label='Vitesse')
    plt.xlabel('Temps')
    plt.ylabel('Amplitude')
    plt.title('Système masse-ressort')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Énergie mécanique
    plt.subplot(3, 3, 2)
    plt.plot(t, kinetic_energy, 'r-', label='Cinétique', alpha=0.7)
    plt.plot(t, potential_energy, 'b-', label='Potentielle', alpha=0.7)
    plt.plot(t, total_energy, 'k-', linewidth=2, label='Totale')
    plt.xlabel('Temps')
    plt.ylabel('Énergie')
    plt.title('Conservation de l\'énergie')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Trajectoire de phase
    plt.subplot(3, 3, 3)
    plt.plot(x, v, 'b-', alpha=0.7)
    plt.scatter([0], [0], c='red', s=100, marker='x', linewidth=3, label='Équilibre')
    plt.xlabel('Position')
    plt.ylabel('Vitesse')
    plt.title('Trajectoire de phase')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Modèle Lotka-Volterra
    plt.subplot(3, 3, 4)
    plt.plot(t_lv, x_lv, 'g-', linewidth=2, label='Proies')
    plt.plot(t_lv, y_lv, 'r-', linewidth=2, label='Prédateurs')
    plt.xlabel('Temps')
    plt.ylabel('Population')
    plt.title('Lotka-Volterra')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Portrait de phase
    plt.subplot(3, 3, 5)
    plt.plot(x_lv, y_lv, 'b-', alpha=0.7)
    plt.scatter([equilibrium_x], [equilibrium_y], c='red', s=100,
               marker='x', linewidth=3, label='Équilibre')
    plt.xlabel('Proies')
    plt.ylabel('Prédateurs')
    plt.title('Portrait de phase')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Populations vs temps (phase)
    plt.subplot(3, 3, 6)
    # Créer une colormap basée sur le temps
    colors = plt.cm.viridis(np.linspace(0, 1, len(t_lv)))
    for i in range(len(t_lv)):
        plt.scatter(x_lv[i], y_lv[i], c=[colors[i]], s=20, alpha=0.6)
    plt.scatter([equilibrium_x], [equilibrium_y], c='red', s=100,
               marker='x', linewidth=3, label='Équilibre')
    plt.xlabel('Proies')
    plt.ylabel('Prédateurs')
    plt.title('Évolution temporelle')
    plt.colorbar(label='Temps')
    plt.grid(True, alpha=0.3)

    # File d'attente
    plt.subplot(3, 3, 7)
    plt.plot(t_queue, queue_length, 'b-', linewidth=2)
    plt.axhline(y=avg_queue_length_theory, color='red', linestyle='--',
               linewidth=2, label='.2f')
    plt.xlabel('Temps')
    plt.ylabel('Longueur de la file')
    plt.title('Évolution de la file d\'attente')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Distribution des longueurs de file
    plt.subplot(3, 3, 8)
    unique_lengths, counts = np.unique(queue_length.astype(int), return_counts=True)
    plt.bar(unique_lengths, counts, alpha=0.7, color='blue', edgecolor='black')
    plt.xlabel('Longueur de la file')
    plt.ylabel('Fréquence')
    plt.title('Distribution des états')
    plt.grid(True, alpha=0.3)

    # Métriques de performance
    plt.subplot(3, 3, 9)
    metrics = ['Utilisation', 'Longueur moyenne', 'Temps d\'attente']
    values = [utilization, np.mean(queue_length), np.mean(service_times) if service_times else 0]
    theory = [utilization, avg_queue_length_theory, 1/(mu_rate - lambda_rate)]

    bars1 = plt.bar(np.arange(len(metrics)) - 0.2, values, 0.4, label='Simulé', alpha=0.7)
    bars2 = plt.bar(np.arange(len(metrics)) + 0.2, theory, 0.4, label='Théorique', alpha=0.7)

    plt.xlabel('Métrique')
    plt.ylabel('Valeur')
    plt.title('Validation du modèle')
    plt.xticks(range(len(metrics)), metrics, rotation=45)
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Ajouter les valeurs sur les barres
    for bar, value in zip(bars1, values):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
                '.2f', ha='center', va='bottom', fontsize=8)

    for bar, value in zip(bars2, theory):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
                '.2f', ha='center', va='bottom', fontsize=8)

    plt.tight_layout()
    plt.show()

    print("\nRÉSUMÉ DES SIMULATIONS:")
    print("=" * 50)
    print("• Système masse-ressort: dynamique déterministe")
    print("• Lotka-Volterra: dynamique écologique")
    print("• File d'attente: processus stochastique")
    print("• Méthodes: Euler explicite, Monte Carlo")
    print("• Validation: comparaison théorie/simulation")

dynamic_systems_simulation()
```

## 🔬 Méthodes d'Optimisation Stochastique

### **Recuit Simulé et Algorithmes Évolutionnaires**

```python
print("=== OPTIMISATION STOCHASTIQUE ===")

def stochastic_optimization():
    """Optimisation stochastique avec recuit simulé et évolution"""

    print("OPTIMISATION STOCHASTIQUE")
    print("=" * 50)

    # Fonction de test (Rastrigin - fonction multi-modale difficile)
    def rastrigin(x):
        """Fonction de Rastrigin (multi-modale)"""
        n = len(x)
        return 10*n + sum(x[i]**2 - 10*np.cos(2*np.pi*x[i]) for i in range(n))

    # Fonction avec contraintes
    def constrained_function(x):
        """Fonction avec contraintes"""
        # Objectif: minimiser
        objective = (x[0] - 1)**2 + (x[1] - 2)**2

        # Contraintes
        g1 = x[0] + x[1] - 3  # x0 + x1 <= 3
        g2 = -x[0]           # x0 >= 0
        g3 = -x[1]           # x1 >= 0

        # Pénalité pour violations de contraintes
        penalty = 1000 * (max(0, g1)**2 + max(0, g2)**2 + max(0, g3)**2)

        return objective + penalty

    # 1. Recuit simulé
    print("RECUITE SIMULÉ:")

    def simulated_annealing(func, bounds, n_iterations=1000,
                          initial_temp=100, cooling_rate=0.99):
        """Recuit simulé"""

        # Initialisation
        n_dims = len(bounds)
        current_point = np.array([np.random.uniform(b[0], b[1]) for b in bounds])
        current_energy = func(current_point)

        best_point = current_point.copy()
        best_energy = current_energy

        temperature = initial_temp

        # Historique
        energies = [current_energy]
        temperatures = [temperature]

        for iteration in range(n_iterations):
            # Générer un voisin
            neighbor = current_point + np.random.normal(0, 0.1, n_dims)

            # Respecter les bornes
            for i in range(n_dims):
                neighbor[i] = np.clip(neighbor[i], bounds[i][0], bounds[i][1])

            neighbor_energy = func(neighbor)

            # Décision d'acceptation
            delta_energy = neighbor_energy - current_energy

            if delta_energy < 0 or np.random.rand() < np.exp(-delta_energy / temperature):
                current_point = neighbor
                current_energy = neighbor_energy

                # Mettre à jour le meilleur
                if current_energy < best_energy:
                    best_point = current_point.copy()
                    best_energy = current_energy

            # Refroidissement
            temperature *= cooling_rate

            # Enregistrer
            energies.append(current_energy)
            temperatures.append(temperature)

        return best_point, best_energy, energies, temperatures

    # Application du recuit simulé
    bounds = [(-5.12, 5.12), (-5.12, 5.12)]  # Pour Rastrigin

    sa_result, sa_energy, sa_energies, sa_temps = simulated_annealing(
        rastrigin, bounds, n_iterations=2000
    )

    print("Recuit simulé sur Rastrigin:")
    print(".4f")
    print(".4f")

    # 2. Algorithme génétique
    print("\nALGORITHME GÉNÉTIQUE:")

    def genetic_algorithm(func, bounds, population_size=50, n_generations=100,
                         mutation_rate=0.1, tournament_size=3):
        """Algorithme génétique simple"""

        n_dims = len(bounds)

        # Initialisation de la population
        population = np.random.rand(population_size, n_dims)
        for i in range(n_dims):
            population[:, i] = population[:, i] * (bounds[i][1] - bounds[i][0]) + bounds[i][0]

        # Évaluation initiale
        fitness = np.array([func(ind) for ind in population])
        best_idx = np.argmin(fitness)
        best_individual = population[best_idx].copy()
        best_fitness = fitness[best_idx]

        # Historique
        best_fitnesses = [best_fitness]

        for generation in range(n_generations):
            # Sélection (tournoi)
            selected_indices = []
            for _ in range(population_size):
                # Tournoi
                tournament_indices = np.random.choice(population_size, tournament_size, replace=False)
                tournament_fitness = fitness[tournament_indices]
                winner_idx = tournament_indices[np.argmin(tournament_fitness)]
                selected_indices.append(winner_idx)

            selected_population = population[selected_indices]

            # Croisement
            offspring = []
            for i in range(0, population_size, 2):
                if i + 1 < population_size:
                    parent1 = selected_population[i]
                    parent2 = selected_population[i+1]

                    # Point de croisement
                    crossover_point = np.random.randint(1, n_dims)

                    child1 = np.concatenate([parent1[:crossover_point], parent2[crossover_point:]])
                    child2 = np.concatenate([parent2[:crossover_point], parent1[crossover_point:]])

                    offspring.extend([child1, child2])

            offspring = np.array(offspring)

            # Mutation
            mutation_mask = np.random.rand(*offspring.shape) < mutation_rate
            mutations = np.random.normal(0, 0.1, offspring.shape)
            offspring += mutation_mask * mutations

            # Respecter les bornes
            for i in range(n_dims):
                offspring[:, i] = np.clip(offspring[:, i], bounds[i][0], bounds[i][1])

            # Nouvelle population
            population = offspring
            fitness = np.array([func(ind) for ind in population])

            # Mettre à jour le meilleur
            current_best_idx = np.argmin(fitness)
            current_best_fitness = fitness[current_best_idx]

            if current_best_fitness < best_fitness:
                best_individual = population[current_best_idx].copy()
                best_fitness = current_best_fitness

            best_fitnesses.append(best_fitness)

        return best_individual, best_fitness, best_fitnesses

    # Application de l'algorithme génétique
    ga_result, ga_energy, ga_fitnesses = genetic_algorithm(
        rastrigin, bounds, population_size=50, n_generations=100
    )

    print("Algorithme génétique sur Rastrigin:")
    print(".4f")
    print(".4f")

    # 3. Comparaison avec optimisation déterministe
    print("\nCOMPARAISON AVEC MÉTHODE DÉTERMINISTE:")

    from scipy.optimize import minimize

    # BFGS (déterministe)
    bfgs_result = minimize(rastrigin, [0.0, 0.0], method='BFGS')
    bfgs_energy = bfgs_result.fun

    print("Comparaison des méthodes:")
    print(".4f")
    print(".4f")
    print(".4f")
    print(".4f")

    # 4. Optimisation avec contraintes
    print("\nOPTIMISATION AVEC CONTRAINTES:")

    constrained_bounds = [(0, 3), (0, 3)]  # Rectangle [0,3] x [0,3]

    # Recuit simulé avec contraintes
    sa_constrained, sa_constrained_energy, _, _ = simulated_annealing(
        constrained_function, constrained_bounds, n_iterations=1000
    )

    print("Optimisation contrainte:")
    print(".4f")
    print(".4f")

    # Vérification des contraintes
    g1 = sa_constrained[0] + sa_constrained[1] - 3
    g2 = -sa_constrained[0]
    g3 = -sa_constrained[1]

    print("Vérification des contraintes:")
    print(".3f")
    print(".3f")
    print(".3f")

    # 5. Visualisation
    plt.figure(figsize=(16, 10))

    # Fonction Rastrigin (2D)
    plt.subplot(2, 3, 1)
    x1 = np.linspace(-5.12, 5.12, 100)
    x2 = np.linspace(-5.12, 5.12, 100)
    X1, X2 = np.meshgrid(x1, x2)
    Z = 10*2 + (X1**2 - 10*np.cos(2*np.pi*X1)) + (X2**2 - 10*np.cos(2*np.pi*X2))

    plt.contourf(X1, X2, Z, levels=50, cmap='viridis')
    plt.colorbar(label='Valeur de la fonction')
    plt.scatter(sa_result[0], sa_result[1], c='red', s=100, marker='x',
               linewidth=3, label='Recuit simulé')
    plt.scatter(ga_result[0], ga_result[1], c='blue', s=100, marker='o',
               linewidth=3, label='Génétique')
    plt.scatter(bfgs_result.x[0], bfgs_result.x[1], c='green', s=100, marker='s',
               linewidth=3, label='BFGS')
    plt.xlabel('x₁')
    plt.ylabel('x₂')
    plt.title('Fonction Rastrigin (2D)')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Convergence du recuit simulé
    plt.subplot(2, 3, 2)
    plt.plot(sa_energies, 'b-', alpha=0.7, linewidth=2)
    plt.xlabel('Itération')
    plt.ylabel('Énergie')
    plt.title('Convergence du recuit simulé')
    plt.grid(True, alpha=0.3)
    plt.yscale('log')

    # Convergence de l'algorithme génétique
    plt.subplot(2, 3, 3)
    plt.plot(ga_fitnesses, 'r-', alpha=0.7, linewidth=2)
    plt.xlabel('Génération')
    plt.ylabel('Meilleure fitness')
    plt.title('Convergence génétique')
    plt.grid(True, alpha=0.3)
    plt.yscale('log')

    # Température du recuit simulé
    plt.subplot(2, 3, 4)
    plt.plot(sa_temps, 'orange', linewidth=2)
    plt.xlabel('Itération')
    plt.ylabel('Température')
    plt.title('Évolution de la température')
    plt.grid(True, alpha=0.3)
    plt.yscale('log')

    # Fonction contrainte
    plt.subplot(2, 3, 5)
    x1_c = np.linspace(0, 3, 50)
    x2_c = np.linspace(0, 3, 50)
    X1_c, X2_c = np.meshgrid(x1_c, x2_c)
    Z_c = (X1_c - 1)**2 + (X2_c - 2)**2

    plt.contourf(X1_c, X2_c, Z_c, levels=20, cmap='plasma')
    plt.colorbar(label='Valeur objective')

    # Contraintes
    plt.plot([0, 3], [3, 0], 'r-', linewidth=2, label='x₁ + x₂ = 3')
    plt.fill_between([0, 3], [3, 0], 3, alpha=0.3, color='red', label='Région faisable')

    plt.scatter(sa_constrained[0], sa_constrained[1], c='white', s=100,
               marker='*', linewidth=2, label='Solution optimale')

    plt.xlabel('x₁')
    plt.ylabel('x₂')
    plt.title('Optimisation contrainte')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Comparaison des méthodes
    plt.subplot(2, 3, 6)
    methods = ['Recuit Simulé', 'Génétique', 'BFGS']
    energies = [sa_energy, ga_energy, bfgs_energy]
    optimal_value = 0.0  # Minimum théorique de Rastrigin

    bars = plt.bar(methods, energies, color=['blue', 'red', 'green'], alpha=0.7)
    plt.axhline(y=optimal_value, color='black', linestyle='--', linewidth=2,
               label='.1f')
    plt.ylabel('Énergie finale')
    plt.title('Comparaison des méthodes')
    plt.yscale('log')
    plt.legend()

    # Ajouter les valeurs sur les barres
    for bar, energy in zip(bars, energies):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
                '.2e', ha='center', va='bottom', fontsize=8)

    plt.xticks(rotation=45)
    plt.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()

    print("\nRÉSUMÉ DE L'OPTIMISATION STOCHASTIQUE:")
    print("=" * 50)
    print("• Recuit simulé: exploration probabiliste")
    print("• Algorithme génétique: évolution de population")
    print("• Méthodes déterministes: exploitation locale")
    print("• Applications: problèmes multi-modaux, contraintes")
    print("• Avantages: robustesse aux minima locaux")

stochastic_optimization()
```

---

## 🎯 GUIDE DE CHOIX : Quelle Méthode pour Quel Problème ?

### **Choisissez Monte Carlo quand :**
- **Intégrales complexes** : dimension élevée, domaines irréguliers
- **Évaluation de risque** : Value at Risk, scénarios extrêmes
- **Pricing financier** : options, produits dérivés
- **Simulation physique** : mécanique statistique, dynamique

### **Choisissez les simulations déterministes quand :**
- **Équations différentielles** : systèmes dynamiques, contrôle
- **Modèles écologiques** : Lotka-Volterra, chaînes alimentaires
- **Files d'attente** : optimisation de ressources, logistique
- **Circuits électriques** : analyse temporelle, stabilité

### **Choisissez l'optimisation stochastique quand :**
- **Fonctions multi-modales** : nombreux minima locaux
- **Espaces de recherche vastes** : exploration globale nécessaire
- **Contraintes complexes** : régions faisables non convexes
- **Problèmes NP-difficiles** : optimisation combinatoire

---

## ⚠️ PIÈGES COURANTS À ÉVITER

### **Erreur #1 : Convergence de Monte Carlo**

```python
print("=== PIÈGE : CONVERGENCE MONTE CARLO ===")

# ❌ MAUVAIS : Échantillonnage insuffisant
def bad_monte_carlo_pi(n_points=100):
    """Estimation de π avec trop peu de points"""
    x = np.random.rand(n_points)
    y = np.random.rand(n_points)
    inside = (x**2 + y**2) <= 1
    pi_estimate = 4 * np.sum(inside) / n_points
    return pi_estimate

# Simulation avec différentes tailles
for n in [10, 100, 1000]:
    estimate = bad_monte_carlo_pi(n)
    error = abs(estimate - np.pi)
    print("10")

print("Problème: variance élevée avec petit échantillon")

# ✅ BON : Analyse de convergence
def good_monte_carlo_pi(n_points=10000):
    """Estimation avec analyse de convergence"""
    x = np.random.rand(n_points)
    y = np.random.rand(n_points)
    inside = (x**2 + y**2) <= 1

    # Estimation progressive
    cumulative_inside = np.cumsum(inside)
    pi_estimates = 4 * cumulative_inside / np.arange(1, n_points + 1)

    # Erreur standard
    std_error = 4 * np.sqrt(cumulative_inside * (np.arange(1, n_points + 1) - cumulative_inside)) / np.arange(1, n_points + 1)**1.5

    return pi_estimates[-1], std_error[-1]

final_estimate, final_error = good_monte_carlo_pi()
print(".6f")
print(".6f")
print("Solution: analyser la convergence et l'erreur statistique")
```

### **Erreur #2 : Pas de temps trop grand**

```python
print("=== PIÈGE : PAS DE TEMPS TROP GRAND ===")

# ❌ MAUVAIS : Pas de temps instable
def unstable_euler(dt=0.1, t_max=5):
    """Méthode d'Euler avec pas trop grand"""
    def f(t, y):
        return -10 * y  # Système instable

    t = np.arange(0, t_max, dt)
    y = np.zeros_like(t)
    y[0] = 1

    for i in range(1, len(t)):
        y[i] = y[i-1] + dt * f(t[i-1], y[i-1])

    return t, y

# Simulation instable
t_bad, y_bad = unstable_euler(dt=0.5)  # Pas trop grand
print("Simulation instable (dt=0.5):")
print(".6f")

# ✅ BON : Analyse de stabilité
def stable_euler_analysis():
    """Analyse de la stabilité numérique"""

    dt_values = [0.01, 0.05, 0.1, 0.2, 0.5]

    plt.figure(figsize=(12, 8))

    for i, dt in enumerate(dt_values):
        t, y = unstable_euler(dt=dt, t_max=2)
        plt.subplot(2, 3, i+1)
        plt.plot(t, y, 'b-', linewidth=2, label=f'dt={dt}')
        plt.plot(t, np.exp(-10*t), 'r--', linewidth=2, label='Solution exacte')
        plt.xlabel('Temps')
        plt.ylabel('y(t)')
        plt.title(f'Pas dt={dt}')
        plt.legend()
        plt.grid(True, alpha=0.3)

        # Calcul de l'erreur maximale
        y_exact = np.exp(-10*t)
        max_error = np.max(np.abs(y - y_exact))
        print("10")

    plt.tight_layout()
    plt.show()

stable_euler_analysis()
print("Règle: choisir dt < 2/|λ| où λ est la plus grande valeur propre")
```

### **Erreur #3 : Recuit simulé mal paramétré**

```python
print("=== PIÈGE : RECUIT SIMULÉ MAL PARAMÉTRÉ ===")

# ❌ MAUVAIS : Paramètres par défaut
def bad_simulated_annealing():
    """Recuit simulé avec paramètres médiocres"""

    def objective(x):
        return (x[0] - 2)**2 + (x[1] - 3)**2 + 10*np.sin(5*x[0])*np.cos(5*x[1])

    # Paramètres médiocres
    result = optimize.dual_annealing(
        objective,
        bounds=[(-5, 5), (-5, 5)],
        maxiter=10,      # Trop peu d'itérations
        initial_temp=1   # Température trop basse
    )

    return result

bad_result = bad_simulated_annealing()
print("Recuit mal paramétré:")
print(".6f")
print(f"Nombre d'évaluations: {bad_result.nfev}")

# ✅ BON : Paramètres optimisés
def good_simulated_annealing():
    """Recuit simulé avec paramètres optimisés"""

    def objective(x):
        return (x[0] - 2)**2 + (x[1] - 3)**2 + 10*np.sin(5*x[0])*np.cos(5*x[1])

    # Paramètres optimisés
    result = optimize.dual_annealing(
        objective,
        bounds=[(-5, 5), (-5, 5)],
        maxiter=1000,       # Plus d'itérations
        initial_temp=100,   # Température plus élevée
        restart_temp_ratio=1e-4,  # Refroidissement progressif
        visit=2.0,          # Paramètre de visite
        accept=-5.0         # Paramètre d'acceptation
    )

    return result

good_result = good_simulated_annealing()
print("Recuit bien paramétré:")
print(".6f")
print(f"Nombre d'évaluations: {good_result.nfev}")
print(".2f")

print("Règles pour le recuit simulé:")
print("• Température initiale: ~10-100x l'échelle du problème")
print("• Nombre d'itérations: 100-1000x la dimension")
print("• Taux de refroidissement: 0.95-0.99")
print("• Plusieurs redémarrages pour robustesse")
```

---

## 🚀 EXERCICES PRATIQUES AVANCÉS

### **Exercice 1 : Simulation de Pandémie**

```python
print("=== EXERCICE : SIMULATION DE PANDEMIE ===")

def pandemic_simulation():
    """Simulation d'une pandémie avec modèle SIR"""

    print("SIMULATION DE PANDEMIE (MODÈLE SIR)")
    print("=" * 50)

    # Paramètres du modèle SIR
    N = 10000      # Population totale
    I0 = 10        # Infectés initiaux
    R0 = 0         # Rétablis initiaux
    S0 = N - I0    # Susceptibles initiaux

    beta = 0.3     # Taux de transmission
    gamma = 0.1    # Taux de rétablissement

    t_max = 160    # Durée de simulation (jours)
    dt = 0.1       # Pas de temps

    # Équations SIR:
    # dS/dt = -βSI/N
    # dI/dt = βSI/N - γI
    # dR/dt = γI

    def sir_model(beta, gamma, S0, I0, R0, t_max, dt):
        """Simulation du modèle SIR"""

        n_steps = int(t_max / dt)
        t = np.linspace(0, t_max, n_steps + 1)

        S = np.zeros(n_steps + 1)
        I = np.zeros(n_steps + 1)
        R = np.zeros(n_steps + 1)

        # Conditions initiales
        S[0] = S0
        I[0] = I0
        R[0] = R0

        # Simulation
        for i in range(n_steps):
            # Taux
            infection_rate = beta * S[i] * I[i] / N
            recovery_rate = gamma * I[i]

            # Mise à jour (méthode d'Euler)
            S[i+1] = S[i] - infection_rate * dt
            I[i+1] = I[i] + (infection_rate - recovery_rate) * dt
            R[i+1] = R[i] + recovery_rate * dt

        return t, S, I, R

    # Simulation de base
    t, S, I, R = sir_model(beta, gamma, S0, I0, R0, t_max, dt)

    # Métriques
    peak_infection = np.max(I)
    peak_time = t[np.argmax(I)]
    total_infected = np.max(R)
    infection_rate = total_infected / N

    print("Simulation SIR de base:")
    print(".1f")
    print(".1f")
    print(".1f")
    print(".1f")

    # Reproduction number (R0)
    r0_calculated = beta / gamma
    print(".2f")

    # 2. Analyse de sensibilité
    print("\nANALYSE DE SENSIBILITÉ:")

    beta_values = [0.2, 0.3, 0.4, 0.5]
    sensitivity_results = []

    for b in beta_values:
        t_sens, S_sens, I_sens, R_sens = sir_model(b, gamma, S0, I0, R0, t_max, dt)
        peak = np.max(I_sens)
        total_inf = np.max(R_sens)
        sensitivity_results.append({
            'beta': b,
            'peak': peak,
            'total_infected': total_inf,
            'r0': b / gamma
        })

    print("Impact du taux de transmission β:")
    for result in sensitivity_results:
        print("β={:.1f}: Pic={:.0f}, Total={:.0f}, R₀={:.2f}".format(
            result['beta'], result['peak'], result['total_infected'], result['r0']
        ))

    # 3. Mesures de contrôle
    print("\nMESURES DE CONTRÔLE:")

    # Réduction du taux de transmission (confinement, masques, etc.)
    reduction_factors = [1.0, 0.8, 0.6, 0.4]  # Pas de réduction, 20%, 40%, 60%

    control_results = []

    for factor in reduction_factors:
        beta_controlled = beta * factor
        t_ctrl, S_ctrl, I_ctrl, R_ctrl = sir_model(
            beta_controlled, gamma, S0, I0, R0, t_max, dt
        )

        peak = np.max(I_ctrl)
        total_inf = np.max(R_ctrl)

        control_results.append({
            'reduction': (1-factor)*100,
            'beta': beta_controlled,
            'peak': peak,
            'total_infected': total_inf
        })

    print("Impact des mesures de contrôle:")
    for result in control_results:
        print("Réduction {:.0f}%: Pic={:.0f}, Total={:.0f}".format(
            result['reduction'], result['peak'], result['total_infected']
        ))

    # 4. Simulation Monte Carlo (incertitude)
    print("\nSIMULATION MONTE CARLO (INCERTITUDE):")

    n_simulations = 100
    beta_range = [0.25, 0.35]  # Incertitude sur β
    gamma_range = [0.08, 0.12]  # Incertitude sur γ

    mc_results = []

    np.random.seed(42)
    for sim in range(n_simulations):
        # Paramètres aléatoires
        beta_mc = np.random.uniform(beta_range[0], beta_range[1])
        gamma_mc = np.random.uniform(gamma_range[0], gamma_range[1])

        # Simulation
        t_mc, S_mc, I_mc, R_mc = sir_model(
            beta_mc, gamma_mc, S0, I0, R0, t_max, dt
        )

        peak = np.max(I_mc)
        total_inf = np.max(R_mc)

        mc_results.append({
            'peak': peak,
            'total_infected': total_inf,
            'r0': beta_mc / gamma_mc
        })

    # Analyse statistique des résultats
    peaks_mc = np.array([r['peak'] for r in mc_results])
    totals_mc = np.array([r['total_infected'] for r in mc_results])
    r0_mc = np.array([r['r0'] for r in mc_results])

    print("Analyse Monte Carlo ({} simulations):".format(n_simulations))
    print(".0f")
    print(".0f")
    print(".0f")
    print(".0f")
    print(".2f")
    print(".2f")

    # 5. Visualisation complète
    plt.figure(figsize=(18, 12))

    # Évolution temporelle de base
    plt.subplot(3, 4, 1)
    plt.plot(t, S/N, 'b-', linewidth=2, label='Susceptibles', alpha=0.8)
    plt.plot(t, I/N, 'r-', linewidth=2, label='Infectés', alpha=0.8)
    plt.plot(t, R/N, 'g-', linewidth=2, label='Rétablis', alpha=0.8)
    plt.xlabel('Temps (jours)')
    plt.ylabel('Proportion de population')
    plt.title('Évolution SIR de base')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Pic d'infection
    plt.subplot(3, 4, 2)
    plt.plot(t, I, 'r-', linewidth=2)
    plt.axvline(x=peak_time, color='orange', linestyle='--', linewidth=2,
               label='.1f')
    plt.xlabel('Temps (jours)')
    plt.ylabel('Nombre d\'infectés')
    plt.title('Pic de l\'épidémie')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Analyse de sensibilité
    plt.subplot(3, 4, 3)
    beta_vals = [r['beta'] for r in sensitivity_results]
    peaks_sens = [r['peak'] for r in sensitivity_results]

    plt.plot(beta_vals, peaks_sens, 'bo-', linewidth=2, markersize=8)
    plt.xlabel('Taux de transmission β')
    plt.ylabel('Pic d\'infection')
    plt.title('Sensibilité à β')
    plt.grid(True, alpha=0.3)

    # Impact des mesures de contrôle
    plt.subplot(3, 4, 4)
    reductions = [r['reduction'] for r in control_results]
    peaks_ctrl = [r['peak'] for r in control_results]

    plt.plot(reductions, peaks_ctrl, 'go-', linewidth=2, markersize=8)
    plt.xlabel('Réduction de transmission (%)')
    plt.ylabel('Pic d\'infection')
    plt.title('Impact des mesures')
    plt.grid(True, alpha=0.3)

    # Distribution Monte Carlo - pics
    plt.subplot(3, 4, 5)
    plt.hist(peaks_mc, bins=20, alpha=0.7, color='red', edgecolor='black', density=True)
    plt.axvline(np.mean(peaks_mc), color='darkred', linestyle='--', linewidth=2,
               label='.0f')
    plt.xlabel('Pic d\'infection')
    plt.ylabel('Densité')
    plt.title('Distribution des pics\n(Monte Carlo)')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Distribution Monte Carlo - totaux
    plt.subplot(3, 4, 6)
    plt.hist(totals_mc, bins=20, alpha=0.7, color='green', edgecolor='black', density=True)
    plt.axvline(np.mean(totals_mc), color='darkgreen', linestyle='--', linewidth=2,
               label='.0f')
    plt.xlabel('Total infectés')
    plt.ylabel('Densité')
    plt.title('Distribution des totaux\n(Monte Carlo)')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Distribution R0
    plt.subplot(3, 4, 7)
    plt.hist(r0_mc, bins=20, alpha=0.7, color='blue', edgecolor='black', density=True)
    plt.axvline(np.mean(r0_mc), color='darkblue', linestyle='--', linewidth=2,
               label='.2f')
    plt.xlabel('Nombre de reproduction R₀')
    plt.ylabel('Densité')
    plt.title('Distribution R₀\n(Monte Carlo)')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Portrait de phase (S vs I)
    plt.subplot(3, 4, 8)
    plt.plot(S/N, I/N, 'b-', linewidth=2, alpha=0.8)
    plt.scatter([S[0]/N], [I[0]/N], c='green', s=100, marker='o',
               label='Début', zorder=5)
    plt.scatter([S[-1]/N], [I[-1]/N], c='red', s=100, marker='x',
               label='Fin', zorder=5)
    plt.xlabel('Susceptibles')
    plt.ylabel('Infectés')
    plt.title('Portrait de phase')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Métriques clés
    plt.subplot(3, 4, 9)
    metrics = ['Pic infection', 'Total infectés', 'Temps pic', 'R₀']
    values = [peak_infection, total_infected, peak_time, r0_calculated]
    colors = ['red', 'green', 'orange', 'blue']

    bars = plt.bar(metrics, values, color=colors, alpha=0.7)
    plt.ylabel('Valeur')
    plt.title('Métriques clés')
    plt.xticks(rotation=45)

    # Ajouter les valeurs sur les barres
    for bar, value in zip(bars, values):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
                '.1f', ha='center', va='bottom', fontsize=8)

    plt.grid(True, alpha=0.3)

    # Comparaison des scénarios de contrôle
    plt.subplot(3, 4, 10)
    scenarios = ['Aucun contrôle'] + [f'Réduction {int(r["reduction"])}%' for r in control_results[1:]]
    peaks_scenarios = [control_results[0]['peak']] + [r['peak'] for r in control_results[1:]]

    bars = plt.bar(scenarios, peaks_scenarios, alpha=0.7, color='purple')
    plt.ylabel('Pic d\'infection')
    plt.title('Comparaison des scénarios')
    plt.xticks(rotation=45)

    for bar, peak in zip(bars, peaks_scenarios):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
                f'{int(peak)}', ha='center', va='bottom', fontsize=8)

    plt.grid(True, alpha=0.3)

    # Intervalle de confiance Monte Carlo
    plt.subplot(3, 4, 11)
    peak_mean = np.mean(peaks_mc)
    peak_std = np.std(peaks_mc)
    peak_ci_lower = peak_mean - 1.96 * peak_std
    peak_ci_upper = peak_mean + 1.96 * peak_std

    plt.hist(peaks_mc, bins=20, alpha=0.7, color='red', edgecolor='black', density=True)
    plt.axvline(peak_mean, color='darkred', linestyle='-', linewidth=2, label='Moyenne')
    plt.axvline(peak_ci_lower, color='orange', linestyle='--', linewidth=2, label='IC 95%')
    plt.axvline(peak_ci_upper, color='orange', linestyle='--', linewidth=2)
    plt.xlabel('Pic d\'infection')
    plt.ylabel('Densité')
    plt.title('Intervalle de confiance\n(Monte Carlo)')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Projection temporelle
    plt.subplot(3, 4, 12)
    # Projection basée sur R0
    r0_range = np.linspace(1.5, 4.0, 50)
    projected_peaks = []

    for r0 in r0_range:
        beta_proj = r0 * gamma
        _, _, I_proj, _ = sir_model(beta_proj, gamma, S0, I0, R0, t_max, dt)
        projected_peaks.append(np.max(I_proj))

    plt.plot(r0_range, projected_peaks, 'b-', linewidth=2, alpha=0.8)
    plt.axvline(r0_calculated, color='red', linestyle='--', linewidth=2,
               label='.2f')
    plt.xlabel('R₀')
    plt.ylabel('Pic d\'infection')
    plt.title('Projection R₀')
    plt.legend()
    plt.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()

    # Rapport final
    print("\nRAPPORT DE SIMULATION PANDEMIE:")
    print("=" * 50)
    print("• Modèle: SIR (Susceptibles-Infectés-Rétablis)")
    print(".1f")
    print(".1f")
    print(".1f")
    print("• Analyse de sensibilité: impact des paramètres")
    print("• Mesures de contrôle: réduction de transmission")
    print("• Incertitude: Monte Carlo avec intervalles de confiance")
    print("• Recommandations: surveillance du pic et mesures préventives")

pandemic_simulation()
```

---

## 🎉 CONCLUSION

**Les simulations complexes permettent de modéliser des phénomènes réels complexes** avec une précision remarquable. NumPy offre les outils nécessaires pour implémenter efficacement ces méthodes numériques avancées.

**Règle d'or :**
- **Choisir le modèle approprié** au phénomène étudié
- **Valider avec des données réelles** quand disponibles
- **Analyser la sensibilité** aux paramètres
- **Quantifier l'incertitude** avec Monte Carlo
- **Interpréter les résultats** dans le contexte métier

---

## 📋 POINTS CLÉS À RETENIR

### **Monte Carlo :**
✅ **Échantillonnage aléatoire** : exploration de l'espace
✅ **Réduction de variance** : variables antithétiques, contrôle
✅ **Convergence** : analyse statistique des résultats
✅ **Applications financières** : pricing, risque, optimisation

### **Systèmes Dynamiques :**
✅ **Équations différentielles** : Euler, Runge-Kutta
✅ **Stabilité numérique** : choix du pas de temps
✅ **Conservation** : vérification des invariants
✅ **Écologie/Physique** : Lotka-Volterra, oscillateurs

### **Optimisation Stochastique :**
✅ **Recuit simulé** : exploration probabiliste
✅ **Algorithmes génétiques** : évolution de population
✅ **Fonctions multi-modales** : évasion des minima locaux
✅ **Contraintes** : méthodes de pénalité

### **Bonnes Pratiques :**
✅ **Validation** : comparaison avec solutions analytiques
✅ **Analyse d'erreur** : stabilité et convergence
✅ **Performance** : vectorisation et optimisation
✅ **Interprétation** : signification physique des résultats
✅ **Documentation** : paramètres et hypothèses
