import matplotlib.pyplot as plt
import pandas as pd


def plot_best_route_progress(best_lengths):
    """
    Rysuje wykres zmian długości najlepszej trasy w kolejnych pokoleniach.
    :param best_lengths: lista długości najlepszej trasy w każdym pokoleniu
    """
    plt.figure(figsize=(8, 4))
    plt.plot(best_lengths, marker='o')
    plt.title('Zmiana długości najlepszej trasy w kolejnych pokoleniach')
    plt.xlabel('Pokolenie')
    plt.ylabel('Długość trasy [km]')
    plt.grid(True)
    plt.tight_layout()
    plt.show()

def save_best_route_progress(best_lengths, path):
    """
    Zapisuje wykres zmian długości najlepszej trasy do pliku PNG.
    """
    plt.figure(figsize=(8, 4))
    plt.plot(best_lengths, marker='o')
    plt.title('Zmiana długości najlepszej trasy w kolejnych pokoleniach')
    plt.xlabel('Pokolenie')
    plt.ylabel('Długość trasy [km]')
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(path)
    plt.close()


def plot_population_histogram(lengths, generation=None):
    """
    Rysuje histogram długości tras w populacji.
    :param lengths: lista długości tras w populacji
    :param generation: numer pokolenia (opcjonalnie, do podpisu)
    """
    plt.figure(figsize=(6, 4))
    plt.hist(lengths, bins=15, color='skyblue', edgecolor='black')
    title = 'Histogram długości tras w populacji'
    if generation is not None:
        title += f' (pokolenie {generation})'
    plt.title(title)
    plt.xlabel('Długość trasy [km]')
    plt.ylabel('Liczba osobników')
    plt.tight_layout()
    plt.show()

def save_population_histogram(lengths, path, generation=None):
    """
    Zapisuje histogram długości tras w populacji do pliku PNG.
    """
    plt.figure(figsize=(6, 4))
    plt.hist(lengths, bins=15, color='skyblue', edgecolor='black')
    title = 'Histogram długości tras w populacji'
    if generation is not None:
        title += f' (pokolenie {generation})'
    plt.title(title)
    plt.xlabel('Długość trasy [km]')
    plt.ylabel('Liczba osobników')
    plt.tight_layout()
    plt.savefig(path)
    plt.close()


def show_osrm_distance_table(distances):
    """
    Wyświetla tabelę dystansów OSMR jako DataFrame.
    :param distances: słownik dystansów distances[a][b]
    """
    df = pd.DataFrame(distances)
    print(df)
    return df

def save_osrm_distance_table(distances, path):
    """
    Zapisuje tabelę dystansów OSMR do pliku CSV.
    """
    df = pd.DataFrame(distances)
    df.to_csv(path)
    return df

def save_scatter_plot(x, y, path, xlabel='', ylabel='', title=''):
    """
    Zapisuje scatter plot do pliku PNG.
    """
    plt.figure(figsize=(6, 4))
    plt.scatter(x, y, c='red', alpha=0.7)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.title(title)
    plt.tight_layout()
    plt.savefig(path)
    plt.close()

def generate_html_report(report_path, city_name, map_path, best_route, total_km, plot_paths):
    """
    Tworzy prosty raport HTML z podsumowaniem i wykresami.
    :param report_path: ścieżka do pliku HTML
    :param city_name: nazwa miasta
    :param map_path: ścieżka do mapy HTML
    :param best_route: lista punktów
    :param total_km: długość trasy
    :param plot_paths: lista ścieżek do plików PNG z wykresami
    """
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(f"""
<html><head><meta charset='utf-8'><title>Raport trasy - {city_name}</title></head><body>
<h1>Raport trasy - {city_name}</h1>
<h2>Najlepsza trasa</h2>
<p>{' → '.join(best_route)}</p>
<p><b>Całkowity dystans:</b> {total_km:.2f} km</p>
<h2>Mapa</h2>
<p><a href='{map_path}'>Otwórz mapę</a></p>
<h2>Wykresy</h2>
""")
        for plot in plot_paths:
            f.write(f"<img src='{plot}' style='max-width:600px;'><br>")
        f.write("</body></html>")

# Przykład użycia:
# best_lengths = [10.2, 9.8, 9.5, 9.3, ...]
# plot_best_route_progress(best_lengths)
# lengths = [10.2, 11.1, 9.8, 10.5, ...]
# plot_population_histogram(lengths, generation=5)
# show_osrm_distance_table(distances)
