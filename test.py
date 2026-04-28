import os
from datetime import datetime

places = {
    "Wawel": (50.054, 19.936),
    "Rynek": (50.061, 19.937),
    "Kazimierz": (50.048, 19.944),
    "Kawiarnia": (50.060, 19.940),
    "Muzeum": (50.057, 19.945)
}
place_names = list(places.keys())

timestamp = datetime.now().strftime("%Y-%m-%d")
filename = f"mapa_1_{timestamp}.html"

print(f"timestamp -> {timestamp} |||  filename -> {filename}")
