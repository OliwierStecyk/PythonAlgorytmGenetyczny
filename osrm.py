import requests

def fetch_osrm_data(selected_places):
    place_names = list(selected_places.keys())
    distances = {a: {b: 0 for b in place_names} for a in place_names}
    geometries = {a: {b: [] for b in place_names} for a in place_names}

    print(f"\n[1/3] Pobieranie tras OSRM dla {len(place_names)} punktów...")
    
    for a in place_names:
        for b in place_names:
            if a == b: continue
            
            url = f"http://router.project-osrm.org/route/v1/foot/{selected_places[a][1]},{selected_places[a][0]};{selected_places[b][1]},{selected_places[b][0]}?overview=full&geometries=geojson"
            
            try:
                r = requests.get(url).json()
                distances[a][b] = r["routes"][0]["distance"] / 1000
                geometries[a][b] = [(lat, lon) for lon, lat in r["routes"][0]["geometry"]["coordinates"]]
            except:
                distances[a][b] = 999
                
    return distances, geometries


if __name__ == "__main__":

    test_places = {
        "A": (50.054, 19.936),
        "B": (50.061, 19.937),
        "C": (50.048, 19.944)
    }
    dist, geom = fetch_osrm_data(test_places)
    print("Distances:", dist)
    print("Geometries:", geom)