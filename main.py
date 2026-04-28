import questionary
from data import cities_data
from osrm import fetch_osrm_data
from ga import GeneticOptimizer
from map_utils import create_route_map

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
    best_route = optimizer.run(pop_size=50, generations=200)

    print("[3/3] Generowanie mapy...")
    total_km, saved_path = create_route_map(
    best_route, 
    selected_coords, 
    geometries, 
    distances, 
    city_name=city_name 
    )   

    print(f"Sukces! Mapa została zapisana w: {saved_path}")

    print("\n" + "="*40)
    print(f"Najlepsza trasa: {' -> '.join(best_route)}")
    print(f"Całkowity dystans: {total_km:.2f} km")
    print("Mapa została zapisana jako mapa.html")
    print("="*40)

if __name__ == "__main__":
    main()