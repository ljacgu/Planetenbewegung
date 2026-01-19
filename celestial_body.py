import numpy as np
import datetime

# Data der planeten (Source: NASA Planetary Fact Sheet & other astronomical data sources)
# Semi-major axis in AU, Period in erde days, Inclination in degrees.
planet_data = {
    'Merkur': {'radius': 0.387, 'period': 88.0, 'inclination': 7.0, 'color': 'gray'},
    'Venus': {'radius': 0.723, 'period': 224.7, 'inclination': 3.4, 'color': 'orange'},
    'Erde': {'radius': 1.0, 'period': 365.25, 'inclination': 0.0, 'color': 'blue'},
    'Mars': {'radius': 1.524, 'period': 687.0, 'inclination': 1.8, 'color': 'red'},
    'Jupiter': {'radius': 5.203, 'period': 4332.5, 'inclination': 1.3, 'color': 'tan'},
    'Saturn': {'radius': 9.537, 'period': 10759, 'inclination': 2.5, 'color': 'gold'},
    'Uranus': {'radius': 19.191, 'period': 30688.5, 'inclination': 0.8, 'color': 'lightblue'},
    'Neptune': {'radius': 30.069, 'period': 60182, 'inclination': 1.8, 'color': 'darkblue'},
}

class CelestialBody:
    """A class to represent a celestial body and calculate its position."""
    def __init__(self, name, data):
        self.name = name
        self.radius = data['radius']  # Semi-major axis (AU)
        self.period = data['period']    # Period (Tage)
        self.color = data['color']
        
        self.inclination = np.deg2rad(data['inclination']) # Inclination 

    def get_position_2d(self, date):
        """Kalkuliert 2D position in die Ekliptikebene für ein gegebenes Datum."""
        # Für einfachere Berechnung, wir vermuten, dass startwert t=0 (1. Jan 2026) und winkel ist 0.
        start_date = datetime.date(2026, 1, 1)
        days = (date - start_date).days
        angle = 2 * np.pi * (days / self.period)
        x = self.radius * np.cos(angle)
        y = self.radius * np.sin(angle)
        return x, y

# Erstelle Instanzen für die Planeten
planets = {name: CelestialBody(name, data) for name, data in planet_data.items()}

if __name__ == '__main__':
    erde = planets['Erde']
    today = datetime.date(2026, 1, 12)
    x, y = erde.get_position_2d(today)
    print(f"Position von Erde am {today}: x={x:.2f} AU, y={y:.2f} AU")
