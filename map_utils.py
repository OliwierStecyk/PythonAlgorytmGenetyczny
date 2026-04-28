import folium
import os
from datetime import datetime

def create_route_map(best_route, places, geometries, distances, city_name="trasa", method_name=None):
    output_dir = "Result"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    method_str = f"_{method_name}" if method_name else ""
    filename = f"mapa_{city_name}{method_str}_{timestamp}.html"
    
    full_path_to_file = os.path.join(output_dir, filename)
    avg_lat = sum([p[0] for p in places.values()]) / len(places)
    avg_lon = sum([p[1] for p in places.values()]) / len(places)
    
    m = folium.Map(location=[avg_lat, avg_lon], zoom_start=14, tiles="CartoDB Positron")
    if method_name:
        folium.map.Marker(
            [avg_lat, avg_lon],
            icon=folium.DivIcon(html=f'<div style="background:rgba(255,255,255,0.8);border:1px solid #333;padding:4px;border-radius:5px;font-size:12px;">Metoda: <b>{method_name}</b></div>')
        ).add_to(m)
    total_km = 0
    full_route_geometry = []

    for i, name in enumerate(best_route):
        folium.CircleMarker(places[name], radius=8, color="red", fill=True).add_to(m)
        folium.Marker(
            places[name], 
            icon=folium.DivIcon(html=f'<div style="background:white; border:1px solid red; padding:3px; border-radius:3px; font-size:10px; font-weight:bold;">{i+1}. {name}</div>')
        ).add_to(m)

        if i > 0:
            prev_name = best_route[i-1]
            segment_dist = distances[prev_name][name] 
            total_km += segment_dist
            full_route_geometry.extend(geometries[prev_name][name])

            path_coords = geometries[prev_name][name]
            if path_coords:
                mid_idx = len(path_coords) // 2
                mid_point = path_coords[mid_idx] 
                
                folium.Marker(
                    location=mid_point,
                    icon=folium.DivIcon(html=f'''
                        <div style="
                            background: rgba(255, 255, 255, 0.8);
                            border: 1px solid blue;
                            border-radius: 5px;
                            padding: 2px 5px;
                            color: blue;
                            font-size: 9px;
                            font-weight: bold;
                            white-space: nowrap;
                        ">
                            {segment_dist:.2f} km
                        </div>''')
                ).add_to(m)

    folium.PolyLine(full_route_geometry, color="blue", weight=5, opacity=0.7).add_to(m)
    
    m.save(full_path_to_file)
    return total_km, full_path_to_file