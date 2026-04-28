import questionary
from data import cities_data
from osrm import fetch_osrm_data
from ga import GeneticOptimizer
from map_utils import create_route_map
import os
from datetime import datetime
import visualization
import random

def main():
    city_name = questionary.select("Wybierz miasto:", choices=list(cities_data.keys())).ask()
    if not city_name: return

    selected_names = questionary.checkbox(
        f"Wybierz punkty w {city_name}:",
        choices=list(cities_data[city_name].keys())
    ).ask()

    if not selected_names or len(selected_names) < 2:
        print("Wybierz minimum 2 punkty!")
        return

    selected_coords = {name: cities_data[city_name][name] for name in selected_names}

    distances, geometries = fetch_osrm_data(selected_coords)

    print("[2/3] Optymalizacja trasy...")
    optimizer = GeneticOptimizer(selected_names, distances)

    pop_size = 50
    generations = 200
    best_lengths = []
    population_lengths = []

    population = [random.sample(selected_names, len(selected_names)) for _ in range(pop_size)]
    for gen in range(generations):
        population.sort(key=optimizer._route_length)
        selected = population[:pop_size//2]
        new_population = list(selected)
        best_lengths.append(optimizer._route_length(population[0]))
        population_lengths.append([optimizer._route_length(ind) for ind in population])
        while len(new_population) < pop_size:
            p1, p2 = random.sample(selected, 2)
            child = optimizer._crossover(p1, p2)
            if random.random() < 0.2:
                idx1, idx2 = random.sample(range(len(child)), 2)
                child[idx1], child[idx2] = child[idx2], child[idx1]
            new_population.append(child)
        population = new_population
    best_route = min(population, key=optimizer._route_length)
    optimizer.best_length = optimizer._route_length(best_route)

    date_str = datetime.now().strftime("%Y-%m-%d")
    result_dir = os.path.join("Result", date_str)
    os.makedirs(result_dir, exist_ok=True)

    print("[3/3] Generowanie mapy...")

    total_km, saved_path = create_route_map(
        best_route,
        selected_coords,
        geometries,
        distances,
        city_name=city_name
    )

    import shutil
    map_filename = os.path.basename(saved_path)
    new_map_path = os.path.join(result_dir, map_filename)
    shutil.move(saved_path, new_map_path)

    plot1_path = os.path.join(result_dir, f"best_route_progress.png")
    visualization.save_best_route_progress(best_lengths, plot1_path)

    plot2_path = os.path.join(result_dir, f"population_histogram_last.png")
    visualization.save_population_histogram(population_lengths[-1], plot2_path, generation=generations)

    plot3_path = os.path.join(result_dir, f"scatter_best_vs_generation.png")
    visualization.save_scatter_plot(
        list(range(1, generations+1)), best_lengths, plot3_path,
        xlabel='Pokolenie', ylabel='Najlepsza długość [km]', title='Najlepsza długość vs pokolenie')

    table_path = os.path.join(result_dir, f"osrm_distances.csv")
    visualization.save_osrm_distance_table(distances, table_path)
    
    report_path = os.path.join(result_dir, f"raport_{city_name}.html")
    visualization.generate_html_report(
        report_path,
        city_name,
        map_filename,
        best_route,
        total_km,
        [os.path.basename(plot1_path), os.path.basename(plot2_path), os.path.basename(plot3_path)]
    )

    print(f"Sukces! Wyniki zapisane w: {result_dir}")
    print(f"Raport: {report_path}")
    print("\n" + "="*40)
    print(f"Najlepsza trasa: {' -> '.join(best_route)}")
    print(f"Całkowity dystans: {total_km:.2f} km")
    score = optimizer.route_score_percent(best_route)
    print(f"Ocenia najlepszej trasy: {score:.2f}% względem najlepszego rozwiązania.")

    print("Mapa, wykresy i raport zapisane w katalogu wyniku.")
    print("="*40)

   
if __name__ == "__main__":
    main()